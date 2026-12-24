"""Prospective blinded allocation. No scores. Private plan must stay with organizer."""
import itertools
import json
import random
import secrets
import shutil
from collections import Counter
from pathlib import Path
from stage7_design import D, SCHEMA, RUBRIC, ROOT, read, sha, require, TOPICS, old
from prepare_reconciled_blinded_reassessment import empty_row
from validate_contextual_batch import prefix, validate_batch
from verify_contextual_packet import verify

def allocation(plan):
    rng=random.Random(7012027)
    records=plan['records']
    lookup={(s['prompt_id'],s['condition'],s['sample_id']):s for s in records}
    require(len(lookup)==len(records)==480,'plan coverage')
    names=sorted({c for _,c,_ in lookup})
    prompts=sorted({p for p,_,_ in lookup})
    rng.shuffle(names)
    rng.shuffle(prompts)
    flip={(p,c):rng.randrange(2) for p in prompts for c in names}
    blocks=[]
    # One 240-key cycle enumerates Z15 x Z16 by coprimality.
    for epoch in range(2):
        if epoch:
            rng.shuffle(names)
            rng.shuffle(prompts)
        for j in range(20):
            packet=[]
            for i in range(12*j,12*j+12):
                p,c=prompts[i%15],names[i%16]
                packet.append(lookup[p,c,epoch^flip[p,c]])
            rng.shuffle(packet)
            blocks.append(packet)
    rng.shuffle(blocks)
    # Choose one packet omitting each of four complementary condition quartets.
    # Repack audit rows later so no primary packet is copied intact.
    for ix in itertools.combinations(range(40),4):
        subset=[s for i in ix for s in blocks[i]]
        if set(Counter(s['condition'] for s in subset).values())!={3} or len({s['condition'] for s in subset})!=16:
            continue
        if sorted(Counter(s['topic'] for s in subset).values())!=[9,9,10,10,10]:
            continue
        if any(len({s['prompt_id'] for s in subset if s['condition']==c})<3 for c in names):
            continue
        audit=[blocks[i].copy() for i in ix]
        for _ in range(2000):
            a,b=rng.sample(audit,2)
            i,j=rng.randrange(12),rng.randrange(12)
            a[i],b[j]=b[j],a[i]
            if not all(len({s[k] for s in packet})==12 for packet in (a,b) for k in ('condition','prompt_id')):
                a[i],b[j]=b[j],a[i]
        rng.shuffle(audit)
        for a in audit:
            rng.shuffle(a)
        break
    else:
        raise ValueError('No balanced audit')
    result={}
    for name,packets in [('primary',blocks),('repeat',audit)]:
        result[name]=[[s['record_id'] for s in packet] for packet in packets]
    validate_allocation(plan,result)
    return result

def validate_allocation(plan,layout):
    index={s['record_id']:s for s in plan['records']}
    require(len(index)==480,'planned IDs')
    for arm,n in [('primary',40),('repeat',4)]:
        packets=layout[arm]
        ids=[rid for packet in packets for rid in packet]
        require(len(packets)==n and len(ids)==len(set(ids))==12*n and set(ids)<=index.keys(),'allocation')
        for packet in packets:
            require(len(packet)==12 and all(len({index[i][k] for i in packet})==12
                for k in ('condition','prompt_id')),'packet duplicate')
        require(Counter(index[i]['condition'] for i in ids)==dict.fromkeys(
            {r['condition'] for r in index.values()},3*n//4),'condition balance')
        counts=Counter(index[i]['topic'] for i in ids)
        require(set(counts)==set(TOPICS) and max(counts.values())-min(counts.values())<=1,'topic balance')

def template(review_id,s,text):
    first,count,total=prefix(text)
    return empty_row(review_id,dict(prompt_context=s['prompt_text'],full_continuation=text,
        first_80_word_text=first,first_80_word_count=count,generated_word_count=total))

def write_batch(folder,rows):
    # Separate isolated directories use a packet-local batch_01 name for the v2.1 allowlist.
    folder.mkdir(parents=True,exist_ok=False)
    require(validate_batch(rows,rows,read(SCHEMA),blank=True)['passed'],'blank validation')
    name='batch_01.jsonl'
    (folder/name).write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rows))
    for src,dst in [(SCHEMA,SCHEMA.name),(RUBRIC/'review_protocol_v2_1.md','review_protocol_v2_1.md'),
                    (RUBRIC/'ANNOTATION_SESSION_PROMPT.md','ANNOTATION_SESSION_PROMPT.md'),
                    (ROOT/'scripts/validate_contextual_batch.py','validate_batch.py'),
                    (ROOT/'scripts/verify_contextual_packet.py','verify_packet.py')]:
        shutil.copyfile(src,folder/dst)
    hashes={p.name:sha(p) for p in folder.iterdir()}
    old.atomic(folder/'packet_manifest.json',dict(protocol_version='2.1',schema_version=2,
        batch=dict(file=name,records=12,sha256=hashes[name]),files_sha256=hashes,source_records_immutable=True))
    verify(folder)

def prepare(run,out):
    """Offline organizer only, after future full run. Never writes scored records."""
    from run_stage7_confirmation import preflight, verify_saved
    plan,toks,inv=preflight('production')
    require(read(run/'plan.json')==plan and read(run/'completion.json')['records']==480,'incomplete run')
    rows=verify_saved(run,plan,toks,inv)
    require(len(rows)==480,'missing records')
    layout=allocation(plan)
    require(layout==read(D/'private/allocation.json'),'allocation drift')
    out.mkdir(mode=0o700,parents=True,exist_ok=False)
    links={}
    for arm,packets in layout.items():
        for ids in packets:
            packet=secrets.token_hex(16)
            blank=[]
            for rid in ids:
                uid=secrets.token_hex(16)
                require(uid not in links,'review ID collision')
                links[uid]=dict(arm=arm,packet=packet,record_id=rid,record_sha256=rows[rid]['record_sha256'])
                blank.append(template(uid,rows[rid]['spec'],rows[rid]['continuation']))
            write_batch(out/'packets'/packet,blank)
    old.atomic(out/'private_linkage.json',links)

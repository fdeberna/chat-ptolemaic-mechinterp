"""Pure functions for complete matched binary outcomes. No historical or model data."""
from itertools import product
import numpy as np
from stage7_design import FACT, CONTROLS, masks, require

def equal(a,b):
    require(np.allclose(a,b,rtol=0,atol=1e-12),'contrast identity')

def contrasts(y):
    """Accept one scalar per condition or aligned vectors, including cell means."""
    require(set(y)==set(masks()),'condition coverage')
    y={k:np.asarray(v,dtype=float) for k,v in y.items()}
    require(len({v.shape for v in y.values()})==1 and
            all(np.isfinite(v).all() for v in y.values()),'matching')
    f={bits:y[name] for bits,name in FACT.items()}
    z={}
    # Boolean lattice inversion for treatment coding
    for bits in FACT:
        key=''.join(c for c,on in zip('ACB',bits) if on) or '0'
        z[key]=sum((-1)**(sum(bits)-sum(t))*v for t,v in f.items()
                   if all(i<=j for i,j in zip(t,bits)))
    for (a,c,b),v in f.items():
        equal(v,z['0']+a*z['A']+c*z['C']+b*z['B']+a*c*z['AC']+
              a*b*z['AB']+c*b*z['CB']+a*c*b*z['ACB'])
    d={f'd{a}{b}':f[a,1,b]-f[a,0,b] for a,b in product(range(2),repeat=2)}
    r={**d,**{'beta_'+k:v for k,v in z.items()},'average_C':sum(d.values())/4,
       'early_B0':d['d10']-d['d00'],'early_B1':d['d11']-d['d01'],
       'late_A0':d['d01']-d['d00'],'late_A1':d['d11']-d['d10'],
       'J_ACB':d['d11']-d['d10']-d['d01']+d['d00']}
    equal(r['average_C'],z['C']+(z['AC']+z['CB'])/2+z['ACB']/4)
    equal(d['d00'],z['C'])
    equal(r['early_B0'],z['AC'])
    equal(r['late_A0'],z['CB'])
    for v in (z['ACB'],r['early_B1']-r['early_B0'],r['late_A1']-r['late_A0']):
        equal(r['J_ACB'],v)
    pairs={'C':('candidate_only','candidate_removed')}
    pairs.update({str(k): (f'only_{k}_{k+2}',f'without_{k}_{k+2}') for k in CONTROLS})
    for k,(only,removed) in pairs.items():
        r['S_'+k]=y[only]-y['base']
        r['N_'+k]=y['intact']-y[removed]
        r['J_'+k]=r['N_'+k]-r['S_'+k]
        equal(r['J_'+k],y['intact']-y[removed]-y[only]+y['base'])
        if k!='C':
            r['DS_'+k]=r['S_C']-r['S_'+k]
            r['DN_'+k]=r['N_C']-r['N_'+k]
            equal(r['DS_'+k],y['candidate_only']-y[only])
            equal(r['DN_'+k],y[removed]-y['candidate_removed'])
    for key,endpoint in [('S','d00'),('N','d11')]:
        equal(r[key+'_C'],r[endpoint])
        r['D'+key+'_mean']=sum(r['D'+key+'_'+str(k)] for k in CONTROLS)/4
        equal(r['D'+key+'_mean'],r[key+'_C']-sum(r[key+'_'+str(k)] for k in CONTROLS)/4)
    equal(r['J_C'],r['early_B0']+r['late_A1'])
    equal(r['J_C'],r['early_B1']+r['late_A0'])
    return r

def matched(y):
    require(all(np.asarray(v).shape==(30,) and np.isin(v,[0,1]).all() for v in y.values()),'30 binary keys')
    r=contrasts(y)
    means=contrasts({k:np.mean(v) for k,v in y.items()})
    for k in r:
        equal(r[k].mean(),means[k])
    return r

def quality(row,strict=False):
    w=row['full_answer']
    q=row['quality']
    return (w['mechanism']['label']=='substantive' and w['answers_question']['label']=='yes'
            and q['incoherence']['label']=='no' and
            (not strict or q['truncation_prevents_conclusion']['label']=='no'))

def transitions(before,after,q0,q1):
    raw=[np.asarray(v) for v in (before,after,q0,q1)]
    require(all(v.shape==(30,) and np.isin(v,[0,1]).all() for v in raw),'30 matched flags')
    m,n,p,q=[v.astype(int) for v in raw]
    r=dict(suppression=m*(1-n),activation=(1-m)*n,net=m-n,delta_Q=q-p)
    for a,b in product(range(2),repeat=2):
        flag=(p==a)&(q==b)
        for key in ['suppression','activation','net']:
            r[f'{key}_{a}{b}']=r[key]*flag
    for key in ['suppression','activation','net']:
        equal(r[key],sum(r[key+'_'+k] for k in ['00','01','10','11']))
        r['selective_'+key]=r[key+'_11']
    equal(r['net'],r['suppression']-r['activation'])
    equal(r['selective_net'],r['selective_suppression']-r['selective_activation'])
    return r

def summarize(values):
    """Ordered topic, prompt, seed. Reuse identical draws across every endpoint."""
    v=np.asarray(values,dtype=float).reshape(5,3,2)
    prompts=v.mean(axis=2)
    topics=prompts.mean(axis=1)
    full=float(topics.mean())
    # Sum the retained values directly to avoid spurious deletion sign flips.
    drop_p=[np.mean([np.delete(row,j).mean() if t==i else row.mean()
            for t,row in enumerate(prompts)]) for i,j in product(range(5),range(3))]
    drop_t=[np.delete(topics,t).mean() for t in range(5)]
    rng=np.random.Generator(np.random.PCG64(7012026))
    ix=rng.integers(0,3,size=(10000,5,3))
    boot=prompts[np.arange(5)[None,:,None],ix].mean(axis=(1,2))
    lo,hi=np.percentile(boot,[2.5,97.5],method='linear')
    deletions=np.round(drop_p+drop_t,14)
    return dict(mean=full,prompt=prompts.flatten().tolist(),topic=topics.tolist(),
        seed=v.mean(axis=(0,1)).tolist(),omit_prompt=drop_p,omit_topic=drop_t,
        minimum=min(deletions),maximum=max(deletions),reversals=int(sum(deletions*round(full,14)<-1e-12)),
        zeros=int(sum(deletions==0)),negative_topics=int(sum(np.round(topics,14)<-1e-12)),low=lo,high=hi)

def evidence(summary,kind):
    """Separate sign, magnitude, composition and precision. Inputs in proportions."""
    require(kind in ('effect','specificity','modification','selective'),'dimension')
    margin=.05 if kind in ('specificity','selective') else .10
    point=round(float(summary['mean']),14)
    sign=0 if abs(point)<=1e-12 else int(np.sign(point))
    direction={'effect':-1,'specificity':-1,'modification':sign,'selective':1}[kind]
    deleted=[round(float(x),14) for x in summary['omit_prompt']+summary['omit_topic']]
    return dict(direction=sign,material=bool(sign and direction*point>=margin-1e-12),
                strict_sign_retained=all(sign*v>1e-12 for v in deleted),
                range_excludes_zero=bool(round(float(summary['low']),14)>1e-12 or
                                         round(float(summary['high']),14)<-1e-12),
                supports_negative=bool(round(float(summary['high']),14)<-1e-12))

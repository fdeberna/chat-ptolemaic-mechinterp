"""CPU-only Gram diagnostics. Reads only the adapter factor file and metadata."""
import math
import numpy as np
from safetensors import safe_open
from stage7_design import D, PIN, inputs, inventory, paths, read, require, sha, table, CONTROLS, old

def squared(a,b,scale):
    a,b=np.asarray(a,dtype=np.float64),np.asarray(b,dtype=np.float64)
    require(a.ndim==b.ndim==2 and a.shape[0]==b.shape[1] and
            np.isfinite(a).all() and np.isfinite(b).all(),'invalid factors')
    g,h=b.T@b,a@a.T
    v=float(scale**2*np.trace(g@h))
    cross=float(scale**2*np.sum(g*h.T))
    require(math.isfinite(v) and v>=0 and math.isclose(v,cross,rel_tol=1e-12),'Gram check')
    return v

def main():
    out=D/'adapter_norms'
    folder=paths(inputs())[1]
    src=folder/'adapter_model.safetensors'
    cfg=read(folder/'adapter_config.json')
    require(sha(src)==PIN and not any(cfg.get(k) for k in
        ['use_dora','use_rslora','rank_pattern','alpha_pattern','fan_in_fan_out']),'adapter variant')
    inv=inventory()
    rows=[]
    with safe_open(str(src),framework='numpy') as f:
        require(set(f.keys())=={r[k+'_tensor_key'] for r in inv for k in 'AB'} and len(f.keys())==392,'keys')
        for r in inv:
            rank=int(r['rank'])
            s=cfg['lora_alpha']/cfg['r']
            require(rank==cfg['r']==16 and cfg['lora_alpha']==int(r['alpha'])==32 and
                    s==float(r['intrinsic_scaling'])==2,'scaling')
            for k in 'AB':
                require(r[k+'_tensor_key']==r['expected_peft_module_path']+'.lora_'+k+'.weight','factor path')
            a,b=[f.get_tensor(r[k+'_tensor_key']) for k in 'AB']
            require(a.dtype==b.dtype==np.float32 and a.shape==(rank,int(r['input_features'])) and
                    b.shape==(int(r['output_features']),rank),'factor schema')
            v=squared(a,b,s)
            rows.append(dict(block=int(r['saved_layer']),component=r['component'],projection=r['projection'],
                module=r['base_module_path'],rank=rank,scale=s,squared_norm=v,frobenius=math.sqrt(v)))
    table(out/'modules.csv',rows)
    def group(label,subset):
        v=math.fsum(r['squared_norm'] for r in subset)
        return dict(group=label,matrices=len(subset),squared_norm=v,frobenius=math.sqrt(v))
    total=group('U',rows)
    for key in ['block','projection','component']:
        groups=[group(v,[r for r in rows if r[key]==v]) for v in sorted({r[key] for r in rows})]
        require(math.isclose(sum(g['squared_norm'] for g in groups),total['squared_norm'],rel_tol=1e-13),'aggregation')
        table(out/(key+'.csv'),groups)
    for name,spans in [('intervals',[(f'{i}-{i+2}',i,i+2) for i in [5,*CONTROLS]]),
                       ('factorial',[('A',1,4),('C',5,7),('B',8,28)])]:
        groups=[dict(**group(label,[r for r in rows if i<=r['block']<=j]),first=i,last=j) for label,i,j in spans]
        if name=='factorial':
            require(math.isclose(sum(r['squared_norm'] for r in groups),total['squared_norm'],rel_tol=1e-13),'factorial total')
        table(out/(name+'.csv'),groups)
    old.atomic(out/'definitions.json',dict(adapter_sha256=PIN,total=total,relative_norms='unavailable',
        squared_norm='s² trace((B.T @ B) @ (A @ A.T)), float64. Sum over distinct matrices before square root.',
        frobenius='sqrt(squared_norm) in stored parameter units. group is block, projection, component or span.',
        checks='392 unique FP32 tensors, finite, shapes and paths matched, alpha 32 / rank 16, trace vs elementwise sum rtol 1e-12'))
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    fig,ax=plt.subplots(figsize=(10,3.6),layout='constrained')
    x=np.arange(1,29)
    for n,c,col,marker in [('All',None,'#162f48','o'),('Attention','self_attn','#087b76','s'),('MLP','mlp','#b24a17','^')]:
        y=[group(i,[r for r in rows if r['block']==i and (not c or r['component']==c)])['frobenius'] for i in x]
        ax.plot(x,y,color=col,label=n,lw=1.7,ms=4,marker=marker)
    ax.axvspan(4.5,7.5,color='#ffedbf',zorder=-1,label='Blocks 5–7')
    ax.set(xlim=(.5,28.5),ylim=(0,None),xticks=x,xlabel='Transformer block (one-based)',ylabel='Frobenius norm')
    ax.spines[['top','right']].set_visible(False)
    ax.grid(axis='y',alpha=.18)
    ax.set_title('Effective adapter update by depth',loc='left',weight='bold',pad=29)
    ax.legend(ncol=4,bbox_to_anchor=(0,1.01),loc='lower left',frameon=False,borderaxespad=0)
    for ext in ['png','svg']:
        fig.savefig(out/('depth.'+ext),dpi=180)
    plt.close(fig)

if __name__=='__main__':
    main()

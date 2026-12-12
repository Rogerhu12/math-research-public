"""Combine saved intrinsic-pressure fields on actual Cartesian torus knots and certify the new physical intervals."""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json
import os
import time
import numpy as np
from flint import ctx
import saved_intrinsic_pressure_candidates as old

OUT = 'bottleneck_paths_through_the_actual_period_and_area_loaded_torus_knots.json'
PAR = 'selected_xyz_intrinsic_pressure_path_with_a_positive_early_physical_scale.npz'
UNIT = 65536
RUN = 48996527774
ZIP = 'a97f0f698704343ab86ac40fb9a5b621e525c9ad02a6396b29aad42a11d7026d'

def restore_old_ledgers(p,hist):
    proof = {}
    for j,item in enumerate(hist['trials']):
        if 'tube' not in item:
            continue
        tube = item['tube']
        inherited = set(map(int,tube['inherited']))
        counts = p/('off-peak-period-shape-'+str(j)+'-continuous-new-full-step-slab-counts.txt')
        rows = [list(map(int,z.split())) for z in counts.read_text().splitlines() if z.strip()]
        by = {r[0]:r for r in rows}
        if len(by)!=len(rows) or any(len(r)<9 or min(r)<0 for r in rows) or set(by)&inherited:
            raise ValueError('invalid saved physical slab ledger')
        certified = {k for k,r in by.items() if r[5]==r[-1]==0}
        if certified!=set(tube['new']['certified_slabs']) or certified|inherited!=set(tube['certified_slabs']) or [sum(r[5] for r in rows),sum(r[-1] for r in rows)]!=tube['remaining_box_counts']:
            raise ValueError('saved interval reports disagree')
        proof[j]=certified|inherited
    if set(proof)!={7,11,8,4,1,5,2}:
        raise ValueError('the expected seven real geometry ledgers are required')
    return proof

def eigen_extrema(T):
    a=(T[:,0]*T[:,0]).sum(-1)
    b=(T[:,0]*T[:,1]).sum(-1)
    d=(T[:,1]*T[:,1]).sum(-1)
    spread=np.hypot((a-d)*.5,b)
    return float(((a+d)*.5-spread).min()),float(((a+d)*.5+spread).max())

def layers(K,knots,fields,hist,proof,d,limit):
    byk={v:i for i,v in enumerate(knots)}
    frames=[]
    labels=[]
    for k,frame in enumerate(K):
        local=[frame]
        keys={hashlib.sha256(frame.tobytes()).digest():0}
        switches={-1:0}
        if k in byk:
            i=byk[k]
            for j in sorted(proof):
                coef=np.asarray(hist['trials'][j]['coefficients'][i])
                node=frame+np.rint(d*np.einsum('s,sijk->ijk',coef,fields[i])).astype(np.int64)
                key=hashlib.sha256(node.tobytes()).digest()
                if key not in keys:
                    keys[key]=len(local)
                    local.append(node)
                s=keys[key]
                if not np.array_equal(local[s],node):
                    raise ArithmeticError('inconsistent integer control identity')
                switches[j]=s
        else:
            switches.update(dict.fromkeys(proof,0))
        if k<limit:
            frames.append([frame])
        else:
            frames.append(local)
        labels.append(switches)
    return frames,labels

def build_graph(f,ids,proof,q,W,d):
    basis=old.law.Basis(q,*old.law.SH,1)
    data=[[W@basis.jets(X/d)[:,1:3] for X in row] for row in f]
    edges=[]
    for k in range(435):
        allowed={(0,0):-1}
        for j,paid in proof.items():
            a,b=ids[k][j],ids[k+1][j]
            if k in paid and a<len(f[k]) and b<len(f[k+1]):
                allowed[(a,b)]=j
        es=[]
        for (a,b),j in allowed.items():
            v=[]
            for u in ([0.,.5,.9998779296875,1.] if k==0 else [0.,.5,1.]):
                lo,hi=eigen_extrema((1-u)*data[k][a]+u*data[k+1][b])
                v.append((u,lo,hi))
            es.append((a,b,j,v))
        edges.append(es)
    return edges

def best_path(edges,scale_first,finish,want_change):
    def scale(t):
        return scale_first+(1-scale_first)*min(1.,t/finish)
    graph=[]
    for k,es in enumerate(edges):
        choices=[]
        for a,b,j,spectrum in es:
            if k<finish and (a or b):
                continue
            error=max(max(1-lo*scale(k+u)**2,hi*scale(k+u)**2-1) for u,lo,hi in spectrum)
            choices.append((a,b,j,error))
        graph.append(choices)
    # First solve for the smallest possible maximum. Within that threshold solve separately for total error.
    costs={(0,False):0.}
    for es in graph:
        next_costs={}
        for a,b,j,e in es:
            for used in (False,True):
                if (a,used) not in costs:
                    continue
                target=(b,used or bool(a or b))
                candidate=max(costs[(a,used)],e)
                next_costs[target]=min(next_costs.get(target,np.inf),candidate)
        costs=next_costs
    threshold=min((v for (_,used),v in costs.items() if used==want_change),default=np.inf)
    if not np.isfinite(threshold):
        return None
    costs={(0,False):(0.,[])}
    for es in graph:
        nxt={}
        for a,b,j,e in es:
            if e>threshold:
                continue
            for used in (False,True):
                source=(a,used)
                target=(b,used or bool(a or b))
                if source not in costs:
                    continue
                excess,seq=costs[source]
                value=excess+e
                if target not in nxt or value<nxt[target][0]:
                    nxt[target]=(value,seq+[(a,b,j)])
        costs=nxt
    total,path=min((v for (_,used),v in costs.items() if used==want_change),key=lambda v:v[0])
    return threshold,total,path

def endpoint(Y,initial,cap,d,raw):
    cert=old.law.parent.certified
    if max(abs(int(Y[0].max())),abs(int(Y[0].min())),abs(int(Y[-1].min())),abs(int(Y[-1].max())))*UNIT>=2**52:
        raise ArithmeticError('increase arithmetic precision for scaled endpoint arrays')
    cert.DEN=d*UNIT
    try:
        return old.law.endpoints([Y[0]*initial,Y[-1]*UNIT],raw,cap)
    finally:
        cert.DEN=d

def fine_price(K,alpha,end,d,B,W):
    low=np.inf
    high=-np.inf
    arg=[None,None]
    left=W@B.jets(K[0]/d)[:,1:3]
    for k in range(435):
        right=W@B.jets(K[k+1]/d)[:,1:3]
        for u in ((0,.5,.9998779296875) if k==0 else ((0,.5,1.) if k==434 else (0,.5))):
            fac=alpha+(1-alpha)*min(1.,(k+u)/end)
            lo,hi=eigen_extrema(fac*((1-u)*left+u*right))
            if lo<low:low=lo;arg[0]=[k,u]
            if hi>high:high=hi;arg[1]=[k,u]
        left=right
    return dict(lower=low,upper=high,peak=max(1-low,high-1),arg=arg)

def main():
    ctx.prec=196
    p=Path('previous')
    out=Path('world')
    out.mkdir(exist_ok=True)
    K,cross,meta,sha,parent=old.source_meta(p)
    del cross
    hist=json.loads((p/old.OUT).read_text())
    if hist['control']!=sha or not hist['finished'] or hist['selected'] is not None or (hist['source'],hist['archive'])!=(old.ANCHOR_RUN,old.ANCHOR_ZIP):
        raise ValueError('different incomplete intrinsic-pressure movie candidates')
    proof=restore_old_ledgers(p,hist)
    d=int(meta['spatial_denominator'])
    pr=meta['initial_product']
    def white(q):
        return old.anchor.previous.target(q,meta['reference_controls'],int(meta['reference_spatial_denominator']),pr[0]/8,pr[1]/pr[2],meta['log_metric'],int(meta['log_metric_denominator']))
    sh=(47,53)
    q=old.law.grid(sh,.293)
    B=old.law.Basis(q,*old.law.SH,1)
    W=white(q)
    fullq=old.law.grid(old.law.SH,0.)
    full=old.law.Basis(fullq,*old.law.SH,1)
    WF=white(fullq)
    knots=hist['knots']
    fields=[]
    for k,r in zip(knots,hist['loads']):
        m,value,jac,_,mask=old.modes(K[k]/d,B,W,full,WF,sh)
        if k!=r['knot'] or mask!=r['free_controls'] or not np.allclose(jac,r['shape_response'],rtol=2e-7,atol=2e-9) or not np.allclose(value,r['period_area'],rtol=1e-9,atol=1e-11):
            raise ValueError('the stored physical pressure directions were not recovered')
        fields.append(m)
    f,ids=layers(K,knots,fields,hist,proof,d,1)
    train=np.unique(np.vstack([old.EARLY,old.law.grid((37,43),.34),old.law.grid((31,39),.639)]),axis=0)
    edges=build_graph(f,ids,proof,train,white(train),d)
    C=F(*parent['endpoint']['D_rational'])
    if C!=F(258575411,10**8):
        raise ValueError('different certified initial diameter')
    cert=old.law.parent.certified
    cover=old.law.parent.cover
    old.law.DEN=d
    cert.DEN=d
    cover.DEN=d
    raw=json.loads((p/old.law.parent.OUT).read_text())
    fine=np.unique(np.vstack([train,old.law.grid((71,73),.219),old.law.grid((59,61),.67),old.law.grid((47,53),.393)]),axis=0)
    BF=old.law.Basis(fine,*old.law.SH,1)
    WW=white(fine)
    info=dict(source=RUN,archive=ZIP,base_control_sha=sha,finished=False,baseline=fine_price(K,1.,1,d,BF,WW),trials=[],selected=None)
    def save():
        (out/OUT).write_text(json.dumps(info))
    save()
    pending=[]
    for drop in (0,64,160,256,384,512):
        for finish in (2,5,12):
            r=best_path(edges,(UNIT-drop)/UNIT,finish,True)
            if r is None:
                continue
            e,total,path=r
            nodes=[0]+[v[1] for v in path]
            pending.append((e,total,drop,finish,nodes,[v[2] for v in path]))
    # Distinct trial shapes, with a small independent evaluation before paying for any new two-foot cover.
    chosen=[]
    seen=set()
    for e,total,drop,finish,nodes,tags in sorted(pending):
        key=(drop,finish if drop else 0,tuple(nodes))
        if key in seen:
            continue
        seen.add(key)
        Y=np.stack([f[k][i] for k,i in enumerate(nodes)])
        cap=C*F(UNIT-drop,UNIT)
        ep=endpoint(Y,UNIT-drop,cap,d,raw)
        fp=fine_price(Y,(UNIT-drop)/UNIT,finish,d,BF,WW)
        i=len(info['trials'])
        rec=dict(training=e,fine=fp,initial=UNIT-drop,finish=finish,endpoint=ep,frame_labels=nodes,originating_rows=tags)
        info['trials'].append(rec)
        save()
        print('true recombined period/area world and continuously ramped scale',i,drop,finish,fp,ep['signed'],flush=True)
        if ep['valid'] and fp['peak']<info['baseline']['peak']:
            chosen.append((fp['peak'],i))
        if len(seen)>=8:
            break
    cert.prepare()
    stop=int(os.environ['BOUR_SCIENCE_START'])+308*60
    for _,i in sorted(chosen):
        rec=info['trials'][i]
        nodes=rec['frame_labels']
        Y=np.stack([f[k][j] for k,j in enumerate(nodes)])
        changed={k for k in range(436) if not np.array_equal(Y[k],K[k])}
        if not changed or min(changed)<=rec['finish']:
            raise ValueError('early scale ramp must be entirely on the original rolling world')
        inherited={k:0 for k in range(435) if k not in changed and k+1 not in changed}
        tube=dict(inherited=inherited)
        rec['tube']=tube
        # Later edges have scale one. Recheck every changed actual edge, including the rows that supplied old positive evidence.
        first=[min(434,int(v[0])) for v in rec['fine']['arg']]
        if not old.movie.geometry(cover,Y,rec['endpoint'],inherited,first,stop,tube,save,'combined-intrinsic-'+str(i)):
            if time.time()>stop-100:
                break
            continue
        info['selected']=i
        digest=hashlib.sha256(Y.tobytes()).hexdigest()
        rec['unscaled_world_sha256']=digest
        np.savez_compressed(out/PAR,controls_before_time_scale=Y,choice=i,initial_scale_units=rec['initial'],scale_denominator=UNIT,scale_ramp_end=rec['finish'],unscaled_world_sha256=digest,**meta)
        break
    info['finished']=True
    save()
    print('accepted complete new recombined integral Cartesian torus',info['selected'],flush=True)

if __name__=='__main__':
    main()

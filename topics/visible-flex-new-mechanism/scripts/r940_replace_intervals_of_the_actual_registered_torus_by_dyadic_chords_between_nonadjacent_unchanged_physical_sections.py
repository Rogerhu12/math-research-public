"""Replace disjoint time intervals by interpolants of two actual nonadjacent full world nets."""
import inspect
import json
from pathlib import Path

import numpy as np
from flint import arb,ctx

import next_two_physical_world_updates as parent

fit=parent.fit
OUT='actual_nonadjacent_physical_section_chords_of_the_one_thirty_second_registered_torus.json'
PAR='selected_nonadjacent_world_knot_chords_and_actual_material_clock_certificates.npz'


def recover():
    s=inspect.getsource(parent.main).split("    old.seven.CACHE['audit']")[0]
    s+="""    stage=inspect.getsource(fit.main)
    anchor='    A=Basis(points((97,109),.437)'
    if stage.count(anchor)!=1:raise ArithmeticError('cannot uniquely locate the first post-restore station assembly')
    stage=stage[:stage.index(anchor)]
    stage+="    return K,ts,g,layers,ref,proof,f['actual_hotspots']\\n"
    env={**fit.__dict__,'restore_selected_steps':restore}
    exec(compile(stage,'strict-physical-world-and-frozen-target-recovery','exec'),env)
    return env['main']([old.seven.TAG+str(j).zfill(4) for j in range(1,n+1)],continue_frozen=True)
"""
    env=dict(parent.__dict__)
    exec(compile(s,'restore-only-the-two-true-integer-world-torus-updates','exec'),env)
    return env['main']()


DEN=2**20


def blend(X,Y,w):
    diff=Y-X
    if int(np.max(abs(diff),initial=0))*DEN>=2**61:
        raise ArithmeticError('dyadic interpolation exceeds safe integer product')
    w=np.asarray(w,dtype=np.int64)
    if np.any((w<0)|(w>DEN)):raise ArithmeticError('nonconvex interpolation')
    return X+(w*diff+DEN//2)//DEN


def replace(dest,source,ts,arc):
    i,j,alpha,which=arc
    if j<=i+1:return
    u=(ts[i+1:j]-ts[i])/(ts[j]-ts[i])
    if which&2:u=u*u*(3.-2.*u)
    weights=np.rint(DEN*u).astype(np.int64)
    weights=weights.reshape((-1,)+(1,)*(source.ndim-1))
    chord=blend(source[i],source[j],weights)
    dest[i+1:j]=blend(source[i+1:j],chord,alpha)


def path(edges,n):
    choices=[[] for _ in range(n+1)]
    for k,row in enumerate(edges):
        choices[row['arc'][1]].append(k)
    best=[(float('inf'),10**9)]*(n+1)
    back=np.full(n+1,-1,dtype=int);best[0]=(0.,0)
    for j in range(1,n+1):
        for k in choices[j]:
            row=edges[k];i=row['arc'][0]
            val=(max(best[i][0],row['cost']),best[i][1]+int(j-i>1))
            if val<best[j]:best[j]=val;back[j]=k
    seq=[];j=n
    while j:
        k=int(back[j])
        if k<0:raise ArithmeticError('no complete physical path')
        seq.append(k);j=edges[k]['arc'][0]
    return best[-1][0],seq[::-1]


def main():
    ctx.prec=185
    p,o=Path('previous'),Path('world');o.mkdir(exist_ok=True)
    K,ts,g,old,ref,proof,spots=recover()
    prev=json.loads((p/'the_next_complete_world_and_material_step_on_the_accepted_ninth_torus_mixture.json').read_text())
    tr=prev['trials'][prev['selected']]
    if fit.digest(K)!=prev['world_sha'] or ref.sha!=prev['target']:raise ArithmeticError('wrong retained world or target')
    with np.load(p/'true_controls_and_directions_after_the_accepted_ninth_torus_mixture.npz') as ar:
        held=ar['held_time'].copy();q=ar['held_material'].copy();gt=ar['geometry_time'].copy()
        baseline_geom=ar['selected_geometry'].copy()
    if len(gt)!=len(baseline_geom) or len(held)!=tr['held_times'] or any(len(c)!=len(K) for c in old):
        raise ArithmeticError('different time or material coefficient arrays')
    n=len(ts)-1
    d=float(arb(proof['initial_physical_diameter']).upper())
    g['D']=d;g['proof']=proof
    A=g['BA']=fit.Basis(fit.points((97,109),.437),*fit.SH,1)
    L=np.linalg.inv(np.linalg.cholesky(ref.at(q)))
    Y=K.copy();mat=[z.copy() for z in old]
    xyz=fit.unique_rows(np.vstack((g['BG'].x,fit.points((45,53),.591),spots[:,1:3],fit.points((61,67),.749))))
    geom=dict(g,BG=fit.Basis(xyz,*fit.SH,2),q=q,Hinv=L)
    geom['material_map']=lambda z,t:fit.material(z,t,fit.context_at(g,ts,t,mat))
    si=np.clip(np.searchsorted(ts,held,side='right')-1,0,n-1)
    gi=np.clip(np.searchsorted(ts,gt,side='right')-1,0,n-1)
    def reset():
        Y[:]=K
        for z,c in zip(mat,old):z[:]=c
    def put(arc):
        replace(Y,K,ts,arc)
        if arc[3]&1:
            for z,c in zip(mat,old):replace(z,c,ts,arc)
    def tensor(ii,qq):
        return parent.previous.local_price(Y,ts,g,mat,q[qq],L[qq],A,held[ii])[:2]
    ids=np.arange(len(q));baseline=np.zeros((len(held),2));feet=np.zeros((len(held),2,3))
    for j in range(len(held)):
        baseline[j],feet[j]=tensor([j],ids)
    base=baseline.max()
    if abs(base-max(tr['held_sides']))>4e-9:raise ArithmeticError(('uniform full tensor mismatch',base,tr['held_sides']))
    # Convert the saved geometry to the original run's own fresh diameter rather than its ancestor's diameter.
    gm=baseline_geom[:,2:4].max(1)
    if gm.max()<=0:raise ArithmeticError('invalid parent geometry normalization')
    gm*=float(tr['geometry'])/gm.max()
    peaks=np.array([baseline[si==j].max(initial=0.) for j in range(n)])
    hot=[]
    for j in np.argsort(-peaks):
        if all(abs(int(j)-k)>3 for k in hot):hot.append(int(j))
        if len(hot)==7:break
    windows={(0,n),(0,n//2),(n//2,n)}
    for j in hot:
        for width in (2,5,10,20,40):
            a=max(0,j-width);b=min(n,j+width+1)
            if b-a>=2:windows.add((a,b))
    edge=[]
    for j in range(n):
        edge.append(dict(arc=(j,j+1,0,0),cost=float(peaks[j]),exact=True,good=True,
                         geometry=float(gm[gi==j].max(initial=0.))))
    saved=dict(world=fit.digest(K),target=ref.sha,held_time=held,held_material=q,geometry_time=gt,
               initial_sampled_sides=baseline,initial_sampled_feet=feet,initial_sampled_geometry=gm)
    S=dict(source=fit.digest(K),target=ref.sha,baseline=float(base),geometry=float(gm.max()),
           endpoint=proof,hot_slabs=hot,rounds=[],selected=False)
    def save():
        fit.report(o,OUT,S)
        np.savez_compressed(o/PAR,**saved)
    save()
    for a,b in sorted(windows):
        hi=np.flatnonzero((si>=a)&(si<b))
        if not len(hi):continue
        worstids=hi[np.argsort(-baseline[hi].max(1))[:5]]
        probe=np.unique(np.r_[worstids,hi[::max(1,len(hi)//4)]])
        qq=np.unique(np.r_[np.arange(0,len(q),max(1,len(q)//111)),
             [np.argmin(np.linalg.norm((q-v+.5)%1.-.5,axis=1)) for v in feet[worstids,:,1:].reshape(-1,2)]])
        hist=baseline[hi].max()
        # Joint raw-world/material interpolation and world-only interpolation are distinct movies.
        for alpha,mode in ((DEN,1),(DEN,0),(DEN,3),(DEN//2,1),(DEN//4,1)):
            arc=(a,b,alpha,mode)
            Y[a:b+1]=K[a:b+1]
            for z,c in zip(mat,old):z[a:b+1]=c[a:b+1]
            put(arc)
            if mode&1:
                try:
                    for z in mat:fit.det_margin(z[a:b+1],g['locks'].radius)
                except ArithmeticError as err:
                    if 'nonpositive continuous material chart margin' in str(err):continue
                    raise
            v,_=tensor(probe,qq)
            if max(v)>=hist-2e-8:continue
            edge.append(dict(arc=arc,cost=float(max(v)),exact=False,good=False,geometry=None))
    S['arcs_after_screen']=len(edge);save()
    for epoch in range(64):
        lower,seq=path(edge,n)
        if lower>=S.get('peak',base)-1e-7:
            S['finite_path_lower']=float(lower);break
        active=[k for k in seq if edge[k]['arc'][1]-edge[k]['arc'][0]>1]
        reset()
        for k in active:put(edge[k]['arc'])
        if not np.array_equal(Y[[0,-1]],K[[0,-1]]) or any(not np.array_equal(z[[0,-1]],c[[0,-1]]) for z,c in zip(mat,old)):
            raise ArithmeticError('physical or material endpoint moved')
        r=dict(round=epoch,lower=float(lower),arcs=[edge[k]['arc'] for k in active]);S['rounds'].append(r)
        for k in active:
            e=edge[k];a,b,*_=e['arc']
            if not e['exact']:
                hi=np.flatnonzero((si>=a)&(si<b))
                v,where=tensor(hi,ids);e.update(exact=True,cost=float(max(v)),sides=v.tolist(),sites=where.tolist())
        true=max(edge[k]['cost'] for k in seq);r['actual_peak']=float(true)
        if true>=S.get('peak',base)-1e-7:save();continue
        failed=[]
        for k in active:
            e=edge[k];a,b,*_=e['arc']
            if e['good']:continue
            ti=gt[(gi>=a)&(gi<b)]
            z=0.
            for section in np.array_split(ti,max(1,(len(ti)+11)//12)):
                if len(section):z=max(z,float(fit.price(Y,ts,section,geom,())[0][:,2:4].max()))
                if z>=1.:break
            e['geometry']=z
            if z>=1.:
                e['cost']=float('inf');failed.append(k)
            else:e['good']=True
        r['failed_geometry_arcs']=failed
        if failed:save();continue
        S.update(selected=True,peak=float(true),geometry=max(edge[k]['geometry'] for k in seq),
                 world_sha=fit.digest(Y),selected_arcs=[edge[k]['arc'] for k in active])
        saved.update(selected_arcs=np.asarray(S['selected_arcs'],dtype=np.int64),
                     material_digests=np.array([fit.digest(z) for z in mat]))
        save()
        htime=np.unique(np.r_[held[::17],ts[hot],0.,1.])
        Hb=fit.Basis(fit.points((39,45)),*fit.SH,1)
        r['marked_H_peak']=[float(np.max(fit.distances(fit.sample_H(P,ts,htime,Hb,(39,45)),
                                    ref.period((39,45))))) for P in (K,Y)]
        save()
    S['finished']=True;save()
    print('physical nonadjacent section chord path', {k:S.get(k) for k in
          ('source','baseline','selected','peak','geometry','world_sha','selected_arcs','finite_path_lower')},flush=True)


if __name__=='__main__':
    main()

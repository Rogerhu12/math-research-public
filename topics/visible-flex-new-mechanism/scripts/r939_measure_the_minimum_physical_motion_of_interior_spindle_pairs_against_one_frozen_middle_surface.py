"""Compare finite labeled interior point configurations at two times using the reach distance inequality."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.spatial import cKDTree
from flint import arb,ctx

import r939_assemble_the_joint_finite_metric_bands_for_a_true_middle_deformation_and_two_actual_endpoint_spindle_fields as lib
import r939_exchange_the_closed_ring_and_center_displacements_on_fourteen_spindle_layouts_and_a_new_independent_world as closed

tr=lib.tr


def norm(A,B):
    return sum((arb(float(a))-arb(float(b)))**2 for a,b in zip(A,B)).sqrt()


def lipschitz_ratio(short,d):
    x=short/(2*d)
    if x>=1:return np.inf
    return 2*d*np.arcsin(x)


def certified(pair,initial,eps,hard_only=False):
    a0,a1,b0,b1=pair
    a,b=norm(a0,a1),norm(b0,b1)
    if b>a:a,b=b,a
    diameter=norm(*initial)
    k=((1+eps)/(1-eps)).sqrt()
    def margin(h):
        r=arb(25459)/100000 if hard_only else (diameter-2*h)/10
        cap=2*r
        if not b+2*h<cap:return None
        return a-2*h-k*cap*((b+2*h)/cap).asin()
    m=margin(arb(0))
    if m is None or not m>0:return None
    lo=0;hi=2**22
    while hi-lo>1:
        mid=(lo+hi)//2;v=margin(arb(mid)/2**30)
        if v is not None and v>0:lo=mid
        else:hi=mid
    r=arb(25459)/100000 if hard_only else diameter/10;L=2*r*(b/(2*r)).asin()
    floor=(a*a-L*L)/(a*a+L*L)
    return dict(large_chord=str(a),small_chord=str(b),initial_witness_chord=str(diameter),
          compared_source_radius=str(r),uses_only_unchanged_hard_poles=hard_only,
          exact_small_intrinsic_upper=str(L),gap_at_zero=str(m),epsilon_lower=str(floor),
          radius_numerator=lo,radius_denominator=2**30,radius_margin=str(margin(arb(lo)/2**30)))


def initial_witness(z):
    it=int(np.argmin(z['times']))
    if z['times'][it]!=0:raise ValueError('missing initial time')
    X=z['physical_world'][it,0]
    ids=[0]
    for j in range(8):ids.append(int(np.argmax(np.sum((X-X[ids[-1]])**2,axis=1))))
    lengths=[np.linalg.norm(X[i]-X[j]) for i,j in zip(ids,ids[1:])]
    k=int(np.argmax(lengths))
    return X[[ids[k],ids[k+1]]],(ids[k],ids[k+1])


def raw_pairs(z,it,config):
    s=z['s'];u=z['u'];Y=z['physical_world'][it]
    P=lib.cap.tangent(Y)
    J=z['label_jac'][it]
    G=tr(J)@z['fixed_anchor_at_mapped_point'][it]@J
    C=tr(np.linalg.inv(np.linalg.cholesky(G)));W=P@C
    e,V=np.linalg.eigh(tr(W)@W);v=C@V
    tree=cKDTree(np.stack((s,np.cos(u),np.sin(u)),axis=1))
    pairs=set()
    for branch,sg in ((0,-1),(1,1)):
        hot=[]
        for i in np.argsort(sg*(e[:,branch]-1))[::-1]:
            if any((s[i]-s[j])**2+2-2*np.cos(u[i]-u[j])<.22**2 for j in hot):continue
            hot.append(int(i))
            if len(hot)>=config['pair_peaks']:break
        for i in hot:
            for length in config['pair_distances']:
                q=np.array([s[i],u[i]])[None,:]+np.array([-1,1])[:,None]*length*v[i,:,branch]/2
                _,ids=tree.query(np.stack((q[:,0],np.cos(q[:,1]),np.sin(q[:,1])),axis=1))
                a,b=map(int,ids)
                if a!=b:pairs.add((min(a,b),max(a,b)))
    return sorted(pairs)


def reference(world,cfg,anchor,s,u):
    val=[]
    for sel in np.array_split(np.arange(len(s)),int(np.ceil(len(s)/350))):
        X=world.world.model.read(.5,s[sel],u[sel])[0]
        B=lib.material_basis(s[sel],u[sel],lib.knots(cfg),cfg['deform_angles'],[(0,0)])[0]
        val.append(X+B@anchor)
    return np.concatenate(val)


def run(cfg,out):
    ctx.prec=160
    world=closed.rings.SavedWorld(cfg)
    with np.load('nestedparent/three-actual-time-section-controls.npz') as z:
        middle=z['controls'].reshape(3,3,-1)[1].T
    report=dict(source=cfg['pair_source_run'],layouts=[],winners={})
    def save(): (out/'summary.json').write_text(json.dumps(report,indent=2)+'\n')
    save()
    for ix,name in enumerate(cfg['pair_layout_files']):
        z=lib.ray.patch.portable.arrays(Path('pairworld')/name)
        initial,initial_indices=initial_witness(z)
        d=np.linalg.norm(initial[0]-initial[1])/10
        count=0;targetpoints=0;positive=[0,0];top=[None]*4
        for it,t in enumerate(z['times']):
            if t==.5:continue
            pairs=raw_pairs(z,it,cfg)
            if not pairs:continue
            indices=np.unique(pairs);mat=z['mapped_material'][it,indices]
            ref=reference(world,cfg,middle,mat[:,0],mat[:,1]);targetpoints+=len(indices)
            q=np.searchsorted(indices,pairs)
            source=z['physical_world'][it,0,indices]
            for ids,loc in zip(pairs,q):
                X=source[loc];R=ref[loc]
                ds=np.linalg.norm(X[0]-X[1]);dr=np.linalg.norm(R[0]-R[1])
                side=int(ds<dr)
                a,b=sorted((ds,dr),reverse=True)
                gap=a-lipschitz_ratio(b,d)
                count+=1
                if gap>0:positive[side]+=1
                for j,gapv in ((side,gap),(2+side,a-lipschitz_ratio(b,.25459))):
                    if gapv<=0 or (top[j] is not None and gapv<=top[j]['full_gap']):continue
                    top[j]=dict(full_gap=gapv,t=float(t),it=it,indices=list(ids),
                        source_material=np.stack((z['s'][list(ids)],z['u'][list(ids)]),axis=1).tolist(),
                        reference_material=mat[loc].tolist(),points=np.concatenate((X,R)).tolist(),
                        initial_indices=initial_indices,initial_points=initial.tolist(),layout=name)
        for side,item in enumerate(top):
            if not item:continue
            item['directed']=certified(item['points'],item['initial_points'],arb(1)/10**6,side>=2)
            key=('source_longer','middle_longer','source_longer_hard_poles','middle_longer_hard_poles')[side]
            old=report['winners'].get(key)
            if item['directed'] and (old is None or item['directed']['radius_numerator']>old['directed']['radius_numerator']):
                report['winners'][key]=item
        report['layouts'].append(dict(layout=name,pairs=count,positives=positive,reference_queries=targetpoints,
                                          maximum_by_orientation=top));save()
    print('FULL_INTERIOR_PAIR_WITNESSES',json.dumps(report['winners']),flush=True)
    print('INTERIOR_PAIR_ACCOUNTING',json.dumps([{k:v for k,v in row.items() if k!='maximum_by_orientation'}
        for row in report['layouts']]),flush=True)


if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))

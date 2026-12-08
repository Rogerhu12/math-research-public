"""Separate the actual saved material and physical ray after its held focal refusal.

No optimizer directions are recomputed. Parallel-source curvature and all
first jets are determined by the original two-jet, including at rational
seams. The omitted part of the raw normal-offset second-jet is tangential
and remains so under each ambient map. The normal-coordinate version below
is for first metrics, focal forms and rolling contacts only.
"""
from fractions import Fraction as F
from pathlib import Path
import json,time
import numpy as np
from flint import ctx
import r940_couple_new_true_material_shears_and_world_updates_to_one_entire_smooth_torus_metric_from_the_saved_four_step_movie as joint
import r940_integrate_the_fixed_two_mark_transverse_world_flow_and_its_full_second_variation_at_arbitrary_material_labels as atlas

ph=joint.physical
chart=ph.chart
ALPHA=(0.,.125,.25,.375,.5,.625,.75,1.)
BETA=(0.,.5,.75,1.)
END=ph.DMAX
R=ph.R


class FastMovie(ph.Movie):
    def __init__(self):
        super().__init__()
        self.phases={}
        self._scales={}

    def phase(self,t):
        if t not in self.phases:
            self.phases[t]=atlas.RawPhase(self.s,t)
        return self.phases[t]

    def geo(self,t,p):
        raw=self.phase(t)(p)
        T,n,B,S=atlas.seam.tensor(raw,self.s.gauge)
        W=np.zeros_like(raw)
        W[:,0]=raw[:,0]+atlas.D*n
        W[:,1:3]=T@(np.eye(3)-atlas.D*S)
        G=T@T.swapaxes(1,2)
        II=B-atlas.D*B@np.linalg.solve(G,B)
        W[:,3:]=II[:,[0,0,1],[0,1,1],None]*n[:,None]
        return W

    def registered(self,t,z,raw=False):
        p,I,e=chart.invert(ph.linear(self.co,t),z+ph.linear(self.origins,t))
        W=self.geo(t,p)
        return (W[:,0],I@W[:,1:3]) if raw else (W,I,p)

    def mapped(self,t):
        if t not in self._map:
            p=chart.grid(99,57,(.339,.163))
            W=self.geo(t,p)
            self._map[t]=(W[:,0],W[:,1:3])
        return self._map[t]


def ray_parts(m,t,W,c,dc):
    old=W.copy()
    world=np.zeros_like(W)
    for k,w in ph.neighboring(t):
        if w:
            J=ph.columns(W,m.anchor[k],m.direction[k])
            old+=w*(J@c[k])
            world+=w*(J@dc[k])
    return old,world


def scales(m,t,old,delta,layout=None):
    if layout is None:
        X,T=m.mapped(t)
    else:
        W=m.geo(t,layout);X,T=W[:,0],W[:,1:3]
    tp=T.copy()
    di=np.zeros_like(tp)
    for k,w in ph.neighboring(t):
        if w:
            aa=ph.area_cols(X,T,m.anchor[k],m.direction[k])
            tp+=w*(aa@old[k]);di+=w*(aa@delta[k])
    return {a:np.sqrt(m.s.area/np.linalg.norm(np.cross((tp+a*di)[:,0],(tp+a*di)[:,1]),axis=1).mean()) for a in ALPHA}


def tensor_price(w,I,scale):
    T=scale*(I@w[:,1:3])
    a,vec=np.linalg.eigh(T@T.swapaxes(1,2))
    return float(abs(np.log(a)).max()),float(abs(a-1).max()),float(np.mean(np.log(a)**2))


def local_radius(w,scale):
    T=w[:,1:3]
    n=np.cross(T[:,0],T[:,1])
    n/=np.linalg.norm(n,axis=1)[:,None]
    B=np.einsum('pi,pji->pj',n,w[:,3:])[:,[0,1,1,2]].reshape(-1,2,2)
    L=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)))
    val=np.linalg.eigvalsh(L@B@L.swapaxes(1,2))
    kv=np.max(abs(val),axis=1);i=int(np.argmax(kv))
    return float(scale/kv[i]),i,val,n


def dataset(m,old,delta,material,z,ts,use_remote,scope,allowed=None):
    tic=time.monotonic()
    H=joint.common_metric(m,z,old)
    options=[(a,b) for a in ALPHA for b in BETA if allowed is None or (a,b) in allowed]
    stats={k:dict(log=0.,relative=0.,mse=0.,radius=100.,focal=100.,phase=None,
                  material_label=None,source_label=None) for k in options}
    normalization_error=0.
    for t in ts:
        scale=scales(m,t,old,delta)
        if use_remote:
            other=scales(m,t,old,delta,chart.grid(127,73,(.247,.819)))
            normalization_error=max(normalization_error,max(abs(other[a]/scale[a]-1) for a,b in options))
        for b in sorted({k[1] for k in options}):
            (W,I,p),_=joint.mapping(m,t,z,b*material)
            first,change=ray_parts(m,t,W,old,delta)
            J=H@I
            for a in [k[0] for k in options if k[1]==b]:
                w=first+a*change
                log,rel,sq=tensor_price(w,J,scale[a])
                rf,idx,val,n=local_radius(w,scale[a])
                r=rf
                if use_remote:
                    ix=np.arange(len(w))[::3]
                    kappa=np.sort(val[ix]*m.s.gauge,axis=1)/scale[a]
                    ri,ro=ph.par.signed_radii(w[ix,0]*scale[a],n[ix]*m.s.gauge,p[ix],kappa)
                    r=min(r,ri,ro)
                v=stats[(a,b)]
                v['log']=max(v['log'],log)
                v['relative']=max(v['relative'],rel)
                v['mse']+=sq/len(ts)
                if rf<v['focal']:
                    v.update(focal=rf,phase=str(t),material_label=z[idx].tolist(),source_label=p[idx].tolist())
                v['radius']=min(v['radius'],r)
        if int(32*t)%8==0:
            print('HELD RAY',scope,str(t),len(z),flush=True)
    for v in stats.values():
        v['rms']=v.pop('mse')**.5
    return stats,normalization_error,time.monotonic()-tic


def main():
    tic=time.monotonic();ctx.prec=120
    m=FastMovie()
    saved=np.load(next(Path('joint-three').rglob('new-physical-torus-and-its-full-positive-material-shears-with-a-single-smooth-metric.npz')))
    old=saved['coef']
    if np.any(saved['material']) or not np.any(saved['proposed_material']):
        raise ArithmeticError('expected a genuine held rejection with material proposal')
    physical=saved['proposed_world']-old
    mat=saved['proposed_material']
    m.anchor=saved['world_centers'];m.direction=saved['world_directions']
    m.ends={i:m.registered(F(i),joint.marks) for i in (0,1)}
    validation=[]
    for t in (F(0),F(7,8),F(1)):
        z=np.asarray([[.32,.29],[.69,.57],[.129,.817]])
        true=ph.Movie.registered(m,t,z)
        quick=m.registered(t,z)
        sta=ph.state(m,t,true,old+.5*physical)
        alt=ph.state(m,t,quick,old+.5*physical)
        validation.append([float(abs(sta['cur']-alt['cur']).max()),float(abs(sta['mat']-alt['mat']).max())])
    if np.max(validation)>1e-8:raise ArithmeticError(('geometric rechart',validation))
    oldz=chart.grid(97,53,(.529,.713));trial,_,screen_sec=dataset(m,old,physical,mat,oldz,[F(i,32) for i in range(33)],False,'old independent grid')
    price={a:joint.macro(m,old+a*physical) for a in ALPHA}
    base=trial[(0.,0.)]
    usable=[k for k,v in trial.items() if v['focal']>=R and price[k[0]]>.3*END+.001 and v['log']<=base['log']+1e-9]
    # Hold a pure material solution and examples on both sides of the
    # sharp geometry boundary for the wholly separate verification.
    top=sorted(usable,key=lambda k:trial[k]['log'])[:5]
    for k in ((0.,0.),(0.,1.),(.25,1.),(.5,1.),(.75,1.),(1.,1.)):
        if k not in top:top.append(k)
    held_norm=chart.grid(111,61,(.463,.273))
    held,scale_gap,sec=dataset(m,old,physical,mat,held_norm,[F(i,64) for i in range(65)],True,'new independent grid',top)
    root=held[(0.,0.)]
    valid=[k for k,v in held.items() if v['radius']>=R and v['log']<root['log']-1e-5
           and price[k[0]]>.3*END+.001 and k in usable]
    key=min(valid,key=lambda k:held[k]['log']) if valid else (0.,0.)
    a,b=key;co=old+a*physical;th=b*mat
    _,_,bounds=joint.regbasis(joint.marks)
    wlip=float(np.exp(-.5)/ph.WIDTH*np.sum(abs(co),axis=1).max())
    mlip=float((bounds*abs(th)).sum(1).max())
    if max(wlip,mlip)>=.89:raise ArithmeticError(('global map derivative',wlip,mlip))
    def dump(d):return {str(k):v for k,v in d.items()}
    out=dict(selected=list(key),held_parent=root,held_selected=held[key],screen_selected=trial[key],
        largest_relative_area_scale_change=scale_gap,macro=price[a],world_lip=wlip,material_lip=mlip,
        reference_old_target_parent=48138277001,preserved_directions_from=48141367333,
        old_grid=trial[(1.,1.)],selected_count=len(valid),geometry_rechart_checks=validation,
        screen_seconds=screen_sec,held_seconds=sec,total_seconds=time.monotonic()-tic)
    path='new-resolved-material-and-physical-ray-on-the-actual-torus'
    np.savez_compressed(path+'.npz',coef=co,material=th,ray=key,world_centers=m.anchor,
                        world_directions=m.direction,target_parent=48138277001)
    Path(path+'.json').write_text(json.dumps(dict(summary=out,screen=dump(trial),held=dump(held),macro=price)))
    print('RESULT '+json.dumps(out,separators=(',',':')),flush=True)


if __name__=='__main__':
    main()

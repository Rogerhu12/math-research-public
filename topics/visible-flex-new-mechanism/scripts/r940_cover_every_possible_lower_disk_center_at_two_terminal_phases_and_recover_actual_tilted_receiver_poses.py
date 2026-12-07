"""Cover all disk-center translations, then seed proper rotations from distinct surviving boxes."""
import json
import sys
from itertools import product
from pathlib import Path

import numpy as np
from scipy.optimize import minimize
from scipy.spatial.transform import Rotation

import positions


def source_maxima(centers, h, n, route, low, radius):
    """All rows are 1-Lipschitz in the receiver center in the fixed upper frame."""
    rows = []
    for a in np.array_split(centers, max(1, (len(centers)+95)//96)):
        v = a[:, None, :] - h
        d2 = np.einsum("aij,aij->ai", v, v)
        d = np.sqrt(d2)
        z = np.einsum("aij,ij->ai", v, n)
        horizontal = np.sqrt(np.maximum(0., d2-z*z))
        bare = 2*radius*np.sin(np.clip(positions.xi*low/(2*radius), 0., np.pi/2))
        result = np.max(d-route, axis=1)
        result = np.maximum(result, (bare-d).max(axis=1))
        for side in (-radius,radius):
            result = np.maximum(result, (radius - np.hypot(horizontal,z-side)).max(axis=1))
        for step in (.12,.23,.34,.45,.56,.67):
            forced = 2*radius*np.sin(np.clip((positions.xi*low-step)/(2*radius), 0., np.pi/2))
            chord = np.hypot(horizontal-step,z) + step**2/(2*radius)
            result = np.maximum(result, (forced-chord).max(axis=1))
        rows.append(result)
    return np.concatenate(rows)


def cover(h,n,route,low,radius,shape,tolerance):
    # The initial box contains the intersection of every material-path upper ball.
    lo=np.max(h-route[:,None],axis=0);hi=np.min(h+route[:,None],axis=0)
    if np.any(lo>hi):
        return np.empty((0,3)),np.empty(0),0.,[],float(np.max(lo-hi)/2)
    half=float(np.max(hi-lo))/2+1e-7
    centers=np.array([(lo+hi)/2])
    offsets=np.array(list(product((-1.,1.),repeat=3)))
    ids=np.arange(len(h)).reshape(shape)[::2,::2].ravel()
    statistics=[];margin=np.inf
    while True:
        ball=np.sqrt(3.)*half
        previous=len(centers)
        estimate=source_maxima(centers,h[ids],n[ids],route[ids],low[ids],radius)
        keep=estimate<=ball+tolerance
        if np.any(~keep):margin=min(margin,np.min(estimate[~keep]-ball))
        centers=centers[keep]
        if len(centers):
            res=source_maxima(centers,h,n,route,low,radius)
            keep=res<=ball+tolerance
            if np.any(~keep):margin=min(margin,np.min(res[~keep]-ball))
            centers,res=centers[keep],res[keep]
        else:res=np.empty(0)
        statistics.append([half,previous,len(centers),None if not len(res) else float(np.min(res))])
        # If all centers fail this is a global conclusion for the charged input tables.
        # If they survive, the reported set still includes boxes that could contain a solution.
        if not len(centers) or half<=.032 or previous>3200:
            return centers,res,half,statistics,float(margin)
        half/=2
        centers=(centers[:,None]+half*offsets).reshape(-1,3)


def feasible_starts(centers,scores,half):
    if not len(centers):return []
    candidates=[centers[np.argmin(scores)]]
    # price minima on both sides and distant components before local refinements
    for i in range(3):
        for sign in (-1,1):
            v=sign*centers[:,i]
            edge=v.max()-.18
            k=np.argmin(np.where(v>=edge,scores,np.inf))
            if all(np.linalg.norm(c-centers[k])>.18 for c in candidates):
                candidates.append(centers[k])
    while len(candidates)<9:
        dist=np.min(np.linalg.norm(centers[:,None]-np.array(candidates),axis=2),axis=1)
        i=np.argmax(dist-2*np.maximum(scores,0))
        if dist[i]<max(.3,half):break
        candidates.append(centers[i])
    return candidates


def rotations(axis):
    orient=[]
    for az in (axis,-axis)+tuple(np.array([np.sqrt(1-z*z)*np.cos(th),np.sqrt(1-z*z)*np.sin(th),z])
                         for z,th in ((1-2*(i+.5)/18,2.39996323*i) for i in range(18))):
        cross=np.cross(axis,az);c=np.dot(axis,az);s=np.linalg.norm(cross)
        if s<1e-8:
            base=np.eye(3) if c>0 else Rotation.from_rotvec(np.pi*np.array([0.,1.,0.])).as_matrix()
        else:
            base=Rotation.from_rotvec(np.arctan2(s,c)*cross/s).as_matrix()
        for gamma in (0,np.pi/2,np.pi,3*np.pi/2):
            orient.append(Rotation.from_matrix(Rotation.from_rotvec(gamma*az).as_matrix()@base).as_rotvec())
    return orient


def solve(p,u,h,n,low,upper,axis,center,xy,t,r,starts):
    positions.r=r
    state=(h,n,low,upper,center,axis,xy)
    idx=np.arange(len(h)).reshape(len(p),len(u))[::2,::4].ravel()
    coarse=(h[idx],n[idx],low[:,idx],upper[:,idx],center,axis,xy)
    scores=[]
    previous=[]
    for x0 in starts+[center]:
        options=[]
        for vec in rotations(axis):
            v=np.r_[x0-center,vec]
            options.append((positions.gates(v,coarse),v))
        options.sort(key=lambda z:z[0])
        previous.append(options[0][1])
        scores+=options[:2]
    scores.sort(key=lambda z:z[0])
    seeds=previous+[v for _,v in scores[:4]]+[np.zeros(6)]
    candidates=[]
    for v in seeds:
        opt=minimize(positions.gates,v,args=(coarse,),method="L-BFGS-B",
                     options={"maxiter":65,"maxls":20,"ftol":2e-14})
        candidates.extend((v,opt.x))
    candidates.sort(key=lambda v:positions.gates(v,state))
    choices=candidates[:3]
    for x in candidates[:2]:
        result=minimize(positions.gates,x,args=(state,),method="L-BFGS-B",
                        options={"maxiter":80,"maxls":20,"ftol":2e-14})
        choices.append(result.x)
    best=min(choices,key=lambda v:positions.gates(v,state))
    violations,Q,A=positions.gates(best,state,True)
    # Retain a separate hard-safe placement. Bisect each actual path from nominal
    # and explicitly verify all finite hard gates at the selected point.
    safe=[]
    for v in [best]+choices[:3]:
        a,b=0.,1.
        for j in range(30):
            s=(a+b)/2;vals=positions.gates(s*v,state,True)[0]
            if max(vals[1:])<=-2e-7:a=s
            else:b=s
        w=a*v;vals=positions.gates(w,state,True)[0]
        if max(vals[1:])<=0:safe.append((vals[0],w))
    def row(v):
        g,Q,A=positions.gates(v,state,True);D=positions.rotation(t*axis)
        return dict(gates=g,x=v.tolist(),world_center=(center+D.T@v[:3]).tolist(),
                    world_rotation=(D.T@A@D).tolist())
    return dict(compromise=row(best),hard_safe=row(min(safe,key=lambda s:s[0])[1]) if safe else None)


def main():
    pose=int(sys.argv[1]);out=Path('out');out.mkdir(exist_ok=True)
    z=np.load(next(Path('fresh').rglob('both-whole-initial-route-tables.npz')))
    p,u=z['p'],z['u'];e,center,xy0=positions.arrange(pose)
    h0,_=positions.cloud(p,u,0)
    low=np.linalg.norm(h0[None]-center-xy0[:,None],axis=2)
    rr=[]
    for r,t in ((.50,.70),(.49,np.pi/4)):
        h,n=positions.cloud(p,u,t);xy=xy0@positions.rotation(t*e).T
        for use in ('direct','both'):
            U=z['direct_material'].copy()
            if use=='both':U=np.minimum(U,z['conditional_steered'])
            U=U/positions.xi
            centers,scores,half,stats,margin=cover(h,n,U[4],low[4],r,(len(p),len(u)),.001)
            key=f'{use}-r{r}-phase{t:.5f}'
            np.savez_compressed(out/f'{key}-all-boxes.npz',center=centers,score=scores,half_width=half,
                                h=h,n=n,upper=U,initial_bare=low,p=p,u=u)
            rec=dict(key=key,statistics=stats,discard_margin=margin if np.isfinite(margin) else None,
                     best_center=centers[np.argmin(scores)].tolist() if len(centers) else None)
            print('GLOBAL_BOXES',pose,key,json.dumps(rec),flush=True)
            # Even an empty set of boxes can supply a usefully hard-safe seed near the nominal lower pole.
            rec.update(solve(p,u,h,n,low,U,e,center,xy,t,r,feasible_starts(centers,scores,half)))
            rr.append(rec)
            (out/'global-center-and-rigid-results.json').write_text(json.dumps(rr,indent=2))
            print('GLOBAL_RIGID',pose,key,json.dumps({k:rec[k] for k in ('compromise','hard_safe')}),flush=True)


if __name__=='__main__':main()

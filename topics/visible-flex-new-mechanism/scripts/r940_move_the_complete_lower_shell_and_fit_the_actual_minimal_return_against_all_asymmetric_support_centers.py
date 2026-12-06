"""Fit all genuine supports of the widened outer shell, the horizontal cap and a minimal annulus."""
from pathlib import Path
import json
import sys

import numpy as np
from scipy.optimize import linprog
from scipy.spatial import cKDTree
from scipy.spatial.transform import Rotation

import r940_place_a_real_complete_minimal_return_between_the_two_moving_hard_openings_and_measure_all_three_sets_of_signed_balls as old

PLOW=np.array([3.6,0.,-2.6])
RS=1.01

def reg(a):
    u=np.clip(a,0.,1.)
    th=u**3*(10-15*u+6*u*u)
    tail=.5-u**4*(7.5-12*u+5*u*u)
    return th,tail


def extended(O,b,shrink,depth,delta):
    T=O.copy()
    n=(len(O[0])-1)//2
    r,z,nr,nz=T[:,:n+1]
    a,t=reg((shrink*nr+depth*nz)/delta)
    T[0,:n+1]=r-shrink*(1-a)+delta*t*nr
    T[1,:n+1]=z-depth*(1-a)+delta*t*nz
    T[0,n+1:]*=(b-shrink)/b
    T[1,n+1:]-=depth+delta/2
    return T


def final_supports(T,delta,az,skip=1):
    # Full phase can be minimized against the cylindrical projections of the actual 3D supports.
    n=(len(T[0])-1)//2
    ix=np.unique(np.r_[np.arange(0,n+1,skip),n])
    r,z,nr,nz=T[:,ix]
    u=np.linspace(0,np.pi,az)
    ca,sa=np.cos(u),np.sin(u)
    def full(r,z):
        return np.stack(np.broadcast_arrays(r[:,None]*ca,r[:,None]*sa,z[:,None]),axis=-1)
    Y,N=full(r,z),full(nr,nz)
    d=np.sum((Y-PLOW)*N,axis=-1)-RS
    w,t=reg(d/delta)
    Y=w[...,None]*Y+(1-w[...,None])*PLOW+((1-w)*RS+delta*t)[...,None]*N
    P=Y.reshape(-1,3);U=N.reshape(-1,3)
    return [old.projected(P+s*U,True) for s in (0,-1,1)]


def treepack(coords):
    return [(cKDTree(p),p) for p in coords]


def itraces(I):
    X,R,N,P=I
    return [np.column_stack((X+s*N,R+s*P)) for s in (0,-1,1)]


def near(v,pack,axis,d,der):
    z=old.projected(v,axis)
    tree,ref=pack
    dist,ix=tree.query(z)
    if not der:return dist-1,None
    raw=(z-ref[ix])/np.maximum(dist,1e-12)[:,None]
    if axis:
        h=np.maximum(z[:,0],1e-12)
        g=np.column_stack([raw[:,0]*v[:,0]/h,raw[:,0]*v[:,1]/h,raw[:,1]])
    else:
        h=np.maximum(z[:,1],1e-12)
        g=np.column_stack([raw[:,0],raw[:,1]*v[:,1]/h,raw[:,1]*(v[:,2]-3.04)/h])
    return dist-1,np.column_stack([g,np.cross(v-d,g)])


def rows(X,N,Ip,Op,Q,d,der=False):
    P=X@Q.T+d;U=N@Q.T
    vals=[];J=[]
    for ts,axis in ((Ip,False),(Op,True)):
        for i,sg in enumerate((-1.,1.),1):
            for V,ref in ((P,ts[i]),(P+sg*U,ts[0])):
                z,G=near(V,ref,axis,d,der);vals.append(z)
                if der:J.append(G)
    return np.array(vals),J


def fit(X,N,I,O,Ip,Op,seeds,limit):
    ident=np.eye(3)
    def score(Q,d):
        v,_=rows(X,N,Ip,Op,Q,d)
        P=X@Q.T+d
        upper=max(old.diam_three(P,I,O),np.linalg.norm(P-PLOW,axis=1).max()+RS+.005)
        return min(v.min(),2*(limit-upper))
    tests=[]
    for dx,dz,yaw,tilt in seeds:
        Q=Rotation.from_euler('yz',[tilt,yaw]).as_matrix()
        d=np.array([dx,0.,dz]);tests.append((score(Q,d),Q,d))
    tests.sort(key=lambda a:-a[0]);best=tests[0]
    for seed in (tests[0],tests[len(tests)//6]):
        s,Q,d=seed
        for it in range(9):
            z,J=rows(X,N,Ip,Op,Q,d,True)
            # Keep the true nearest contacts at every sample site close to the current limiting value.
            values=[];direction=[]
            for row,G in zip(z,J):
                use=row<=s+.38
                values.extend(row[use]);direction.extend(G[use])
            if not values:break
            A=np.column_stack([-np.asarray(direction),np.ones(len(values))])
            lp=linprog([0.]*6+[-1.],A_ub=A,b_ub=values,
                       bounds=[(-.12,.12)]*3+[(-.045,.045)]*3+[(None,None)],method='highs')
            if not lp.success:break
            x=lp.x
            trials=[]
            for f in (1.,.5,.25,.125,.0625):
                q=Rotation.from_rotvec(f*x[3:6]).as_matrix()@Q
                t=d+f*x[:3];trials.append((score(q,t),q,t))
            candidates=max(trials,key=lambda a:a[0])
            if candidates[0]<=s+1e-7:break
            s,Q,d=candidates
            if s>best[0]:best=(s,Q.copy(),d.copy())
    return best


def full_base_cross(I,Op,nang):
    x,r,nx,nr=I
    u=np.linspace(0,np.pi,nang)
    def points(x,r):
        return np.stack(np.broadcast_arrays((x+.32)[:,None],r[:,None]*np.sin(u),
                            3.04-r[:,None]*np.cos(u)),axis=-1).reshape(-1,3)
    P=points(x,r)
    val=[]
    for k,sg in enumerate((-1,1),1):
        val.extend([near(P,Op[k],True,0,False)[0].min(),
                    near(points(x+sg*nx,r+sg*nr),Op[0],True,0,False)[0].min()])
    return list(map(float,val))


def recover(z):
    d0,dz,tilt,theta=z['pose']
    Q=np.array([[np.cos(tilt)*np.cos(theta),-np.cos(tilt)*np.sin(theta),np.sin(tilt)],
                [np.sin(theta),np.cos(theta),0.],
                [-np.sin(tilt)*np.cos(theta),np.sin(tilt)*np.sin(theta),np.cos(tilt)]])
    return (z['world']-np.array([d0,0.,dz]))@Q,z['normal']@Q


def main(cfg,out):
    out.mkdir(exist_ok=True,parents=True)
    buf=[];summ=[]
    folder=Path(cfg['input_dir'])
    for b in cfg['b']:
        for depth in cfg['depths']:
            Z=np.load(folder/f'three-pieces-3.34-0.16-{b}.npz')
            I=Z['hard_inner'];O=Z['hard_outer']
            T=extended(O,b,cfg['shrink'],depth,cfg['delta_deep'])
            ci=old.cut_profile(I,5);ct=old.cut_profile(T,3)
            base=old.baseline(ci,ct)
            # Include the convex hull of the actual deeper shell and the lower asymmetric sphere.
            pr=float(np.max(np.hypot(ct[0]+PLOW[0],ct[1]-PLOW[2]))+RS+.005)
            pi=float(np.max(np.hypot(ci[0]+.32-PLOW[0],ci[1]+3.04-PLOW[2]))+RS+.005)
            upper=max(base[0],pr,pi)
            oa=final_supports(T,.005,65,3);Op=treepack(oa)
            cd=full_base_cross(ci,Op,129)
            pre=dict(b=b,depth=depth,hard_D_sample_hull=upper,hard_mark_lower=base[1],
                     hard_signed_gaps=cd,outer_to_lower_sphere_upper=pr,
                     inner_to_lower_sphere_upper=pi)
            print('NEW_DEEP_OUTER',json.dumps(pre),flush=True)
            summ.append(pre)
            if upper>=cfg['max_hard_D'] or min(cd)<-.005:continue
            dense=final_supports(T,.005,257,1)
            np.savez_compressed(out/f'deep-shell-{b}-{depth}.npz',
                                actual_lower_support_projections=np.array(dense),centered_support=T)
            for R0,qhi in cfg['returns']:
                p=np.load(folder/f'three-pieces-{R0}-{qhi}-{b}.npz')
                ax,an=recover(p)
                ids=np.arange(len(ax)).reshape(len(p['material_q']),-1)[::3,::4].ravel()
                seeds=[(x,z,y,t) for x in (-.12,0.,.12) for z in (-.14,-.07,0.,.08)
                       for y in (0.,.32,.63) for t in (-.07,0.,.07)]
                Ip=treepack(itraces(ci))
                merit,Q,d=fit(ax[ids],an[ids],ci,ct,Ip,Op,seeds,cfg['work_diameter'])
                X,N,*_=old.points_and_normals(R0,.01,qhi,29,337)
                dv,_=rows(X,N,treepack(itraces(I)),treepack(dense),Q,d)
                P=X@Q.T+d
                D=max(upper,old.diam_three(P,I,T),np.linalg.norm(P-PLOW,axis=1).max()+RS+.005)
                rec=dict(b=b,depth=depth,R0=R0,qhi=qhi,work_merit=merit,
                         all_eight_held=dv.min(axis=1).tolist(),held_hull_D_estimate=D,
                         hard_signed_gaps=cd,Q=Q.tolist(),d=d.tolist(),
                         true_lower_tip_distance_bound=np.linalg.norm(PLOW-[-3.87,0,3.04])+RS,
                         restore_id=cfg['restore_id'])
                buf.append(rec)
                print('DEEP_MINIMAL_THREE',json.dumps(rec),flush=True)
                np.savez_compressed(out/f'deep-three-{b}-{depth}-{R0}-{qhi}.npz',
                                    pose_rotation=Q,pose_center=d,physical=P,normal=N@Q.T,
                                    complete_centered_inner=I,complete_deep_centered_outer=T,
                                    held_signed=dv)
                (out/'continuation.json').write_text(json.dumps(dict(core=summ,rows=buf),indent=2))
    (out/'continuation.json').write_text(json.dumps(dict(core=summ,rows=buf),indent=2))


if __name__=='__main__':
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))

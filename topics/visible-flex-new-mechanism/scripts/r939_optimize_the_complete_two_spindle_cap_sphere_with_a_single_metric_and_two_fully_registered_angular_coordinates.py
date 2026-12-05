"""Change the actual spindle shapes, both spines and the complete metric on one nine-time material sphere."""
import json
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import cKDTree,ConvexHull
from scipy.spatial.distance import pdist

import r939_continue_both_exact_nonround_polar_disks_through_every_moving_latitude_of_a_closed_spatial_sphere as new

c=new.center;f=new.f;b=new.b;TAU=new.TAU


def basis():
    columns=[]
    # Global coefficients plus flank-specific signs, acting on the genuine old body frame and tangent rotations.
    for j in range(10):
        for k in range(2):
            v=np.zeros(171);a=v[:90].reshape(3,3,10)
            a[:,:,j]=np.array([[-1.,0.,1.],[-.35,.4,.35],[1.,0.,-1.]]) if k else np.array([[.45,-.65,.45],[.15,.45,-.2],[-.45,.65,-.45]])
            columns.append(v)
    for j in range(3):
        v=np.zeros(171);v[96:].reshape(5,5,3)[:,:,j]=np.outer([-1.,-.5,0,.5,1.],[.5,-.35,1,-.35,.5])
        columns.append(v)
    return np.stack(columns)


DIRECTIONS=basis()


def parameters(y,base):
    factors=np.array([[.966,1.028,.21],[1.024,.971,-.36]])+y[:6].reshape(2,3)
    z=base+y[7:]@DIRECTIONS;gamma=y[6]
    return z,factors,gamma


class Mesh:
    def __init__(self,n,m,phase,order,p):
        S=b.A/b.el.CAP_RAD
        # All charts share one anchor inside the exact disk. Guard and held measurements have independent other knots.
        anchor=-b.POLE+.05*S
        ed=np.r_[c.edges(p),-b.POLE+S*np.array([.71,.76,1.56]),b.POLE-S*np.array([.71,.76,1.56]),[-.85*b.CUT,.85*b.CUT]]
        s=np.unique(np.r_[anchor,-anchor,np.linspace(anchor,-anchor,n)+0.,ed,np.linspace(-b.POLE+.21*S,b.POLE-.21*S,n//2)+phase*.025])
        self.s=s[(s>=anchor)&(s<=-anchor)];self.u=TAU*(np.arange(m)+phase)/m
        self.p=p;self.n=order


def rows(y,base,W,t):
    z,h,g=parameters(y,base)
    J,diag=new.registered(z,t,W.s,W.u,W.p,h,W.n,g)
    X,V,U,A,B,D=J
    J1=np.stack([V,U],axis=-1);I=J1.swapaxes(-1,-2)@J1
    return J,I.reshape(-1,2,2),diag


def all_fields(y,base,W,ts):
    return np.stack([rows(y,base,W,t)[1] for t in ts])


def tip_volume(factors,t,poses,theta_max=.05):
    """Close both omitted pole disks in the same physical poses with outward orientation."""
    nodes,weights=np.polynomial.legendre.leggauss(8)
    theta=theta_max*(nodes+1)/2;weights=theta_max*weights/2
    S=b.A/b.el.CAP_RAD;u=TAU*np.arange(49)[None,:]/49
    total=0.
    for i,side in enumerate([-1,1]):
        h=(1-t)*factors[i,0]+t*factors[i,1];yaw=factors[i,2]
        j=new.caps.cap_six(S,h,0.,theta[:,None],u-yaw)
        j[...,2]*=side
        ang=np.array([[np.cos(yaw),-np.sin(yaw),0],[np.sin(yaw),np.cos(yaw),0],[0,0,1]])
        O=poses[i,:3,:3]@ang
        X=j[0]@O.T+poses[i,:3,3]
        flux=side*np.cross(-S*j[1]@O.T,j[2]@O.T)
        total+=TAU*np.dot(weights,np.sum(X*flux,axis=-1).mean(axis=1))/3
    return float(total)

def verify(y,base,W,ts,dh,diam_floor):
    z,fac,gauge=parameters(y,base)
    Is=[];states=[];ar=[];vol=[];poses=[];kmax=0.;hard=0.;den=9.;iu=0.;iv=0.
    truepole=b.POLE;S=b.A/b.el.CAP_RAD
    for t in ts:
        J,I,diag=rows(y,base,W,t);Q,V,U,A,B,D=J
        Is.append(I);den=min(den,diag['minimum_ratio'])
        iu=max(iu,diag['max_scale_error']);iv=max(iv,diag['phase_error'])
        G=I.reshape(-1,2,2);N=np.cross(U,V);dens=np.linalg.norm(N,axis=-1)
        N/=dens[...,None]
        II=np.stack([np.sum(N*v,axis=-1) for v in [A,B,D]],axis=-1).reshape(-1,3)
        e=np.array(b.el.profiles.eigen(II,np.stack([G[:,0,0],G[:,0,1],G[:,1,1]],axis=1)))
        kmax=max(kmax,float(abs(e).max()))
        cap=np.abs(W.s)>b.POLE-.70*S
        gt=I.reshape(len(W.s),len(W.u),2,2)[cap]
        radii=b.shape(W.s[cap])[1]
        hard=max(hard,float(np.max(abs(gt[...,0,0]-1))),float(np.max(abs(gt[...,0,1])/radii[:,None])),
                   float(np.max(abs(gt[...,1,1]/radii[:,None]**2-1))))
        H,ends=f.poses(z,t,W.s,W.p,dh);R=H[:,:3,:3]
        X=(R@Q.transpose(0,2,1)).transpose(0,2,1)+H[:,:3,3,None].transpose(0,2,1)
        n=(R@N.transpose(0,2,1)).transpose(0,2,1)
        ep,_=f.poses(z,t,np.array([-b.POLE,b.POLE]),W.p,dh)
        pts=np.vstack([X.reshape(-1,3),ends]);normals=np.vstack([n.reshape(-1,3),ep[:,:3,2]*np.array([[-1],[1]])])
        poses.append((pts,normals))
        area=TAU*np.trapezoid(dens.mean(axis=1),W.s)
        # The unsampled .05-radian polar tips have exactly the spherical intrinsic area.
        area+=4*np.pi*S**2*(1-np.cos(.05))
        ar.append(float(area))
        integrand=np.sum(X*n,axis=-1)*dens/3
        vr=TAU*np.trapezoid(integrand.mean(axis=1),W.s)
        vol.append(float(vr)+tip_volume(fac,t,ep))
    I=np.stack(Is);_,eig,_=b.comparison(I)
    pts0=poses[0][0];hull=ConvexHull(pts0);diam=float(pdist(pts0[hull.vertices]).max())
    ref=max(diam_floor,diam);rad=ref/10;worst=[-np.inf,-np.inf];where=[None,None]
    for t,(P,N) in zip(ts,poses):
        tree=cKDTree(P)
        for j,sg in enumerate([-1.,1.]):
            ds,ix=tree.query(P+sg*rad*N,k=2)
            ix=np.where(ix[:,0]==np.arange(len(P)),ix[:,1],ix[:,0]);d=np.linalg.norm(P[ix]-P-sg*rad*N,axis=1)
            i=np.argmin(d);zloss=rad-d[i]
            if zloss>worst[j]:worst[j]=float(zloss);where[j]=[float(t),int(i),int(ix[i])]
    chord=[np.linalg.norm(P[-1]-P[-2]) for P,N in [poses[0],poses[-1]]]
    # Use all marked sampled points on every sixth latitude in addition to the exact material poles.
    sel=np.r_[np.arange(0,len(W.s),6)[:,None]*len(W.u)+np.arange(0,len(W.u),max(len(W.u)//12,1))[None,:]].ravel()
    sel=np.r_[sel,len(pts0)-2,len(pts0)-1]
    delta=pdist(poses[-1][0][sel])-pdist(poses[0][0][sel])
    marked=max(abs(chord[1]-chord[0]),np.max(abs(delta)))/2
    return dict(g=float(np.max(abs(eig-1))),minimum_eigenvalue=float(eig.min()),cap_error=hard,
                curvature=kmax,ordered_balls=worst,pairs=where,D0_sample=diam,D_ball_test=ref,
                marks=float(marked),pole_chords=[float(x) for x in chord],areas=ar,
                signed_volumes=vol,area_span=float(np.ptp(ar)/np.mean(ar)),minimum_angular_ratio=den,
                true_length_numerical_error=iu,angular_inverse_error=iv,factors=fac.tolist(),gauge=float(gauge))


def physical_ok(y):
    _,h,frac=parameters(y,np.zeros(171))
    return abs(frac)<1.01 and h[:,:2].min()>.915 and h[:,:2].max()<1.075 and h[0,1]-h[0,0]>.025 and h[1,0]-h[1,1]>.025


def solve(y,base,W,ts):
    I=all_fields(y,base,W,ts);G,eig,U=b.comparison(I);er=abs(eig-1)
    ind=np.unique(np.r_[np.argsort(er.ravel())[-680:],np.arange(0,er.size,max(1,er.size//440))])
    ti,pi,k=np.unravel_index(ind,eig.shape);v=U[ti,pi,:,k];mu=eig[ti,pi,k]
    cols=[]
    def area(I):
        d=np.linalg.det(I).reshape(len(ts),len(W.s),len(W.u))
        return np.trapezoid(np.sqrt(d).mean(axis=2),W.s,axis=1)
    area0=area(I);norm=area0.mean();vals=(area0-area0[0])/norm;ac=[]
    for j in range(len(y)):
        p=y.copy();p[j]+=2e-5
        T=all_fields(p,base,W,ts);dt=(T[ti,pi]-I[ti,pi]-mu[:,None,None]*((T[0,pi]+T[-1,pi])/2-G[pi]))/2e-5
        cols.append(np.sign(mu-1)*np.einsum('ij,ijk,ik->i',v,dt,v))
        d=(area(T)-area0)/(2e-5*norm);ac.append(d-d[0])
    n=len(y);A=np.stack(cols,axis=1);B=np.stack(ac,axis=1)
    M=np.vstack([np.column_stack([A,-np.ones(len(A)),np.zeros(len(A))]),
                 np.column_stack([B,np.zeros(len(B)),-np.ones(len(B))]),
                 np.column_stack([-B,np.zeros(len(B)),-np.ones(len(B))])])
    # Lower bounds per endpoint deformation remain strict in every retained finite shape.
    lim=[.011,.011,.08,.011,.011,.08,.10]+[.015]*len(DIRECTIONS)
    q=linprog(np.r_[np.zeros(n),1.,1.2],A_ub=M,b_ub=np.r_[-er.ravel()[ind],-vals,vals],
              bounds=[(-x,x) for x in lim]+[(0.,None)]*2,method='highs')
    if not q.success:raise RuntimeError(q.message)
    return q.x[:n],[float(q.x[-2]),float(q.x[-1])]


def main():
    cfg=json.load(open(sys.argv[1]));out=Path(sys.argv[2]);f.wide.setup(cfg['front']);f.pr=c.velocity
    base=np.load('previous/recover.npz')['control'];assert len(base)==171
    p=b.Phase(4.72,np.pi);ts=np.linspace(0.,1.,9);root=np.zeros(7+len(DIRECTIONS))
    W=Mesh(*cfg['guard'],p);outcomes=[];initial=[];winner=None
    def score(q):
        return q['g']+3*max(0.,max(q['ordered_balls']))+.45*q['area_span']+1.4*max(0.,.3*q['D_ball_test']-q['marks'])
    def save():
        (out/'summary.json').write_text(json.dumps(dict(initial=initial,steps=outcomes,final=final),indent=2)+'\n')
        if winner is not None:np.savez_compressed(out/'recover.npz',reference=base,shape=winner[0],spatial_directions=DIRECTIONS)
    final=[]
    for gf in [0.,.45,1.]:
        yy=root.copy();yy[6]=gf;q=verify(yy,base,W,ts,.03,cfg['test_diameter'])
        initial.append(q)
        if winner is None or score(q)<score(winner[1]):winner=(yy,q)
    save();print('SPINDLE_SEEDS',json.dumps(initial),flush=True)
    for it in range(cfg['stages']):
        yy,prev=winner;work=Mesh(cfg['work'][0],cfg['work'][1],.19+.17*it,cfg['work'][2],p)
        direction,pred=solve(yy,base,work,ts[::2]);trials=[];best=score(prev)
        for a in [1.,.58,.30,.13,.055]:
            y=yy+a*direction
            if not physical_ok(y):trials.append(dict(a=a,used=False));continue
            q=verify(y,base,W,ts,.028,cfg['test_diameter']);trials.append(dict(a=a,used=True,measurement=q))
            if score(q)<best and q['curvature']<1.51 and q['cap_error']<3e-5:
                winner=y,q;best=score(q)
        outcomes.append(dict(stage=it,linear=pred,trials=trials,shape=winner[0].tolist()))
        save();print('SPINDLE_STAGE',it,score(winner[1]),winner[1]['g'],winner[1]['cap_error'],flush=True)
    for n,m,phase,order in cfg['held']:
        final.append(verify(winner[0],base,Mesh(n,m,phase,order,p),ts,.014,cfg['test_diameter']))
    save();print('SPINDLE_HELD',json.dumps(final),flush=True)

if __name__=='__main__':main()

"""Retain true fitted Hu disks and optimize the complete common C2 transition profile."""
import json
from pathlib import Path
import sys

import numpy as np
from scipy.interpolate import BSpline

import r940_fit_common_intrinsic_hu_disks_with_bounded_variable_cylinder_curvature_to_the_returned_two_caps as rolled

import r940_test_all_global_rigid_poses_on_the_returned_hu_cap_by_true_antipodal_mark_quadratics as poses

plane,avg=rolled.plane,rolled.avg
REG=rolled.reg
base=BSpline(np.r_[np.zeros(6),np.ones(6)],np.r_[np.ones(3),np.zeros(3)],5)
for knot in np.arange(1,7)/7:
    base=base.insert_knot(knot)
free=np.r_[0,np.arange(3,len(base.c)-3)]
P=np.zeros((len(base.c),len(free)))
P[:3,0]=1
P[free[1:],np.arange(1,len(free))]=1
basis=BSpline(base.t,P,5,axis=0)


def profile(s):
    a=.33**2;u=np.clip((s-a)/(1-a),0,1)
    return np.stack((basis(u),basis(u,1)/(1-a),basis(u,2)/(1-a)**2))


def prepare(z,r,nu,cart,site,model,t):
    ix,V,e,n,center,span=rolled.local(z,r,nu,cart,site,model['angle'])
    radius=site['radius'];a=round(nu*site['angular_fraction'])
    j=int(avg.true_indices(r,np.array([radius]))[0])*nu+a%nu
    T=plane.frame(z,j,r,nu)
    U=plane.root(np.asarray(site['H']))@np.linalg.solve(plane.root(T@T.T),T)
    mat=cart[:,ix];p=mat[0]-site['center'];h=site['width']
    raw=mat@U;raw[0]=center+p@U
    k0,k1=[np.interp(t,model['times'],q) for q in np.asarray(model['curvatures']).T]
    D=raw+rolled.bend(V,e,n,k0,k1)-z[:,ix]
    s=2*np.einsum('jpz,pz->jp',mat,p)/(h*h)
    s[0]=np.sum(p*p,axis=1)/(h*h)
    for j,(n,m) in enumerate(((1,1),(1,2),(2,2))):
        s[j+3]+=2*np.sum(mat[n]*mat[m],axis=1)/(h*h)
    return ix,z[:,ix],D,s,profile(s[0])


def change(z,D,s,h,h1,h2):
    Y=z+h[None,:,None]*D
    Y[1:]+=((h1*s[1:])[:,:,None])*D[0]
    for j,(a,b) in enumerate(((1,1),(1,2),(2,2))):
        Y[j+3]+=(h1*s[a])[:,None]*D[b]+(h1*s[b])[:,None]*D[a]+(h2*s[a]*s[b])[:,None]*D[0]
    return Y


def gram(Y):
    U,V=Y[1:3]
    return np.stack((np.sum(U*U,axis=1),np.sum(U*V,axis=1),np.sum(V*V,axis=1)))


def eig(G,B):
    det=G[0]*G[2]-G[1]**2
    if np.min(det/np.maximum(G[0]*G[2],1e-28))<1e-10:
        return np.full(len(det),-1e9),np.full(len(det),1e9)
    a=(G[0]*B[2]+G[2]*B[0]-2*G[1]*B[1])/(2*det)
    b=np.sqrt(np.maximum(0.,a*a-(B[0]*B[2]-B[1]**2)/det))
    return a-b,a+b


def price(banks,controls,tube,windows=False):
    gmax=fmax=0.;glow=1.;limits=None;floor=0;incompatible=0;accviol=0
    for j,(_,z,D,s,phi) in enumerate(banks):
        h,h1,h2=phi@controls
        Y=change(z,D,s,h,h1,h2);G=gram(Y)
        if j==0:ref=G
        lo,hi=eig(ref,G);glow=min(glow,float(lo.min()))
        gmax=max(gmax,float(np.max(np.maximum(hi-1,1-lo))))
        nn=np.cross(Y[1],Y[2]);ln=np.linalg.norm(nn,axis=1)
        if min(ln)<1e-12:return 1e9,1e9,0.,[0,0,0]
        nn/=ln[:,None];B=tube*np.einsum('ipd,pd->ip',Y[3:],nn);c,d=eig(G,B)
        fmax=max(fmax,float(np.max(np.maximum(abs(c),abs(d)))))
        if not windows:continue
        # With h and h' frozen, delete the achieved h'' contribution and
        # solve both rank-one focal pencils exactly in that scalar.
        sx,sy=s[1:3];norm=np.hypot(sx,sy)
        xr=np.divide(sx,norm,out=np.zeros_like(sx),where=norm>1e-12)
        yr=np.divide(sy,norm,out=np.zeros_like(sy),where=norm>1e-12)
        rad=np.stack((xr*xr,2*xr*yr,yr*yr));tan=np.stack((yr*yr,-2*xr*yr,xr*xr))
        mix=np.stack((-xr*yr,xr*xr-yr*yr,xr*yr))
        slope=tube*np.sum(nn*D[0],axis=1)*norm**2
        low=np.full(len(norm),-np.inf);high=np.full(len(norm),np.inf)
        bad=np.zeros(len(norm),dtype=bool)
        for sign in (-1,1):
            pencil=G+sign*B
            tt=np.sum(pencil*tan,axis=0);tr=np.sum(pencil*mix,axis=0)
            rr=np.sum(pencil*rad,axis=0)-sign*slope*h2
            # Values within the zero tolerance are reported as unresolved.
            ok=tt>1e-12;bad|=~ok
            need=np.divide(tr**2,tt,out=np.zeros_like(tt),where=ok)-rr
            v=sign*slope;pos=v>1e-12;neg=v< -1e-12
            low[pos]=np.maximum(low[pos],need[pos]/v[pos]);high[neg]=np.minimum(high[neg],need[neg]/v[neg])
            bad|=(~pos&~neg&(need>1.e-12))
        active=(norm>1e-10)&(s[0]>.33**2)&(s[0]<1.)
        if limits is None:limits=(low,high,bad)
        else:limits=(np.maximum(limits[0],low),np.minimum(limits[1],high),limits[2]|bad)
    if limits is not None:
        low,high,bad=limits
        floor=int(np.sum(active));incompatible=int(np.sum(active&(bad|(low>high))))
        accviol=int(np.sum(active&~bad&(low<=high)&((h2<low-1e-10)|(h2>high+1e-10))))
    return gmax,fmax,glow,[floor,incompatible,accviol]


def intervals(a,b,c):
    # Floating construction on the actual sample. Endpoint certification is separate.
    tol=1e-12*max(1.,abs(a),abs(b),abs(c))
    if abs(a)<=tol:
        if abs(b)<=tol:return [(-np.inf,np.inf)] if c>=-tol else []
        return [(-c/b,np.inf)] if b>0 else [(-np.inf,-c/b)]
    disc=b*b-4*a*c
    if disc<0:return [(-np.inf,np.inf)] if a>0 else []
    large=-.5*(b+np.copysign(np.sqrt(disc),b))
    if abs(large)<tol:x=y=-b/(2*a)
    else:x,y=sorted((large/a,c/large))
    return [(-np.inf,x),(y,np.inf)] if a>0 else [(x,y)]


def velocity_windows(banks,co):
    # One and the same velocity at each material site throughout the movie.
    # Each Loewner trace and determinant is at most quadratic in that velocity.
    states=[]
    for _,z,D,s,phi in banks:
        h,hp,_=phi@co
        T=z[1:3]+h[None,:,None]*D[1:3]
        scale=1/np.maximum(1.,np.hypot(s[1],s[2]))
        K=(scale*s[1:3])[:,:,None]*D[0]
        values=[]
        for sign in (-1,0,1):
            U,V=T+sign*K
            values.append(np.stack((np.sum(U*U,axis=1),np.sum(U*V,axis=1),np.sum(V*V,axis=1))))
        states.append(np.array(values))
    allc=[]
    for G in states:
        for L in (G-.25*states[0],3.4*states[0]-G):
            for Z in (L[:,0]+L[:,2],L[:,0]*L[:,2]-L[:,1]**2):
                minus,zero,plus=Z
                allc.append(np.stack(((plus+minus)/2-zero,(plus-minus)/2,zero),axis=1))
    coeff=np.stack(allc);active=np.flatnonzero((s[0]>.33**2)&(s[0]<1.))
    empty=outside=0
    for i in active:
        w=[(-np.inf,np.inf)]
        for a,b,c in coeff[:,i]:
            allowed=intervals(a,b,c)
            w=[(max(p,q),min(r,t)) for p,r in w for q,t in allowed if max(p,q)<=min(r,t)]
            if not w:break
        empty+=int(not w)
        outside+=int(bool(w) and not any(a-1.e-9<=hp[i]/scale[i]<=b+1.e-9 for a,b in w))
    return [len(active),empty,outside]


def select(banks,seed,tube):
    old=np.asarray(seed)*base.c[free]
    if np.max(abs(base.c-P@base.c[free]))>1e-12:raise ArithmeticError('old profile is outside the nested spline')
    def cost(v,ratio):
        g,f,lo,_=price(banks,v,tube)
        return max(g/2.4,f/ratio,.12/max(lo,1e-8))+.012*(g/2.4+f/ratio)
    candidates=[]
    # Overlapping broad coefficient changes can move the active circle when
    # a single compact basis column leaves the current worst value unchanged.
    m=len(free);u=np.linspace(0,1,m);directions=[np.ones(m),1-u,u,
        np.maximum(0.,1-2*abs(u-.35)),np.maximum(0.,1-2*abs(u-.7)),*np.eye(m)]
    for ratio,full in ((3.,False),(4.2,False),(3.,True)):
        v=base.c[free].copy() if full else old.copy();best=cost(v,ratio)
        for step in (.16,.075,.035,.012):
            for direction in directions:
                moves=[v]
                for sign in (-1.,1.):
                    q=np.clip(v+sign*step*direction,0.,1.)
                    if full:q[0]=1.
                    if not np.array_equal(q,v):moves.append(q)
                prices=[best]+[cost(q,ratio) for q in moves[1:]]
                winner=int(np.argmin(prices));v=moves[winner];best=prices[winner]
        candidates.append(v)
    return old,candidates


def run(c,parent,make,geom,saved):
    position,orbit,old,disks=rolled.restore(c,parent,make)
    path=next(parent.rglob('curved-developable-hu-cores-on-the-whole-changed-initial-and-terminal-spheres.json'))
    doc=json.loads(path.read_text());models=doc['profiles']
    valid=[q for q in doc['independent'] if q['sections'] and q['sections'][0]['t']==0. and q['sections'][-1]['t']==1.]
    def score(q):
        g,f,d=(max(z[k] for z in q['sections']) for k in ('gram','focal','ordinary'))
        return max(g,f-1,d-1),g+.01*(d+f)
    actual=min(valid,key=score)
    if not np.allclose(doc['plane_parent'],old['coefficients'],rtol=0,atol=0):
        raise ArithmeticError('the nested movie did not reproduce the returned initial plate')
    hot=[max(actual['sections'],key=lambda x:x[k])['t'] for k in ('gram','focal','ordinary','rim','opposite')]
    steps=3*abs(orbit[0]);tube=c['tube']
    def radii(n):
        q=np.unique(np.r_[saved,REG.rad,np.linspace(.002,1.059,n),np.asarray(c['Plate'].SPANS).ravel(),[s['radius'] for s in disks]])
        return q[(q>.001)&(q<1.05995)]
    times=np.unique(np.rint((steps/3)*np.r_[hot,np.linspace(0.,1.,7)]).astype(int))/(steps/3)
    r=radii(61);nu=64;cart=avg.repair.cartesian(r,nu)
    work=[position(r,nu,113,float(t)) for t in times];gains=[[],[],[],[]];diagnostic=[]
    for j,(s,m) in enumerate(zip(disks,models)):
        banks=[prepare(z,r,nu,cart,s,m,t) for t,z in zip(times,work)]
        orig,changed=select(banks,actual['coefficients'][j],tube)
        for k,v in enumerate([orig,*changed]):gains[k].append(v.tolist())
        diagnostic.append([dict(prices_and_acceleration=price(banks,v,tube,True),velocity=velocity_windows(banks,v)) for v in [orig,*changed]])
    del work
    out=c['out']/'one-common-time-independent-hu-transition-profile-with-exact-focal-acceleration-windows.json'
    result=dict(rolled_parent=actual['coefficients'],focal_window_diagnostics=diagnostic,independent=[dict(controls=g,sections=[]) for g in gains])
    REG.save(out,result)
    r=radii(117);nu=192;cart=avg.repair.cartesian(r,nu)
    def currents(t):
        z=position(r,nu,179,float(t));ys=[z.copy() for _ in gains]
        for j,(s,m) in enumerate(zip(disks,models)):
            ix,Z,D,S,phi=prepare(z,r,nu,cart,s,m,t)
            for k,g in enumerate(gains):
                ys[k][:,ix]=change(Z,D,S,*(phi@np.array(g[j])))
        return ys
    refs=currents(0.)
    for t in np.unique(np.rint(steps*np.r_[times,hot,np.linspace(0,1,17)]).astype(int))/steps:
        for k,Y in enumerate(currents(t)):
            row=plane.parent_law.ang.aligned.inspect(Y,refs[k],r,nu,c['flag'],tube,t==1.)
            row['t']=float(t);row['chord_debts']=plane.pair.edge_data(refs[k],Y,r,nu,tube,avg.shared)[0]
            if t==0.:row['initial_metric_change_from_rolled_parent']=float(plane.metrics(Y,refs[0],tube)[0].max())
            result['independent'][k]['sections'].append(row)
            if t==1.:
                X,Ymarks=avg.shared.marks(refs[k][0],Y[0])
                fits=[]
                for sign in (1,-1):
                    record=poses.evaluate(X,Ymarks,sign)
                    # The last 32 points have the conservative radius. A true
                    # common-pose sampled upper uses the opposite radial bound.
                    upper=X.copy();end=Ymarks.copy()
                    upper[-32:,:2] *= 1.351295/1.35;end[-32:,:2] *= 1.351295/1.35
                    pars=poses.coefficients(upper,end,sign)
                    record['evaluated_pose_with_an_outer_equator_bound']=float(np.sqrt(np.max(poses.at(np.array(record['grid_pose']),pars)[0])))
                    fits.append(record)
                result['independent'][k]['joint_rigid_pose_search']=fits
                print('TRUE HU TERMINAL COMMON POSE INCLUDING THE OUTER EQUATOR WINDOW',k,[(f['sign'],f['evaluated_pose_with_an_outer_equator_bound'],f['decision']) for f in fits],flush=True)
        REG.save(out,result)
    for q in result['independent']:
        print('COMPLETE COMMON HU RADIAL TRANSITION WITH BOTH TRUE DERIVATIVE WINDOWS',q['sections'][0]['initial_metric_change_from_rolled_parent'],plane.parent_law.peaks(q['sections']),q['sections'][-1]['signed'],flush=True)


if __name__=='__main__':
    folder=Path(sys.argv[-1])
    def start(c):
        c['capture_complete_material_jets']=True
        return plane.parent_law.ang.aligned.disks.actual.run(c,folder,continuation=run)
    plane.parent_law.ang.aligned.disks.actual.world.main(sys.argv[1:-1],experiment=start)

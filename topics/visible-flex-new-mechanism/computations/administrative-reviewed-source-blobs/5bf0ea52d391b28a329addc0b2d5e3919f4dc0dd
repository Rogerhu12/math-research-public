"""Shared affine anisotropy cones and genuine rank-one Euclidean conformal realizations on a phase."""
from itertools import product
import numpy as np
from scipy.optimize import linprog
from r935_global_ambient_conformal_motion_and_ordered_normal_ratio_transform import geometry,extrema,directed_ratios


def dyads(a,b):
    return np.column_stack((a[:,0]*b[:,0],a[:,1]*b[:,1],a[:,2]*b[:,2],
            a[:,0]*b[:,1]+a[:,1]*b[:,0],a[:,0]*b[:,2]+a[:,2]*b[:,0],a[:,1]*b[:,2]+a[:,2]*b[:,1]))


def symmetric(p):
    a,b,c,d,e,f=p
    return np.array([[a,d,e],[d,b,f],[e,f,c]])


def root(P):
    v,Q=np.linalg.eigh(P)
    if v[0]<=0:raise ValueError('spatial preconditioner is not positive')
    return (Q*np.sqrt(v))@Q.T


def anisotropy(T,opt):
    A,B=T[:,0],T[:,1];aa=dyads(A,A);bb=dyads(B,B)
    tr=aa+bb;d=aa-bb;o=2*dyads(A,B)
    identity=np.array([1.,1.,1.,0.,0.,0.])
    def value(p):
        return np.hypot(d@p,o@p)/(tr@p)
    best=identity;upper=max(value(best));lower=0.;history=[]
    directions=np.linspace(0,2*np.pi,opt['polygon'],endpoint=False)
    base=np.vstack([np.cos(t)*d+np.sin(t)*o for t in directions])
    den=np.tile(tr,(len(directions),1));lmin,lmax=opt['eigen_window']
    unit=np.eye(3);c=dyads(unit,unit);end=np.r_[np.full(3,lmax),np.full(3,-lmin)]
    restrict=np.vstack((c,-c))
    for _ in range(opt['bisections']):
        eta=(lower+upper)/2;matrix=np.vstack((base-eta*den,restrict));rhs=np.r_[np.zeros(len(base)),end]
        accepted=False;infeasible=False
        for __ in range(opt['separations']):
            r=linprog(np.zeros(6),A_ub=matrix,b_ub=rhs,A_eq=[[1,1,1,0,0,0]],b_eq=[3],
                      bounds=[(None,None)]*6,method='highs')
            if not r.success:
                infeasible=r.status==2;break
            p=r.x;ev,V=np.linalg.eigh(symmetric(p));bad=np.where(value(p)>eta+2e-8)[0]
            rows=[];bounds=[]
            if ev[0]<lmin-1e-9:
                v=V[:,0][None,:];rows.append(-dyads(v,v)[0]);bounds.append(-lmin)
            if ev[-1]>lmax+1e-9:
                v=V[:,-1][None,:];rows.append(dyads(v,v)[0]);bounds.append(lmax)
            if len(bad):
                idx=bad[np.argsort(value(p)[bad])[-24:]]
                v=d[idx]@p;w=o[idx]@p;h=np.hypot(v,w)
                rows.extend(d[idx]*(v/h)[:,None]+o[idx]*(w/h)[:,None]-eta*tr[idx]);bounds.extend(np.zeros(len(idx)))
            if not rows:
                accepted=True;best=p;upper=max(value(p));break
            matrix=np.vstack((matrix,rows));rhs=np.r_[rhs,bounds]
        if infeasible:lower=eta
        history.append([float(eta),bool(accepted),bool(infeasible)])
        if not accepted and not infeasible:break
    return symmetric(best),dict(sampled_best=float(upper),floating_relaxation_lower=float(lower),history=history)


def evaluations(x):
    return np.column_stack((np.ones(len(x)),2*x,np.einsum('ij,ij->i',x,x)))


def coeff_rows(x,n,k):
    return np.column_stack((k,2*(k[:,None]*x+n),k*np.einsum('ij,ij->i',x,x)+2*np.einsum('ij,ij->i',x,n)))


def aperture(rows,tau,eta,gain,cut):
    X,n,g,k=rows
    i=np.arange(len(X))
    ev=evaluations(X);l=np.sqrt(g[:,1]/(1+eta))
    r=np.sqrt(g[:,0]/(1-eta)) if eta<1 else np.full(len(i),np.inf)
    maximum=k[:,1];minimum=k[:,0]
    use=np.isfinite(r)
    M=np.vstack((-ev,ev[use],coeff_rows(X,n,maximum),-coeff_rows(X,n,minimum)))
    rhs=np.r_[-l,r[use],np.full(2*len(i),gain/tau)]
    bmax=.965*.18/(np.sqrt(3)*cut)
    mask=np.zeros((6,5))
    for j in range(3):
        mask[2*j,1+j]=1;mask[2*j+1,1+j]=-1
    mask[:,0]=-bmax
    return np.vstack((M,mask)),np.r_[rhs,np.zeros(6)]


def window_realizations(matrix,rhs,cut,opt,old=None):
    # Coordinates are a,b_x,b_y,b_z,c. This proposal uses actual feasible points of both signs.
    amin,amax=opt['inverse_scale'];span=.965*.18/cut
    bounds=[(amin,amax)]+[(None,None)]*3+[(0,amax*span**2)]
    def feasible(c,A=matrix,h=rhs):
        r=linprog(c,A_ub=A,b_ub=h,bounds=bounds,method='highs')
        if not r.success:return None
        return r.x
    def hh(x):return x[4]-x[1:4]@x[1:4]/x[0]
    def plane(v):return np.r_[v@v,-2*v,1.]
    seed=feasible(np.zeros(5))
    if seed is None:return [],dict(status='no point located in the linear window')
    cand=[seed];vmax=span/np.sqrt(3);net=np.linspace(-vmax,vmax,opt['net'])
    extra=[np.zeros(3),seed[1:4]/seed[0]]
    if old is not None:extra.append(np.asarray(old))
    points=list(product(net,repeat=3))+extra
    planes=np.array([plane(np.asarray(v)) for v in points])
    # Hypograph cutting planes find an actual positive h witness.
    for _ in range(14):
        aa=np.block([[matrix,np.zeros((len(matrix),1))],[-planes,np.ones((len(planes),1))]])
        r=linprog([0,0,0,0,0,-1],A_ub=aa,b_ub=np.r_[rhs,np.zeros(len(planes))],
                  bounds=bounds+[(None,None)],method='highs')
        if not r.success:break
        pick=r.x[:5];cand.append(pick)
        if hh(pick)>1e-10 or r.x[5]-hh(pick)<1e-10:break
        planes=np.vstack((planes,plane(pick[1:4]/pick[0])))
    high=max(cand,key=hh);out=[]
    # Try all signs until a few distinct Euclidean images have been realized.
    bestlo=hh(seed);used=0
    for pv in planes:
        u=feasible(pv);used+=1
        if u is None:continue
        bestlo=min(bestlo,hh(u))
        if hh(u)>0 or hh(high)<0:continue
        x,y=u,high
        for _ in range(55):
            m=(x+y)/2
            if hh(m)>0:y=m
            else:x=m
        z=(x+y)/2
        # Set c from the *real Euclidean* pair and reread every original inequality.
        w=z[1:4]/z[0];z=z.copy();z[-1]=z[0]*(w@w)
        violation=max(0.,float(np.max(matrix@z-rhs)))
        if violation>3e-7 or any(np.linalg.norm(w-d['w'])<1e-6 and abs(-np.log(z[0])-d['log_scale'])<1e-6 for d in out):
            continue
        out.append(dict(w=w.tolist(),log_scale=float(-np.log(z[0])),realization_error=violation))
        if len(out)>=opt['solutions']:break
    return out,dict(status='finite Euclidean section search',tested=used,lowest_value=float(bestlo),
                    highest_value=float(hh(high)),obtained=len(out))

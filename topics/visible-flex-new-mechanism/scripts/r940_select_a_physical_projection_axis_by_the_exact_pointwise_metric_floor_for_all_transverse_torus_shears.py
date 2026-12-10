"""Arbitrary transverse vector shears and their per-site sharp directional metric bound."""
from itertools import product
from math import gcd
import numpy as np
from flint import arb
from genuine_quadratic_shear_wells import wells,support_bounds,interval_support
from finite_cylindrical_world_cones import spectrum
from coupled_affine_and_local_physical_cones import period_loads,period_ray_rows


def matrix(q):
    w,x,y,z=map(int,q)
    n=w*w+x*x+y*y+z*z
    return np.array([[n-2*(y*y+z*z),2*(x*y-w*z),2*(x*z+w*y)],
                     [2*(x*y+w*z),n-2*(x*x+z*z),2*(y*z-w*x)],
                     [2*(x*z-w*y),2*(y*z+w*x),n-2*(x*x+y*y)]],np.int64),n


def frames():
    seen=set();out=[]
    for q in sorted(product(range(-2,3),repeat=4),key=lambda h:(sum(i*i for i in h),h)):
        if q==(0,0,0,0) or next(x for x in q if x)<0:continue
        A,n=matrix(q);col=A[:,2].tolist();d=gcd(gcd(abs(col[0]),abs(col[1])),abs(col[2]))
        sign=1 if next(k for k in col if k)>0 else -1
        key=tuple(sign*k//d for k in col)
        if key not in seen:out.append((q,A,n));seen.add(key)
    return out


def sharp_floor(Y,G0,axes):
    T=Y[:,1:3]
    L=np.linalg.inv(np.linalg.cholesky(G0));T=L@T
    G=T@T.swapaxes(-1,-2);p=T@axes
    x=p[:,0];y=p[:,1];sq=x*x+y*y
    a=(G[:,0,0,None]*y*y-2*G[:,0,1,None]*x*y+G[:,1,1,None]*x*x)/np.maximum(sq,1e-300)
    base=np.max(abs(np.linalg.eigvalsh(G)-1),axis=1)
    return np.where(sq>0,np.maximum(abs(a-1),sq-1),base[:,None])


def check_floor(Y,G0,v):
    T=np.linalg.inv(np.linalg.cholesky(G0))@Y[:,1:3]
    p=T@v;ell=np.linalg.norm(p,axis=1)
    ok=ell>1e-8
    r=p[ok]/ell[ok,None];u=np.stack((-r[:,1],r[:,0]),axis=1)
    tu=np.einsum('pi,pia->pa',u,T[ok]);tw=np.einsum('pi,pia->pa',r,T[ok])
    transverse=np.cross(v,tu);transverse/=np.linalg.norm(transverse,axis=1)[:,None]
    target=ell[ok,None]*v+np.sqrt(np.maximum(0,1-ell[ok]**2))[:,None]*transverse
    dz=(target-tw)/ell[ok,None]
    Z=T[ok]+p[ok,:,None]*dz[:,None]
    cost=np.max(abs(np.linalg.eigvalsh(Z@Z.swapaxes(-1,-2))-1),axis=1)
    expected=sharp_floor(Y[ok],G0[ok],v[:,None])[:,0]
    err=float(max(np.max(abs(dz@v)),np.max(abs(cost-expected))))
    if err>2e-7:raise ArithmeticError(('pointwise sharp transverse shear',err))
    return err


def choose(B,q,times):
    frame=frames();V=np.stack([A[:,2]/n for _,A,n in frame],axis=1)
    F=B.jets(0.,q)[:,1:3];G=F@F.swapaxes(-1,-2);rows=[]
    for t in times:
        Y=B.jets(t,q);rows.append(sharp_floor(Y,G,V).max(axis=0))
    rows=np.asarray(rows);res=rows.max(axis=0);sel=int(np.argmin(res))
    # Individual phase candidates expose the cost of sharing a single world axis.
    per_time=rows.min(axis=1);best=frame[sel]
    check=check_floor(B.jets(1.,q),G,best[1][:,2]/best[2])
    record=dict(frames=len(frame),sharp_local_attainment_error=check,clock=np.asarray(times).tolist(),selected_quaternion=list(best[0]),
                finite_shared_axis_floor=float(res[sel]),phasewise_best=per_time.tolist(),
                selected_phase_floors=rows[:,sel].tolist(),worst_axis=float(res.max()))
    return best[1],best[2],record


def source(Y,v):
    T=Y[:,1:3];u=np.cross(T[:,0],T[:,1]);J=np.linalg.norm(u,axis=-1);n=u/J[:,None]
    E,F,G=np.einsum('pia,pa->pi',Y[:,3:],n).T
    p=T@v;x,y=p.T;Q=G*x*x-2*F*x*y+E*y*y
    B=np.stack((E,F,F,G),axis=1).reshape(-1,2,2)
    return T,n,J,B,p,(E*G-F*F)/(J*J),Q/(J*J)


def parts(b,coeff,frame):
    axes=frame[:,:2];c=coeff.reshape(2,-1).T
    return [M@c@axes.T for M in b]


def physical(Y,b,c,frame):
    value,slope,second=parts(b,c,frame);v=frame[:,2];p=Y[:,1:3]@v
    out=Y.copy();out[:,0]+=value;out[:,1:3]+=p[:,:,None]*slope[:,None]
    out[:,3:]+=(Y[:,3:]@v)[:,:,None]*slope[:,None]+(p[:,[0,0,1]]*p[:,[0,1,1]])[:,:,None]*second[:,None]
    return out


def profile(Y,edges,frame):
    return wells(Y[:,0]@frame[:,2],edges)


def metric_rows(Y,H,b,c,frame,count):
    T=physical(Y,b,c,frame)[:,1:3];E,L,_,V=spectrum(T,H)
    p,j=np.unravel_index(np.argsort(E.ravel())[-count:],E.shape)
    ray=np.einsum('pi,pij->pj',V[p,:,j],L[p]);u=np.einsum('pi,pia->pa',ray,T[p])@frame
    J=(2*(2*j-1)*u[:,2])[:,None,None]*u[:,:2,None]*b[1][p,None,:]
    return E[p,j],J.reshape(len(p),-1)


def focal_rows(Y,b,c,frame,r,count):
    v=frame[:,2];T,n,J,B,p,_,_=source(Y,v);_,d,h=parts(b,c,frame)
    m=n-v[None,:]*np.sum(n*d,axis=1)[:,None];eta=np.linalg.norm(m,axis=1);normal=m/eta[:,None]
    Z=T+p[:,:,None]*d[:,None];II=(B+np.sum(n*h,axis=1)[:,None,None]*p[:,:,None]*p[:,None,:])/eta[:,None,None]
    L=np.linalg.inv(np.linalg.cholesky(Z@Z.swapaxes(-1,-2)));k,Q=np.linalg.eigh(L@II@L.swapaxes(-1,-2))
    a,j=np.unravel_index(np.argsort(abs(k).ravel())[-count:],k.shape)
    ray=np.einsum('pi,pij->pj',Q[a,:,j],L[a])
    pu=np.einsum('pi,pi->p',ray,p[a]);zu=np.einsum('pi,pia->pa',ray,Z[a])@frame[:,:2]
    nr=n[a]@frame[:,:2];sg=np.sign(k[a,j]);ev=k[a,j]
    second=nr*(pu**2/eta[a])[:,None]
    slope=ev[:,None]*(nr*((normal[a]@v)/eta[a])[:,None]-2*pu[:,None]*zu)
    jac=(r*sg)[:,None,None]*(second[:,:,None]*b[2][a,None,:]+slope[:,:,None]*b[1][a,None,:])
    return r*abs(ev),jac.reshape(len(a),-1),a,ray,sg


def periods(Y,b,c,frame,grid,H0):
    n=len(Y);width=len(c)//2;Z=physical(Y,b,c,frame)
    cols=np.zeros((n,6,2*width));p=Y[:,1:3]@frame[:,2]
    cols[:,1:3]=np.tile(p[:,:,None]*b[1][:,None,:],(1,1,2))
    axes=np.repeat(frame[:,:2].T,width,axis=0)
    H,area,J=period_loads(Z,cols,axes,grid)
    return period_ray_rows(H,H0,J)


def curvature_rows(Y,b,frame,r):
    _,n,_,_,_,K,F=source(Y,frame[:,2])
    a=(n@frame[:,:2])*(r*r*F[:,None])
    return r*r*K,(a[:,:,None]*b[2][:,None,:]).reshape(len(Y),-1)


def terminal_loss(edge,row,den):
    return sum(interval_support(edge,c,den)**2 for c in row.reshape(2,-1)).sqrt().upper()


def slope_loss(edge,c):
    return np.linalg.norm([support_bounds(edge,x)[1] for x in c.reshape(2,-1)])


def slope_adjust(T,v,d):
    return T+(T@v)[:,:,None]*d[:,None]


def audit(Y,Q,edges,R,r):
    b=profile(Y,edges,R);b1=profile(Q,edges,R);j=np.arange(b[0].shape[1]*2)
    c=.035*np.cos(j*.531);w=.027*np.sin(.371*j+.41)
    Z=physical(Y,b,c,R);Z1=physical(Q,b1,c,R)
    _,n,_,_,_,K,_=source(Y,R[:,2]);_,nz,_,_,_,newK,_=source(Z,R[:,2])
    _,slope,_=parts(b,c,R);h,beta=curvature_rows(Y,b,R,r)
    m=n-R[:,2]*np.sum(n*slope,axis=1)[:,None];eta=np.linalg.norm(m,axis=1)
    errs=[float(abs((h+beta@c)/eta**4-r*r*newK).max()),float(abs(physical(Z,profile(Z,edges,R),-c,R)-Y).max())]
    d=Q[:,0]-Y[:,0];hg,_,_=parts(b,c,R);hq,_,_=parts(b1,c,R)
    num=(np.sum(n*d,axis=1)+np.sum(n*(hq-hg-(d@R[:,2])[:,None]*slope),axis=1))/eta
    errs.append(float(abs(num-np.sum(nz*(Z1[:,0]-Z[:,0]),axis=1)).max()))
    val,J,a,u,sg=focal_rows(Y,b,c,R,r,1);unit=u[0];fresh=[]
    step=2**-16
    for v in (c+step*w,c-step*w):
        X=physical(Y,b,v,R)[a]
        T,_,_,II,_,_,_=source(X,R[:,2]);t=unit@T[0]
        fresh.append(r*sg[0]*(unit@II[0]@unit)/(t@t))
    errs.append(float(abs((fresh[0]-fresh[1])/(2*step)-(J@w)[0])))
    if max(errs[:3])>2e-8 or errs[3]>2e-5:raise ArithmeticError(('physical planar shear identity',errs))
    return errs

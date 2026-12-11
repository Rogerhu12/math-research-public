"""Compact cylindrical world rotations on the physical three-space of the retained torus."""
import numpy as np
from flint import arb
import planar_shear_full_gram as op
import signed_planar_gain_windows as win

XY=np.array([[1.,0.,0.],[0.,1.,0.]])
VIRTUAL=np.array([[0.,0.,1.],[1.,0.,0.],[0.,1.,0.]])
SHIFT=1.

def cylindrical(x,axis):
    height=x@axis;v=x-height[...,None]*axis
    s=.5*np.sum(v*v,axis=-1)-SHIFT
    return np.stack((s,height,np.zeros_like(s)),axis=-1),v

def rotate(X,axis,angle):
    z=(X@axis)[...,None]*axis
    return z+(X-z)*np.cos(angle)[...,None]+np.cross(axis,X)*np.sin(angle)[...,None]

def coords_tangent(T,radial,axis):
    return np.stack(((T*radial[...,None,:]).sum(axis=-1),T@axis),axis=-1)

def tangent(X,T,axis,coeff):
    q,v=cylindrical(X,axis);w=win.local_values(q,VIRTUAL,coeff,1)
    ds=coords_tangent(T,v,axis);da=(ds@w[...,1:3,None])[...,0]
    K=np.cross(axis,X)
    P=T+da[...,None]*K[...,None,:]
    return rotate(X,axis,w[...,0]),rotate(P,axis,w[...,0,None]),da

def gain_data(X,T,axis,coeff):
    """All finite gains of one layer have exactly the rank-one Gram polynomial."""
    q,v=cylindrical(X,axis);w=win.local_values(q,VIRTUAL,coeff,1)
    d=(coords_tangent(T,v,axis)@w[...,1:3,None])*np.cross(axis,X)[...,None,:]
    return win.gram_polynomials(T.reshape(-1,2,3),d.reshape(-1,2,3))

def six(F,axis,coeff):
    x,t,h=F[:,0],F[:,1:3],F[:,3:]
    q,v=cylindrical(x,axis);w=win.local_values(q,VIRTUAL,coeff,2)
    ds=coords_tangent(t,v,axis);tc=t-(t@axis)[...,None]*axis
    ix=[0,0,1];jx=[0,1,1];s2=coords_tangent(h,v,axis)
    s2[:,:,0]+=(tc[:,ix]*tc[:,jx]).sum(-1)
    dt=(ds@w[:,1:3,None])[...,0]
    Hess=w[:,[3,4,4,5]].reshape(-1,2,2)
    d2=(s2@w[:,1:3,None])[...,0]+(ds@Hess@ds.swapaxes(1,2))[:,ix,jx]
    k=np.cross(axis,x);kt=np.cross(axis,t)
    first=t+dt[...,None]*k[:,None]
    second=(h+d2[...,None]*k[:,None]+dt[:,ix,None]*kt[:,jx]+dt[:,jx,None]*kt[:,ix]
            +(dt[:,ix]*dt[:,jx])[:,:,None]*np.cross(axis,k)[:,None])
    out=np.concatenate((x[:,None],first,second),axis=1)
    return rotate(out,axis,w[:,0,None])

def tangent_columns(x,t,axis):
    q,v=cylindrical(x,axis);B=op.basis(q,XY,1)
    ds=coords_tangent(t,v,axis)
    d=ds@B[...,1:3,:]
    k=np.cross(axis,x);kt=np.cross(axis,t)
    val=B[...,0,:,None]*k[...,None,:]
    diff=d[...,None]*k[...,None,None,:]+B[...,None,0,:,None]*kt[...,None,:]
    return val,diff

def acceleration(x,t,h,along,axis):
    q,v=cylindrical(x,axis);B=op.basis(q,XY,2)
    w=along@t;hh=np.array([along[0]**2,2*along[0]*along[1],along[1]**2])@h
    dz=np.array([v@w,w@axis])
    proj=w-(w@axis)*axis
    ddz=np.array([v@hh+proj@proj,hh@axis])
    b1=dz@B[1:3];b2=ddz@B[1:3]+np.array([dz[0]**2,2*dz[0]*dz[1],dz[1]**2])@B[3:]
    return b2[:,None]*np.cross(axis,x)+2*b1[:,None]*np.cross(axis,w)+B[0,:,None]*np.cross(axis,hh)

def directed_point(x,c,den,frame):
    nums,k=frame;axis=np.array([arb(int(a))/int(k) for a in nums[0]],object)
    x=np.asarray(x,object);z=x@axis;v=x-z*axis;s=(v@v)/2-1
    weight=[[win.endpoint_basis(a*8/3-i) for i in range(-(win.N//2),win.N//2+1)] for a in (s,z)]
    mat=c.reshape(win.N,win.N)
    a=sum((arb(int(mat[i,j]))*weight[0][i]*weight[1][j] for i,j in np.argwhere(mat!=0)),arb(0))/int(den)
    K=np.array([axis[(i+1)%3]*x[(i+2)%3]-axis[(i+2)%3]*x[(i+1)%3] for i in range(3)],object)
    return z*axis+a.cos()*v+a.sin()*K

def coefficient_bounds(c,den):
    """Bound displacement, |K| |grad(theta)|, and the complete map Hessian.
    The middle number controls the map and inverse singular values independently
    of the rotation angle. It bounds the co-rotated shear, not D(Phi-I).
    """
    from fractions import Fraction as Q
    a=np.pad(c.reshape(win.N,win.N),((2,2),(2,2)))
    H=Q(3,8);R=Q(3)
    mag=lambda v: Q(int(abs(v).max()),int(den))
    f=[np.diff(a,axis=i) for i in range(2)]
    f1,f2=[mag(v)/H for v in f]
    g=R*f1+f2
    h=sum((mag(np.diff(v,axis=j))*((R,1)[i])*((R,1)[j])/H**2 for i,v in enumerate(f) for j in range(2)),Q(0))+f1
    return R*mag(a),R*g,R*h+2*g+R*g*g

def unrestricted_angular_floor(X,T,axis):
    """Necessary fixed-target strain for any angle profile at each whitened site.
    It is sharp whenever (d radius_squared, d height) has rank two at that site.
    """
    k=np.cross(axis,X);r=np.linalg.norm(k,axis=-1)
    u=np.divide(k,r[...,None],out=np.zeros_like(k),where=r[...,None]>0)
    residual=T-(T@u[...,None])*u[...,None,:]
    values=np.linalg.eigvalsh(residual@residual.swapaxes(-1,-2))
    floor=np.abs(values[...,-1]-1)
    if np.any(r==0):
        original=np.linalg.eigvalsh((T@T.swapaxes(-1,-2))[r==0])
        floor=np.asarray(floor).copy()
        floor[r==0]=np.max(abs(original-1),axis=-1)
    return floor

def move(X,T,axes,coef):
    for axis,c in zip(axes,coef):X,T,_=tangent(X,T,axis[0],c)
    return X,T

def jets(F,axes,coef):
    for axis,c in zip(axes,coef):F=six(F,axis[0],c)
    return F

def directed_endpoint(d,cap,marks,chord,frs,c,den):
    from signed_directed_quaternion_support import quadratic
    cap=arb(cap)
    for coeff in c[0]:
        delta,ell,_=coefficient_bounds(coeff,den)
        ay=lambda q:arb(q.numerator)/q.denominator
        g=ay(ell)/2
        L=(1+g*g).sqrt()+g
        a=(cap+2*ay(delta)).upper();b=(cap*L).upper()
        cap=a if a<b else b
    def change(x,k):
        for fr,w in zip(frs,c[k]):x=directed_point(x,w,den,fr)
        return x
    xy=[[change(v,k) for v in marks[k]] for k in (0,-1)];sg=[]
    for row,s in zip(d.ep['signed'],(1,-1)):
        ix=[d.labels.index(j) for j in row['labels']]
        a,b,h=quadratic([xy[0][i].tolist() for i in ix],[xy[1][i].tolist() for i in ix],
                        dict(sign=s,labels=list(range(len(ix))),weights=row['weights']))
        if not b>0:return dict(valid=False)
        if h/b<d.sl:val=a+b*d.sl**2-2*h*d.sl
        elif h/b>d.su:val=a+b*d.su**2-2*h*d.su
        else:val=a-h*h/b
        sg.append((val.sqrt()/cap).lower() if val>0 else arb(0))
    delta=change(chord[1],-1)-change(chord[0],-1)
    length=(delta@delta).sqrt();margin=d.sl*length-cap
    return dict(valid=bool(min(sg)>arb(3)/10 and margin>0),D=str((d.s0*cap).upper()),
                signed=list(map(str,sg)),image=str((arb(d.ep['physical_s0'][0])*margin/2).lower()))

INCLUDE_PHYSICAL_AREA=True
def frame_columns(x,t,frame):
    return tangent_columns(x,t,frame[0])

def dual_rows(X,T,axes,top):
    from spatial_profile_response_rows import dual_rows as rows
    return rows(X,T,axes,top,frame_columns)

def actual_laws(X,T,axes,derivative,physical_scale=1.):
    from spatial_profile_response_rows import actual_laws as law
    return law(X,T,axes,derivative,physical_scale,frame_columns)

def geometry(F,scale,rad,axes):
    from spatial_profile_response_rows import geometry as geo
    return geo(F,scale,rad,axes,frame_columns,lambda x,t,h,v,a:acceleration(x,t,h,v,a[0]),jets)

def frames(frame):
    nums,den=frame
    return [(np.roll(nums,-i,axis=0),den) for i in range(3)]

def signed_contact_peak(X,n,r,tree,gap,sign):
    """Maximize the ordered finite chord quotient by moving its tangent-ball centers."""
    who=np.arange(len(X))
    def evaluate(alpha):
        idx=tree.query(X+(sign*r/alpha)*n,k=2)[1]
        other=np.where(idx[:,0]!=who,idx[:,0],idx[:,1])
        d=X[other]-X
        den=np.einsum('pi,pi->p',d,d);nom=sign*2*r*np.einsum('pi,pi->p',d,n)
        ratio=nom/den;j=int(np.argmax(ratio))
        roof=alpha+np.maximum(nom-alpha*den,0)/gap
        return float(ratio[j]),float(roof.max()),(j,int(other[j]))
    low,_,pair=evaluate(1.)
    if low>0:
        for _ in range(24):
            value,upper,exposed=evaluate(low)
            nex=max(value,low)
            if value>low:pair=exposed
            if upper-nex<=2e-11*max(1.,abs(nex)):
                return nex,max(nex,upper),pair
            if nex==low:break
            low=nex
    # This also covers a sign with no positive initial chord or a numerical tie.
    low=-np.inf
    for start in range(0,len(X),96):
        ids=who[start:start+96];d=X[None]-X[ids,None]
        den=np.einsum('pqj,pqj->pq',d,d);den[np.arange(len(ids)),ids]=1
        a=sign*2*r*np.einsum('pj,pqj->pq',n[ids],d)/den
        a[np.arange(len(ids)),ids]=-np.inf
        i,j=np.unravel_index(np.argmax(a),a.shape)
        if a[i,j]>low:low=float(a[i,j]);pair=int(ids[i]),int(j)
    return low,low,pair

def finite_contact_price(F,r):
    from scipy.spatial import cKDTree
    X=F[:,0];T=F[:,1:3];N=np.cross(T[:,0],T[:,1])
    N/=np.linalg.norm(N,axis=1)[:,None];tree=cKDTree(X)
    gap=tree.query(X,k=2)[0][:,1]**2
    if np.any(gap==0):return np.full(3,np.inf)
    W=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)))
    B=(F[:,[3,4,4,5]]@N[:,:,None])[...,0].reshape(-1,2,2)
    k=r*np.linalg.eigvalsh(W@B@W.swapaxes(1,2))
    signed=[signed_contact_peak(X,N,r,tree,gap,sg)[1] for sg in (-1,1)]
    return np.r_[np.max(abs(k)),signed]

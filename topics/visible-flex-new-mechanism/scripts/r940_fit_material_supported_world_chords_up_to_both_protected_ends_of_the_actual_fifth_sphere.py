"""Material-local real chord fields preserve the hard waist, polar jets and each section's convex hull."""
from fractions import Fraction

import numpy as np


def design(original,history,grid,hull):
    sites=[p for row in history for p in hull.old.labels(row)]
    for key in hull.keys:
        sites.extend(hull.old.labels(max(history,key=lambda row:row[key])))
    # Each measured worst site survives; the shifted centers give its true one-jet
    # and two-jet independent columns on both sides of the active contact.
    hot=hull.sec.canonical(np.asarray(sites))
    peak=hull.sec.canonical(np.asarray([p for key in hull.keys for p in hull.old.labels(max(history,key=lambda row:row[key]))]))
    if len(hot)>70:hot=hot[np.linspace(0,len(hot)-1,70,dtype=int)]
    hot=hull.sec.canonical(np.r_[peak,hot])
    centers=[]
    for y,u in hot:
        y=float(np.clip(y,.006,.996))
        for sign in (-1.,0.,1.):
            yy=float(np.clip(y+sign*min(.018,.27*y,.27*(1-y)),.003,.998))
            centers.append((yy,(u+.014*sign)%1.))
    # Material bumps stop short of the pole and of the entire hard seam.
    seed=hull.sec.canonical(np.array(centers))
    pool=hull.sec.canonical(np.r_[seed,hull.sec.canonical(grid(27,67,.409,sites))])
    xyz=original(0.,seed)[:,0];sample=original(0.,pool)[:,0]
    points=np.r_[sample,sample*np.array([1.,1.,-1.])]
    records=[]
    for i,((y,u),x) in enumerate(zip(seed,xyz)):
        radial=min(.125,.91*y,.91*(1-y));angular=.09 if i%2 else .15
        d=points-x;length=np.linalg.norm(d,axis=1)
        local=min(.30,max(.026,.4*radial+.08))
        ids=np.flatnonzero((length>.20*local)&(length<1.65*local))
        if not len(ids):continue
        for v in [np.eye(3)[i%3],-np.eye(3)[i%3],np.eye(3)[(i+1)%3],-np.eye(3)[(i+1)%3]]:
            j=ids[np.argmax((d[ids]@v)/(.4*local+length[ids]))]
            if d[j]@v<.09*local:continue
            records.append(([y,u,angular],radial,pool[j%len(sample)],1. if j<len(sample) else -1.))
    if not records:raise ArithmeticError('no live material chord foot')
    return (*[np.asarray(a) for a in zip(*records)],list(hot))


def weights(q,centers,widths):
    y,u=q.T;cy,cu,hu=centers.T
    s=(y[:,None]-cy)/widths;ang=np.pi*(u[:,None]-cu)
    denom=np.sin(np.pi*hu)**2
    d=1.-s*s-np.sin(ang)**2/denom
    p=np.maximum(0.,d);dy=-2*s/widths;du=-np.pi*np.sin(2*ang)/denom
    z=np.empty((*p.shape,6));z[:,:,0]=p**4
    z[:,:,1]=4*p**3*dy;z[:,:,2]=4*p**3*du
    z[:,:,3]=12*p*p*dy*dy-8*p**3/(widths*widths)
    z[:,:,4]=12*p*p*dy*du
    z[:,:,5]=12*p*p*du*du-8*np.pi**2*p**3*np.cos(2*ang)/denom
    return z


def cover(centers,widths,scale):
    raw,inv=np.unique(np.c_[centers,widths],axis=0,return_inverse=True)
    a=[[Fraction(float(v)) for v in row] for row in raw]
    rows=[]
    for y,u,hu,hy in a:
        if not (0<y-hy and y+hy<1 and 0<hu<Fraction(1,2)):
            raise ValueError('support meets a protected endpoint')
        row=[]
        for z,v,hv,hz in a:
            dist=abs(u-v)
            row.append(scale if abs(y-z)<=hy+hz and min(dist,1-dist)<=hu+hv else 0)
        rows.append(row)
    return np.unique(np.asarray(rows,dtype=np.int64),axis=0)[:,inv]


def audit(orig,probe,center,width,target,coeff,hull):
    t=.713;v=np.array([.62,-.43]);h=5.e-6
    q=probe[(probe[:,0]>.015)&(probe[:,0]<.988)]
    q=np.r_[q,center[::max(1,len(center)//23),:2]]
    def field(p):
        p=p.copy();p[:,1]%=1.
        z=orig(t,p)
        return hull.apply(z,weights(p,center,width),target(t),coeff)
    z=field(q);a=field(q+h*v)[:,0];b=field(q-h*v)[:,0]
    one=np.einsum('j,pjd->pd',v,z[:,1:3])
    two=np.einsum('j,pjd->pd',np.array([v[0]**2,2*v[0]*v[1],v[1]**2]),z[:,3:])
    # Subtract the attained parent from both sides; only the newly installed
    # material six-jet is tested, independently of any inherited waist expansion.
    def raw(p):
        p=p.copy();p[:,1]%=1.
        return orig(t,p)
    base=raw(q);a-=raw(q+h*v)[:,0];b-=raw(q-h*v)[:,0]
    one-=np.einsum('j,pjd->pd',v,base[:,1:3])
    two-=np.einsum('j,pjd->pd',np.array([v[0]**2,2*v[0]*v[1],v[1]**2]),base[:,3:])
    return [float(np.max(abs((a-b)/(2*h)-one)/(1+abs(one)))),
            float(np.max(abs((a+b-2*(z[:,0]-base[:,0]))/h**2-two)/(1+abs(two))))]

"""Compact material jets for separately changing the metric and focal loads on a physical torus."""
import numpy as np
from flint import arb
from fractions import Fraction

DEN=2**28
MOTION_DEN=2**30


def difference(q,p):
    return (np.asarray(q)-p+.5)%1.-.5


def contact(F,rad):
    T=F[:,1:3];n=np.cross(T[:,0],T[:,1]);n/=np.linalg.norm(n,axis=1)[:,None]
    W=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)))
    b=np.einsum('nkc,nc->nk',F[:,[3,4,4,5]],n).reshape(-1,2,2)
    v,Q=np.linalg.eigh(W@b@W.swapaxes(1,2))
    ii,j=np.unravel_index(abs(v).argmax(),v.shape)
    direction=Q[ii,:,j]@W[ii];direction/=np.linalg.norm(direction)
    return float(rad*abs(v[ii,j])),ii,np.rint(direction*DEN).astype(np.int64),np.rint(n[ii]*DEN).astype(np.int64)


def spectral_contact(F,W):
    T=F[:,1:3];U=W@T
    ev,V=np.linalg.eigh(U@U.swapaxes(1,2))
    s=np.column_stack((1.-ev[:,0],ev[:,1]-1.))
    i,k=np.unravel_index(s.argmax(),s.shape)
    direction=V[i,:,k]@W[i];direction/=np.linalg.norm(direction)
    actual=direction@T[i];actual/=np.linalg.norm(actual)
    return float(s[i,k]),i,np.rint(direction*DEN).astype(np.int64),np.rint(actual*DEN).astype(np.int64)


def select(records,limit=16,linear=False):
    seeds=[];top=max(z[0] for z in records)
    for score,t,q,v,n in sorted(records,key=lambda z:-z[0]):
        if score<(.93*top if linear else .9975) and len(seeds)>2:break
        if any(abs(t-t0)<.03 and np.linalg.norm(difference(q,x))<.018 for _,t0,x,_,_ in seeds):continue
        seeds.append((score,t,q.copy(),v,n))
        if len(seeds)==limit:break
    fields=[]
    for score,t,q,v,n in seeds:
        for width,period in [(1/32,3/64),(1/16,3/32),(1/8,3/16)]:
            fields.append([float(t),float(q[0]),float(q[1]),width,period,*v.tolist(),*n.tolist(),int(linear)])
    return np.array(fields,float)


def basis(q,cfg):
    """Bernstein shoulders vanish to third order before the nearest periodic cut."""
    q=np.asarray(q).reshape(-1,2);z=difference(q[:,None,:],cfg[None,:,1:3])
    h=cfg[:,3];v=cfg[:,5:7]/DEN
    u=np.maximum(1.-(z*z).sum(axis=2)/h**2,0.)
    w=u**4;dw=-8*u[:,:,None]**3*z/h[None,:,None]**2
    x=(z*v[None]).sum(axis=2);out=np.empty((len(q),6,len(cfg)))
    out[:,0]=.5*x*x*w
    for i in range(2):out[:,1+i]=x*v[None,:,i]*w+.5*x*x*dw[:,:,i]
    for j,(a,b) in enumerate([(0,0),(0,1),(1,1)]):
        d2=48*u*u*z[:,:,a]*z[:,:,b]/h**4
        if a==b:d2-=8*u**3/h**2
        out[:,3+j]=v[None,:,a]*v[None,:,b]*w+x*(v[None,:,a]*dw[:,:,b]+v[None,:,b]*dw[:,:,a])+.5*x*x*d2
    linear=cfg[:,10]>0
    if np.any(linear):
        sl=np.where(linear)[0];xx=x[:,sl];hh=h[sl];vv=v[sl];ww=w[:,sl];d=dw[:,sl]
        out[:,0,sl]=hh*xx*ww
        for a in range(2):out[:,1+a,sl]=hh*(vv[None,:,a]*ww+xx*d[:,:,a])
        for j,(a,b) in enumerate([(0,0),(0,1),(1,1)]):
            u0=u[:,sl];d2=48*u0*u0*z[:,sl,a]*z[:,sl,b]/hh**4
            if a==b:d2-=8*u0**3/hh**2
            out[:,3+j,sl]=hh*(vv[None,:,a]*d[:,:,b]+vv[None,:,b]*d[:,:,a]+xx*d2)
    return out


def factors(t,cfg):
    return np.maximum(1.-abs(t-cfg[:,0])/cfg[:,4],0.)[:,None]*cfg[:,7:10]/DEN


def collapse(A,Z):
    return np.einsum('nkd,kd->nk',A.reshape(len(A),len(Z),3),Z,optimize=True)


def endpoint(old,cfg,coef):
    def fq(v):
        a=Fraction(float(v));return arb(a.numerator)/a.denominator
    def amp(t):
        z=arb(0)
        for row,a in zip(cfg,coef):
            clock=Fraction(1)-abs(Fraction(t)-Fraction(row[0]))/Fraction(row[4])
            if clock<=0:continue
            v2=sum(int(x)**2 for x in row[5:7]);n2=sum(int(x)**2 for x in row[7:10])
            envelope=arb(v2).sqrt()/(4*DEN) if row[10] else arb(128)/3125*arb(v2)/DEN**2
            z+=envelope*fq(row[3])**2*arb(n2).sqrt()/DEN*abs(int(a))/MOTION_DEN*arb(clock.numerator)/clock.denominator
        return z.upper()
    a,b=amp(0),amp(1);oldD=arb(old['D']);D=(oldD+2*a).upper()
    # Each previously recorded number was obtained by dividing its certified
    # absolute Procrustes lower bound by this same stored diameter cap.
    signs=[((arb(x)*oldD-a-b)/D).lower() for x in old['signed']]
    img=(arb(old['image'])-a-b).lower()
    return dict(valid=bool(min(signs)>arb(3)/10 and img>0),D=str(D),signed=list(map(str,signs)),
                image=str(img),endpoint_displacements=[str(a),str(b)])

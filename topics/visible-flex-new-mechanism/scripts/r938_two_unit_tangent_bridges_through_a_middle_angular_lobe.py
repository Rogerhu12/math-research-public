"""Two actual spatial end moments on a middle lobe of the fixed half-disk material."""
from functools import lru_cache
import numpy as np
from r938_half_radius_disk_and_the_translated_wider_parallel_wall import (
    EDGE,END,FLAT,RB,T,ZTOP,SIX,radial_root,fields,material)
from r938_marked_half_disk_mesh_and_the_interior_ball_diameter import Grid as BaseGrid

L=END-FLAT-EDGE
SPLIT=.42
MID=EDGE+SPLIT*L
K=16
PANEL=36
ANGLES=53
COUNT=57
BASIS=np.array([[1.,0.,0.,-10.,15.,-6.],[0.,1.,0.,-6.,8.,-3.],
 [0.,0.,.5,-1.5,1.5,-.5],[0.,0.,0.,10.,-15.,6.],[0.,0.,0.,-4.,7.,-3.],
 [0.,0.,0.,.5,-1.,.5]])
UNIT_Z=np.array([0.,0.,1.])
ORIENT=np.array([0,1,2,0,1,2])

def norm(x):return np.linalg.norm(x,axis=-1)
def unit(x):
    n=norm(x)
    if not np.all(n>1e-9):raise ArithmeticError('a physical tangent numerator vanished')
    return x/n[...,None]
def dot(x,y):return np.einsum('...i,...i->...',x,y)
def sv(x):
    t=np.clip(x,0.,1.);return t**3*(10+t*(-15+6*t))
def mode(p,j):
    return np.stack((np.ones_like(p) if j==0 else np.zeros_like(p),
         np.cos(p+j*np.pi/2),np.sin(p+j*np.pi/2),
         2**j*np.cos(2*p+j*np.pi/2),2**j*np.sin(2*p+j*np.pi/2)),axis=-1)
def coords(p,j):
    return np.stack((np.cos(p+j*np.pi/2),np.sin(p+j*np.pi/2),np.zeros_like(p)),axis=-1)
def E(r,p,j):
    # Derivatives in the genuine arclength and original material angle.
    c,s=np.cos(p+j*np.pi/2),np.sin(p+j*np.pi/2)
    c3,s3=3**j*np.cos(3*p+j*np.pi/2),3**j*np.sin(3*p+j*np.pi/2)
    c2=2**j*np.cos(2*p+j*np.pi/2)
    stack=lambda x,y,z:np.stack(np.broadcast_arrays(x,y,z),axis=-1)
    xy=stack(r*c-r**3*c3/3,r*s+r**3*s3/3,r*r*c2)
    first=stack(c-r*r*c3,s+r*r*s3,2*r*c2)
    second=stack(-2*r*c3,2*r*s3,2*c2)
    v=1+r*r
    return np.stack((xy,first/v[...,None],second/v[...,None]**2-
                    first*(2*r/v**3)[...,None]),axis=-2)

def boundaries(p,q,j):
    r=np.asarray(radial_root(EDGE));a=E(r,p,j)
    e=coords(p,j);et=coords(p,j+1)
    if j==0:
        b0=(RB-FLAT)*e+ZTOP*UNIT_Z
    else:
        b0=(RB-FLAT)*e
    b=np.stack((b0,e,0*e),axis=-2)
    xi=(1+np.cos(p))/2
    hs=(xi**K,-.5*K*xi**(K-1)*np.sin(p),
        K*(K-1)/4*xi**(K-2)*np.sin(p)**2-.5*K*xi**(K-1)*np.cos(p))
    kr=[(.95 if i==0 else 0.)+.54*hs[i]+mode(p,i)@q[:5] for i in range(j+1)]
    kt=[mode(p,i)@q[5:10] for i in range(j+1)]
    kz=(-.90 if j==0 else 0.)+1.305*hs[j]+mode(p,j)@q[10:15]
    from math import comb
    m=sum(comb(j,i)*(kr[i][:,None]*coords(p,j-i)+kt[i][:,None]*coords(p,j-i+1))
          for i in range(j+1))+kz[:,None]*UNIT_Z
    tr=.6+q[15];ta=q[16]
    tangent=(tr*e+ta*et-(.8*UNIT_Z if j==0 else 0.))/np.sqrt(tr*tr+ta*ta+.64)
    return a,np.stack((m,tangent,0*m),axis=-2),b

def hermite(t,h,dr):
    coef=np.polynomial.polynomial.polyder(BASIS.T,m=dr,axis=0)
    return np.polynomial.polynomial.polyval(t,coef).T*h**(ORIENT-dr)

def moments(raw,w,mass,target):
    # H5 gradient and Hessian, batched on the original material angles.
    na=raw.shape[1];lam=np.zeros((na,3));identity=np.eye(3)
    def eval_state(ll):
        v=raw+w[:,None,None]*ll;n=norm(v)
        if not np.all(n>1e-8):raise ArithmeticError('singular normalized unit field')
        T0=v/n[...,None]
        g=np.einsum('s,sac->ac',mass,T0)-target
        H=np.einsum('sa,saij->aij',mass[:,None]*w[:,None]/n,
                    identity-T0[...,None]*T0[...,None,:])
        return T0,g,H,n
    for it in range(48):
        V,g,H,n=eval_state(lam);eps=norm(g)
        if not np.all(np.isfinite(H)):raise ArithmeticError('nonfinite moment Hessian')
        eig=np.linalg.eigvalsh(H)[:,0]
        if not np.all(eig>1e-9):raise ArithmeticError('degenerate three-dimensional endpoint moments')
        if np.max(eps)<2e-12:
            return V,dict(max_residual=float(eps.max()),minimum_hessian=float(eig.min()),
                 minimum_tangent=float(n.min()),iterations=it,lambdas=lam.tolist())
        d=np.linalg.solve(H,-g[...,None])[...,0]
        done=eps<2e-12
        for step in range(24):
            h=2.**-step
            test=lam+h*d
            v=raw+w[:,None,None]*test
            lengths=norm(v);valid=np.min(lengths,axis=0)>1e-8
            t=v/np.maximum(1e-30,lengths)[...,None]
            error=norm(np.einsum('s,sac->ac',mass,t)-target)
            take=(~done)&valid&(error<(1.-.05*h)*eps)
            lam[take]=test[take];done|=take
            if done.all():break
        else:raise ArithmeticError('three-moment angle failed the line search')
    raise ArithmeticError('three-moment Newton reached its iteration budget')

def make_segment(q,p,which,A,B):
    N=PANEL;t=np.linspace(0.,1.,N+1);x=t[:,None,None]
    length=(SPLIT if which==0 else 1-SPLIT)*L;h=length/N
    d=B[:,0]-A[:,0];n=unit(d);capacity=norm(d)/length
    if not np.all((capacity>0)&(capacity<.98)):raise ArithmeticError('invalid middle chord capacity')
    # sinc(alpha)=|d|/length, so the unclamped analytic circular tangent has the exact mean.
    lo=np.zeros_like(capacity);hi=np.full_like(capacity,np.pi)
    for _ in range(54):
        m=(lo+hi)/2;take=np.sinc(m/np.pi)>capacity
        lo=np.where(take,m,lo);hi=np.where(take,hi,m)
    ang=(2*x-1)*((lo+hi)/2)[None,:,None]
    et=coords(p,1)
    transverse=unit(np.cross(et,n)) if which==0 else unit(np.cross(n,et))
    interior=np.cos(ang)*n+np.sin(ang)*transverse
    # The two endpoint tangent germs are physical, including the inner Enneper acceleration.
    if which==0:
        rr=radial_root(EDGE+length*t[:,None]);start=E(rr,p[None,:],0)[...,1,:]
    else:start=np.broadcast_to(A[None,:,1],interior.shape)
    finish=np.broadcast_to(B[None,:,1],interior.shape)
    width=.20
    weights=sv((t-.008)/width)*sv((1-t-.008)/width)
    for end,wt in ((start,sv((t-.008)/width)),(finish,sv((1-t-.008)/width))):
        wt=wt[:,None,None]
        # Add transverse travel only to a near-antipodal blend, with a smooth cutoff.
        outward=sv((-dot(end,interior)-.4)/.45)[...,None]
        interior=unit((1-wt)*end+wt*interior+1.25*outward*wt*(1-wt)*et)
    qside=q[17+20*which:37+20*which].reshape(2,2,5)
    for j,c in enumerate((.32,.68)):
        a=np.maximum(0.,1.-((t-c)/.33)**2)**3*weights
        for k,e in enumerate((et,transverse)):
            interior=interior+(a[:,None]*(mode(p,0)@qside[j,k])[None,:])[...,None]*e
    interior=unit(interior)
    mass=np.full(N+1,h);mass[[0,-1]]*=.5
    target=d-h*h/12*(A[:,2]-B[:,2])
    velocity,stats=moments(interior,weights,mass,target)
    acc=np.zeros_like(velocity);acc[1:-1]=(velocity[2:]-velocity[:-2])/(2*h)
    acc[0]=A[:,2];acc[-1]=B[:,2]
    inc=h*(velocity[:-1]+velocity[1:])/2+h*h*(acc[:-1]-acc[1:])/12
    pos=np.concatenate((A[None,:,0],A[None,:,0]+np.cumsum(inc,axis=0)),axis=0)
    debt=pos[-1]-B[:,0]
    pos-=sv(t)[:,None,None]*debt;velocity-=(30*t**2*(1-t)**2/length)[:,None,None]*debt
    acc-=(60*t*(1-t)*(1-2*t)/length**2)[:,None,None]*debt
    sample=np.stack((pos,velocity,acc),axis=-2)
    end=np.concatenate((A,B),axis=1)
    for i in (0,1,2):sample[:,:,i]-=np.einsum('sj,ajc->sac',hermite(t,length,i),end)
    # The additive correction to the true analytic hard-end Hermite reference is clamped.
    sample[[0,-1]]=0.
    stats.update(capacity=[float(capacity.min()),float(capacity.max())],
                 position_correction=float(norm(debt).max()))
    return np.fft.rfft(sample,axis=1)/len(p),stats

@lru_cache(maxsize=4)
def table(key):
    q=np.frombuffer(key,dtype='<f8');p=np.arange(ANGLES)*2*np.pi/ANGLES
    a,m,b=boundaries(p,q,0)
    return (make_segment(q,p,0,a,m),make_segment(q,p,1,m,b))

class Grid(BaseGrid):
    def __init__(self,nr,na):
        super().__init__(nr,na)
        # Insert the common middle circle in the two actual closed triangulations.
        for snew in (MID,):
            i=int(np.searchsorted(self.s,snew))
            if self.s[i]==snew:continue
            cut=self.active_start+i*na
            old=self.tri
            crossing=(old.min(axis=1)<cut)&(old.max(axis=1)>=cut)
            if np.count_nonzero(crossing)!=2*na:raise ValueError('unexpected radial ring topology')
            retained=old[~crossing];retained=retained+(retained>=cut)*na
            j=np.arange(na);bands=[retained]
            for src in (cut-na,cut):
                a=src+j;b=a+na
                bands.extend((np.stack((a,b,np.roll(b,-1)),axis=1),np.stack((a,np.roll(b,-1),np.roll(a,-1)),axis=1)))
            self.tri=np.concatenate(bands)
            self.s=np.insert(self.s,i,snew);self.active_stop+=na;self.ringcount+=1
        self.six,self.basis=fields(self.s,self.phi);self.d=material(self.s)[0]
    def jets(self,q):
        key=np.ascontiguousarray(q,dtype='<f8').tobytes()
        return self._jets(key)
    @lru_cache(maxsize=2)
    def _jets(self,key):
        q=np.frombuffer(key,dtype='<f8');tabs=table(key);result=self.six.copy()
        pp=self.phi; all_ends=[boundaries(pp,q,j) for j in (0,1,2)]
        for side,(s0,s1) in enumerate(((EDGE,MID),(MID,END-FLAT))):
            mask=(self.s>EDGE)&(self.s<END-FLAT)&((self.s<=MID) if side==0 else (self.s>MID))
            s=self.s[mask];length=s1-s0;h=length/PANEL
            c=tabs[side][0];u=(s-s0)/length
            i=np.clip(np.floor(u*PANEL).astype(int),0,PANEL-1);v=u*PANEL-i
            e=np.arange(c.shape[1]);phase=np.exp(1j*pp[:,None]*e)
            phase[:,1:]*=2
            coeff=np.concatenate((c[i],c[i+1]),axis=2)
            for k,(dr,da) in enumerate(SIX):
                ref=np.concatenate(all_ends[da][side:side+2],axis=1)
                result[mask,:,k,:]=(np.einsum('sj,pjc->spc',hermite(u,length,dr),ref)
                  +np.einsum('ak,skjc,sj->sac',phase*(1j*e)**da,coeff,hermite(v,h,dr),optimize=True).real)
        return result

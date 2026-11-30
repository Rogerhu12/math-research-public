"""A length-normalized middle curve, genuine normal tangent data and two adjustable arc planes."""
from functools import lru_cache
from math import comb
import numpy as np
from r859_material_two_jets_with_variations import Jet,dot as jdot
from r938_half_radius_disk_and_the_translated_wider_parallel_wall import EDGE,END,FLAT,SIX,radial_root,material,primitive
from r938_two_unit_tangent_bridges_through_a_middle_angular_lobe import (
    MID,L,SPLIT,UNIT_Z,ORIENT,Grid as OriginalGrid,BASIS,
    unit,norm,dot,mode,coords,sv,E,moments,hermite,boundaries as original_boundaries)
ANGLES=81;PANELS=48;COUNT=69;CLOCK=256
D,U,_=map(float,material(MID))
SETTINGS=None
def harmonic(c,p,order):
    n=np.arange(len(c))
    if order:n=n[1:];c=c[1:]
    return np.cos(np.asarray(p)[:,None]*n+order*np.pi/2)@(c*n**order)
def cos_power(p,order,k):
    c=np.array([(1 if j==0 else 2)*comb(2*k,k+j)/2**(2*k) for j in range(k+1)])
    return harmonic(c,p,order)
def curve(p,q,order):
    p=np.atleast_1d(p);rr=[];tt=[];zz=[]
    for i in range(order+1):
        h=cos_power(p,i,16);h2=cos_power(p,i,32);cm=mode(p,i)
        rr.append((.95 if i==0 else 0.)+.54*(h+q[57]*(h-h2))+cm@q[:5])
        tt.append(cm@q[5:10])
        zz.append((-.90 if i==0 else 0.)+1.305*(h+q[58]*(h-h2))+cm@q[10:15])
    return sum(comb(order,i)*(rr[i][:,None]*coords(p,order-i)+tt[i][:,None]*coords(p,order-i+1)) for i in range(order+1))+zz[-1][:,None]*UNIT_Z
@lru_cache(maxsize=8)
def clock_data(key):
    q=np.frombuffer(key,dtype='<f8');h=2*np.pi/CLOCK
    a=np.arange(CLOCK)*h;v=norm(curve(a,q,1));limit=np.roll(v,-1)
    if np.min(v)<=.07:raise ArithmeticError('low speed on the original middle curve')
    pref=np.r_[0.,np.cumsum(h*(v+limit)/2)]
    m=pref[-1]/(2*np.pi)
    return v,pref,m,curve(np.zeros(1),q,0)[0]
def inverse(p,key):
    v,pref,m,_=clock_data(key);h=2*np.pi/CLOCK
    f=SETTINGS['clock_weight'];g=(1-f)*m+f*v
    pref=(1-f)*m*(np.arange(CLOCK+1)*h)+f*pref
    target=np.mod(p,2*np.pi)*m
    i=np.clip(np.searchsorted(pref,target,side='right')-1,0,CLOCK-1)
    lo=np.zeros_like(p);hi=np.ones_like(p);dv=g[(i+1)%CLOCK]-g[i]
    for _ in range(51):
        t=(lo+hi)/2
        value=pref[i]+h*(g[i]*t+dv*primitive(t))
        lo=np.where(value<target,t,lo);hi=np.where(value>=target,t,hi)
    t=(lo+hi)/2
    t=np.where(target==pref[i],0.,t)
    speed=g[i]+dv*sv(t)
    if not np.all(speed>0):raise ArithmeticError('nonpositive finite angular clock')
    dr=dv*30*t*t*(1-t)**2/h
    return (i+t)*h,m/speed,-dr*m*m/speed**3
def jv(x,dx,ddx):
    return [Jet(coefficients={(0,0,0):x[:,k],(0,1,0):dx[:,k],(0,2,0):.5*ddx[:,k]}) for k in range(3)]
def sub(a,b):return [x-y for x,y in zip(a,b)]
def mul(a,z):return [x*z for x in a]
def jc(a,b):return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]
def jun(a):return mul(a,jdot(a,a).sqrt().reciprocal())
def arr(a,j):return np.stack([x.at(0,j) for x in a],axis=-1)
def registered_middle(p,key):
    q=np.frombuffer(key,dtype='<f8')
    _,_,m,anchor=clock_data(key);alpha,t1,t2=inverse(p,key)
    scale=1+SETTINGS['scale_weight']*(D/m-1)
    if scale<=0:raise ArithmeticError('nonpositive middle radius rescaling')
    C=[scale*curve(alpha,q,j) for j in range(5)];C[0]+=(1-scale)*anchor
    M0=jv(*C[:3]);w=jv(*C[1:4]);w2=jv(*C[2:5]);T=jun(w)
    if SETTINGS['tangent']=='retained':
        tm=np.sqrt((.6+q[15])**2+.64+q[16]**2)
        V=jv(*[((.6+q[15])*coords(alpha,j)+q[16]*coords(alpha,j+1)-
                      (.8*UNIT_Z if j==0 else 0.))/tm for j in (0,1,2)])
    elif SETTINGS['tangent']=='projected':
        e=jv(coords(alpha,0),coords(alpha,1),coords(alpha,2))
        ey=jv(coords(alpha,1),coords(alpha,2),coords(alpha,3))
        v=[(.6+q[15])*x+q[16]*y-.8*z for x,y,z in zip(e,ey,UNIT_Z)]
        V=jun(sub(v,mul(T,jdot(v,T))))
    else:
        # Real geometric curvature and signed geodesic curvature of the target latitude.
        kv=mul(sub(w2,mul(T,jdot(w2,T))),jdot(w,w).reciprocal())
        kn=jdot(kv,kv).sqrt()
        if np.any(kn.value<=abs(U/D)+1e-5):
            raise ArithmeticError('circle curvature falls below the prescribed geodesic curvature')
        ne=mul(kv,kn.reciprocal());bi=jc(T,ne)
        cc=(-U/D)*kn.reciprocal()
        sn=SETTINGS['frenet_sign']*(1-cc*cc).sqrt()
        V=[cc*x+sn*y for x,y in zip(ne,bi)]
    def derive(x,order):
        out=arr(x,order)
        if order==1:return out*t1[:,None]
        if order==2:return out*t1[:,None]**2+arr(x,1)*t2[:,None]
        return out
    return [np.stack((derive(M0,j),derive(V,j),0*C[0]),axis=1) for j in (0,1,2)]
@lru_cache(maxsize=24)
def every_end(key,angles):
    p=np.frombuffer(angles,dtype='<f8');q=np.frombuffer(key,dtype='<f8')
    mid=registered_middle(p,key)
    out=[]
    for j in range(3):
        a,_,b=original_boundaries(p,q[:57],j)
        out.append((a,mid[j],b))
    return out
def ends(p,q):
    return every_end(np.ascontiguousarray(q,dtype='<f8').tobytes(),np.ascontiguousarray(p,dtype='<f8').tobytes())
def make_segment(q,p,which,A,B):
    N=PANELS;t=np.linspace(0.,1.,N+1);x=t[:,None,None]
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
    old=unit(np.cross(et,n)) if which==0 else unit(np.cross(n,et))
    phase=mode(p,0)@q[59+5*which:64+5*which]
    if SETTINGS['tangent']=='frenet':phase=phase+q[15+which]
    transverse=np.cos(phase)[:,None]*old+np.sin(phase)[:,None]*np.cross(n,old)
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
    a,m,b=ends(p,q)[0]
    return (make_segment(q,p,0,a,m),make_segment(q,p,1,m,b))
class Grid(OriginalGrid):
    @lru_cache(maxsize=2)
    def _jets(self,key):
        q=np.frombuffer(key,dtype='<f8');tabs=table(key);result=self.six.copy()
        pp=self.phi;all_ends=ends(pp,q)
        for side,(s0,s1) in enumerate(((EDGE,MID),(MID,END-FLAT))):
            mask=(self.s>EDGE)&(self.s<END-FLAT)&((self.s<=MID) if side==0 else (self.s>MID))
            s=self.s[mask];length=s1-s0;h=length/PANELS
            c=tabs[side][0];u=(s-s0)/length
            i=np.clip(np.floor(u*PANELS).astype(int),0,PANELS-1);v=u*PANELS-i
            e=np.arange(c.shape[1]);phase=np.exp(1j*pp[:,None]*e);phase[:,1:]*=2
            coeff=np.concatenate((c[i],c[i+1]),axis=2)
            for k,(dr,da) in enumerate(SIX):
                ref=np.concatenate(all_ends[da][side:side+2],axis=1)
                result[mask,:,k,:]=(np.einsum('sj,pjc->spc',hermite(u,length,dr),ref)
                  +np.einsum('ak,skjc,sj->sac',phase*(1j*e)**da,coeff,hermite(v,h,dr),optimize=True).real)
        return result
def configure(cfg):
    global SETTINGS
    SETTINGS=cfg
    for fn in (table,every_end,clock_data,Grid._jets):fn.cache_clear()

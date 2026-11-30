"""One fixed native frame; positive vector endpoint closure and C2 physical radial reconstruction."""
import hashlib
from functools import partial
import numpy as np
import jax
jax.config.update("jax_enable_x64",True)
import jax.numpy as j
from r1070_poisson_clock_and_bishop_frame import A,B,WIDTH,TAU
from r1070_positive_ray_moments import moment,stats,dot,weights,prefixes,evaluate,inverse_density

FAMILIES={"positive-density":(0.,0.,1.,.022),"azimuthal-correction":(.16,-.12,1.65,.030),
          "normal-reserve":(-.16,.15,1.25,.065)}

class Dictionary:
    def __init__(self,family,nrad,modes):
        self.family=family;self.nrad=int(nrad);self.modes=int(modes)
        self.shape=(nrad,2*modes+1,4,3)
        self.aw,self.rw,self.peak,self.curve=FAMILIES[family]
    def lift(self,old,z):
        ans=np.zeros(self.shape)
        nr=min(self.nrad,old.nrad);na=min(2*self.modes+1,2*old.modes+1)
        ans[:nr,:na]=z[:nr,:na]
        return ans
    def identity(self,z):
        zz=np.ascontiguousarray(z,dtype="<f8")
        return dict(family=self.family,shape=list(zz.shape),sha256=hashlib.sha256(
            (self.family+" "+str(tuple(zz.shape))).encode()+zz.tobytes()).hexdigest())

def unit(a):
    return a/j.linalg.norm(a,axis=-1,keepdims=True)

def smooth(x):
    x=j.clip(x,0.,1.)
    return x**3*(10-15*x+6*x*x)

def yaw(v,alpha):
    co=j.cos(alpha);si=j.sin(alpha)
    return j.stack((co*v[...,0]-si*v[...,1],si*v[...,0]+co*v[...,1],v[...,2]),-1)

def native(coeff,y,q):
    """Actual clamped polynomial quaternion, normalized before any physical differentiation."""
    n=coeff.shape[1]
    a=j.clip(y,0.,1.)*n;i=j.clip(j.floor(a).astype(j.int32),0,n-1);t=a-i
    b=j.stack(((1-t)**5,5*t*(1-t)**4,10*t*t*(1-t)**3,10*t**3*(1-t)**2,
               5*t**4*(1-t),t**5),axis=-1)
    val=unit(j.einsum("...d,d...i->...i",b,coeff[:,i,:]))
    e=j.stack((j.cos(q)+j.zeros_like(y),j.sin(q)+j.zeros_like(y),j.zeros_like(y)),-1)
    v=val[...,1:];rot=e+2*j.cross(v,val[...,:1]*e+j.cross(v,e))
    return (A+WIDTH*y)[...,None]*rot

def value_dr(coeff,y,q):
    f=lambda rr:native(coeff,rr,q)
    return jax.jvp(f,(y,),(j.ones_like(y),))

def native_jet(coeff,y,q):
    (p,v),(again,b)=jax.jvp(lambda rr:value_dr(coeff,rr,q),(y,),(j.ones_like(y),))
    return p,v,b

def spectral(a,order):
    """Uniform proper real trigonometric polynomial, with the even Nyquist cosine convention."""
    n=a.shape[0]
    k=j.arange(n//2+1,dtype=float)
    c=j.fft.rfft(a,axis=0)
    mult=(1j*k)**order
    if order%2 and n%2==0:
        mult=mult.at[-1].set(0)
    return j.fft.irfft(c*mult[:,None,None],n=n,axis=0)

def physical_features(d,n):
    y=np.linspace(0,1,n+1)
    z=2*y-1;z=z+d.rw*z*(1-z*z)
    return np.polynomial.chebyshev.chebvander(z,d.nrad-1)

def all_rays(coeff,z,rfeat,angular,alpha,yout,quadweight,full_length,anchors):
    # Angular lanes have shared physical nodes; the material radial input yout can be arbitrary.
    nq=angular.shape[0];n=rfeat.shape[0]-1
    y=j.broadcast_to(j.linspace(0,1,n+1),(nq,n+1))
    angle=TAU*j.arange(nq)/nq
    pp=angle[:,None]-alpha
    native0,der0=value_dr(coeff,y,pp)
    vel=yaw(der0,alpha)
    t0=unit(vel)
    tangent=yaw(jax.jvp(lambda qq:native(coeff,y,qq),(pp,),(j.ones_like(pp),))[1],alpha)
    e=unit(tangent-t0*j.sum(t0*tangent,axis=-1,keepdims=True))
    b=j.cross(t0,e)
    gate=smooth((y-.026)/.105)*smooth((.974-y)/.105)
    # Exactly supported within the full-density plateau; isolated zero anchors leave
    # the rest of the radial interval open to both actual three-dimensional directions.
    room=smooth((y-.134)/.046)*smooth((.866-y)/.046)
    anchor_gate=j.sin(j.pi*anchors*y)**2
    anchor_gate=j.where(j.abs(anchors*y-j.rint(anchors*y))<2e-12,0.,anchor_gate)
    def speed(phi):
        _,dv=value_dr(coeff,y,phi)
        raw=j.linalg.norm(dv,axis=-1)
        raw=j.where((y<=2/n)|(y>=1-2/n),WIDTH,raw)
        # Correct only the scalar quadrature clock. The phase-zero Cartesian position stays
        # precisely native; the common full length and the raw correction are recorded.
        gap=full_length-j.sum(raw*quadweight,axis=1,keepdims=True)
        eff=raw+gap*gate/j.sum(gate*quadweight,axis=1,keepdims=True)
        return eff,gap[:,0]
    base,gap=speed(pp)
    initial,gap0=speed(angle[:,None])
    wtime=j.stack((j.sin(alpha),1-j.cos(alpha),j.sin(2*alpha),1-j.cos(2*alpha)))
    field=j.einsum("kr,rac,qa->qkc",rfeat,j.einsum("ratc,t->rac",z,wtime),angular)
    mweight=base*gate*quadweight
    mass=j.sum(mweight,axis=1)
    nu=mweight/mass[:,None]
    goal=j.sum(nu[...,None]*t0,axis=1)
    # A continuous, reference-only finite hull certificate. Positive anchor margin
    # permits unrestricted raw words away from the anchors. Else a covariance ball
    # keeps the same true three-coordinate target interior without changing the target.
    def covariance(w,mean):
        centered=t0-mean[:,None,:]
        return j.einsum("qk,qki,qkj->qij",w,centered,centered)
    def least_bound(mat):
        return j.maximum(0.,j.linalg.det(mat))/(j.trace(mat,axis1=-2,axis2=-1)**2+1e-90)
    cf=covariance(nu,goal);safe=least_bound(cf)/8
    is_anchor=(anchor_gate<1e-20)&(gate>0)
    wa=j.where(is_anchor,nu,0.);wa=wa/j.sum(wa,axis=1,keepdims=True)
    am=j.sum(wa[...,None]*t0,axis=1);ac=covariance(wa,am)
    delta=j.linalg.solve(ac+1e-14*j.eye(3),(goal-am)[...,None])[...,0]
    affine=1+j.einsum("qki,qi->qk",t0-am[:,None,:],delta)
    wa=wa*jax.nn.softplus(80*affine)/80;wa=wa/j.sum(wa,axis=1,keepdims=True)
    am=j.sum(wa[...,None]*t0,axis=1);ac=covariance(wa,am)
    margin=.5*least_bound(ac)-j.sqrt(j.sum((am-goal)**2,axis=1)+1e-30)
    freedom=smooth(margin/(safe+1e-24))
    z1=room*anchor_gate*field[...,0];z2=room*anchor_gate*field[...,1]
    limited=safe[:,None]/j.sqrt(safe[:,None]**2+z1*z1+z2*z2+1e-80)
    scale=freedom[:,None]+(1-freedom[:,None])*limited
    t=unit(t0+(z1*scale)[...,None]*e+(z2*scale)[...,None]*b)
    lw=j.where(gate>0,j.log(j.maximum(nu,1e-300))+field[...,2],-1e4)
    c=moment(lw,t,goal)
    p,mean,cov=stats(lw,t,c)
    dens=base*(1-gate)+p*mass[:,None]/quadweight
    deltavel=dens[...,None]*t-base[...,None]*t0
    target_y=j.broadcast_to(yout[None,:],(nq,yout.shape[0]))
    labels=evaluate(initial[...,None],target_y,-1,prefixes(initial[...,None]))[...,0]
    rr=inverse_density(dens,labels)
    rv=evaluate(dens[...,None],rr,0)[...,0]
    rvy=evaluate(dens[...,None],rr,1)[...,0]
    init_v=evaluate(initial[...,None],target_y,0)[...,0]
    init_vy=evaluate(initial[...,None],target_y,1)[...,0]
    ry=init_v/rv
    ryy=(init_vy-rvy*ry**2)/rv
    npos,nv,nb=native_jet(coeff,rr,pp)
    value=yaw(npos,alpha)+evaluate(deltavel,rr,-1,prefixes(deltavel))
    dy=yaw(nv,alpha)+evaluate(deltavel,rr,0)
    dyy=yaw(nb,alpha)+evaluate(deltavel,rr,1)
    first=dy*ry[...,None]
    second=dyy*(ry*ry)[...,None]+dy*ryy[...,None]
    # Remove the actual finite solver's endpoint jet discrepancy by its unique quintic
    # Hermite lift. This is a measured Cartesian position change, not a corrected metric tag.
    base_pos,base_first,base_second=native_jet(coeff,target_y,pp)
    base_pos=yaw(base_pos,alpha);base_first=yaw(base_first,alpha);base_second=yaw(base_second,alpha)
    diff=value-base_pos;d1=first-base_first;d2=second-base_second
    v0=diff[:,0];v1=d1[:,0];v2=d2[:,0]/2
    e0=diff[:,-1]-v0-v1-v2;e1=d1[:,-1]-v1-2*v2;e2=d2[:,-1]-2*v2
    hc=j.stack((v0,v1,v2,10*e0-4*e1+.5*e2,-15*e0+7*e1-e2,6*e0-3*e1+.5*e2),axis=1)
    def lift(order):
        powers=j.stack([j.zeros_like(yout) if i<order else
            (1 if order==0 else i if order==1 else i*(i-1))*yout**(i-order)
            for i in range(6)],axis=1)
        return j.einsum("ri,qij->qrj",powers,hc)
    corr=diff-lift(0);corr1=d1-lift(1);corr2=d2-lift(2)
    def exact_ends(a):
        a=a.at[:,0].set(0.);a=a.at[:,-1].set(0.)
        return j.where(alpha==0,j.zeros_like(a),a)
    corr=exact_ends(corr);corr1=exact_ends(corr1);corr2=exact_ends(corr2)
    value=base_pos+corr;first=base_first+corr1;second=base_second+corr2
    jet=j.stack((value,first,spectral(value,1),second,spectral(first,1),spectral(value,2)),axis=-2)
    # Distinguish actual fixed geometry and purely numerical quadrature effects.
    phys_goal=j.sum((base*quadweight)[...,None]*t0,axis=1)
    endpoint=j.sum((dens*quadweight)[...,None]*t,axis=1)-phys_goal
    err=j.linalg.norm(endpoint,axis=-1)
    eig=j.linalg.eigvalsh(cov)[:,0]
    own_scalar=j.max(j.abs(j.linalg.norm(first,axis=-1)/j.maximum(1e-15,
        j.linalg.norm(value_dr(coeff,target_y,angle[:,None])[1],axis=-1))-1))
    facts=j.stack((j.max(err),j.min(eig),j.min(dens),j.max(j.linalg.norm(c,axis=-1)),
        j.max(j.abs(gap)),j.max(j.abs(gap0)),j.min(base),j.max(j.abs(mean-goal)),
        own_scalar,j.max(j.abs(evaluate(dens[...,None],rr,-1,prefixes(dens[...,None]))[...,0]-labels)),
        j.max(j.abs(hc)),j.min(margin),j.min(freedom),j.min(safe)))
    return jet,facts

class RayEngine:
    def __init__(self,donor,d,n,nq,yout,anchor_count):
        self.coeff=j.asarray(donor.coeff);self.d=d;self.n=int(n);self.nq=int(nq)
        q=TAU*np.arange(nq)/nq;q=q+d.aw*np.sin(q)
        a=np.ones((nq,2*d.modes+1))
        for k in range(1,d.modes+1):
            a[:,2*k-1]=np.cos(k*q);a[:,2*k]=np.sin(k*q)
        # The common theoretical length uses the real semicircle source and real killed mass.
        t,w=np.polynomial.legendre.leggauss(100)
        dv=2*.45*.24/(1-(.45*.24)**2)
        full=WIDTH*np.dot(.5*w,np.sqrt(1+(dv*np.sin(np.pi*t/2))**2))/donor.mass
        self.inputs=(self.coeff,j.asarray(physical_features(d,n)),j.asarray(a),j.asarray(yout),
                     j.asarray(weights(n)),float(full),int(anchor_count))
    def raw(self,z,alpha):
        c,r,a,y,w,l,h=self.inputs
        return all_rays(c,z,r,a,alpha,y,w,l,h)

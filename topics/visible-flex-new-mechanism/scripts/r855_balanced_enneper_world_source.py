"""R855. Explicit Enneper disk, a C² world annulus and two radial material functions."""
from math import comb
import numpy as np
from numpy.polynomial import Polynomial, Chebyshev

from r855_outer_positive_meridian_material import T0,RB,ZTOP,RATE_END,CUT,smooth,radial_grid
from r855_balanced_real_azimuthal_rays import T,INITIAL_RATE,correction
RATE=INITIAL_RATE
RADIAL_SCALE=.10
DESIGN_SCALE=.30
# Jets store value, t, sigma, tt, t-sigma, sigma-sigma, tt-sigma (for the true marking).
ORD=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2),(2,1))
G=Polynomial([0,0,0,10,-15,6])
CUTOFF=Polynomial([0,0,0,64,-192,192,-64])

def signed_jet(a):
    z=np.zeros_like(a)
    return (a,z,z,z,z,z,z)

def radial_jet(a,at,att):
    z=np.zeros_like(a)
    return (a,at,z,att,z,z,z)

def angular_jet(a,az,azz):
    z=np.zeros_like(a)
    return (a,z,az,z,z,azz,z)

def plus(a,b):
    return tuple(x+y for x,y in zip(a,b,strict=True))

def times(a,b):
    x,t,s,tt,ts,ss,tts=a
    y,u,v,uu,uv,vv,uuv=b
    return (x*y,t*y+x*u,s*y+x*v,tt*y+2*t*u+x*uu,
            ts*y+t*v+s*u+x*uv,ss*y+2*s*v+x*vv,
            tts*y+tt*v+2*ts*u+2*t*uv+s*uu+x*uuv)

def scale(a,c):
    return tuple(c*x for x in a)

def inverse_root(a):
    x,t,s,tt,ts,ss,tts=a
    v=x**-.5
    d=-.5*v/x
    dd=.75*v/x**2
    return (v,d*t,d*s,d*tt+dd*t*t,d*ts+dd*t*s,d*ss+dd*s*s,
            d*tts+dd*(tt*s+2*t*ts)-1.875*v*t*t*s/x**3)

def sine(s,m):
    return angular_jet(np.sin(m*s),m*np.cos(m*s),-m*m*np.sin(m*s))

def cosine(s,m):
    return angular_jet(np.cos(m*s),-m*np.sin(m*s),-m*m*np.cos(m*s))

def enneper_jets(r,s,rp=1.,rpp=0.):
    v=radial_jet(r,np.broadcast_to(rp,r.shape),np.broadcast_to(rpp,r.shape))
    v2=times(v,v);v3=times(v2,v)
    x=plus(times(v,cosine(s,1)),scale(times(v3,cosine(s,3)),-1/3))
    y=plus(times(v,sine(s,1)),scale(times(v3,sine(s,3)),1/3))
    return x,y,times(v2,cosine(s,2))


def one(t):
    return np.stack((np.ones_like(t),np.zeros_like(t),np.zeros_like(t)))
def product(a,b):
    return np.array((a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+2*a[1]*b[1]+a[0]*b[2]))
def univariate(f,t):
    return np.stack([f.deriv(j)(t) for j in range(3)])
def switch(t,start,end):
    w=end-start;v=(t-start)/w
    return np.stack([smooth(v,j)/w**j for j in range(3)])
def ghost(t):
    a=one(t)-switch(t,0.,.025)
    w=product(a,np.stack((t,np.ones_like(t),np.zeros_like(t))))*RATE
    w[0]+=T
    return w

def radial_keys(degree):
    k,j,n=degree
    return [('center',a,0) for a in range(k+1)]+[('wave',a,0) for a in (1,2)]+[
        ('cell',a,l) for a in range(n+1) for l in range(1+k//3)]
def indices(degree):
    return [(f,*key,j) for f in ('radius','height') for key in radial_keys(degree)
            for j in range(degree[1]+1)]
def design_labels(k):
    return [(f,i) for f in ('meridian','circumference') for i in range(k+1)]
def id_coordinates(degree,k):return indices(degree)+design_labels(k)

def radial_tables(t,degree):
    x=np.asarray(t);cut=univariate(CUTOFF,x)
    y=Polynomial([1/(1-T0),-1/(1-T0)])
    taper=switch(x,.74,T0)
    fac=one(x)+product(taper,univariate(y**7,x)-one(x))
    cut=product(cut,fac)
    # After the blend, keep all true powers of the short boundary distance.
    # Expanded powers in t and 1+(u**7-1) lose these small factors in binary.
    tail=x>=T0
    xt=x[tail];d=1.-xt;factor=64./(1.-T0)**7
    cut[:,tail]=factor*np.array([xt**3*d**10, xt**2*d**9*(3*d-10*xt),
                                xt*d**8*(6*d**2-60*xt*d+90*xt**2)])
    # The two logarithmic modes retain their literal derivatives at every
    # interior material radius. The coefficient and its first two derivatives
    # vanish at the last point, where only a finite placeholder is needed.
    u=np.where(x==1.,1.,1.-x);L=np.log(2.);angle=-np.log(u/(1-T0))/L
    ar=1/(u*L);arr=1/(u**2*L)
    grown=[]
    for name,k,j in radial_keys(degree):
        if name=='center':
            p=Chebyshev.basis(k,domain=[0.,1.])
            rad=univariate(p,x)
        else:
            if name=='wave':
                exp=np.exp(2j*np.pi*angle);f,fp,fpp=(np.array((exp,2j*np.pi*exp,-(2*np.pi)**2*exp)).real
                    if k==1 else np.array((exp,2j*np.pi*exp,-(2*np.pi)**2*exp)).imag)
            else:
                d=(angle-k)/1.3;p=(Polynomial([1.,0.,-1.])**3)*Polynomial([0.,1.])**j
                a=np.clip(d,-1.,1.);keep=abs(d)<1.
                f,fp,fpp=(keep*p(a),keep*p.deriv()(a)/1.3,keep*p.deriv(2)(a)/1.3**2)
            rad=product(switch(x,.63,.78),np.array([f,fp*ar,fpp*ar**2+fp*arr]))
        out=product(cut,rad);out[:,x==1.]=0.
        grown.append(out)
    return np.array(grown)
def seam_plane(s):
    c=cosine(s,4);v=signed_jet(np.ones_like(s))
    f=plus(scale(v,T*T+T**6/9),scale(c,-2*T**4/3))
    ir=inverse_root(f);rho=times(f,ir)
    dr=times(plus(scale(v,T+T**5/3),scale(c,-4*T**3/3)),ir)
    ddr=times(plus(plus(scale(v,1+5*T**4/3),scale(c,-4*T**2)),scale(times(dr,dr),-1)),ir)
    c2=cosine(s,2)
    return [(rho,scale(dr,RATE),scale(ddr,RATE**2)),(scale(c2,T*T),scale(c2,2*T*RATE),scale(c2,2*RATE**2))]
def base_meridian(t,s,tail,net):
    x=t[:,0];r=np.clip(x/T0,0.,1.)
    polys=[Polynomial([1,0,0,-10,15,-6]),Polynomial([0,1,0,-6,8,-3]),Polynomial([0,0,.5,-1.5,1.5,-.5]),
           G,Polynomial([0,0,0,-4,7,-3]),Polynomial([0,0,0,.5,-1,.5])]
    weight=[radial_jet(*[(T0**([0,1,2,0,1,2][k]-j)*p.deriv(j)(r))[:,None] for j in range(3)])
            for k,p in enumerate(polys)]
    deltas=correction(net,x,s);result=[]
    for i,(first,delta) in enumerate(zip(seam_plane(s),deltas,strict=True)):
        end=net['outer_material'][0]
        vals=(end[0],RATE_END,0.) if i==0 else (end[1],end[2],end[3])
        tail3=(tail[:,0],np.full(len(tail),RATE_END),np.zeros(len(tail))) if i==0 else tail[:,1:4].T
        far=radial_jet(*(q[:,None] for q in tail3))
        elem=delta
        for w,d in zip(weight[:3],first):elem=plus(elem,times(w,d))
        for w,c in zip(weight[3:],vals):elem=plus(elem,scale(w,c))
        result.append(tuple(np.where(t>=T0,ex,old) for ex,old in zip(far,elem)))
    return result
class Patch:
    def __init__(self,t,s,degree,design_degree,net,tail):
        self.t=np.asarray(t,float);self.s=np.asarray(s,float)
        self.degree=tuple(degree);self.design_degree=int(design_degree)
        self.labels=id_coordinates(degree,design_degree)
        self.n=len(self.labels);self.nfield=len(indices(degree))
        self.shape=(len(t),self.s.shape[-1]);self.net=net;self.tail=tail
        if self.s.ndim not in (1,2) or (self.s.ndim==2 and self.s.shape!=self.shape):raise ValueError('bad angular evaluation labels')
        t=self.t[:,None];s=self.s[None,:] if self.s.ndim==1 else self.s
        u,up,upp=ghost(t)
        x,y,_=enneper_jets(u,s,up,upp)
        denom=inverse_root(plus(times(x,x),times(y,y)))
        self.nx=times(x,denom);self.ny=times(y,denom)
        a,at,att=switch(t,0.,T0)
        self.switch=(a,at,att)
        S=radial_jet(a,at,att)
        uj=radial_jet(u,up,upp)
        rel=plus(signed_jet(np.ones_like(t)),scale(times(times(uj,uj),plus(cosine(s,4),scale(sine(s,4),-1j))),-1/3))
        xw,tw,sw,ttw,tsw,ssw,ttsw=rel
        lj=(np.log(xw),tw/xw,sw/xw,ttw/xw-tw**2/xw**2,tsw/xw-tw*sw/xw**2,
            ssw/xw-sw**2/xw**2,ttsw/xw-(ttw*sw+2*tw*tsw)/xw**2+2*tw**2*sw/xw**3)
        self.gauge=plus(angular_jet(s,np.ones_like(s),np.zeros_like(s)),times(S,tuple(np.imag(q) for q in lj)))
        rho,h=base_meridian(t,s,tail,net)
        self.reference=[times(rho,self.nx),times(rho,self.ny),h]
        from r855_intrinsic_length_design import reference,design_tables
        self.material_reference,self.reference_intrinsic_curvature_bound=reference(self.t,self.tail,net["reference_length"])
        self.material_design=design_tables(self.t,self.design_degree)
        self.m0,self.R0=self.material_reference[[0,2]]
        self.rad=radial_tables(self.t,self.degree)
        self.radindex={key:i for i,key in enumerate(radial_keys(self.degree))}
        self.ang=np.asarray([cosine(self.s,2*j) for j in range(degree[1]+1)])[:,[0,2,5],:]
        self.basis0=self.material_design[0]

    def scalar(self,C):
        eq='it,ij,js->ts' if self.s.ndim==1 else 'it,ij,jts->ts'
        return tuple(RADIAL_SCALE*np.einsum(eq,self.rad[:len(C),a],C,self.ang[:,b],
                                          optimize=True) for a,b in ORD)

    def field(self,q):
        assert np.shape(q)==(self.n,)
        _,m,_=self.degree
        n=len(self.rad)-1
        cr,ch=q[:self.nfield].reshape(2,n+1,m+1)
        rad=self.scalar(cr);z=self.scalar(ch)
        x,y,h=self.reference
        out=[plus(x,times(rad,self.nx)),plus(y,times(rad,self.ny)),plus(h,z)]
        Y=np.stack([np.stack([np.broadcast_to(a[k],self.shape) for a in out],axis=-1)
                    for k in range(7)])
        a,b=q[self.nfield:].reshape(2,-1)
        meridian=self.m0*np.exp(self.basis0@a)
        circumference=self.R0*np.exp(self.basis0@b)
        return Y,meridian,circumference


    def direction(self,start,end,orders=(1,2,4)):
        """All actual Cartesian jet directions, collapsed only to the caller's requested derivative orders."""
        L=end-start;shape=(len(orders),*self.shape,3,L)
        Y=np.zeros(shape);dm=np.zeros((len(self.t),L));dR=np.zeros_like(dm)
        for k,label in enumerate(self.labels[start:end]):
            name=label[0]
            if name in ('meridian','circumference'):
                (dm if name=='meridian' else dR)[:,k]=self.basis0[:,label[1]]
                continue
            i=self.radindex[label[1:4]];j=label[4]
            jet=tuple(RADIAL_SCALE*self.rad[i,a,:,None]*self.ang[j,b] for a,b in ORD)
            if name=='height':Y[:,...,2,k]=np.stack([jet[v] for v in orders])
            else:
                for a,unit in enumerate((self.nx,self.ny)):
                    z=times(jet,unit)
                    Y[:,...,a,k]=np.stack([z[v] for v in orders])
        return Y,dm,dR

def prolong(q,degree,design_degree,new_degree):
    old=id_coordinates(degree,design_degree)
    coeff=dict(zip(old,q,strict=True))
    return np.array([coeff.get(key,0.) for key in id_coordinates(new_degree,design_degree)])


def package(patch):
    d=dict(vars(patch));d.pop('radindex')
    return d
def unpack(tables):
    p=Patch.__new__(Patch);p.__dict__.update(tables);p.degree=tuple(p.degree)
    p.radindex={key:i for i,key in enumerate(radial_keys(p.degree))}
    return p

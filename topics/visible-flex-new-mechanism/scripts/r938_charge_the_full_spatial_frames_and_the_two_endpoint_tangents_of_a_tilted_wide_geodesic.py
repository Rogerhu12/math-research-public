"""Compare the two actual registered endpoints with one curvature-limited spatial geodesic."""
from functools import lru_cache
from fractions import Fraction as Q
import numpy as np
from flint import arb
from r938_enclose_the_clairaut_speed_and_complete_length_of_a_diagonal_on_the_frozen_wide_material_radius import ar,bounds,dot,hull,norm,positive_angle,rational,unit


def cross(a,b):
    return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]


def sub(a,b):return [x-y for x,y in zip(a,b,strict=True)]
def add(a,b):return [x+y for x,y in zip(a,b,strict=True)]
def mul(c,a):return [c*x for x in a]
def linear(columns,v):return [dot(r,v) for r in zip(*columns,strict=True)]


class Endpoints:
    def __init__(self,spectrum,count):
        self.spec=np.asarray(spectrum);self.n=count
        if self.spec.ndim!=3 or self.spec.shape[0]!=3 or self.spec.shape[2]!=3:raise ValueError('Expected the three registered hard primary fields')
        theta=2*np.pi*np.arange(count)/count;mode=np.arange(self.spec.shape[1])
        e=np.exp(1j*np.outer(mode,theta))
        self.X=(e.T@self.spec[0]).real
        V=(e.T@self.spec[1]).real;U=(e.T@((1j*mode[:,None])*self.spec[0])).real
        self.e=U/np.linalg.norm(U,axis=1)[:,None]
        t=V-np.sum(V*self.e,axis=1)[:,None]*self.e
        self.t=t/np.linalg.norm(t,axis=1)[:,None];self.nor=np.cross(self.e,self.t)
        self.seams=[self.X,V,U]

    @lru_cache(maxsize=None)
    def frame(self,j):
        j%=self.n;ang=2*arb.pi()*j/self.n
        c=ang.cos();s=ang.sin();ck=arb(1);sk=arb(0);X=[arb(0) for _ in range(3)]
        U=X.copy();V=X.copy()
        # Evaluate each angle independently. Recurrence on interval roots would
        # amplify their radii over hundreds of Fourier modes.
        for m in range(self.spec.shape[1]):
            if m:ck=(ang*m).cos();sk=(ang*m).sin()
            for axis in range(3):
                z=self.spec[0,m,axis];w=self.spec[1,m,axis]
                re,im=ar(rational(z.real)),ar(rational(z.imag))
                X[axis]+=re*ck-im*sk
                U[axis]-=m*(re*sk+im*ck)
                V[axis]+=ar(rational(w.real))*ck-ar(rational(w.imag))*sk
        e=unit(U);t=unit(sub(V,mul(dot(V,e),e)));return X,e,t,cross(e,t)

    def tilted(self,j,c,p):
        X,e,t,n=self.frame(j%self.n);v=c/p;u=(1-v**2).sqrt()
        return X,[sub(mul(u,e),mul(v,t)),add(mul(v,e),mul(u,t)),n]

    def approximate(self,c,p):
        v=c/p;u=np.sqrt(1-v*v)
        return np.stack((u*self.e-v*self.t,v*self.e+u*self.t,self.nor),axis=2)


def positive_run(profile):
    spans=[];start=None
    for i,k in enumerate(profile.k):
        if k>0:
            if start is None:start=i
        elif start is not None:
            spans.append((start,i));start=None
    if start is not None:spans.append((start,len(profile.k)))
    if not spans:return (0,0)
    # A single physical interval is used at every tilt and for every angle.
    return max(spans,key=lambda pair:sum(profile.dm[slice(*pair)]))


def reference(profile,c,B,piece,sign,subdivisions):
    ca,cb=c.lower(),c.upper()
    times=[w*hull(1/(1-(ca/p.upper())**2).sqrt(),1/(1-(cb/p.lower())**2).sqrt())
           for w,p in zip(profile.w,profile.rows,strict=True)]
    i,j=piece;dur=[sum(times[:i],arb(0)),sum(times[i:j],arb(0)),sum(times[j:],arb(0))]
    klo=ar(min((bounds(k)[0] for k in profile.k[i:j]),default=0.))
    if sign and i<j and not (klo>0 and B*B>klo):raise ValueError('Invalid definite interval')
    h=sign*(B+klo/B)/2 if sign else arb(0);d=(B-klo/B)/2 if sign else B
    zero=arb(0);psi=zero;P=[zero,zero,zero];W=zero
    rows=[]
    for dur_t,spin,noise in zip(dur,[zero,h,zero],[B,d,B],strict=True):
        if dur_t.is_zero():continue
        dt=dur_t/subdivisions
        for k in range(subdivisions):
            # Uniform time inside this segment. Keep accumulated positions exact
            # within the explicit circular-arc interval at each endpoint.
            if spin.is_zero():
                v=[zero,psi.cos(),psi.sin()];mass=mul(dt,v)
                cover=[hull(x,x+y) for x,y in zip(P,mass,strict=True)]
            else:
                ran=hull(psi,psi+spin*dt)
                cover=[zero,P[1]+hull(zero,dt)*ran.cos(),P[2]+hull(zero,dt)*ran.sin()]
                # Midpoint-sinc form avoids cancellation as curvature approaches zero.
                half=spin*dt/2;middle=psi+half;z=dt*half.sinc()
                mass=[zero,z*middle.cos(),z*middle.sin()]
            rows.append((noise*dt,cover));P=add(P,mass);psi+=spin*dt;W+=noise*dt
    mean=[sum(weight*v[k] for weight,v in rows)/W for k in range(3)]
    var=sum(weight*sum(x**2 for x in sub(v,mean)) for weight,v in rows)/W
    if not var>0:raise ArithmeticError('Cannot separate the covariance from zero on this grid')
    return P,mean,var.sqrt(),psi,W


def approximate_pair(port,c,ps,shift,ref,B,length):
    X0=port[0].X;X1=np.roll(port[1].X,-shift,axis=0);chord=X1-X0
    f0=port[0].approximate(c,ps[0]);f1=np.roll(port[1].approximate(c,ps[1]),-shift,axis=0)
    length=float(length);B=float(B)
    P,mean,sd,phi,W=ref;P=np.array([float(z.mid()) for z in P]);mean=np.array([float(z.mid()) for z in mean])
    sd,phi,W=[float(x.mid()) for x in (sd,phi,W)]
    co,si=np.cos(phi),np.sin(phi)
    rr=np.array([[1,0,0],[0,co,si],[0,-si,co]])
    gl=f1@rr;A=gl-f0;C=chord-gl@P+A@mean
    matrix=np.concatenate((A,(C/sd)[:,:,None]),axis=2)
    _,sv,vh=np.linalg.svd(matrix,full_matrices=False);j=int(np.argmax(sv[:,0]))
    witness=dict(index=j,ray=vh[j,0].tolist(),center_excess=float(sv[j,0]-W))
    return witness, f0[:,:,1],f1[:,:,1],chord


def joint_at(port,j,shift,c,ps,ref,ray):
    x,first=port[0].tilted(j,c,ps[0]);y,last=port[1].tilted(j+shift,c,ps[1])
    P,mean,sd,ang,W=ref
    gl=[last[0],sub(mul(ang.cos(),last[1]),mul(ang.sin(),last[2])),
        add(mul(ang.sin(),last[1]),mul(ang.cos(),last[2]))]
    A=[sub(v,w) for v,w in zip(gl,first,strict=True)]
    C=add(sub(sub(y,x),linear(gl,P)),linear(A,mean))
    v=unit([ar(rational(z)) for z in ray])
    return bounds(norm(add(linear(A,v[:3]),mul(v[3]/sd,C)))-W)


def turn_candidates(t,u,D,B,length):
    lng=np.linalg.norm(D,axis=1);e=D/lng[:,None]
    best=None
    # Every listed direction gives an independent necessary inequality.
    for a,b in ((0.,0.),(.18,0.),(0.,.18),(.18,.18),(-.18,0.),(0.,-.18),(-.18,-.18),(-.3,.1),(.1,-.3)):
        v=e+a*t+b*u;v/=np.linalg.norm(v,axis=1)[:,None]
        aa=np.arccos(np.clip(np.sum(v*t,axis=1),-1,1));bb=np.arccos(np.clip(np.sum(v*u,axis=1),-1,1))
        cut=np.clip((length+(aa-bb)/B)/2,0,length)
        def loss(theta,h):
            g=np.minimum(theta/B,h)
            return g-(np.sin(theta)-np.sin(theta-B*g))/B
        m=np.sum(v*D,axis=1)+loss(aa,cut)+loss(bb,length-cut)-length
        j=int(np.argmax(m));value=float(m[j])
        if best is None or value>best['center_excess']:
            best=dict(index=j,ray=v[j].tolist(),fraction=float(cut[j]/length),center_excess=value)
    return best


def turn_at(port,j,shift,c,ps,B,length,ray,fraction):
    x,F=port[0].tilted(j,c,ps[0]);y,G=port[1].tilted(j+shift,c,ps[1]);v=unit([ar(rational(z)) for z in ray])
    a,b=[positive_angle(dot(row[1],v)) for row in (F,G)]
    # Fix two nonoverlapping durations even when the exact total time is uncertain.
    ell=Q(max(0.,bounds(length)[0]));part=rational(fraction)
    tau=[ell*part,ell*(1-part)]
    def loss(theta,allowed):
        t=Q(max(0.,bounds(theta)[0]));beta=Q(bounds(B)[1]);h=ar(min(t/beta,allowed));th=ar(t);bb=ar(beta)
        return h-(th.sin()-(th-bb*h).sin())/bb
    return bounds(dot(v,sub(y,x))+loss(a,tau[0])+loss(b,tau[1])-length)

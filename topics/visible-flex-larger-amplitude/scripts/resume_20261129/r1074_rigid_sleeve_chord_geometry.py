"""The R1074 central chord and its two real double-jet collars, in material radius."""
import numpy as np
from r1070_poisson_clock_and_bishop_frame import A,B,TAU,zrot
from r1070_positive_mast_world import native_jets

H=.10
INNER=A+H
OUTER=B-H
WIDTH=OUTER-INNER
FAMILIES={"transported-bow":(0.,0.,1.,.021),"rotated-normal":(.16,-.14,1.6,.034),
          "chord-reserve":(-.15,.17,1.25,.067)}

def pose(donor,alpha):
    return donor.inner_frame(alpha)@donor.inner.T

def apply(m,v):
    return np.einsum("...ij,...j->...i",m,v)

def dot(a,b):
    return np.sum(a*b,axis=-1)

def norm(a):
    return np.linalg.norm(a,axis=-1)

def rotation_between(a,b):
    v=np.cross(a,b)
    cross=np.zeros(a.shape[:-1]+(3,3))
    cross[...,0,1]=-v[...,2];cross[...,0,2]=v[...,1];cross[...,1,0]=v[...,2]
    cross[...,1,2]=-v[...,0];cross[...,2,0]=-v[...,1];cross[...,2,1]=v[...,0]
    return np.eye(3)+cross+cross@cross/(1+dot(a,b))[...,None,None]

def carrier(donor,r,q,alpha):
    r,q=np.broadcast_arrays(np.asarray(r,float),np.asarray(q,float))
    z=np.clip((r-INNER)/WIDTH,0.,1.)
    l=1-z**3*(10-15*z+6*z*z)
    dl=-30*z*z*(1-z)**2/WIDTH
    ddl=-60*z*(1-z)*(1-2*z)/WIDTH**2
    w=native_jets(donor,r,q,0.)
    d=np.einsum("ij,...kj->...ki",pose(donor,alpha)-np.eye(3),w)
    u=w+l[...,None,None]*d
    u[...,1,:]+=dl[...,None]*d[...,0,:]
    u[...,3,:]+=2*dl[...,None]*d[...,1,:]+ddl[...,None]*d[...,0,:]
    u[...,4,:]+=dl[...,None]*d[...,2,:]
    return u

def endpoint_data(j0,j1,rotation):
    left=np.einsum("ij,...kj->...ki",rotation,j0)
    p=left[:,0];end=j1[:,0];d=end-p;length=norm(d);e=d/length[:,None]
    def slopes(j):
        v=j[:,1]*WIDTH;w=j[:,3]*WIDTH**2
        vy=dot(v,e)/length;vyy=dot(w,e)/length
        first=v/vy[:,None]-d
        second=(w-(d+first)*vyy[:,None])/vy[:,None]**2
        return first,second,vy
    a,c,vi=slopes(left);b,f,vo=slopes(j1)
    return p,d,e,length,a,c,b,f,np.minimum(vi,vo)

def polynomial(t,cf):
    return np.polynomial.polynomial.polyval(t,np.asarray(cf,float))

def ends(x,ep,delta):
    # Quintic polynomials with a physical first and second graph jet at the cut.
    _,_,_,_,vl,al,vr,ar,_=ep
    x=np.asarray(x)
    def part(y,fs,ss,sign):
        v=sign*y/delta
        w=np.clip(v,0,1)
        raw=[np.zeros(y.shape+(3,)) for _ in range(3)]
        for order in range(3):
            t1=np.polynomial.polynomial.polyder([0,1,0,-6,8,-3],order)
            t2=np.polynomial.polynomial.polyder([0,0,.5,-1.5,1.5,-.5],order)
            c1=sign*delta*(sign/delta)**order*polynomial(w,t1)
            c2=delta**2*(sign/delta)**order*polynomial(w,t2)
            raw[order]=np.where((v<1)[...,None],c1[...,None]*fs[:,None]+c2[...,None]*ss[:,None],0.)
        return raw
    ll=part(x,vl,al,1.);rr=part(x-1.,vr,ar,-1.)
    return [a+b for a,b in zip(ll,rr)]

class Dictionary:
    def __init__(self,family,nrad,modes):
        self.family=family;self.nrad=int(nrad);self.modes=int(modes)
        self.aw,self.rw,self.peak,self.curve=FAMILIES[family]
        self.shape=(self.nrad,2*self.modes+1,4,2)
    def lift(self,old,z):
        out=np.zeros(self.shape)
        a=min(self.nrad,old.nrad);b=min(2*self.modes+1,2*old.modes+1)
        out[:a,:b]=z[:a,:b]
        return out
    def identity(self,z):
        import hashlib
        w=np.ascontiguousarray(z,dtype="<f8")
        return dict(family=self.family,shape=list(w.shape),sha256=hashlib.sha256(
            (self.family+" "+str(tuple(w.shape))).encode()+w.tobytes()).hexdigest())

def physical_data(donor,word,n,q,alpha,delta):
    """Build the actual curve and its first two material derivatives at each native node."""
    y=np.linspace(0,1,n+1)[None,:]
    r=INNER+WIDTH*y
    j0=native_jets(donor,INNER*np.ones_like(q),q,0.)
    j1=native_jets(donor,OUTER*np.ones_like(q),q,0.)
    ref=native_jets(donor,r,q[:,None],0.)
    pp=ref[:,:,0];p1=WIDTH*ref[:,:,1];p2=WIDTH**2*ref[:,:,3]
    ini=endpoint_data(j0,j1,np.eye(3));ep=endpoint_data(j0,j1,pose(donor,alpha))
    p0,d0,e0,len0=ini[:4];p,d,e,ll=ep[:4]
    x=dot(pp-p0[:,None],e0[:,None])/len0[:,None]
    x1=dot(p1,e0[:,None])/len0[:,None];x2=dot(p2,e0[:,None])/len0[:,None]
    x[:,0]=0.;x[:,-1]=1.
    def jets(ep):
        k,k1,k2=ends(x,ep,delta)
        return np.stack((ep[0][:,None]+x[...,None]*ep[1][:,None]+k,
                    x1[...,None]*(ep[1][:,None]+k1),
                    x2[...,None]*(ep[1][:,None]+k1)+x1[...,None]**2*k2),2)
    base=jets(ep);old=jets(ini);ref3=np.stack((pp,p1,p2),2)
    rot=rotation_between(e0,e)
    bow=np.einsum("qij,qykj->qyki",rot,ref3-old)
    # A continuous transverse frame, using global material azimuth projected into the chord plane.
    g=np.stack((-np.sin(q),np.cos(q),np.zeros_like(q)),-1)
    first=g-dot(g,e)[:,None]*e;first/=norm(first)[:,None]
    basis=np.stack((first,np.cross(e,first)),1)
    pairs=np.arange(word.nrad)[None,:]
    v=np.linspace(0,1,n+1)[:,None]
    z=v+word.rw*np.sin(TAU*v)/TAU
    zz=1+word.rw*np.cos(TAU*v);zzz=-TAU*word.rw*np.sin(TAU*v)
    taper=(4*v*(1-v))**3
    tp=3*(4*v*(1-v))**2*(4-8*v)
    tpp=6*(4*v*(1-v))*(4-8*v)**2-24*(4*v*(1-v))**2
    freq=np.pi*pairs;cc=np.cos(z*freq);ss=np.sin(z*freq)
    rad=np.stack((cc*taper,cc*tp-ss*freq*zz*taper,
        cc*tpp-2*ss*freq*zz*tp-(cc*(freq*zz)**2+ss*freq*zzz)*taper),1)
    ang=np.ones((len(q),2*word.modes+1));warped=q+word.aw*np.sin(q)
    for k in range(1,word.modes+1):
        ang[:,2*k-1]=np.cos(k*warped);ang[:,2*k]=np.sin(k*warped)
    tf=np.array([np.sin(alpha),1-np.cos(alpha),np.sin(2*alpha),1-np.cos(2*alpha)])
    return (base,bow,rad,ang,basis,tf,ref3),dict(minimum_original_projection=float(x1.min()),
       least_real_endpoint_projection=float(ep[-1].min()),min_chord=float(ll.min()),max_chord=float(ll.max()))

"""Evaluate the true two form and reciprocal-height support jets on circular levels of one finite native shoulder and an analytic cap."""
import numpy as np
import r938_attach_two_hard_wide_rims_by_actual_bounded_planar_turns_in_every_physical_section_and_test_the_resulting_space_surface as old
geom=old.geom
G=old.motion.old.G

def dot(x,y):return np.sum(x*y,axis=-1)
def cross2(x,y):return x[:,0]*y[:,1]-x[:,1]*y[:,0]

def whole_native(n,first=38,last=68):
    parts=[]
    for i in range(first+2,last,3):
        row,_=old.ref.build.trace_table(n,1.,i,1/512);parts.append(row)
    if parts[-1].arc[-1]!=n['t'][last]:raise ValueError('The finite native definition lacks the entire horizontal cut')
    P=type(parts[0]).__new__(type(parts[0]));P.arc=np.r_[parts[0].arc,*[p.arc[1:] for p in parts[1:]]]
    P.rate=1.;P.side=P.offset=0.
    P.controls=tuple(np.concatenate([p.controls[j] for p in parts]) for j in range(3))
    return P

def cap_source(cap):
    def evaluate(s,u):
        a=G.const(s);b=G.const(u);a[1,0]=b[0,1]=1.
        C=G.Port(None,1.,cap).raw(a,b)
        return np.stack((C[0,0],C[1,0],C[0,1],2*C[2,0],C[1,1],2*C[0,2]))
    return evaluate

def horizontal(W):
    X,T,U,A,M,C=W;raw=np.cross(U,T);area=np.linalg.norm(raw,axis=1)
    if np.any(area<1e-8):raise ArithmeticError('The donor itself is not regular')
    N=raw/area[:,None];D=[np.cross(M,T)+np.cross(U,A),np.cross(C,T)+np.cross(U,M)]
    D=[(d-dot(d,N)[:,None]*N)/area[:,None] for d in D]
    nh=np.linalg.norm(N[:,:2],axis=1)
    if np.any(nh<1e-6):raise ArithmeticError('A section reaches a vertical pole normal')
    n=N[:,:2]/nh[:,None];t=np.column_stack((-n[:,1],n[:,0]))
    ps,pu=[cross2(N[:,:2],d[:,:2])/nh**2 for d in D]
    zs,zu=T[:,2],U[:,2];J=zs*pu-zu*ps
    if np.any(zs<=1e-7) or np.any(J<=1e-8):raise ArithmeticError('The (height, horizontal normal angle) donor chart folds')
    hs=-N[:,2]/nh
    ds,du=[-d[:,2]/nh+N[:,2]*dot(d[:,:2],N[:,:2])/nh**3 for d in D]
    hzz=(pu*ds-ps*du)/J;hzp=(zs*du-zu*ds)/J
    V=(zs[:,None]*U[:,:2]-zu[:,None]*T[:,:2])/J[:,None]
    rho=dot(V,t);h=dot(X[:,:2],n);hp=dot(X[:,:2],t)
    return np.stack((h,hs,hzz,hp,hzp,rho)),np.arctan2(n[:,1],n[:,0]),(zs,zu,ps,pu,J)

class Section:
    def __init__(self,source,lo,hi,z,size):
        self.source=source;self.lo=lo;self.hi=hi;self.z=z;self.size=size
        u=np.arange(size)*2*np.pi/size;a=np.full(size,lo);b=np.full(size,hi)
        l=source(a,u)[0,:,2];r=source(b,u)[0,:,2]
        if np.any(l>=z) or np.any(r<=z):raise ValueError('One true constant height lies outside its donor interval')
        s=a+(b-a)*(z-l)/(r-l)
        for it in range(32):
            W=source(s,u);d=W[0,:,2]-z
            if abs(d).max()<8e-14:break
            a=np.where(d<0,s,a);b=np.where(d>=0,s,b)
            prop=s-d/W[1,:,2]
            s=np.where((prop>a)&(prop<b),prop,(a+b)/2)
        else:raise ArithmeticError('The pilot horizontal cuts did not close')
        H,phi,J=horizontal(W)
        v=np.unwrap(phi);delta=np.diff(np.r_[v,v[0]+2*np.pi])
        if delta.min()<=0:raise ArithmeticError('The true horizontal support fails its positive-degree chart')
        self.phi=np.r_[v,v[0]+2*np.pi];self.u=np.r_[u,2*np.pi];self.s=np.r_[s,s[0]]
        self.pilot=dict(minimum_normal_angle_gap=float(delta.min()),minimum_height_speed=float(J[0].min()),minimum_J=float(J[-1].min()),
                        minimum_horizontal_radius_of_curvature=float(H[5].min()))
    def read(self,phi):
        t=(phi-self.phi[0])%(2*np.pi)+self.phi[0]
        u=np.interp(t,self.phi,self.u);s=np.interp(t,self.phi,self.s)
        for it in range(18):
            W=self.source(s,u);H,q,(zs,zu,ps,pu,J)=horizontal(W)
            dz=W[0,:,2]-self.z;da=np.angle(np.exp(1j*(q-phi)))
            err=max(abs(dz).max(),abs(da).max())
            if err<9e-13:break
            ds=(pu*dz-zu*da)/J;du=(zs*da-ps*dz)/J
            s=np.clip(s-np.clip(ds,-.017,.017),self.lo,self.hi)
            u-=np.clip(du,-.14,.14)
        else:raise ArithmeticError('The true normal-angle and height inverse did not close')
        return H,dict(inverse_residual=float(err),minimum_J=float(J.min()),max_support_identity=float(abs(dot(W[0,:,:2],W[0,:,:2])-H[0]**2-H[3]**2).max()))

class Fourier:
    def __init__(self,section,size,degree):
        if degree>=size//2:raise ValueError('The angular bank reaches the Nyquist frequency')
        u=2*np.pi*np.arange(size)/size
        H,d=section.read(u);C=np.fft.rfft(H[:3],axis=1)/size
        C[:,1:]*=2.;self.C=C[:,:degree+1];self.m=np.arange(degree+1)
        self.z=section.z;self.r=section;self.identity=d
    def angular(self,phi,order):
        f=np.exp(1j*self.m[:,None]*phi[None])*(1j*self.m[:,None])**order
        return (self.C@f).real
    def audit(self,phi):
        H,d=self.r.read(phi);V=self.angular(phi,0);v=self.angular(phi,1);q=self.angular(phi,2)
        actual=np.stack((*V,v[0],v[1],V[0]+q[0]))
        return dict(maximum_six=abs(actual-H).max(axis=1).tolist(),inverse=d)

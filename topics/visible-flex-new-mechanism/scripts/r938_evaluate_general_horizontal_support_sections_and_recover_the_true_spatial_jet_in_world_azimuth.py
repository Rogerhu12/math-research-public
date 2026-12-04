"""Shared horizontal-section calculations for both the wide and half-length donors.

The section and Fourier routines are the unchanged general routines from
b223474fbabc1626daed6997912e0cbe02fbc7d8. The Cartesian envelope is from
ac90305342eeaaef8d29a79f42c6e62f4151770b. The paired-point operations
below use the very same height supports at the input surface labels.
"""
import numpy as np

def dot(x,y):return np.sum(x*y,axis=-1)
def cross2(x,y):return x[:,0]*y[:,1]-x[:,1]*y[:,0]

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
            s=np.where(abs(d)<4e-14,s,np.where((prop>a)&(prop<b),prop,(a+b)/2))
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


def raw(h,theta,z):
    v,d,k,dd,b,pp=h;rho=v+pp
    if min(v.ravel())<=0 or rho.min()<=1e-7:raise ArithmeticError('Nonpositive horizontal support or radius of curvature')
    R=np.hypot(v,k);a=theta[None]+np.arctan2(k,v);c,s=np.cos(a),np.sin(a)
    er=np.stack((c,s,0*c),axis=-1);et=np.stack((-s,c,0*c),axis=-1)
    p=d/v;q=k/v;f=b/v-d*k/v**2;g=-R**2/v**2
    x=dd/v-p*p-v/rho*f*f;y=-v/rho*f*g;t=R**2/v**2-v/rho*g*g
    Z=R*p;U=R*q;ZZ=R*(x+p*p);ZU=R*(y+p*q);UU=R*(t+q*q)
    def times(x,v):return x[:,:,None]*v
    dst=np.stack((times(R,er),times(Z,er),times(U,er)+times(R,et),times(ZZ,er),times(ZU,er)+times(Z,et),
                  times(UU-R,er)+2*times(U,et)))
    dst[0,:,:,2]=z[:,None];dst[1,:,:,2]=1.
    return dst,a



def radial_coefficients(model,controls,z,derivative):
    primary=model.hard(0,z,derivative)+model.hard(1,z,derivative)
    layout=controls.reshape(model.nrad,len(model.freq))
    b=model.b((z-model.lo.z)/model.span,derivative)/model.span**derivative
    added=b@layout
    for k,freq in enumerate(model.freq):
        primary[:,freq]+=(-1j if model.sin[k] else 1)*added[:,k]
    return primary


def resolve_world_azimuth(model,controls,z,phi):
    """At paired physical heights/azimuths, return log R and its complete jet.

    A positive h and rho everywhere guarantee a unique root in phi +/- pi/2.
    Precompute every coefficient that depends only on the given height.
    """
    q0,q1,q2=(radial_coefficients(model,controls,z,j) for j in range(3))
    f=model.lo.m
    def angular(E,Q,order):
        return np.einsum('ni,ni->n',E,Q*(1j*f)**order).real
    theta=phi.copy()
    low=phi-np.pi/2;high=phi+np.pi/2
    for _ in range(35):
        e=np.exp(1j*theta[:,None]*f)
        val=angular(e,q0,0);k=angular(e,q0,1);pp=angular(e,q0,2)
        rho=val+pp
        if np.min(val)<=0 or np.min(rho)<=0:
            raise ArithmeticError("horizontal support lost its convex azimuth chart")
        rad2=val*val+k*k;err=theta+np.arctan2(k,val)-phi
        if np.max(abs(err))<4e-12:break
        low=np.where(err<0,theta,low);high=np.where(err>=0,theta,high)
        candidate=theta-err*rad2/(val*rho)
        theta=np.where(abs(err)<3e-12,theta,np.where((candidate>low)&(candidate<high),candidate,(low+high)/2))
    else:raise ArithmeticError("normal-to-world azimuth failed to converge")
    d=angular(e,q1,0);b=angular(e,q1,1);dd=angular(e,q2,0)
    p=d/val;q=k/val;v=b/val-p*q;g=-rad2/val**2
    return np.array([.5*np.log(rad2),p,q,dd/val-p*p-val/rho*v*v,
                     -val/rho*v*g,-g-val/rho*g*g]),theta


def apply_to_material(old,model,controls,collars,geom):
    """Keep both original openings and change the physical radius at fixed z,azimuth.

    This composes the complete height graph with the two fields of the source
    position. The explicit C2 transition is tested as part of the actual surface.
    """
    XH=old[...,0]+1j*old[...,1]
    if np.min(abs(XH[0]))<=1e-9:raise ArithmeticError("an annular point lies on the polar axis")
    E=XH[1]/XH[0];F=XH[2]/XH[0]
    C=XH[3]/XH[0]-E*E;M=XH[4]/XH[0]-E*F;D=XH[5]/XH[0]-F*F
    ders=np.array((E,F,C,M,D))
    original=geom.Jet.array(np.vstack((np.log(abs(XH[0])),ders.real)))
    angle=geom.Jet.array(np.vstack((np.angle(XH[0]),ders.imag)))
    z=geom.Jet.array(old[...,2])
    active=(z.a[0]>model.lo.z)&(z.a[0]<model.hi.z)
    new=original.a.copy();relabel=np.full(len(active),np.nan)
    ids=np.flatnonzero(active)
    for i in range(0,len(ids),1024):
        j=ids[i:i+1024];zz=z.a[0,j];u=angle.a[0,j]
        h,t=resolve_world_azimuth(model,controls,zz,u);relabel[j]=t
        v,d,a,dd,b,aa=h
        Z=geom.Jet.array(z.a[:,j]);U=geom.Jet.array(angle.a[:,j])
        # Evaluate chain rule at zero increments using jet algebra.
        Z=Z-zz;U=U-u
        raw=Z*d+U*a+.5*Z*Z*dd+Z*U*b+.5*U*U*aa+v
        def ramp(x):
            return geom.smooth(geom.clipjet(x,0.,1.))
        lower,upper=(model.lo.z,model.hi.z) if len(collars)==2 else collars[2:4]
        w=ramp((geom.Jet.array(z.a[:,j])-lower)/collars[0])*ramp((upper-geom.Jet.array(z.a[:,j]))/collars[1])
        base=geom.Jet.array(original.a[:,j])
        new[:,j]=(base+w*(raw-base)).a
    R=geom.Jet.array(new).exp()
    out=np.stack(((R*angle.cos()).a,(R*angle.sin()).a,z.a),axis=-1)
    return out,relabel


def material_jets(work,q,a):
    jac=np.stack((q[1:3].T,a[1:3].T),axis=-1)
    determinant=np.linalg.det(jac)
    if determinant.min()<=0:raise ArithmeticError("material chart has reversed orientation")
    inv=np.linalg.inv(jac);G=inv@work[1:3].transpose(1,0,2)
    out=work.copy();out[1:3]=G.transpose(1,0,2)
    B=work[3:]-q[3:,:,None]*out[1]-a[3:,:,None]*out[2]
    Hess=np.stack((B[[0,1]],B[[1,2]]),axis=1).transpose(2,0,1,3)
    H=np.einsum('nai,nijc,nbj->nabc',inv,Hess,inv)
    out[3],out[4],out[5]=H[:,0,0],H[:,0,1],H[:,1,1]
    return out,determinant

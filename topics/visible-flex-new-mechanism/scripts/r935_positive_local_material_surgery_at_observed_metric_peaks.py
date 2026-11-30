"""Two positive coordinate changes on a compact material patch, with exact prescribed derivative at its center."""
import numpy as np
from r885_complete_named_scientific_operands import raw,sha,aid
from r932_common_closed_phase_flow_and_visible_stationary_caps import rotate


def composition(A,H,B,Q):
    jac=A@B
    hess=np.einsum('...akl,...ki,...lj->...aij',H,B,B,optimize=True)
    hess+=np.einsum('...ak,...kij->...aij',A,Q,optimize=True)
    return jac,hess


def gate(z):
    active=abs(z)<1.
    v=np.where(active,z,0.);h=1.-v*v
    return tuple(np.where(active,a,0.) for a in (h**4,-8*v*h**3,-8*h**3+48*v*v*h*h))


def inside_map(k,u,v):
    H,Hv,Hvv=gate(v);d=min(k,1./k)-1.
    def forward(x):
        h,h1,h2=gate(x)
        f=x*h;f1=h+x*h1;f2=2*h1+x*h2
        return x+d*H*f,1.+d*H*f1,d*Hv*f,d*H*f2,d*Hv*f1,d*Hvv*f
    if k<=1:return forward(u)
    left=np.full(u.shape,-1.);right=np.full(u.shape,1.)
    for _ in range(55):
        mid=(left+right)/2
        negative=forward(mid)[0]<u
        left=np.where(negative,mid,left);right=np.where(negative,right,mid)
    x=np.where(u==0.,0.,(left+right)/2)
    _,g,h,gg,gh,hh=forward(x)
    a=1/g;b=-h/g
    return x,a,b,-gg*a*a/g,-(gg*a*b+gh*a)/g,-(gg*b*b+2*gh*b+hh)/g


def one(X,j,k):
    o=1-j;u=X[...,j];v=X[...,o]
    J=np.broadcast_to(np.eye(2),X.shape[:-1]+(2,2)).copy()
    H=np.zeros(X.shape[:-1]+(2,2,2));out=X.copy()
    mask=(abs(u)<1)&(abs(v)<1)
    if np.any(mask):
        x,a,b,aa,ab,bb=inside_map(k,u[mask],v[mask])
        out[...,j][mask]=x
        J[...,j,j][mask]=a;J[...,j,o][mask]=b
        H[...,j,j,j][mask]=aa;H[...,j,j,o][mask]=ab;H[...,j,o,j][mask]=ab;H[...,j,o,o][mask]=bb
    return out,J,H


def patch(y,p,desc):
    y,p=np.broadcast_arrays(np.asarray(y,float),np.asarray(p,float))
    center=np.asarray(desc['center'],float);A=np.asarray(desc['basis'],float)
    scales=np.asarray(desc['ratios'],float);S=np.linalg.inv(A)
    if not np.all(np.isfinite(A)) or np.min(scales)<=0 or not np.all(np.isfinite(scales)):
        raise ArithmeticError('invalid positive local scales')
    if np.sum(abs(A[0]))>=min(center[0],1.-center[0]) or np.sum(abs(A[1]))>=np.pi:
        raise ValueError('local coordinate rectangle meets a hard edge or its translated copy')
    d=np.stack((y-center[0],np.arctan2(np.sin(p-center[1]),np.cos(p-center[1]))),axis=-1)
    local=d@S.T;moving=np.all(abs(local)<1.,axis=-1)
    mid,J1,H1=one(local,0,scales[0])
    out,J2,H2=one(mid,1,scales[1])
    J,H=composition(J2,H2,J1,H1)
    result=np.stack((y,p),axis=-1)+(out-local)@A.T
    jac=A@J@S
    hess=np.einsum('ak,...klm,li,mj->...aij',A,H,S,S,optimize=True)
    jac=np.where(moving[...,None,None],jac,np.eye(2));hess=np.where(moving[...,None,None,None],hess,0.)
    if not np.isfinite(jac).all() or np.any(np.linalg.det(jac)<=0):
        raise ArithmeticError('finite local registration lost its positive Jacobian')
    return result,jac,hess,moving


def ring(y,p,desc):
    center,width,k,b=map(float,(desc['y'],desc['width'],desc['ratio'],desc['twist_derivative']))
    if not 0.<width<min(center,1-center) or k<=0:raise ValueError('invalid positive full-ring clock')
    u=(y-center)/width;active=abs(u)<1.
    J=np.broadcast_to(np.eye(2),y.shape+(2,2)).copy();H=np.zeros(y.shape+(2,2,2))
    Y=np.stack((y,p),axis=-1)
    if np.any(active):
        z=u[active];v,du,_,ddu,__,___=inside_map(k,z,np.zeros_like(z))
        g,g1,g2=gate(z)
        Y[...,0][active]=center+width*v
        Y[...,1][active]+=b*width*z*g
        J[...,0,0][active]=du;J[...,1,0][active]=b*(g+z*g1)
        H[...,0,0,0][active]=ddu/width;H[...,1,0,0][active]=b*(2*g1+z*g2)/width
    return Y,J,H,active


def ring_at(y,width,mean,M,fraction):
    if min(np.linalg.eigvalsh(mean))<=0 or min(np.linalg.eigvalsh(M))<=0:
        raise ValueError('degenerate phase-zero mean or target')
    exact=np.sqrt(np.linalg.det(M)/np.linalg.det(mean))
    shear=(M[0,1]-exact*mean[0,1])/mean[1,1]
    k=exact**fraction
    factor=np.expm1(fraction*np.log(exact))/np.expm1(np.log(exact)) if abs(exact-1.)>1e-10 else fraction
    return dict(kind='ring',y=y,width=min(width,.92*y,.92*(1.-y)),ratio=float(k),
                twist_derivative=float(shear*factor),angular_mean=mean.tolist(),fixed=M.tolist(),fraction=fraction)


def coordinates(y,p,descs):
    y,p=np.broadcast_arrays(np.asarray(y,float),np.asarray(p,float))
    Y=np.stack((y,p),axis=-1)
    J=np.broadcast_to(np.eye(2),y.shape+(2,2)).copy()
    H=np.zeros(y.shape+(2,2,2))
    moving=np.zeros(y.shape,dtype=bool)
    for d in reversed(descs):
        method=ring if d.get('kind')=='ring' else patch
        Z,A,C,changed=method(Y[...,0],Y[...,1],d)
        J,H=composition(A,C,J,H);Y=Z;moving|=changed
    return Y,J,H,moving


def pull(six,J,H):
    t=six[...,1:3,:]
    C=np.stack((six[...,3,:],six[...,4,:],six[...,4,:],six[...,5,:]),axis=-2)
    C=C.reshape(six.shape[:-2]+(2,2,3))
    P=np.einsum('...ki,...ka->...ia',J,t,optimize=True)
    D=np.einsum('...ki,...lj,...kla->...ija',J,J,C,optimize=True)+np.einsum('...kij,...ka->...ija',H,t,optimize=True)
    return np.stack((six[...,0,:],P[...,0,:],P[...,1,:],D[...,0,0,:],D[...,0,1,:],D[...,1,1,:]),axis=-2)


def build(center,L,C,radii,fraction):
    y,p=map(float,center);ev,U=np.linalg.eigh(C)
    if min(ev)<=0 or not (0.<fraction<=1.):raise ValueError('singular peak or invalid fraction')
    if y<=0 or y>=1:raise ValueError('exact hard labels cannot be shifted')
    wy=min(radii[0],.92*y,.92*(1-y));wa=min(radii[1],.85*np.pi)
    if min(wy,wa)<1e-12:raise ValueError('material peak is too close to a hard endpoint for this finite chart')
    axes=np.linalg.solve(L.T,U)
    scale=np.max(abs(axes)/np.array([[wy],[wa]]),axis=0)
    A=.46*axes/scale
    ratios=ev**(-fraction/2.)
    J=A@np.diag(ratios)@np.linalg.inv(A)
    return dict(center=[y,p],basis=A.tolist(),ratios=ratios.tolist(),initial_spectrum=ev.tolist(),
                intended_corrected_spectrum=(ev**(1.-fraction)).tolist(),center_J=J.tolist(),
                radii=[wy,wa],fraction=fraction)


class Registered:
    def __init__(self,parent,descs):
        self.parent=parent;self.descs=tuple(descs);self.base=parent.base;self.book=parent.book
        self.desc=dict(kernel='compact positive two-coordinate maps on the fixed R935 final chart',
                       source=parent.tag(),charts=self.descs)
        self._tag=[self.desc['kernel'],sha(raw(self.desc))]
    def tag(self):return self._tag
    def original(self,*args):return self.parent.original(*args)
    def added_displacement(self):return self.parent.added_displacement()
    def orbit(self,y,p,beta):
        y,p=np.broadcast_arrays(np.asarray(y,float),np.asarray(p,float))
        def read():
            Y,J,H,moving=coordinates(y,p+beta,self.descs)
            if np.any(Y[...,0]<0.) or np.any(Y[...,0]>1.):raise ValueError('actual material query outside annulus')
            z=self.parent.orbit(y,p+beta,0.)['six'].copy()
            if np.any(moving):
                b=self.parent.orbit(Y[...,0][moving],Y[...,1][moving],0.)['six']
                z[moving]=pull(b,J[moving],H[moving])
            return dict(six=rotate(z,beta))
        return self.book.unit('R935 genuinely remapped material six at the same public phase',
                                  [self.tag(),aid(y),aid(p),float(beta)],read)

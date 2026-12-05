"""Positive curvature densities for center sections and the true two-label shape derivative at a translating polar cap."""
import numpy as np
from scipy.interpolate import BSpline

import r939_close_the_outer_area_by_a_positive_physical_height_speed_and_translate_the_rotated_upper_spindle_while_repairing_the_actual_center_curvature as pacing

yaw=pacing.yaw
reg=yaw.reg


class PositiveSections:
    def __init__(self,source,angles=192,degree=15):
        self.source=source;self.src=source.src
        for k in ('zl','zr','L','r','left','right','body','receiver','angle','time','settings'):
            setattr(self,k,getattr(source,k))
        self.t=np.r_[[0.]*6,[.05,.13,.22,.33,.45,.56,.66,.76,.85,.93],[1.]*6]
        self.knots=np.unique(np.r_[self.t,source.knots])
        n=len(self.t)-6
        self.free=np.arange(3,n-3)
        self.spline=BSpline(self.t,np.eye(n)[:,self.free],5)
        phi=(np.arange(angles)+.183)*np.pi/angles
        modes=np.arange(degree+1);self.freq=2*modes
        kernel=np.exp(-1j*phi[:,None]*self.freq)*(1-modes/(degree+1))/angles
        tests=[np.ones(angles)]
        for k in (2,4):
            for v in (np.cos(k*phi),np.sin(k*phi)):
                for sign in (-1,1):tests.append(1+.76*sign*v)
        tests=np.stack(tests);s=[]
        for ix in self.free:
            x=np.mean(self.t[ix+1:ix+6]);z=self.zl+self.L*x
            rho=source.center(np.full_like(phi,z),phi)[5]
            if rho.min()<=0:raise ValueError('A sampled positive curvature atom became nonpositive')
            s.append(((tests*rho)@kernel)/(1-self.freq**2))
        self.spec=np.stack(s);self.spec[:,:,1:]*=2
        self.co=np.zeros(self.spec.shape[:2]);self.size=self.co.size
    def table(self,z,phi):
        z,phi=np.broadcast_arrays(z,phi);z=z.ravel();phi=phi.ravel()
        H=self.source.center(z,phi);x=np.clip((z-self.zl)/self.L,0.,1.)
        b,bu,buu=(self.spline(x,nu=k)/self.L**k for k in range(3))
        exp=np.exp(1j*phi[:,None]*self.freq)
        def ang(mult):return np.einsum('nm,ijm->nij',exp*mult,self.spec,optimize=True).real
        F=ang(1.)-H[0,:,None,None]
        T=ang(1j*self.freq)-H[3,:,None,None]
        Q=ang(1-self.freq**2)-H[5,:,None,None]
        def prod(w,h):return w[:,:,None]*h
        def rep(w,h):return w[:,:,None]*h[:,None,None]
        d=[prod(b,F),prod(bu,F)-rep(b,H[1]),prod(buu,F)-2*rep(bu,H[1])-rep(b,H[2]),
           prod(b,T),prod(bu,T)-rep(b,H[4]),prod(b,Q)]
        return H,np.stack(d).reshape(6,len(z),self.size)
    def center(self,z,phi):
        z,phi=np.broadcast_arrays(z,phi);z=z.ravel();phi=phi.ravel()
        if len(z)>450:return np.concatenate([self.center(z[i:i+450],phi[i:i+450]) for i in range(0,len(z),450)],axis=1)
        H,D=self.table(z,phi);return H+np.einsum('kni,i->kn',D,self.co.ravel())


def physical_delta(law,x,phi,D,B,A,H):
    # H is already in the new physical Z, while A and B vary f(x) and f'(x).
    x=np.asarray(x).ravel();b,_,_=law.tables(x);l=b@law.c
    nf=D.shape[-1];n=B.shape[1];out=np.zeros((6,len(x),nf+n))
    out[0,:,:nf]=D[0];out[1,:,:nf]=D[1]/l[:,None];out[3,:,:nf]=D[3]
    out[0,:,nf:]=-H[1,:,None]*A
    out[1,:,nf:]=-H[2,:,None]*A-H[1,:,None]*B/l[:,None]
    out[3,:,nf:]=-H[4,:,None]*A
    return out


def material(law,wide,labels,x,u,variation=False):
    s=law.source;L,R,lo,hi=reg.donors(s.src,wide);d=law.shift()
    def cap(amount):
        def read(x,u):
            w=yaw.rotate(R(x,u),s.angle);w[0,:,2]+=amount
            return w
        return read
    def boundary(amount,a,b):
        eng=reg.mat.Material(L,cap(amount),.18,lock=.001,stop=.0017,ramp=.0017)
        return eng.labels(a,b)
    abc,beta,hb=labels.mapping(x.ravel(),u.ravel())
    w0,b0,met=boundary(d,abc[0],beta[0])
    if met['minimum_material_jacobian']<=0:raise ArithmeticError('Nonpositive registered boundary clock')
    w=reg.mat.pull(w0,abc,beta);b=reg.mat.pull(b0,abc,beta)
    world=yaw.Orbit(law.center,s.r,.18,lo,hi+d,34,61)
    W,info,Z,phi=world.evaluate(w[0],b[0],return_nodes=True)
    Y=yaw.compose(W,w,b);T=Y[1:3].transpose(1,0,2);G=T@T.swapaxes(1,2)
    info.update(met)
    if not variation:return Y,G,info
    raw=law.invert(Z);H,D=s.table(raw,phi);H+=np.einsum('kni,i->kn',D,s.co.ravel())
    BB,DD,AA=law.tables(raw);l=BB@law.c;dd=DD@law.c
    H=law.transform(H,l,dd);A=AA[:,law.free];B=BB[:,law.free]
    delta=physical_delta(law,raw,phi,D,B,A,H)
    geom=yaw.fields(lambda z,q:H,Z,phi,s.r,.18)
    dW=reg.diff.spatial_variation(H,phi,geom,W,delta,.18)
    moved,_b,_=boundary(d+1.,abc[0],beta[0])
    if np.max(abs(_b-b0))>1e-12:raise ArithmeticError('Vertical translation changed horizontal phase')
    beta_change=reg.mat.pull(moved-w0,abc,beta)
    vector=np.r_[np.zeros(s.size),law.mass[law.free]]
    actual=reg.diff.material_columns(W,w,b,dW,move_w=beta_change[:3,:,None]*vector)
    base=yaw.compose(W,w0,b0);zero=np.zeros_like(hb[:3])
    av=np.concatenate((hb[:3],zero),axis=2);bv=np.concatenate((zero,hb[:3]),axis=2)
    lab=reg.diff.material_columns(base,abc,beta,np.zeros((3,len(Z),3,labels.size)),av,bv)
    return Y,G,info,reg.diff.metric_variation(Y,np.concatenate((actual,lab),axis=3))


def curvature_rays(H,columns,r):
    h,p,k,v,b,rho=H;a=np.hypot(1.,p);c=1./(a*rho);m=b/a;q=k/a**3
    s=np.zeros((len(h),2,2));s[:,0,0]=c;s[:,0,1]=s[:,1,0]=-c*m;s[:,1,1]=c*m*m-q
    eig,V=np.linalg.eigh(s);u,vr=V[:,0,0],V[:,1,0];proj=u-m*vr
    dp=columns[1];dc=-c[:,None]*(p[:,None]*dp/a[:,None]**2+columns[5]/rho[:,None])
    dm=columns[4]/a[:,None]-(b*p/a**3)[:,None]*dp
    dq=columns[2]/a[:,None]**3-(3*k*p/a**5)[:,None]*dp
    d=(proj**2)[:,None]*dc-(2*c*proj*vr)[:,None]*dm-(vr**2)[:,None]*dq
    return eig[:,0],d


def center_columns(law,z,phi):
    s=law.source;H,D=s.table(z,phi);H+=np.einsum('kni,i->kn',D,s.co.ravel())
    BB,DD,A=law.tables(z);l=BB@law.c;lp=DD@law.c
    B=BB[:,law.free];Bd=DD[:,law.free];d=l[:,None];v=lp[:,None];k=H[2,:,None];p=H[1,:,None]
    fresh=law.transform(H,l,lp);dH=np.zeros((6,len(z),D.shape[-1]+len(law.free)))
    n=D.shape[-1];dH[:,:,:n]=D;dH[1,:,:n]=D[1]/d;dH[4,:,:n]=D[4]/d
    dH[2,:,:n]=(D[2]*d-D[1]*v)/d**3
    dH[1,:,n:]=-p*B/d**2;dH[4,:,n:]=-H[4,:,None]*B/d**2
    dH[2,:,n:]=(k*B-p*Bd)/d**3-3*fresh[2,:,None]*B/d
    return fresh,dH,A[:,law.free]


def area_rows(law,quad):
    s=law.source;r=s.r;v=0.;g=np.zeros(s.size+len(law.free))
    for i in range(0,len(quad.z),3):
        js=slice(i,i+3);zz=quad.z[js];z,u=np.meshgrid(zz,quad.phi,indexing='ij');z=z.ravel();u=u.ravel()
        H,D=s.table(z,u);H+=np.einsum('kni,i->kn',D,s.co.ravel())
        B=quad.B[js]@law.c;l=np.repeat(B,len(quad.phi));h,p,k,f,b,rho=H;T=np.hypot(l,p);q=p/T
        weight=np.repeat(quad.weights[js],len(quad.phi))*yaw.PER/len(quad.phi)
        integ=h*T-f*q*b+r*(l+p*np.arctan(p/l))
        der=T[:,None]*D[0]+(h*q-f*b*l*l/T**3+r*(np.arctan(p/l)+p*l/T**2))[:,None]*D[1]-(q*b)[:,None]*D[3]-(q*f)[:,None]*D[4]
        dl=h*l/T+f*p*b*l/T**3+r*l*l/T**2
        b0=np.repeat(quad.B[js][:,law.free],len(quad.phi),axis=0)
        v+=weight@integ;g+=np.r_[weight@der,(weight*dl)@b0]
    return v+quad.fixed,g

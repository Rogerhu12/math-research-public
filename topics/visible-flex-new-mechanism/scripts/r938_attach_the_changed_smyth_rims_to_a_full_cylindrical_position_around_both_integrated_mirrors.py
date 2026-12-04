"""One C2 cylindrical position with two real complete meridians and both noncircular hard collars."""
import numpy as np
from scipy.interpolate import CubicSpline,BPoly
from scipy.special import gammaln
from r938_build_a_quarter_symmetric_radial_annulus_from_both_archived_negative_smyth_rims import Rim,Surface,tap,periodic,dot
from r938_register_an_entire_star_annulus_and_fix_a_shared_two_jet_radial_metric import Chart
from r938_trace_geodesic_polar_labels_and_jacobi_fields_on_one_inverse_smyth_world import interpolate
from r938_lift_the_two_quarter_reversed_mirrors_into_one_registered_physical_star import baseangle


class Mouth:
    def __init__(self,r,L):
        self.r=r;self.source=r.source;self.L=L
        for n in ('xfun','tfun','afun','tau','angles','vp','ap'):
            setattr(self,n,getattr(r,n))
    def vz(self,u,nu=0):return np.zeros_like(u,dtype=float)+(0 if nu else 1/self.L)
    def az(self,u,nu=0):return np.zeros_like(u,dtype=float)


def band(t,width):
    a,da,dda=tap(t,width);b,db,ddb=tap(1-t,width)
    return (1-a)*(1-b),-da*(1-b)+(1-a)*db,-dda*(1-b)-2*da*db-(1-a)*ddb


class Cylinder:
    spec=Surface.spec
    def __init__(self,r,d,amount,spread,radcut):
        self.r=r;self.L=d['L'];self.source=r.source;self.mouth=Mouth(r,self.L)
        self.amount=amount;self.spread=spread;self.radcut=radcut;self.freq=np.arange(r.nu//2+1)
        self.d=d;self.t=d['t'];self.P=CubicSpline(d['t'],d['P'])
        self.axis=BPoly.from_derivatives(self.t,
          np.stack([d['G'][:,[0,2]],self.L*d['T'][:,[0,2]],
                    -self.L**2*d['n'][:,None]*d['N'][:,[0,2]]],axis=1))
        so=r.source;u=so['u'];p=r.theta
        X=so['X'];T=so['F'][:,:,0];N=so['F'][:,:,2];acc=-so['n'][:,None]*N
        R=np.linalg.norm(X[:,:2],axis=1);er=X[:,:2]/R[:,None]
        ps=r.vp(u);p2=r.ap(u)
        F=np.stack([R,X[:,2]],axis=1)
        S=np.stack([dot(er,T[:,:2]),T[:,2]],axis=1)
        A=np.stack([dot(er,acc[:,:2])+R*ps**2,acc[:,2]],axis=1)
        f=periodic(p,F)
        v=periodic(p,S-f(p,1)*ps[:,None])
        a=periodic(p,A-2*v(p,1)*ps[:,None]-f(p,2)*ps[:,None]**2-f(p,1)*p2[:,None])
        start=np.stack([f(r.ph),self.L*v(r.ph),self.L**2*a(r.ph)])
        self.left=np.fft.rfft(start,axis=1)/r.nu
        self.left[:,1::2]=0.
        self.left[:,-1]*=.5
        for i in range(3):self.left[i]-=self.base(np.array([0.]),i)[0]
        if self.amount:
            t=self.t;C=self.coeff(t,0)
            rhs=2*np.sum(C.real*(-self.freq.astype(float)**2)[None,:,None],axis=1)
            NN=d['N'][:,[0,2]];rr=d['G'][:,0]
            c=(rr*NN[:,0]-rr**2*d['ell']-dot(NN,rhs))[:,None]*NN
            inside=band(t,.04)[0][:,None]
            self.C=CubicSpline(t,c*inside)
            self.B=self.C.antiderivative();self.A=self.B.antiderivative()
            self.peakC=float(np.max(np.linalg.norm(c,axis=1)))
        else:self.peakC=0.
    def base(self,t,j):
        a=self.axis(t,nu=j);b=(-1)**j*self.axis(1-t,nu=j)*[1.,-1.]
        c=np.zeros((len(t),len(self.freq),2),complex)
        c[:,0]=(a+b)/2;c[:,2]=(a-b)/4
        return c
    def arm(self,t,j):
        l=.18*self.freq[None,:,None];x=t[:,None,None]
        a=self.left[0][None,:,:];b=self.left[1][None,:,:]+l*a
        c=(self.left[2][None,:,:]+2*l*self.left[1][None,:,:]+l*l*a)/2
        h=a+x*b+x*x*c;hp=b+2*x*c;E=np.exp(-l*x)
        w,wp,wpp=[z[:,None,None] for z in tap(t,.75)]
        if j==0:return E*w*h
        if j==1:return E*(wp*h+w*(hp-l*h))
        return E*(wpp*h+2*wp*(hp-l*h)+w*(2*c-2*l*hp+l*l*h))
    def coeff(self,t,j):
        v=self.arm(t,j)+(-1)**j*self.arm(1-t,j)*np.exp(.5j*np.pi*self.freq)[None,:,None]*np.array([1.,-1.])
        # Projection at both mirror angles leaves the complete hard data
        # at its nodes to their measured discretization errors.
        a=2*np.sum(v.real,axis=1)-v[:,0].real
        b=2*np.sum((v*np.exp(.5j*np.pi*self.freq)[None,:,None]).real,axis=1)-v[:,0].real
        v[:,0]-=(a+b)/2;v[:,2]-=(a-b)/4
        return self.base(t,j)+v

    def ext(self,t,j):
        tc=np.clip(t,0,1)
        if j==2:return self.C(tc)*((t>=0)&(t<=1))[...,None]
        if j==1:return self.B(tc)
        return self.A(tc)+(t-tc)[...,None]*self.B(tc)
    def kernel(self,t,ph):
        x=t[:,None];p=ph[None,:];l=self.spread;h=np.sin(p);dh=np.cos(p);ddh=-h
        # cos^4 times a C0-curvature primitive, in the fixed (R,Z) plane.
        w=np.cos(p)**4;wp=-4*np.cos(p)**3*np.sin(p)
        wpp=12*np.cos(p)**2*np.sin(p)**2-4*np.cos(p)**4
        g=[];xc=x+l*h;xd=x-l*h
        for j in range(3):
            g.append((self.ext(xc,j)+self.ext(xd,j)-2*self.ext(x,j))/(2*l*l))
        gh=(self.ext(xc,1)-self.ext(xd,1))/(2*l)
        gxh=(self.ext(xc,2)-self.ext(xd,2))/(2*l)
        ghh=(self.ext(xc,2)+self.ext(xd,2))/2
        ww=lambda v:v[...,None]
        a=w[:,:,None]*g[0]; a1=ww(w)*g[1];a2=ww(w)*g[2]
        ap=ww(wp)*g[0]+ww(w*dh)*gh
        axp=ww(wp)*g[1]+ww(w*dh)*gxh
        app=ww(wpp)*g[0]+ww(2*wp*dh+w*ddh)*gh+ww(w*dh*dh)*ghh
        b0,b1,b2=[z[:,None,None] for z in band(t,self.radcut)]
        return [b0*a,b1*a+b0*a1,b0*ap,b2*a+2*b1*a1+b0*a2,b1*ap+b0*axp,b0*app]
    def geometry(self,t,n,unused=None):
        p=2*np.pi*np.arange(n)/n;v=[]
        order=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
        c=[self.coeff(t,j) for j in range(3)]
        for j,k in order:
            v.append(np.stack([self.spec(c[j][:,:,i],n,k) for i in range(2)],axis=-1))
        if self.amount:
            left=self.kernel(t,p);right=self.kernel(1-t,p+np.pi/2)
            for i,(j,k) in enumerate(order):v[i]+=self.amount*(left[i]+(-1)**j*right[i]*[1.,-1.])
        (val,vx,vu,vxx,vxu,vuu)=v
        er=np.stack([np.cos(p),np.sin(p),np.zeros(n)],axis=-1)[None,:,:]
        ep=np.stack([-np.sin(p),np.cos(p),np.zeros(n)],axis=-1)[None,:,:]
        ez=np.array([0,0,1.])
        pos=lambda a:a[:,:,0,None]*er+a[:,:,1,None]*ez
        rad=lambda a:a[:,:,0,None]
        X=pos(val);T=pos(vx);U=pos(vu)+rad(val)*ep
        XX=pos(vxx);XU=pos(vxu)+rad(vx)*ep
        UU=pos(vuu)+2*rad(vu)*ep-rad(val)*er
        aa=dot(T,T);bb=dot(T,U);cc=dot(U,U)
        nrm=np.cross(T,U);area=np.linalg.norm(nrm,axis=2);N=nrm/np.maximum(area,1e-14)[:,:,None]
        a=-dot(N,XX);b=-dot(N,XU);c=-dot(N,UU);det=np.maximum(area,1e-14)**2
        tr=(a*cc+c*aa-2*b*bb)/det;K=(a*c-b*b)/det
        kap=(abs(tr)+np.sqrt(np.maximum(0,tr*tr-4*K)))/2
        G=[]
        for V in [XX,XU,UU]:
            m,k=dot(V,T),dot(V,U)
            G.extend([(m*cc-bb*k)/det,(aa*k-bb*m)/det])
        return dict(X=X,N=N,Xx=T,Xu=U,XX=XX,XU=XU,UU=UU,A=aa,B=bb,C=cc,G=np.stack(G,axis=-1),
            K=K,kap=kap,support=dot(X,N),min_radius=float(np.min(val[:,:,0])),
            min_area=float(area.min()),max_z_t=float(np.max(vx[:,:,1])),
            min_k=float(1/max(np.linalg.norm(X,axis=2).ravel())))


class Labels:
    def __init__(self,cyl):
        d=cyl.d;t=d['t'];self.c=Chart(cyl.r,cyl.L);self.P=cyl.P;self.L=cyl.L
        reg=[];w=band(t,.015)[0]
        for i,r in enumerate([d['G'][:,0],d['G'][::-1,0]]):
            v=d['P']/(r*baseangle(self.c,t,i*np.pi/2)[2])
            reg.append(CubicSpline(t,1+w*(v-1)))
        self.reg=reg
        vmax=max(np.max(f(t)) for f in reg)
        for k in range(4,257):
            mu=np.exp(gammaln(2*k+1)-2*gammaln(k+1)-2*k*np.log(2))
            if 2*mu*vmax<.90:break
        self.mu=mu;self.k=k
        j=np.arange(1,k+1);self.nu=2*j
        self.cj=2*np.exp(gammaln(2*k+1)-gammaln(k-j+1)-gammaln(k+j+1)-2*k*np.log(2))
    def measure(self,g,t,n,shift):
        u=2*np.pi*(np.arange(n)+shift)/n;x=t[:,None];u=u[None,:];mu=self.mu
        a,b=(f(x) for f in self.reg);ap,bp=(f(x,1) for f in self.reg)
        c=(1-mu*(a+b))/(1-2*mu);cp=-mu*(ap+bp)/(1-2*mu)
        S=np.sin(u.T*self.nu)
        I=mu*u+(S@(self.cj/self.nu))[None,:]
        J=mu*u+(S@(self.cj*(-1.)**np.arange(1,self.k+1)/self.nu))[None,:]
        w=np.cos(u)**(2*self.k);v=np.sin(u)**(2*self.k)
        psi=c*u+(a-c)*I+(b-c)*J
        pt=cp*u+(ap-cp)*I+(bp-cp)*J;pu=c+(a-c)*w+(b-c)*v
        phi,l,h=baseangle(self.c,x,psi)
        pt=l+h*pt;pu=h*pu
        A=interpolate(g['A'],np.broadcast_to(x,phi.shape),phi)
        B=interpolate(g['B'],np.broadcast_to(x,phi.shape),phi);C=interpolate(g['C'],np.broadcast_to(x,phi.shape),phi)
        P=self.P(t)[:,None]
        E=(A+2*B*pt+C*pt*pt)/self.L**2;F=(B+C*pt)*pu/(self.L*P);G=C*pu*pu/(P*P)
        err=(abs(E+G-2)+np.sqrt((E-G)**2+4*F*F))/2
        i,j=np.unravel_index(np.argmax(err),err.shape)
        return dict(gram=float(err[i,j]),at=[float(t[i]),float(u[0,j])],minimum_angular_jac=float(pu.min()))

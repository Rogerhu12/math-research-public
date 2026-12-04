"""Interpolate strictly convex horizontal sections through one positive control for every radius of curvature."""
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
import r938_develop_one_wide_surface_from_a_horizontal_support_under_both_principal_curvature_cones_and_intermediate_rim_distances as old

def coeff(f,degree):
    c=np.fft.rfft(f,axis=-1)[...,:degree+1]/f.shape[-1];c[...,1:]*=2
    return c

def waves(m,phi,d=0):
    return (1j*m[:,None])**d*np.exp(1j*m[:,None]*phi[None])

class Edge:
    def __init__(self,section,N,order):
        self.z=section.z;theta=np.arange(N)*2*np.pi/N;M=4*order
        if M>=N//2:raise ValueError('The positive trigonometric kernel aliases')
        # Squared Fejer on 2 theta, normalized by its mean. Translates of the sampled kernel sum to one.
        t=np.arange(-order,order+1);v=1-abs(t)/(order+1)
        ker=np.convolve(v,v);wt=np.zeros(M+1);wt[::2]=ker[2*order:]/ker[2*order]
        hs=[];errs=[]
        for u in np.array_split(theta,(N+190)//191):
            H,info=section.read(u);hs.append(H);errs.append(info['inverse_residual'])
        H=np.concatenate(hs,axis=1);c=coeff(H,M)*wt;freq=np.arange(M+1)
        self.C=np.zeros((3,M+1),complex)
        ok=freq!=1
        self.C[0,ok]=c[5,ok]/(1-freq[ok]**2)
        self.C[1,0]=c[1,0];self.C[1,2:]=c[4,2:]/(1j*freq[2:])
        self.C[2]=c[2]
        self.floor=float(H[5].min())
        if self.floor<=0:raise ValueError('Nonpositive true section radius among the defining samples')
        self.info=dict(sites=N,degree=M,smallest_source_rho=self.floor,maximum_root_residual=max(errs),
                       half_turn_difference=abs(H[:,:N//2]-H[:,N//2:]).max(axis=1).tolist())
        self.M=M
    def audit(self,section,N,shift):
        a=2*np.pi*(np.arange(N)+shift)/N;H,_=section.read(a);m=np.arange(self.M+1);v=self.C@waves(m,a);dv=self.C@waves(m,a,1)
        R=np.stack((v[0],v[1],v[2],dv[0],dv[1],(self.C[0]*(1-m*m))@waves(m,a))).real
        return abs(R-H).max(axis=1).tolist()

class Model:
    def __init__(self,lo,hi,opt):
        self.lo=lo;self.hi=hi;self.span=hi.z-lo.z;self.m=np.arange(lo.M+1);self.angles=opt['columns']
        self.extra=2*(self.angles-1);self.mfull=np.arange(lo.M+self.extra+1)
        div=1-self.m**2
        edges=[]
        for e in [lo,hi]:
            k1=np.sum(abs(e.C[1]*div));k2=np.sum(abs(e.C[2]*div))
            edge=min(opt['endwidth']*self.span,e.floor/(1.1*k1+1e-10),np.sqrt(e.floor/(1.1*k2+1e-10)))/self.span
            edges.append(edge)
        ks=np.r_[0,edges[0],2.5*edges[0],opt['knots'],1-2.5*edges[1],1-edges[1],1.]
        if np.any(np.diff(ks)<=0):raise ValueError('Boundary layers overlap free knots')
        self.knots=ks;self.t=np.r_[np.zeros(5),ks,np.ones(5)];m=len(self.t)-6
        self.b=BSpline(self.t,np.eye(m),5);self.n=(m-6)*self.angles
        self.free=np.arange(3,m-3);self.F=np.zeros((m,len(self.mfull)),complex)
        self.D=np.zeros((len(self.free),self.angles,len(self.mfull)),complex);self.floor=[]
        f=self.m;mn=(hi.C[0]-lo.C[0])/self.span
        N=1
        while N<4*len(self.mfull):N*=2
        theta=np.arange(N)*2*np.pi/N;W=waves(f,theta)
        pos=2*(theta[:,None]-np.arange(self.angles)[None,:]*np.pi/self.angles);wt=np.ones_like(pos)
        for j in range(1,self.angles):wt+=2*(1-j/self.angles)*np.cos(j*pos)
        wt/=self.angles
        for i in range(m):
            k=self.t[i+1:i+6];x=k.mean()
            L=(1-x)*lo.C[0]+x*hi.C[0];floor=(1-x)*lo.floor+x*hi.floor
            if i<3 or i>=m-3:
                e=lo if i<3 else hi;dx=(k-(0 if i<3 else 1))*self.span
                quad=(dx.sum()**2-dx@dx)/20
                H=e.C[0]+dx.mean()*e.C[1]+.5*quad*e.C[2]
                floor=e.floor-np.sum(abs((H-e.C[0])*div))
            else:
                corr=0.
                for side,e in enumerate((lo,hi)):
                    s=(x-side)*self.span;d=abs(s);w=opt['influence']*self.span
                    t=min(1.,d/w);env=1-t**3*(10-15*t+6*t*t);decay=opt['decay']*f/self.span
                    corr=corr+env*np.exp(-decay*d)*(s*(e.C[1]-mn)*(1+decay*d)+.5*s*s*e.C[2])
                cr=(corr*div)@W
                # Bound the minimum on every interval by the endpoint interpolation error.
                low=float(cr.real.min()-np.sum((f**2)*abs(corr*div))*(2*np.pi/N)**2/8)
                lam=min(1.,.69*floor/max(-low,1e-14));H=L+lam*corr;floor+=min(0.,lam*low)
            if floor<=0:raise ArithmeticError('A horizontal control has no positive lower bound')
            self.floor.append(float(floor))
            self.F[i,:len(f)]=H
            if i in self.free:
                rho=((H*div)@W).real
                cc=coeff((rho[:,None]*wt).T,len(self.mfull)-1)
                # All profiles are pi-periodic. Inverting 1+d_phi^2 on this space is unique.
                cc[:,1::2]=0.;den=1-self.mfull**2;den[1]=1.
                self.D[i-3]=cc/den
        self.info=dict(boundary_widths=edges,knots=ks.tolist(),control_floors=self.floor,
                       lower_factor=opt['factor_min'],rho_lower=min(self.floor)*min(1.,opt['factor_min']),
                       n=self.n,angular_product_degree=int(self.mfull[-1]))
    def coefficients(self,c):
        H=self.F.copy();H[self.free]+=np.einsum('ij,ijm->im',c.reshape(len(self.free),self.angles),self.D);return H
    def field(self,z,u,c,paired=False):
        H=self.coefficients(c);w=self.mfull
        if paired:
            z=np.asarray(z);u=np.asarray(u)
            ans=[]
            for ix in np.array_split(np.arange(len(u)),max(1,(len(u)+383)//384)):
                zz=(z[ix]-self.lo.z)/self.span;W=waves(w,u[ix]);arr=[]
                for a,b in old.jets:
                    co=self.b(zz,a)@H/self.span**a;arr.append(np.einsum('im,mi->i',co,(1j*w[:,None])**b*W).real)
                ans.append(np.array(arr))
            return np.concatenate(ans,axis=1)
        x=(z-self.lo.z)/self.span
        return np.array([(self.b(x,a)@(H@waves(w,u,b)).real)/self.span**a for a,b in old.jets])
    def table(self,z,u):
        x=(z-self.lo.z)/self.span
        B=self.field(z,u,np.zeros(self.n));s=[]
        for a,b in old.jets:
            rad=self.b(x,a)[:,self.free]/self.span**a
            A=(self.D@waves(self.mfull,u,b)).real
            s.append(np.einsum('zr,rmu->zurm',rad,A).reshape(len(z),len(u),self.n))
        return B,np.array(s)
    def zgrid(self,sub,shift=0.):
        v=(np.arange(sub)+.5+shift)/sub;v=v[(v>0)&(v<1)]
        x=np.unique(np.r_[self.knots,(self.knots[:-1,None]+np.diff(self.knots)[:,None]*v).ravel()])
        return self.lo.z+x*self.span

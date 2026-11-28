"""R793 periodic Gauss--Codazzi transfer on the actual pre-bent R791 half waist.

The working representation is a Fourier series in true material angle and a
piecewise quintic in s. Its six published derivatives come from that same
position series. The exact equations and the small-data continuum estimate
are separate from a finite Galerkin trajectory.
"""
from functools import lru_cache
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import BPoly
from scipy.optimize import brentq
import r791_prebent_lever_waist_two_jets as geom
from r788_periodic_central_gauss_codazzi import project,angular,primitive,polar_frame


class TransferError(RuntimeError):
    pass


def closed_data(theta,a,b,harmonic):
    f=a*np.cos(harmonic*theta)+b*np.cos(3*theta)
    fp=-harmonic*a*np.sin(harmonic*theta)-3*b*np.sin(3*theta)
    fpp=-harmonic**2*a*np.cos(harmonic*theta)-9*b*np.cos(3*theta)
    q=np.sqrt(1-f*f);qp=-f*fp/q
    qpp=-(fp*fp+f*fpp)/q-f*f*fp*fp/q**3
    st=np.sin(theta);ct=np.cos(theta)
    def closure(d):return np.mean(q*np.cos(theta+d*st))
    d=float(brentq(closure,-.09,.09,xtol=1.e-14))
    l=theta+d*st;lp=1+d*ct;lpp=-d*st
    nr,tan,axis=polar_frame(l)
    G=q[:,None]*tan+f[:,None]*axis
    Gp=qp[:,None]*tan-(q*lp)[:,None]*nr+fp[:,None]*axis
    Gpp=(qpp-q*lp*lp)[:,None]*tan-(2*qp*lp+q*lpp)[:,None]*nr+fpp[:,None]*axis
    nu=np.linalg.norm(Gp,axis=1)
    n=Gp/nu[:,None];E=-np.cross(G,n)
    p=np.sum(np.cross(G,Gp)*Gpp,axis=1)/nu**3
    n0,G0,_=polar_frame(theta);dg=G-G0
    rows=np.column_stack((p,1/nu-1,E-axis,dg,n+n0,geom.WAIST*primitive(dg)))
    return rows,d,float(abs(closure(d)))



class HalfTransfer:
    def __init__(self,amplitude,cross,harmonic,modes,substeps,rtol,atol,viscosity):
        self.N=2*modes+1;self.pad=4*modes+1
        self.theta=2*np.pi*np.arange(self.pad)/self.pad
        self.cos=np.cos(self.theta);self.sin=np.sin(self.theta)
        self.freq=np.arange(modes+1);self.viscosity=float(viscosity)
        high=8*modes+1
        start,self.angle_correction,self.closure_residual=closed_data(2*np.pi*np.arange(high)/high,amplitude,cross,harmonic)
        val=project(start,self.N)
        m=geom.BEND/2;end=geom.BEND
        knots=np.unique(np.r_[np.linspace(m,end,substeps+1),(1-geom.ROUND)*end])
        self.order=modes;self.steps=0;self.nfev=0;self.minimum=1.;self.limited=0;self.small_reciprocal=0
        data=[]
        def append(x,y):
            first=self.rhs(x,y.ravel()).reshape(self.N,14)
            _,k,ks=self.angle(x)
            f0=y[:,11:14]
            # F_delta,s=W*E_delta in the exact differential system. The
            # time integrator uses its Galerkin projection. Differentiate
            # that projected product at the knot for the quintic derivatives.
            wide=project(y[:,2:5],self.pad);wide1=project(first[:,2:5],self.pad)
            w=1-geom.WAIST*k*self.cos;ws=-geom.WAIST*ks*self.cos
            f1=project(w[:,None]*wide,self.N)
            f2=project(ws[:,None]*wide+w[:,None]*wide1,self.N)
            coeff=[np.fft.rfft(z,axis=0)/self.N for z in (f0,f1,f2)]
            if x==m:
                reflection=np.array([1.,-1.,-1.])
                coeff=[.5*(p+(-1)**j*reflection*p.conj()) for j,p in enumerate(coeff)]
            data.append(coeff)
        append(knots[0],val)
        for lo,hi in zip(knots[:-1],knots[1:]):
            sol=solve_ivp(self.rhs,(lo,hi),val.ravel(),method="DOP853",rtol=rtol,
                atol=atol,max_step=min(.04,hi-lo))
            self.nfev+=sol.nfev;self.steps+=len(sol.t)-1
            if not sol.success or sol.t[-1]<hi-1.e-11:
                raise TransferError("working transfer stopped at s="+str(sol.t[-1]))
            val=sol.y[:,-1].reshape(self.N,14)
            append(hi,val)
        self.end_state=val.copy()
        self.poly=BPoly.from_derivatives(knots,data,extrapolate=False)
        self.der=[self.poly,self.poly.derivative(1),self.poly.derivative(2)]

    @staticmethod
    def angle(s):
        q,qp,qpp=geom.clock(np.array([s/geom.BEND]))
        return (.1*(.5-q[0]),-.1*qp[0]/geom.BEND,-.1*qpp[0]/geom.BEND**2)

    def rhs(self,s,mem):
        y=project(mem.reshape(self.N,14),self.pad);d=angular(y[:,:2])
        chi,k,_=self.angle(s);co,si=self.cos,self.sin
        Nax=np.array([np.cos(chi),-np.sin(chi),0.])
        E0=np.array([np.sin(chi),np.cos(chi),0.]);ez=np.array([0.,0.,1.])
        G0=-si[:,None]*Nax+co[:,None]*ez;n0=-co[:,None]*Nax-si[:,None]*ez
        r=geom.WAIST;A=1/r-k*co;W=r*A
        p,Y=y[:,0],y[:,1];pp,YY=d[:,0],d[:,1]
        P=1+Y
        self.minimum=min(self.minimum,float(P.min()))
        if not np.all(np.isfinite(y)):
            raise TransferError("nonfinite working transfer at s="+str(s))
        # Numerical continuation is explicitly regularized only outside the
        # positive-curvature region. Its actual position jets are always priced.
        inv=1/np.maximum(P,.18)
        if P.min()<.18:self.small_reciprocal+=1
        ps=A*p*pp-k*co*P*YY+k*si*(2*Y+Y*Y-p*p)
        Ys=A*(p*YY-P*pp)-2*k*si*p*P
        WL0=-k*co;dL=A*p*p*inv+WL0*Y;WL=WL0+dL;WT=A*p*inv
        de,dg,dn=y[:,2:5],y[:,5:8],y[:,8:11]
        es=-(k*si)[:,None]*dg+dL[:,None]*n0+WL[:,None]*dn
        gs=(k*si)[:,None]*de+WT[:,None]*(n0+dn)
        ns=-dL[:,None]*E0-WL[:,None]*de-WT[:,None]*(G0+dg)
        value=project(np.column_stack((ps,Ys,es,gs,ns,W[:,None]*de)),self.N)
        if self.viscosity:
            c=np.fft.rfft(mem.reshape(self.N,14)[:,:2],axis=0)
            c*=(-self.viscosity*(self.freq/self.order)**8)[:,None]
            value[:,:2]+=np.fft.irfft(c,n=self.N,axis=0)
        total=np.mean(mem.reshape(self.N,14)[:,:2]**2)
        if total>.12:
            self.limited+=1
            value[:,:2]/=(1+1000*(total-.12)**2)
        return value.ravel()

    def tensor(self,e,s):
        # t[i,j] is d_e^i d_s^j of the weak transfer's position perturbation.
        e,s=np.broadcast_arrays(np.asarray(e,float),np.asarray(s,float))
        e=e.ravel();s=s.ravel();k=self.freq
        exp=np.exp(1j*e[:,None]*k[None,:]/geom.R)*(2.-(k==0))
        out=np.empty((3,3,len(e),3))
        for j,phi in enumerate(self.der):
            a=phi(s)
            for i in range(3):
                out[i,j]=np.real(np.einsum("nk,nkd->nd",exp*(1j*k/geom.R)**i,a))
        return out


@lru_cache(maxsize=320)
def transfer(amplitude,cross,harmonic,modes,substeps,rtol,atol,viscosity):
    return HalfTransfer(amplitude,cross,harmonic,modes,substeps,rtol,atol,viscosity)


class FullTransfer(HalfTransfer):
    """Continue the same state through one actual flare and the extra left sleeve.

    The extension after RIGHT is a reflected copy of the left .30 material.
    Its background is the rigidly oriented true phase-zero flare.
    """
    def __init__(self,*args):
        super().__init__(*args)
        amplitude,cross,harmonic,modes,substeps,rtol,atol,viscosity=args
        self.waist_nfev=self.nfev;self.waist_minimum=self.minimum
        lo=geom.BEND;mid=geom.RIGHT;hi=geom.BEND-geom.LEFT
        out=np.unique(np.r_[np.linspace(lo,mid,substeps+1),
            lo+geom.FLARE*(.5+np.array([-1.,1.])/np.sqrt(12.)),
            np.linspace(mid,hi,substeps+1)])
        vals=[];y=self.end_state.copy()
        def add(s,v):
            rad,q,qq,A,ap=self.flare(s)
            rhs=self.ext_rhs(s,v.ravel()).reshape(self.N,14)
            vals.append([np.fft.rfft(x,axis=0)/self.N for x in
                (v[:,11:14],A*v[:,2:5],ap*v[:,2:5]+A*rhs[:,2:5])])
        add(out[0],y)
        for a,b in zip(out[:-1],out[1:]):
            sol=solve_ivp(self.ext_rhs,(a,b),y.ravel(),method="DOP853",rtol=rtol,
                    atol=atol,max_step=min(.025,b-a))
            self.nfev+=sol.nfev;self.steps+=len(sol.t)-1
            if not sol.success or sol.t[-1]<b-1.e-11:
                raise TransferError("full flare/sleeve working transfer stopped at s="+str(sol.t[-1]))
            y=sol.y[:,-1].reshape(self.N,14)
            add(b,y)
        p=BPoly.from_derivatives(out,vals,extrapolate=False)
        self.extension=[p,p.derivative(1),p.derivative(2)]

    @staticmethod
    def flare(s):
        w=geom.radius(geom.J(np.array([s]),s=1.))
        r,q,qq=[float(a[0]) for a in (w.v,w.s,w.ss)]
        A=np.hypot(1.,q)
        return r,q,qq,A,q*qq/A

    def ext_rhs(self,s,mem):
        r,q,qq,A,ap=self.flare(s);B0=r*A;C=-r*qq/(A*A)
        y=project(mem.reshape(self.N,14),self.pad);d=angular(y[:,:2]);p,Y=y[:,0],y[:,1]
        P=1+Y;self.minimum=min(self.minimum,float(P.min()))
        if not np.all(np.isfinite(y)):raise TransferError("nonfinite flare/sleeve state")
        inv=1/np.maximum(P,.18)
        if P.min()<.18:self.small_reciprocal+=1
        pp,yp=d[:,0],d[:,1]
        ps=A/r*(p*pp+C*P*yp)-q/r*p*(1+p*p+C*P*P)
        ys=A/r*(p*yp-P*pp)-q/r*P*(p*p+C*(2*Y+Y*Y))
        axis=np.array([-np.sin(.05),np.cos(.05),0.]);nx=np.array([np.cos(.05),np.sin(.05),0.])
        ez=np.array([0.,0.,1.]);nr=self.cos[:,None]*nx+self.sin[:,None]*ez
        G0=-self.sin[:,None]*nx+self.cos[:,None]*ez;E0=(axis+q*nr)/A;n0=(q*axis-nr)/A
        L0=-qq/A**3;DL=L0*Y+p*p*inv/B0;L=L0+DL;T=p*inv/B0
        de,dg,dn=y[:,2:5],y[:,5:8],y[:,8:11]
        es=A*(DL[:,None]*n0+L[:,None]*dn)
        gs=A*T[:,None]*(n0+dn)
        ns=-A*(DL[:,None]*E0+L[:,None]*de+T[:,None]*(G0+dg))
        val=project(np.column_stack((ps,ys,es,gs,ns,A*de)),self.N)
        total=np.mean(mem.reshape(self.N,14)[:,:2]**2)
        if total>.12:
            self.limited+=1;val[:,:2]/=1+1000*(total-.12)**2
        if self.viscosity:
            c=np.fft.rfft(mem.reshape(self.N,14)[:,:2],axis=0)
            c*=(-self.viscosity*(self.freq/self.order)**8)[:,None]
            val[:,:2]+=np.fft.irfft(c,n=self.N,axis=0)
        return val.ravel()

    def tensor(self,e,s):
        e,s=np.broadcast_arrays(np.asarray(e,float),np.asarray(s,float))
        e=e.ravel();s=s.ravel()
        out=np.empty((3,3,len(e),3));inside=s<=geom.BEND
        if np.any(inside):out[:,:,inside]=super().tensor(e[inside],s[inside])
        if np.any(~inside):
            k=self.freq;exp=np.exp(1j*e[~inside,None]*k[None,:]/geom.R)*(2.-(k==0))
            for j,phi in enumerate(self.extension):
                a=phi(s[~inside])
                for i in range(3):
                    out[i,j,~inside]=np.real(np.einsum("nk,nkd->nd",exp*(1j*k/geom.R)**i,a))
        return out

@lru_cache(maxsize=240)
def extended(amplitude,cross,harmonic,modes,substeps,rtol,atol,viscosity):
    return FullTransfer(amplitude,cross,harmonic,modes,substeps,rtol,atol,viscosity)

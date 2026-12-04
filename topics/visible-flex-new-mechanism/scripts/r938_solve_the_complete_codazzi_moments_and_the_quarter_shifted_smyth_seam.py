"""Solve for the whole polar continuation with a free quarter-shifted seam."""
import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.special import comb
from scipy.optimize import least_squares
from r938_restore_two_near_cylindrical_smyth_disks_and_their_first_negative_cauchy_circles import march


def cum(F,x):
    return cumulative_simpson(F,x=x,axis=0,initial=0)


def grid(n):
    return .5*(1-np.cos(np.pi*np.linspace(0,1,n)))


def bern(x,n):
    x=x[:,None]
    j=np.arange(n+1)
    return comb(n,j)*x**j*(1-x)**(n-j)


def trig(u,k):
    return np.cos(np.outer(k,u)),np.sin(np.outer(k,u))


class Bridge:
    def __init__(self,donor,cfg):
        self.d=donor
        self.cfg=cfg
        self.k=2*np.arange(cfg["modes"]+1)
        self.n0=donor.coefficients(donor.n,cfg["modes"],"cos")
        self.m0=donor.coefficients(donor.m,cfg["modes"],"sin")
        self.l0=donor.coefficients(donor.ell,cfg["modes"],"cos")
        self.low=cfg["free_angles"]; self.nr=cfg["free_radial"]
        self.nclock=cfg["clock_controls"]
        self.ng=self.low+1
        self.edge_idx=np.arange(0,self.ng,2)
        self.nparam=1+self.nclock+self.ng*self.nr+len(self.edge_idx)
        from numpy.polynomial.legendre import leggauss
        self.gl,self.gw=leggauss(24)
        self.xproj=grid(cfg["projection_stations"])
        self.xr=grid(cfg["fit_radial"])
        self.ua=2*np.pi*(np.arange(cfg["fit_angles"])+.31)/cfg["fit_angles"]
        self.ue=2*np.pi*np.arange(cfg["frame_angles"])/cfg["frame_angles"]
        self.bfit=trig(self.ua,self.k)
        self.bedge=trig(self.ue,self.k)
        self.fe=donor.sample(donor.F,self.ue); self.xe=donor.sample(donor.X,self.ue)
        # Finite dual correction coefficients are fixed after solving on
        # xproj. Held grids use these same coefficients and physical clock.

    def zero(self):
        z=np.zeros(self.nparam)
        z[0]=1.20
        z[1:1+self.nclock]=[-.3]*self.nclock
        z[-len(self.edge_idx)]=.50
        return z

    def model(self,z,x):
        from numpy.polynomial import Polynomial as Poly
        L=z[0]; a=-self.d.K*self.d.P
        X=Poly([0.,1.]); one=1-X
        v=self.d.v*one**2*(1+2*X)+L*a*X*one**2
        for j,c in enumerate(z[1:1+self.nclock]):
            v+=c*comb(self.nclock-1,j)*X**(2+j)*one**(self.nclock-j)
        P=Poly([self.d.P])+L*v.integ()
        return L,P(x),v(x),v.deriv()(x)/L

    def modes(self,z,x,coeff=None):
        L,P,v,acc=self.model(z,x)
        if np.min(P)<.03: raise FloatingPointError("radius below guard")
        k=self.k[None,:]
        xcol=x[:,None]; Pc=P[:,None]
        # Signed entrance layer loses its highest modes over their own
        # wavelength. Forcing n is a true real Fourier field, including
        # the retained high initial modes outside the low free controls.
        a=1.+.8*k
        b=(1-xcol)**3*(1-a*xcol)*np.exp(-a*xcol)
        N=b*self.n0[None,:]
        j0=1+self.nclock
        ctrl=z[j0:j0+self.nr*self.ng].reshape(self.nr,self.ng)
        N[:,:self.ng]+=xcol*(1-xcol)*(bern(x,self.nr-1)@ctrl)
        N[:,self.edge_idx]+=(xcol**2*(3.-2*xcol))*z[-len(self.edge_idx):][None,:]
        J0=self.d.P*self.l0
        M0=self.d.P**2*self.m0
        # One common smooth finite weight on all grids. The Gauss nodes
        # depend only on the queried x and the frozen polynomial clock.
        nodes=x[:,None]+.5*(1.-x[:,None])*(1.+self.gl[None,:])
        pnodes=self.model(z,nodes.ravel())[1].reshape(nodes.shape)
        tail=.5*(1.-x)*((pnodes**-2)@self.gw)
        w=np.where((self.k%4==0)[None,:],-k*L*Pc,
                   (L*v)[:,None]-k**2*L**2*Pc*tail[:,None])
        W=(xcol*(1-xcol))**2*w
        inM=-k*L*Pc
        def response(val,Minit,Jinit):
            M=Minit+cum(inM*val,x)
            J=Jinit+cum((L*v)[:,None]*val+L*k*M/Pc**2,x)
            return M,J
        M,J=response(N,M0,J0)
        def row(M,J):
            return np.where(self.k%4==0,M[-1],J[-1])
        if coeff is None:
            dM,dJ=response(W,0.,0.)
            den=row(dM,dJ)
            if np.any(abs(den[1:])<1e-13): raise FloatingPointError("singular end moment")
            coeff=np.r_[0.,-row(M,J)[1:]/den[1:]]
        N=N+W*coeff[None,:]
        M,J=response(N,M0,J0)
        return dict(L=L,P=P,v=v,acc=acc,K=-acc/P,n=N,m=M/Pc**2,ell=J/Pc,coef=coeff)

    def read(self,z,x):
        c=self.modes(z,self.xproj)["coef"]
        return self.modes(z,x,c)

    def rays(self,F0,X0,x,z,raw,cs,ss,keep=False):
        n=raw["n"]@cs; m=raw["m"]@ss
        F=F0.copy(); X=X0.copy()
        Fs=[F]; Xs=[X]
        for i,dx in enumerate(np.diff(x)):
            # The midpoint rate is the mean of the two true stored rates.
            F,X=march(F,X,.5*(n[i]+n[i+1]),.5*(m[i]+m[i+1]),z[0]*dx)
            if keep: Fs.append(F); Xs.append(X)
        return (np.array(Fs),np.array(Xs)) if keep else (F,X)

    def residue(self,z):
        a=self.read(z,self.xr); C,S=self.bfit
        ell=a["ell"]@C; m=a["m"]@S; n=a["n"]@C
        E=ell*n-m*m-a["K"][:,None]
        top=(abs(n+ell)+np.sqrt((n-ell)**2+4*m*m))/2
        Fe,Xe=self.rays(self.fe,self.xe,self.xr,z,a,*self.bedge)
        Xd=seam(Xe,1); Td=seam(Fe[:,:,0],-1)
        Ed=seam(Fe[:,:,1],1); Nd=seam(Fe[:,:,2],1)
        # Positive shape branch can change across K=0. Only absolute
        # curvature and the physical seam conditions enter this trial.
        w=np.sqrt(self.cfg["fit_angles"]/len(self.ue))
        fields=[E.ravel(),.7*np.maximum(top-3.4,0).ravel(),
                5*w*Xd.ravel(),2.8*w*Td.ravel(),1.4*w*Ed.ravel(),1.4*w*Nd.ravel(),
                2*np.maximum(.16-a["P"],0),.002*z[1:]]
        return np.concatenate(fields)

    def solve(self):
        z=self.zero()
        lo=np.r_[.75,np.full(self.nclock,-3.5),np.full(self.nr*self.ng,-15.),
                 np.full(len(self.edge_idx),-3.4)]
        hi=np.r_[1.85,np.full(self.nclock,3.5),np.full(self.nr*self.ng,15.),
                 np.full(len(self.edge_idx),3.4)]
        init=self.residue(z)
        sol=least_squares(self.residue,z,bounds=(lo,hi),max_nfev=self.cfg["nfev"],
                          x_scale="jac",ftol=2e-8,xtol=1e-7,gtol=1e-7,verbose=0)
        return sol.x,dict(initial_l2=float(np.linalg.norm(init)),
                          final_l2=float(np.linalg.norm(sol.fun)),nfev=int(sol.nfev),
                          njev=int(sol.njev or 0),status=int(sol.status),message=sol.message)


def rotated(a):
    # Q(x,y,z)=(y,-x,-z), applied to the shifted source label.
    return np.stack((a[...,1],-a[...,0],-a[...,2]),axis=-1)


def seam(a,sign):
    if len(a)%4: raise ValueError("physical seam array needs four equal angle sectors")
    return a-sign*rotated(np.roll(a,-len(a)//4,axis=0))


def project_seam(a,sign):
    result=np.zeros_like(a); term=a.copy()
    for j in range(4):
        result+=term/4
        term=sign*rotated(np.roll(term,-len(a)//4,axis=0))
    return result

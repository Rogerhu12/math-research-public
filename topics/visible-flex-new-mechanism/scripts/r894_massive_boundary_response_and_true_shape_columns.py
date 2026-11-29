"""Full-cap positive-mass boundary responses in the two genuine named material rims."""
from math import comb
import numpy as np
from scipy.linalg import cho_factor, cho_solve, eigh


def bernstein(n,x):
    return np.column_stack([comb(n,i)*x**i*(1-x)**(n-i) for i in range(n+1)])


def angular(k,phi):
    v=[np.ones_like(phi)]; d=[np.zeros_like(phi)]
    for j in range(1,k+1):
        c=np.cos(j*phi); s=np.sin(j*phi)
        v.extend((c,s)); d.extend((-j*s,j*c))
    return np.stack(v,axis=1),np.stack(d,axis=1)


def translated_trace(k,theta):
    """Column coordinates of f(phi+theta), in real modes on both marked rims."""
    nang=2*k+1; T=np.eye(2*nang)
    for offset in (0,nang):
        for j in range(1,k+1):
            c=np.cos(j*theta); s=np.sin(j*theta); i=offset+2*j-1
            T[i:i+2,i:i+2]=[[c,s],[-s,c]]
    return T


def product(a,b,weight):
    return a.T@(weight[:,None]*b)


def bilinear(q,F,W,alpha):
    """Integrate grad pairs with coefficients q=(00,01,11), plus alpha times value pairs."""
    a,b,c=q; x,y,v=F
    return (product(x,x,W*a)+product(x,y,W*b)+product(y,x,W*b)
            +product(y,y,W*c)+product(v,v,W*alpha))


def symmetric(a):
    return (a+a.T)*.5


class MassiveResponse:
    """A single registered grid. The returned angular argument is measured in radians."""
    def __init__(self,cuts,nu,k,mu,radial_order,angular_order,angular_offset=0.):
        self.cuts=np.asarray(cuts,dtype=float); self.nu=nu; self.k=k; self.mu=float(mu)
        if (self.cuts.ndim!=1 or len(self.cuts)<2 or self.cuts[0]!=0. or self.cuts[-1]!=1.
                or not np.all(np.diff(self.cuts)>0) or type(nu) is not int or nu<1
                or type(k) is not int or k<1 or not np.isfinite(mu) or mu<=0
                or type(radial_order) is not int or radial_order<nu+1
                or type(angular_order) is not int or angular_order<2*k+1
                or not np.isfinite(angular_offset)):
            raise ValueError('invalid full cap, mass or integration grid')
        gx,gw=np.polynomial.legendre.leggauss(radial_order)
        xi=(gx+1)/2; widths=np.diff(self.cuts)
        self.u=(self.cuts[:-1,None]+widths[:,None]*xi).ravel()
        self.phi=2*np.pi*np.mod(np.arange(angular_order)+angular_offset,angular_order)/angular_order
        wr=(widths[:,None]*gw[None,:]/2).ravel()
        self.W=np.repeat(wr,angular_order)*(2*np.pi/angular_order)
        rr=1+len(widths)*nu; self.na=2*k+1; self.n=rr*self.na
        rb=np.zeros((len(self.u),rr)); dr=np.zeros_like(rb)
        b=bernstein(nu,xi); low=bernstein(nu-1,xi); db=np.zeros_like(b)
        db[:,:-1]-=nu*low;db[:,1:]+=nu*low
        for i,w in enumerate(widths):
            rows=slice(i*radial_order,(i+1)*radial_order)
            cols=slice(i*nu,i*nu+nu+1)
            rb[rows,cols]=b;dr[rows,cols]=db/w
        fv,df=angular(k,self.phi)
        def tensor(r,s):
            return np.einsum('ui,pj->upij',r,s).reshape(len(self.W),self.n)
        self.base=tensor(rb,fv);self.rad=tensor(dr,fv);self.ang=tensor(rb,df)
        self.boundary=np.r_[np.arange(self.na),np.arange(self.n-self.na,self.n)]
        self.free=np.arange(self.na,self.n-self.na)
        self.hard=False

    def points(self,v):
        v=np.asarray(v,float)
        if v.shape!=(len(self.u),len(self.phi),3) or not np.all(np.isfinite(v)):
            raise ValueError('need both actual tangents on this entire named grid')
        return v.reshape(len(self.W),3)

    def solve(self,Xu,Xphi):
        self.hard=False
        U=self.points(Xu); V=self.points(Xphi); normal=np.cross(U,V)
        rho=np.linalg.norm(normal,axis=1)
        if not np.all(np.isfinite(rho)) or np.any(rho<=0):
            raise ValueError('singular actual cap metric')
        self.U=U.copy();self.V=V.copy();self.normal=normal/rho[:,None];self.rho=rho
        E=np.sum(U*U,axis=1);F=np.sum(U*V,axis=1);G=np.sum(V*V,axis=1)
        self.A=np.stack((G,-F,E))/rho;self.I=np.stack((E,F,G))/rho
        basis=(self.rad,self.ang,self.base); W=self.W;mu=self.mu
        stiff=symmetric(bilinear(self.A,basis,W,mu*rho)); ix=self.free; ends=self.boundary
        C=np.zeros((self.n,2*self.na));C[ends]=np.eye(2*self.na)
        if len(ix):
            factor=cho_factor(stiff[np.ix_(ix,ix)],lower=True)
            C[ix]=cho_solve(factor,-stiff[np.ix_(ix,ends)])
        self.C=C
        self.P=tuple(x@C for x in basis)
        # J^u is continuous at internal radial faces. J^phi may also be chosen continuous.
        vu=self.base; ru=self.rad; af=self.ang
        i00,i01,i11=self.I; w=W/(mu*rho)
        d00=product(vu,vu,W*i00)+product(ru,ru,w)
        d01=product(vu,vu,W*i01)+product(ru,af,w)
        d11=product(vu,vu,W*i11)+product(af,af,w)
        dual=symmetric(np.block([[d00,d01],[d01.T,d11]]))
        B=np.zeros((2*self.n,2*self.na))
        mass=np.pi*np.ones(self.na);mass[0]=2*np.pi
        B[ends,np.arange(2*self.na)]=np.r_[-mass,mass]
        H=cho_solve(cho_factor(dual,lower=True),B); self.H=H
        H0,H1=np.split(H,2)
        self.J=(vu@H0,vu@H1,ru@H0+af@H1)
        self.upper=symmetric(C.T@stiff@C);self.lower=symmetric(B.T@H)
        self.hard=True
        return dict(primal=self.upper,dual=self.lower,primal_coefficients=C,flux_coefficients=H,
                    cuts=self.cuts,degree=self.nu,angular_degree=self.k,mass=self.mu,
                    material_u=self.u,material_phi=self.phi,minimum_area=float(np.min(rho)),
                    primal_free_error=float(np.linalg.norm((stiff@C)[ix])),
                    flux_system_error=float(np.linalg.norm(dual@H-B)),continuous_integrals_verified=False)

    def variation(self,dXu,dXphi):
        if not self.hard:raise ValueError('an actual base world is required')
        dU=self.points(dXu);dV=self.points(dXphi);rho=self.rho
        dE=2*np.sum(self.U*dU,axis=1);dG=2*np.sum(self.V*dV,axis=1)
        dF=np.sum(dU*self.V+self.U*dV,axis=1)
        dR=np.sum(self.normal*(np.cross(dU,self.V)+np.cross(self.U,dV)),axis=1)
        dA=(np.stack((dG,-dF,dE))-self.A*dR)/rho
        dI=(np.stack((dE,dF,dG))-self.I*dR)/rho
        # Both extrema are stationary at their discrete optimizers. Boundary labels are fixed.
        upper=symmetric(bilinear(dA,self.P,self.W,self.mu*dR))
        lower=-symmetric(bilinear(dI,self.J,self.W,-dR/(self.mu*rho*rho)))
        return upper,lower

    def paired(self,theta):
        if not self.hard:raise ValueError('an actual base world is required')
        T=translated_trace(self.k,theta)
        den=symmetric(T.T@self.upper@T)
        lam,vec=eigh(self.lower,den,subset_by_index=[len(den)-1,len(den)-1])
        f=vec[:,-1]
        return dict(ratio=float(lam[-1]),trace=f,rotated_trace=T@f,
                    primal_commutator=self.upper-den,dual_commutator=self.lower-T.T@self.lower@T,
                    continuous_lower_bound_verified=False)

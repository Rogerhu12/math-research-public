"""Unrestricted analytic angular potentials, clamped cap moments and signed mean closure."""
import numpy as np
from scipy.interpolate import BSpline, CubicHermiteSpline
from scipy.integrate import cumulative_trapezoid
from functools import lru_cache
import darboux_two_valley_material as material

A=material.A
B=material.B
L=np.log(B/A)


def cum(v,x):
    return cumulative_trapezoid(v,x,axis=0,initial=0.)


def metric(mat,x):
    r=A*np.exp(x);r=np.clip(r,A,B);W,Wr=mat.profile(r)
    e=np.sqrt(1+W*W);eta=1/e;w=W/e
    ex=r*W*Wr/e;etax=-ex/e**2;wx=r*Wr/e**3
    return e,eta,ex,etax,w,wx,eta*eta-eta*etax


def radial_nodes(mat,sp,mult=1.):
    r=np.unique(np.r_[np.linspace(A,B,round(sp["radial"]*mult)+1),
        np.geomspace(A,B,round(sp["radial"]*mult)+1),
        material.cell_cuts(sp["dyadic"]+int(mult>1.9)),mat.patch.grain(),
        np.geomspace(A,B,sp["cells"]+1)])
    x=np.log(np.clip(r,A,B)/A)
    x=x[np.r_[True,np.diff(x)>3e-11]];x[-1]=L
    return x


@lru_cache(maxsize=16)
def spline(cells):
    t=np.r_[np.full(6,0.),np.linspace(0,L,cells+1)[1:-1],np.full(6,L)]
    return BSpline(t,np.eye(len(t)-6)[:,3:-3],5,axis=0)


def nword(sp):
    return (sp["cells"]-1)*sp["modes"]+2


def family_weight(x,fam):
    t=x/L
    if fam=="balanced-rays":return 1+0*t,0*t
    if fam=="collar-rays":return .9+.45*(2*t-1)**2,1.8*(2*t-1)/L
    return 1+.14*np.cos(6*np.pi*t),-.84*np.pi*np.sin(6*np.pi*t)/L


def coeff0(sp,design,t):
    rng=np.random.default_rng(design["seed"]);z=rng.normal(size=nword(sp))*design["noise"]
    z[:-2].reshape(-1,sp["modes"])[:]/=(1+np.arange(sp["modes"]))[None,:]
    z[-2:]=[design["ray2"],design["ray3"]]
    return np.sqrt(t)*z


def prolong(z,old,new):
    a=z[:-2].reshape(-1,old["modes"]);x=np.linspace(0,L,4*new["cells"]+30)
    c=np.linalg.lstsq(spline(new["cells"])(x),spline(old["cells"])(x)@a,rcond=1e-13)[0]
    co=np.zeros((len(c),new["modes"]));co[:,:old["modes"]]=c
    return np.r_[co.ravel(),z[-2:]]


def angular(n,k,fam):
    # Fourier coefficients of normalized real Poisson kernels at +/-omega.
    # There is one common full infinite analytic function irrespective of the
    # evaluation cutoff. A shift, width and pure mode identify each column.
    rho0,sh={"balanced-rays":(.42,.137),"collar-rays":(.49,.284),"valley-rays":(.54,.373)}[fam]
    rho=rho0-.04*((k-1)%3)
    angle=(.21+sh*k+.028*k*k)
    return (n==k).astype(float)+.24*rho**n*np.cos(n*angle)


def bump(x,center,width):
    t=(x-center)/width;a=np.maximum(1-t*t,0.)
    v=a**5;dv=-10*t*a**4/width
    return v,dv


class Space:
    def __init__(self,mat,sp,fam,mult=1.,tail=1.):
        self.mat=mat;self.sp=sp;self.fam=fam
        self.x=x=radial_nodes(mat,sp,mult);self.r=A*np.exp(x)
        e,eta,ex,etax,w,wx,c=metric(mat,x)
        self.e=e;self.eta=eta;self.ex=ex;self.etax=etax;self.w=w;self.wx=wx;self.c=c
        self.N=N=max(16,round(sp["angular_tail"]*tail));self.n=n=np.arange(1,N+1)
        # Reserve modes are fixed across all quadrature/tail refinements.
        self.control_mode=13
        self.eps=1e-30
        mid=np.argmax(e);self.bump,self.bumpx=bump(x,x[mid],.012)
        self.kernel=e[:,None]*(c[:,None]-n*n)
        den=np.trapz(self.kernel*self.bump[:,None],x,axis=0)
        if np.min(abs(den))<=1e-9:
            raise FloatingPointError("degenerate cap moment projection")
        self.den=den
        fw,fwx=family_weight(x,fam)
        spl=spline(sp["cells"])
        self.rb=fw[:,None]*spl(x);self.rbx=fw[:,None]*spl(x,nu=1)+fwx[:,None]*spl(x)
        self.angular=np.stack([angular(n,k,fam) for k in range(1,sp["modes"]+1)])
        self.seeds=[];rr=np.clip(self.r,A,B)
        for f in mat.modes:
            z=f(rr);p=f(rr,nu=1);P=f(rr,nu=2)
            self.seeds.append((p-z/rr,rr*P-p+z/rr))
        self.reserve=self.controls()

    def moments(self,V,Vx):
        K=self.kernel
        cor=np.trapz(K*V,self.x,axis=0)/self.den
        V=V-self.bump[:,None]*cor
        Vx=Vx-self.bumpx[:,None]*cor
        J=cum(K*V,self.x)
        # Use the true two-end moments without subtracting two nearly equal
        # large interior integrals at the rapidly vanishing outer collars.
        rev=-cum((K*V)[::-1],-self.x[::-1])[::-1]
        mid=self.x>=L/2;J[mid]=rev[mid]
        B=self.eta[:,None]*V+J
        return np.stack((V,Vx,B))

    def raw(self,z):
        a=z[:-2].reshape(-1,self.sp["modes"])
        co=a@self.angular
        V=self.rb@co;Vx=self.rbx@co
        for i,(v,vx) in enumerate(self.seeds):
            V[:,i+1]+=z[-2+i]*v;Vx[:,i+1]+=z[-2+i]*vx
        return self.moments(V,Vx)

    def density(self,field):
        V,Vx,B=field
        return .5*np.sum((V*self.n)**2-self.eta[:,None]*B*(Vx+V),axis=1)

    def fee(self,field):
        return float(np.trapz(self.density(field),self.x))

    def controls(self):
        # Actual signed costs are measured from the same fixed metric and rim
        # projection. Every microscopic material transition remains in the grid.
        choices=[]
        for r in np.linspace(.087,.201,25):
            for width in (.016,.037):
                n=self.control_mode;j=n-1
                v,dv=bump(self.x,np.log(r/A),width)
                # A localized V corrected by its genuine whole-rim moment.
                V=np.zeros((len(self.x),self.N));Vx=V.copy()
                V[:,j]=v;Vx[:,j]=dv
                f=self.moments(V,Vx);I=self.fee(f)
                choices.append((I,float(r),width,f[:, :, j].copy()))
        lo=min(choices,key=lambda q:q[0]);hi=max(choices,key=lambda q:q[0])
        if lo[0]>=-1e-13 or hi[0]<=1e-13:
            # Two signs are guaranteed for exact J-packets in opposite-slope
            # intervals. Construct these directly if projected bumps miss one.
            for r in np.linspace(.085,.206,49):
                for width in (.021,.045):
                    j=self.control_mode-1;k=self.kernel[:,j]
                    B,Bx=bump(self.x,np.log(r/A),width)
                    use=B>0
                    if np.min(abs(k[use]),initial=1.)<.1:continue
                    v=np.divide(Bx,k,out=np.zeros_like(Bx),where=use)
                    vx=CubicHermiteSpline(self.x,v,np.gradient(v,self.x,edge_order=2))(self.x,1)
                    V=np.zeros((len(self.x),self.N));Vx=V.copy();V[:,j]=v;Vx[:,j]=vx
                    f=self.moments(V,Vx);choices.append((self.fee(f),float(r),width,f[:,:,j].copy()))
            lo=min(choices,key=lambda q:q[0]);hi=max(choices,key=lambda q:q[0])
        return lo,hi

    def balance(self,field,chosen=None):
        I=self.fee(field);j=self.control_mode-1
        rec=self.reserve[0 if I>0 else 1] if chosen is None else self.reserve[chosen]
        q,location,width,w=rec
        old=field[:,:,j];v,vx,b=old;g,gx,d=w
        cross=.5*np.trapz(2*(j+1)**2*v*g-
            self.eta*(b*(gx+g)+d*(vx+v)),self.x)
        if I==0:t=0.
        elif q*I>=0:
            # Retain a finite full residual rather than inventing a compensated rim.
            t=0.
        else:
            root=np.sqrt(cross*cross-4*q*I)
            div=cross+np.copysign(root,cross)
            t=-2*I/div if abs(div)>1e-28 else np.sqrt(-I/q)
        ans=field.copy();ans[:,:,j]+=t*w
        return ans,dict(before=I,after=self.fee(ans),packet_radius=location,packet_width=width,
                        packet_mode=j+1,packet_fee=q,packet_multiplier=float(t),
                        fee_negative=self.reserve[0][0],fee_positive=self.reserve[1][0])

    def operators(self,z):
        field,control=self.balance(self.raw(z))
        V,Vx,B=field;S=self.density(field);x=self.x
        integral=cum(S,x);rev=-cum(S[::-1],-x[::-1])[::-1]
        integral[x>L/2]=rev[x>L/2]
        raw=self.w**2+2*integral
        # The true positive branch is unchanged wherever raw >= .16 w^2.
        # If it fails, continue with a positive mean and explicitly charge
        # every lost mean-Gauss row in the physical frame residual.
        floor=.16*self.w**2;good=raw>=floor
        M=np.sqrt(np.maximum(raw,floor));Mx=np.zeros_like(M)
        safe=(M>1e-24)&good
        Mx[safe]=(self.w[safe]*self.wx[safe]+S[safe])/M[safe]
        Mx[~good]=.4*self.wx[~good]
        M[[0,-1]]=0.;Mx[[0,-1]]=0.
        a=self.eta[:,None]*(Vx+V);b=B;y=-V*self.n
        theta=float(np.trapz(self.e*Mx+np.sum(Vx+V,axis=1),x))
        return dict(a=a,b=b,y=y,m=M,mx=Mx,raw=raw,field=field,control=control,
              theta=theta,tilt_by_parts=float(np.trapz(V.sum(axis=1)-self.ex*(M-self.w),x)),
              negative_radicand=float(max(0.,-np.min(raw))),clipped_rows=int(np.sum(~good)),
              max_rim_moment=float(np.max(abs(np.trapz(self.kernel*V,x,axis=0)))),
              extreme_ordinate=float(np.min(np.divide(raw,self.w**2,out=np.ones_like(raw),where=self.w>1e-10))))

    def tail_enclosure(self,z):
        # l^1 angular strip-tail bounds for the original potential, including
        # the complete moment correction. Original rays and reserve are finite modes.
        a=z[:-2].reshape(-1,self.sp["modes"])
        rho={"balanced-rays":.42,"collar-rays":.49,"valley-rays":.54}[self.fam]
        N=self.N
        base=.24*np.max(abs(self.rb)@np.abs(a).sum(axis=1))
        basex=.24*np.max(abs(self.rbx)@np.abs(a).sum(axis=1))
        denlow=max(1e-15,np.trapz(self.e*self.bump,self.x)*
                         (1-min(.99,np.max(self.c)/(N+1)**2)))
        d=L*np.max(self.e)*(1+np.max(abs(self.c))/(N+1)**2)/denlow
        base2=base*(1+d*np.max(abs(self.bump)))
        deriv=basex+base*d*np.max(abs(self.bumpx))
        return dict(rho=rho,observed_cutoff=N,V_tail_l1=float(base2*rho**(N+1)/(1-rho)),
                    Vx_tail_l1=float(deriv*rho**(N+1)/(1-rho)),
                    description="Analytic geometric majorant from all unretained Poisson coefficients and the fixed moment lift, evaluated with sampled radial suprema; radial quadrature/enclosures separate.")


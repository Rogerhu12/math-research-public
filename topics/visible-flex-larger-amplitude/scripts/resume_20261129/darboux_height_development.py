"""Finite height representation, radial inverse design and two-true-rim Cartesian development."""
from functools import lru_cache
import numpy as np
from scipy.interpolate import BSpline, CubicHermiteSpline, CubicSpline
from scipy.integrate import solve_ivp
import darboux_two_valley_material as m

A,B=m.A,m.B
PI=np.pi


def weight(r,lo,hi):
    h=hi-lo
    t=(r-lo)/h
    s,p,pp=m.ramp(t)
    return s,p/h,pp/h**2


@lru_cache(maxsize=16)
def space(cells):
    middle=np.linspace(A,B,cells+1)[1:-1]
    t=np.r_[np.full(6,A),middle,np.full(6,B)]
    n=len(t)-6
    # Omitting three endpoint coefficients gives exact zero through the second derivative.
    return BSpline(t,np.eye(n)[:,3:-3],5,axis=0,extrapolate=False)


def count(spec):
    return len(space(spec["cells"]).c[0])*(spec["modes"]+1)+3


def radial_basis(r,spec,family):
    spl=space(spec["cells"]);r=np.asarray(r)
    out=[spl(r,nu=k) for k in (0,1,2)]
    if family=="cap-weighted":
        w=.8+.45*((r-MID)/(B-A))**2
        dw=.90*(r-MID)/(B-A)**2
        dd=np.full_like(r,.90/(B-A)**2,dtype=float)
    elif family=="valley-local":
        t=(r-A)/(B-A)
        w=1+.22*np.cos(6*np.pi*t);dw=-.22*6*np.pi*np.sin(6*np.pi*t)/(B-A)
        dd=-.22*(6*np.pi/(B-A))**2*np.cos(6*np.pi*t)
    else:return out
    return [w[:,None]*out[0],w[:,None]*out[1]+dw[:,None]*out[0],
            w[:,None]*out[2]+2*dw[:,None]*out[1]+dd[:,None]*out[0]]


MID=m.MID


def split(words,spec):
    return words[:-3].reshape(-1,spec["modes"]+1),words[-3:]


def initial(spec,design,theta,family):
    rng=np.random.default_rng(design["seed"])
    z=rng.normal(size=count(spec))*design["noise"]
    c,small=split(z,spec);c/=1+np.arange(c.shape[1])[None,:]**2
    small[:]=[0.,design["mode2"],design["mode3"]]
    return z


def prolong(z,old,spec,family):
    a,b=split(z,old)
    t=np.linspace(A,B,4*spec["cells"]+37)
    co=np.linalg.lstsq(radial_basis(t,spec,family)[0],radial_basis(t,old,family)[0]@a,rcond=1e-13)[0]
    pad=np.zeros((co.shape[0],spec["modes"]+1));pad[:,:co.shape[1]]=co
    return np.r_[pad.ravel(),b]


def angular(phi,k,family):
    eta={"mixed-kernels":.15,"cap-weighted":-.21,"valley-local":.29}[family]
    # Physical phi is the actual material label. This interior basis has an
    # infinite angular spectrum even at finite algebraic dimension.
    p=np.asarray(phi)[:,None];j=np.asarray(k)[None,:]
    psi=p+eta*np.sin(p);dp=1+eta*np.cos(p);dd=-eta*np.sin(p)
    co=np.cos(j*psi);sn=np.sin(j*psi)
    return co,-j*sn*dp,-j*j*co*dp*dp-j*sn*dd


class Height:
    def __init__(self,mat,words,spec,family,theta):
        self.m=mat;self.w=np.asarray(words);self.spec=spec;self.family=family
        self.theta=float(theta);self.sin=np.sin(theta);self.cos=np.cos(theta)

    def radial(self,r):
        r=np.atleast_1d(r);co,v=split(self.w,self.spec);k=self.spec["modes"]
        zz=self.m.height(r)-self.m.z_top;Za=float(self.m.height(A))-self.m.z_top
        dz=self.m.height(r,nu=1);ddz=self.m.height(r,nu=2)
        g,gp,gpp=weight(r,A+.009,B-.009)
        top=np.column_stack((zz,dz,ddz))
        low=np.column_stack((v[0]+Za+self.cos*(zz-Za),self.cos*dz,self.cos*ddz))
        d=top-low
        base=g[:,None]*d+low
        base[:,1]+=gp*d[:,0]
        base[:,2]+=2*gp*d[:,1]+gpp*d[:,0]
        low_1=np.column_stack((-r*self.sin,-np.full(len(r),self.sin),0*r))
        alpha=(1-g)[:,None]*low_1
        alpha[:,1]-=gp*low_1[:,0]
        alpha[:,2]-=2*gp*low_1[:,1]+gpp*low_1[:,0]
        out=[np.zeros((len(r),k+1)) for _ in range(3)]
        for n in range(3):
            out[n][:,0]+=base[:,n];out[n][:,1]+=alpha[:,n]
            for j in (2,3):out[n][:,j]+=v[j-1]*self.m.modes[j-2](r,nu=n)
        return out

    def jet(self,r,phi):
        r=np.atleast_1d(r);phi=np.atleast_1d(phi)
        c,cr,crr=self.radial(r);k=np.arange(c.shape[1])
        co=np.cos(k[:,None]*phi);si=np.sin(k[:,None]*phi)
        main=(c@co,cr@co,c@(-k[:,None]*si),crr@co,cr@(-k[:,None]*si),c@(-k[:,None]**2*co))
        words,_=split(self.w,self.spec)
        b,br,brr=[v@words for v in radial_basis(r,self.spec,self.family)]
        cp,dp,pp=angular(phi,k,self.family)
        add=(b@cp.T,br@cp.T,b@dp.T,brr@cp.T,br@dp.T,b@pp.T)
        return tuple(a+d for a,d in zip(main,add))

    def paired(self,r,phi):
        r,phi=np.broadcast_arrays(np.asarray(r),np.asarray(phi));shape=r.shape;r=r.ravel();phi=phi.ravel()
        uq,ids=np.unique(r,return_inverse=True);c,cr,crr=self.radial(uq)
        k=np.arange(c.shape[1]);co=np.cos(phi[:,None]*k);si=np.sin(phi[:,None]*k)
        sumrow=lambda v,b:np.sum(v[ids]*b,axis=-1).reshape(shape)
        main=(sumrow(c,co),sumrow(cr,co),sumrow(c,-k*si),sumrow(crr,co),sumrow(cr,-k*si),sumrow(c,-k*k*co))
        words,_=split(self.w,self.spec)
        b,br,brr=[v@words for v in radial_basis(uq,self.spec,self.family)]
        cp,dp,pp=angular(phi,k,self.family)
        add=(sumrow(b,cp),sumrow(br,cp),sumrow(b,dp),sumrow(brr,cp),sumrow(br,dp),sumrow(b,pp))
        return tuple(a+d for a,d in zip(main,add))


def coefficients(r,jet):
    u,p,q,P,Q,S=jet;rr=np.asarray(r)[:,None]
    return P*S-(Q-q/rr)**2,rr*p*P,rr+p*S-q*q/rr


def design_metric(mat,prm):
    cfg=prm["metric_design"];spec=prm["levels"][0]
    des=prm["starts"][0];theta=np.arcsin(prm["sin_tilt"])
    w=initial(spec,des,theta,"mixed-kernels")
    f=Height(mat,w,spec,"mixed-kernels",theta)
    lo,hi=cfg["interval"]
    r=np.unique(np.r_[np.linspace(lo,hi,cfg["radii"]),m.cell_cuts(-4),mat.patch.grain()])
    r=r[(r>=lo)&(r<=hi)];p=np.linspace(0,2*PI,cfg["angles"],endpoint=False)
    aa,bb,cc=coefficients(r,f.jet(r,p))
    norm=np.mean(cc**2,axis=1)
    if np.min(norm)<=1e-22:raise FloatingPointError("degenerate physical inverse radial projection")
    k1=2*np.mean(cc*aa,axis=1)/norm;k0=2*np.mean(cc*bb,axis=1)/norm
    s1=CubicSpline(r,k1);s0=CubicSpline(r,k0)
    e,e1=mat.metric(r)
    # Exact linear RHS evaluated on its declared cubic coefficient table.
    ode=solve_ivp(lambda x,y:s1(x)*y+s0(x),(lo,hi),[e[0]],t_eval=r,rtol=2e-11,atol=1e-13,method="DOP853")
    if not ode.success or len(ode.t)!=len(r):raise FloatingPointError("radial inverse design did not finish")
    raw=ode.y[0]
    # Fixed C2 seam and positive squared slope target; the physical full
    # residual is charged at and away from both seams after this bounded design.
    left=weight(r,lo,lo+.008)[0];right=1-weight(r,hi-.008,hi)[0]
    bound=cfg["log_window"]
    delta=left*right*bound*np.tanh((raw-e)/(bound*(e-1+.002)))
    mat.delta=CubicSpline(r,delta,bc_type=((1,0.),(1,0.)))
    mat.metric_bounds=(lo,hi)
    ef,ep=mat.metric(r)
    debt=np.max(abs(aa+bb/ef[:,None]-ep[:,None]*cc/(2*ef[:,None])))
    asc=(np.asarray(r,dtype="<f8").tobytes()+np.asarray(mat.delta.c,dtype="<f8").tobytes()
         +np.asarray(mat.valleys,dtype="<f8").tobytes()+np.asarray([mat.patch.x0,mat.patch.width,mat.patch.amplitude],dtype="<f8").tobytes())
    from hashlib import sha256
    return dict(frozen_sha256=sha256(asc).hexdigest(),frozen_bytes=len(asc),min_projection_norm=float(norm.min()),
                raw_opposite_E_error=float(raw[-1]-e[-1]),raw_E_min=float(raw.min()),raw_E_max=float(raw.max()),
                fixed_log_slope_change=float(np.max(abs(delta))),full_design_darboux_peak=float(debt),
                representation="Actual R814 W and one frozen compactly spliced radial log-squared-slope spline; all stages use these same coefficients.")


def ring_knots(spec,mat,independent):
    n=spec["physical_radial"]*(2 if independent else 1)
    extra=m.cell_cuts(spec["dyadic_levels"])
    r=np.unique(np.r_[np.linspace(A,B,n+1),extra,mat.patch.grain(),mat.metric_bounds,
                 np.linspace(A,B,spec["cells"]+1),A+.009,B-.009])
    r=r[np.r_[True,np.diff(r)>5e-12]];r[-1]=B
    return r


def form(he,r,phi):
    u,p,q,P,Q,S=he.jet(r,phi);ee,ep=he.m.metric(np.asarray(r));E=ee[:,None];Ep=ep[:,None]
    rr=np.asarray(r)[:,None];c=1-p*p/E-(q/rr)**2
    if np.min(c)<=0 or not np.isfinite(c).all():raise FloatingPointError("nonpositive horizontal graph cosine squared")
    L=np.sqrt(E-p*p);Lr=(Ep/2-p*P)/L;Lp=-p*Q/L
    b1=-p*q/L;b1r=-(P*q+p*Q)/L+p*q*Lr/L**2;b2=rr*np.sqrt(E*c)/L
    om=(b1r-Lp)/b2
    aa,bb,cc=coefficients(r,(u,p,q,P,Q,S));D=aa+bb/E-.5*Ep*cc/E
    return L,Lr,om,c,D


def fourier(v):
    return np.fft.fft(v,axis=1)/v.shape[1]


class Development:
    def __init__(self,height,independent=True):
        self.he=height;self.theta=height.theta
        spec=height.spec;self.r=r=ring_knots(spec,height.m,independent)
        n=spec["physical_angles"]*(2 if independent else 1)
        phi=2*PI*np.arange(n)/n
        self.k=np.rint(np.fft.fftfreq(n)*n).astype(int)
        L,Lr,om,c,D=form(height,r,phi);self.min_chart=float(c.min())
        mid=(r[:-1]+r[1:])/2
        _,_,om_m,c_m,Dm=form(height,mid,phi)
        self.min_chart=min(self.min_chart,float(c_m.min()))
        h=np.diff(r)[:,None];da=h*(om[:-1]+4*om_m+om[1:])/6
        cumulative=np.r_[np.zeros((1,n)),np.cumsum(da,axis=0)]
        bo=phi+cumulative-cumulative[-1]
        inner0=np.arctan2(np.sin(phi),height.cos*np.cos(phi))
        bi=inner0+cumulative
        self.speed=P0=max(float(np.max(L)),1.)
        self.max_curvform=max(np.max(abs(D)/(r[:,None]*np.sqrt(height.m.metric(r)[0])[:,None]*c**1.5)),
                              np.max(abs(Dm)/(mid[:,None]*np.sqrt(height.m.metric(mid)[0])[:,None]*c_m**1.5)))
        self.max_D=max(float(np.max(abs(D))),float(np.max(abs(Dm))))
        def primitives(beta,rim,where):
            z=np.exp(1j*beta);vel=L*z;acc=(Lr+1j*L*om)*z
            interp=CubicHermiteSpline(r,fourier(vel),fourier(acc),axis=0).antiderivative()
            anchor=np.fft.fft(rim)/len(rim)-interp(where)
            return interp,anchor
        self.outer=primitives(bo,B*np.exp(1j*phi),B)
        innerrim=A*(height.cos*np.cos(phi)+1j*np.sin(phi))
        self.inner=primitives(bi,innerrim,A)
        outer_at_a=(self.outer[0](A)+self.outer[1]).sum()
        self.center=np.array([outer_at_a.real-innerrim[0].real,0.,float(height.paired(A,0.)[0])+A*height.sin])
        self.inner[1][0]+=self.center[0]
        self.splice=(A+.024,B-.024)
        low,high=self.splice;H0=1.875/(high-low);width=B-A
        cr=P0*np.pi*width+H0*np.pi*(P0*width**2+B*np.pi*width)
        cp=P0*width**2/2+B*np.pi*width
        M=self.max_curvform
        q=M*np.hypot(cr/np.sqrt(height.m.metric(r)[0].min()),cp/A)
        self.sampled_estimate=float(2*q+q*q)

    def read(self,r,phi):
        r,phi=np.broadcast_arrays(np.asarray(r),np.asarray(phi));shape=r.shape
        r=r.ravel();phi=phi.ravel();rr,ii=np.unique(r,return_inverse=True)
        exp=np.exp(1j*phi[:,None]*self.k[None,:]);g,gp,gpp=weight(r,*self.splice)
        def fill(pair):
            sp,cc=pair
            z=sp(rr)+cc;d=sp(rr,nu=1);dd=sp(rr,nu=2)
            def ev(c,k):return np.einsum("ij,ij->i",c[ii],exp*(1j*self.k)**k)
            return np.stack((ev(z,0),ev(d,0),ev(z,1),ev(dd,0),ev(d,1),ev(z,2)),axis=1)
        yi=fill(self.inner);yo=fill(self.outer);diff=yo-yi
        xyz=yi+g[:,None]*diff
        xyz[:,1]+=gp*diff[:,0]
        xyz[:,3]+=2*gp*diff[:,1]+gpp*diff[:,0]
        xyz[:,4]+=gp*diff[:,2]
        z=np.stack(self.he.paired(r,phi),axis=1)
        return np.stack((xyz.real,xyz.imag,z),axis=-1).reshape(shape+(6,3))

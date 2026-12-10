"""New R1511 locked-core / explicit oscillating right-tail transfer budget.
Only a linear-mode and finite first-field diagnostic: no full nonlinear cap
or all-frequency inverse is asserted. Numerical work runs only in Actions.
"""
import hashlib,json,math,os,time
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import least_squares

A=7/5
AA=math.sqrt(18/5)
T=23/20
R=1.425
RT=1.405
RL=.609
RC=.6145
DELTA=.0002
CENTERS=np.array([.6097,.6110,.6123,.6136])
WIDTH=.00055
OUT=Path(os.environ.get("LARGER_RESULT_DIR","result"))
OUT.mkdir(exist_ok=True)
START=time.perf_counter()

def step(x):
    x=np.asarray(x,float)
    s=np.zeros_like(x);ds=np.zeros_like(x)
    s[x>=1]=1
    good=(x>0)&(x<1)
    t=x[good]
    a=-1/t+1/(1-t)
    u=np.exp(-np.abs(a))
    z=np.where(a>=0,1/(1+u),u/(1+u))
    s[good]=z
    ds[good]=z*(1-z)*(1/t**2+1/(1-t)**2)
    return s,ds

def rounded_relu(x):
    x=np.asarray(x,float)
    v=np.maximum(x,0);d=(x>0).astype(float)
    m=np.abs(x)<DELTA
    z=x[m]/(DELTA/3)+3
    vv=np.zeros_like(z);dd=np.zeros_like(z)
    for k in range(7):
        t=np.maximum(z-k,0)
        vv+=(-1)**k*math.comb(6,k)*t**7
        dd+=(-1)**k*math.comb(6,k)*t**6
    v[m]=(DELTA/3)*vv/math.factorial(7)
    d[m]=dd/math.factorial(6)
    return v,d

def hump(r):
    val=np.zeros_like(r);der=np.zeros_like(r)
    for center,coef in [(.615,1),(.615+.96/2.68,-1),
                         (1.403-.96/2.68,-1),(1.403,1)]:
        v,d=rounded_relu(r-center);val+=2.68*coef*v;der+=2.68*coef*d
    # Outside support the exact expression is zero; remove cancellation only there.
    outside=(r<=.615-DELTA)|(r>=1.403+DELTA)
    val[outside]=0;der[outside]=0
    return val,der

qmin=AA-math.sqrt(AA*AA-A+T*T)
qmax=AA-math.sqrt(AA*AA-A)
qright=qmin+(qmax-qmin)/4
def radial_rhs(x,y):
    return [y[1],2*AA*y[1]+(x*x-A)*y[0]]
back=solve_ivp(radial_rhs,(T,-T),[1,qright],rtol=2e-13,atol=2e-15,dense_output=True,method="DOP853")
assert back.success
left=back.y[:,-1]
lam=.25/(math.exp(2*AA*T)*left[1])
forward=solve_ivp(radial_rhs,(-T,1.5),left,rtol=2e-13,atol=2e-15,dense_output=True,method="DOP853")
assert forward.success
xx=np.linspace(-T,1.5,16001)
rr,vv=forward.sol(xx)
assert np.all(np.diff(rr)>0)
x_of_r=CubicSpline(.6*rr,xx)

def core(r):
    x=x_of_r(np.asarray(r,float))
    r0,v=forward.sol(x)
    w=.48*lam*np.exp(-2*AA*x)*v
    k=(x*x-A)*r0/(.6*v*v)
    n=w/np.sqrt(1+w*w)
    nd=w*k/(1+w*w)**1.5
    return x,w,k,n,nd

def core_modes(x):
    r0,v=forward.sol(np.asarray(x,float))
    rp=.6*v
    rpp=.6*(2*AA*v+(np.asarray(x)**2-A)*r0)
    f2=np.exp(AA*x-x*x)
    p2=(AA-2*x)*f2
    d2=((AA-2*x)**2-2)*f2
    e3=np.exp(AA*x-1.5*x*x)
    f3=x*e3
    p3=(1+x*(AA-3*x))*e3
    d3=(2*(AA-3*x)+x*((AA-3*x)**2-3))*e3
    return np.stack([f2,f3]),np.stack([p2/rp,p3/rp]),np.stack([(d2-p2*rpp/rp)/rp**2,(d3-p3*rpp/rp)/rp**2])

def bumps(r):
    z=(np.asarray(r)[...,None]-CENTERS)/WIDTH
    h=np.maximum(1-z*z,0)
    b=h**6
    d=-12*z*h**5/WIDTH
    d[np.abs(z)>=1]=0
    return b,d

class Profile:
    def __init__(self,n0,base):
        self.n0=n0;self.base=base;self.L=n0*(R-RT)
        self.ell0=-n0**2.5+n0*n0*math.sin(2*math.pi*n0)
    def ell(self,n):
        e=-n**2.5+n*n*np.sin(2*np.pi*n)-self.ell0
        d=-2.5*n**1.5+2*n*np.sin(2*np.pi*n)+2*np.pi*n*n*np.cos(2*np.pi*n)
        return e,d
    def values(self,r,alpha=None):
        r=np.atleast_1d(r).astype(float)
        h,hd=hump(r)
        s,sd=step((r-.601)/.008);sd/= .008
        # The analytic core is used only on the support of (1-s).
        clipped=np.minimum(r,.609)
        _,w0,k0,n0,nd0=core(clipped)
        nu=(1-s)*n0+s*self.base+h
        nud=(1-s)*nd0+sd*(self.base-n0)+hd
        assert np.all(nu>0) and np.all(nu<1)
        lw=np.log(nu)-.5*np.log1p(-nu*nu)
        k=nud/(nu*(1-nu*nu))
        t,td=step((r-(1.403+DELTA))/(RT-(1.403+DELTA)))
        td/=RT-(1.403+DELTA)
        n=self.L/(R-r)
        el,ed=self.ell(n)
        lw+=t*el
        k+=td*el+t*ed*n*n/self.L
        if alpha is not None:
            b,d=bumps(r);lw+=b@alpha;k+=d@alpha
        w=np.exp(np.maximum(lw,-745))
        return w,k
    def natural(self,j,cut):
        m=j*j
        def rhs(n,y):
            r=R-self.L/n;rn=self.L/(n*n)
            _,ellp=self.ell(n)
            c=math.cos(y[0]);s=math.sin(y[0])
            return [ellp*(m*c*c/r-s*c)-rn*s*s,
                    rn*s*c+ellp*(m*s*c/r-s*s)]
        sol=solve_ivp(rhs,(cut,self.n0),[-np.pi/2,0],method="DOP853",
                      rtol=3e-11,atol=3e-12,max_step=.015,dense_output=True)
        assert sol.success
        return sol
    def propagate(self,j,start,end,initial,alpha=None,sens=False,dense=False):
        m=j*j
        def rhs(r,y):
            _,ks=self.values(r,alpha);k=float(ks[0])
            c=math.cos(y[0]);s=math.sin(y[0])
            angular=k*(m*c*c/r-s*c)-s*s
            amp=(1+m*k/r)*s*c-k*s*s
            if not sens:return [angular,amp]
            _,bd=bumps(np.array(r))
            fp=-2*m*k*s*c/r-k*(c*c-s*s)-2*s*c
            return np.r_[angular,amp,fp*y[2:]+bd*(m*c*c/r-s*c)]
        y=np.r_[initial,np.zeros(4)] if sens else np.asarray(initial)
        sol=solve_ivp(rhs,(start,end),y,method="DOP853",rtol=1e-10,atol=2e-11,
                      max_step=.00018 if abs(end-start)<.02 else .002,dense_output=dense)
        if not sol.success:raise RuntimeError(sol.message)
        return sol

def initial_data():
    f,p,_=core_modes(np.array(T))
    return [(math.atan2(p[i],f[i]),math.log(math.hypot(f[i],p[i]))) for i in range(2)]

def finite_first_field(r,w,k,fs,fps,epsilon,nq=192):
    q=2*np.pi*np.arange(nq)/nq
    er=np.stack([np.cos(q),np.sin(q),np.zeros(nq)],axis=-1)
    et=np.stack([-np.sin(q),np.cos(q),np.zeros(nq)],axis=-1)
    ez=np.array([0.,0.,1.])
    shape=(len(r),nq,3)
    XR=np.broadcast_to(er,shape).copy()+w[:,None,None]*ez
    XQ=r[:,None,None]*et
    XRR=(w*k)[:,None,None]*ez+np.zeros(shape)
    XRQ=np.broadcast_to(et,shape).copy()
    XQQ=-r[:,None,None]*er
    for i,j in enumerate([2,3]):
        f,fp=fs[i],fps[i]
        fpp=k*(j*j*f/r-fp)
        aa=w*(r*fp-j*j*f)/(j*j-1)
        ap=-w*fp
        app=-w*k*fp-w*fpp
        co=np.cos(j*q)[None,:,None];si=np.sin(j*q)[None,:,None]
        XR+=epsilon*(ap[:,None,None]*co*er-ap[:,None,None]*si*et/j+fp[:,None,None]*co*ez)
        XQ+=epsilon*(-(j-1/j)*aa[:,None,None]*si*er-j*f[:,None,None]*si*ez)
        XRR+=epsilon*(app[:,None,None]*co*er-app[:,None,None]*si*et/j+fpp[:,None,None]*co*ez)
        XRQ+=epsilon*(-(j-1/j)*ap[:,None,None]*si*er-j*fp[:,None,None]*si*ez)
        XQQ+=epsilon*(-(j*j-1)*aa[:,None,None]*co*er-(j-1/j)*aa[:,None,None]*si*et-j*j*f[:,None,None]*co*ez)
    E=np.einsum("...i,...i->...",XR,XR);F=np.einsum("...i,...i->...",XR,XQ);G=np.einsum("...i,...i->...",XQ,XQ)
    N=np.cross(XR,XQ);area=np.linalg.norm(N,axis=-1);N/=area[...,None]
    e=np.einsum("...i,...i->...",N,XRR);f=np.einsum("...i,...i->...",N,XRQ);g=np.einsum("...i,...i->...",N,XQQ)
    det=E*G-F*F
    trace=(G*e-2*F*f+E*g)/det
    gauss=(e*g-f*f)/det
    disc=np.sqrt(np.maximum(trace*trace-4*gauss,0))
    C=np.maximum(np.abs((trace+disc)/2),np.abs((trace-disc)/2))
    g0=1+w*w
    return dict(epsilon=epsilon,minimum_area=float(area.min()),
        sampled_max_abs_curvature=float(C.max()),
        radial_target_gram=[float(np.max(np.abs(E/g0[:,None]-1))),
                           float(np.max(np.abs(F)/(r*np.sqrt(g0))[:,None])),
                           float(np.max(np.abs(G/r[:,None]**2-1)))],
        angular_metric_ranges=[float(np.max(np.ptp(E,axis=1)/g0)),
                               float(np.max(np.ptp(F,axis=1)/(r*np.sqrt(g0)))),
                               float(np.max(np.ptp(G,axis=1)/r**2))])

def run_case(n0,base):
    profile=Profile(n0,base)
    natural=[];outer=[];core_out=[]
    data=initial_data()
    for i,j in enumerate([2,3]):
        n7=profile.natural(j,7);n9=profile.natural(j,9)
        ang=float(n9.y[0,-1])
        natural.append(dict(j=j,cut7_angle=float(n7.y[0,-1]),cut9_angle=ang,
            projective_cut_difference=abs(math.sin(ang-n7.y[0,-1]))))
        outer.append(profile.propagate(j,RT,RC,[ang,0],dense=True))
        core_out.append(profile.propagate(j,.6,RL,data[i],dense=True))
    targets=np.array([s.y[0,-1] for s in core_out])
    tail_rows=[]
    seeds=[[0.,0.,0.,0.],[6.,-6.,6.,-6.],[-6.,6.,-6.,6.]]
    for word,seed in enumerate(seeds):
        try:
            cache={}
            def calc(alpha):
                key=tuple(alpha)
                if cache.get("key")==key:return cache["res"],cache["jac"],cache["sol"]
                sols=[profile.propagate(j,RC,RL,outer[i].y[:,-1],alpha,sens=True)
                      for i,j in enumerate([2,3])]
                dif=np.array([s.y[0,-1] for s in sols])-targets
                res=np.r_[np.sin(dif),1e-8*alpha]
                jac=np.vstack([np.array([s.y[2:,-1] for s in sols])*np.cos(dif)[:,None],1e-8*np.eye(4)])
                cache.update(key=key,res=res,jac=jac,sol=sols)
                return res,jac,sols
            fit=least_squares(lambda p:calc(p)[0],seed,jac=lambda p:calc(p)[1],
                bounds=(-10,10),max_nfev=100,ftol=2e-11,xtol=2e-11,gtol=2e-11)
            alpha=fit.x
            sols=[profile.propagate(j,RC,RL,outer[i].y[:,-1],alpha,dense=True)
                  for i,j in enumerate([2,3])]
            mismatch=[abs(math.sin(sols[i].y[0,-1]-targets[i])) for i in range(2)]
            r=np.unique(np.r_[np.linspace(.6,RL,181),np.linspace(RL,RC,221),
                               np.linspace(RC,1.4027,1101),np.linspace(1.4027,RT,341)])
            fs=[];fps=[];logmaximum=[]
            for i in range(2):
                y=np.empty((2,len(r)))
                lo=r<RL;mid=(r>=RL)&(r<RC);hi=r>=RC
                y[:,lo]=core_out[i].sol(r[lo])
                scale=core_out[i].y[1,-1]-sols[i].y[1,-1]
                orient=math.cos(core_out[i].y[0,-1]-sols[i].y[0,-1])
                y[:,mid]=sols[i].sol(r[mid]);y[:,hi]=outer[i].sol(r[hi])
                y[1,~lo]+=scale
                logmaximum.append(float(y[1].max()))
                if y[1].max()>200:raise ArithmeticError("Mode norm exceeds exp(200); double-precision geometry is outside this word domain; log norm="+str(float(y[1].max())))
                vals=np.exp(y[1]);sg=np.ones(len(r));sg[~lo]=orient
                fs.append(vals*np.cos(y[0])*sg);fps.append(vals*np.sin(y[0])*sg)
            fs=np.array(fs);fps=np.array(fps)
            w,k=profile.values(r,alpha);fpp=np.stack([k*(j*j*fs[i]/r-fps[i]) for i,j in enumerate([2,3])])
            cn=np.arange(n0,9.000001,.002)
            rn=R-profile.L/cn
            wt,kt=profile.values(rn,alpha)
            nr=np.r_[r,rn];ww=np.r_[w,wt];kk=np.r_[k,kt]
            curvature=np.abs(ww*kk)/(1+ww*ww)**1.5
            parallel=ww/np.sqrt(1+ww*ww)/nr
            row=dict(seed=seed,alpha=alpha.tolist(),nfev=int(fit.nfev),status=int(fit.status),
                projective_residual=mismatch,
                actual_fixed_core_cauchy_seam_relative=mismatch,
                mode_max_abs=[float(np.max(np.abs(fs[i]))) for i in range(2)],
                mode_max_abs_radial_derivative=[float(np.max(np.abs(fps[i]))) for i in range(2)],
                mode_max_abs_second_radial_derivative=[float(np.max(np.abs(fpp[i]))) for i in range(2)],
                log_amplitude_max=logmaximum,
                sampled_reference_meridian_curvature=float(curvature.max()),
                sampled_reference_parallel_curvature=float(parallel.max()),
                outer_counterphase_height_derivative=float(np.max(np.abs(1.82*fs[0]+1.792*fs[1]))),
                finite_first_field=[finite_first_field(r,w,k,fs,fps,ep) for ep in [-.01,-.03,-.06,-.1]],
                scope="Two low modes only. A nonzero reported seam is retained. Finite first fields are not nonlinear isometries. No closed reach or completion is claimed.")
            np.savez_compressed(OUT/f"n{n0}-b{base:g}-word{word}-original.npz",
                r=r,w=w,k=k,f=fs,fp=fps,alpha=alpha,
                core_radius=.6*left[0],core_initial_data=np.array(data),
                natural_tail_cut=np.array(natural,dtype=object))
            tail_rows.append(row)
            print("ACTUAL_WORD",json.dumps(dict(n0=n0,base=base,**row),allow_nan=False),flush=True)
        except Exception as exc:
            failure=dict(seed=seed,natural_failure=dict(type=type(exc).__name__,message=str(exc)))
            tail_rows.append(failure)
            print("ACTUAL_WORD_FAILURE",json.dumps(dict(n0=n0,base=base,**failure)),flush=True)
    return dict(n0=n0,baseline_normal_slope=base,natural=natural,words=tail_rows)

case=os.environ.get("SCIENCE_INPUT","n4-b10")
n0=int(case.split("-")[0][1:]);base=10.**(-int(case.split("-")[1][1:]))
report=dict(input=case,source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    frozen_core=dict(A=A,a=AA,T=T,q_fraction=.25,right_physical_radius=.6,
        physical_slope_scale=.48,left_normalized_slope=.25,lambda_value=lam,
        left_physical_radius=float(.6*left[0]),right_q=qright),
    right_profile_definition="Positive analytic core; C-infinity normal-slope blend; explicit C5 rounded trapezoid; four C5 log-slope controls; explicit infinitely oscillating positive tail exp(-n^(5/2)+n^2 sin(2*pi*n)), n=n0*.02/(1.425-r).",
    scope="New explicit physical right profile attached to the locked compact core. No left tail or full annular inverse is supplied by this budget.")
try:
    report["result"]=run_case(n0,base)
except Exception as exc:
    report["natural_failure"]=dict(type=type(exc).__name__,message=str(exc))
    raise
finally:
    report["wall_seconds"]=time.perf_counter()-START
    path=OUT/"complete-original-return.json"
    path.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    print("ORIGINAL_RECEIPT",json.dumps(dict(bytes=path.stat().st_size,sha256=hashlib.sha256(path.read_bytes()).hexdigest(),wall_seconds=report["wall_seconds"])),flush=True)

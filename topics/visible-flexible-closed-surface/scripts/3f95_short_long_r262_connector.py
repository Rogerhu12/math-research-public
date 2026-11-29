"""Fit the W585 long physical rim to the real R262 raw pre-cut prefix.

This finite starting problem uses the uncorrected common-cut source before
its correction window. The zero controls keep its complete physical right
two-jet. Old C+W and the three certified 5778 meshes belong to R262.
"""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
from types import SimpleNamespace
for key in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):
    os.environ[key]="1"
import numpy as np
from scipy.linalg import solveh_banded,LinAlgError

HERE=Path(__file__).resolve().parent

def mod(name):
    spec=importlib.util.spec_from_file_location(name,HERE/(name+".py"))
    m=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m

base=mod("3f95_short_curvature_bridge")
band=mod("3f95_short_banded_bridge")
native=mod("3f95_short_long_r262_window")
joint=native.load_source()
KEYS=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))


def trans(t,a):
    if a==0:return 1-10*t**3+15*t**4-6*t**5
    if a==1:return -30*t*t+60*t**3-30*t**4
    return -60*t+180*t*t-120*t**3


def harmonics(pva,u,modes):
    axes,orders=np.asarray(modes).T
    w=np.ones(len(u))/(len(u)-1)
    w[[0,-1]]*=.5
    basis=np.cos(u[:,None]*orders-(axes==1)*np.pi/2)
    basis*=np.where(orders==0,1,2)[None,:]*w[:,None]
    return np.array([[(p[:,axis]*basis[:,i]).sum() for i,axis in enumerate(axes)] for p in pva])


class Setup:
    def __init__(self,o):
        meta=json.loads(native.META.read_text())
        bridge=json.loads(native.BRIDGE.read_text())
        if hashlib.sha256(native.BRIDGE.read_bytes()).hexdigest()!=meta["bridge_parameter_certificate_sha256"]:
            raise ValueError("Wrong physical M12 root metric")
        class PreCut(joint.CommonCutSource):
            def __init__(self):
                joint.ad.base.Source.__init__(self,o.data,native.META)
                self.metric=joint.ExactMetric(meta,bridge,self.end)
        self.src=PreCut()
        if not(0<=o.start<o.end<float(self.src.common_start/self.src.metric.lam)):
            raise ValueError("Window exceeds true uncorrected native prefix")
        self.s0,self.s1=o.start,o.end
        ring=json.loads(o.ring.read_text())
        if not ring.get("projected"):raise ValueError("Expected full reflection-projected W585 ring")
        self.ring_sha=hashlib.sha256(o.ring.read_bytes()).hexdigest()
        self.f,self.p,self.mu2=ring["f"],ring["p"],ring["mu2"]
        f0,self.p0,self.c0=np.asarray(self.src.metric.profile(np.array([self.s0],dtype=joint.LD)),float)[:,0]
        self.scale=self.f/f0
        self.L=self.scale*(self.s1-self.s0)
        self.height,self.width,self.rate=o.shift,o.width,o.decay
        if not 0<self.width<=self.L:raise ValueError("The metric entrance window must end before the native outlet")
        self.modes=[(axis,3*j) for j in range(o.inlet_modes+1) for axis in range(3) if axis!=1 or j]
        rows=np.asarray(ring["rows"],float)
        rows=rows[rows[:,0]<=np.pi/3+1e-12]
        u=rows[:,0]
        if abs(u[-1]-np.pi/3)>1e-11 or np.max(abs(np.diff(u)-u[1]))>1e-11:
            raise ValueError("Expected all equally spaced half-sector physical rows")
        q,b=rows[:,14],rows[:,13]
        ell=b*b/q-self.mu2*q
        left=[base.rotate_to_cyl(v,u) for v in (rows[:,1:4],rows[:,4:7],ell[:,None]*rows[:,10:13])]
        right=self.point(self.s0,u)
        self.left_coef=harmonics(left,u,self.modes)
        self.native_coef=harmonics([right[i] for i in (0,1,3)],u,self.modes)
        self.diff=self.left_coef-self.native_coef

    def point(self,s,u):
        jets=self.src.point(joint.LD(s)/self.src.metric.total,np.asarray(u,dtype=joint.LD))
        for i,(a,_) in enumerate(KEYS):
            jets[i]=self.scale**(1-a)*base.rotate_to_cyl(jets[i],u)
        jets[0,:,2]+=self.height
        return jets

    def native_entrance(self,u):
        """All nine physical mixed jets by exact chain rules in the native angular chart."""
        u=np.asarray(u,dtype=joint.LD)
        s=joint.LD(self.s0)*self.src.metric.lam
        e,ep,epp=self.src.chart_all(s)
        psi=u.copy()
        for _ in range(12):psi-=(psi-e*np.sin(3*psi)/3-u)/(1-e*np.cos(3*psi))
        if np.max(abs(psi-e*np.sin(3*psi)/3-u))>joint.LD("2e-17"):
            raise ArithmeticError("Native material inverse residual")
        cell=min(max(0,int(np.searchsorted(self.src.mesh,s,side="right")-1)),len(self.src.h)-1)
        c,dc=self.src.coefficients(cell,s)
        power=self.src.power[cell]
        t=(s-self.src.mesh[cell])/self.src.h[cell]
        dd=20*power[5]
        for m in range(4,1,-1):dd=dd*t+m*(m-1)*power[m]
        dd/=self.src.h[cell]**2
        M=self.src.M
        modes=3*np.arange(1,M+1)
        plane_orders=np.r_[1,1+modes,1-modes]
        plane_phase=np.exp(1j*psi[:,None]*plane_orders)
        vert_phase=np.exp(1j*psi[:,None]*modes)
        def derivatives(row,degree):
            # Planar coordinates are e^(i psi)*(R+iT).
            cc=np.r_[row[0],(row[1:M+1]+row[M+1:2*M+1])/2,
                     (row[1:M+1]-row[M+1:2*M+1])/2]
            out=[]
            for b in range(degree+1):
                plane=plane_phase@(((1j*plane_orders)**b)*cc)
                zz=(vert_phase@(((1j*modes)**b)*row[2*M+1:3*M+1])).real
                if not b:zz+=row[-1]
                out.append(np.stack((plane.real,plane.imag,zz),axis=-1))
            return out
        X=derivatives(c,4)
        Xs=derivatives(dc,3)
        Xss=derivatives(dd,2)
        sn,cs=np.sin(3*psi),np.cos(3*psi)
        # Scalar triples store value, first, second ordinary psi derivatives.
        SJ=np.stack((sn,3*cs,-9*sn))
        CJ=np.stack((cs,-3*sn,-9*cs))
        rho=-e*CJ
        rho[0]+=1
        def prod(x,y):
            return np.stack((x[0]*y[0],x[1]*y[0]+x[0]*y[1],
                             x[2]*y[0]+2*x[1]*y[1]+x[0]*y[2]))
        rc=1/rho[0]
        inv=np.stack((rc,-rho[1]*rc**2,2*rho[1]**2*rc**3-rho[2]*rc**2))
        ps=prod(ep*SJ/3,inv)
        uss=-epp*SJ/3
        usp=-ep*CJ
        upp=3*e*SJ
        p2=prod(ps,ps)
        pss=-prod(uss+2*prod(usp,ps)+prod(upp,p2),inv)
        pos=np.asarray(X[:3])
        vel=np.asarray(Xs[:3])+prod(ps[:,:,None],np.asarray(X[1:4]))
        acc=(np.asarray(Xss[:3])+2*prod(ps[:,:,None],np.asarray(Xs[1:4]))
             +prod(p2[:,:,None],np.asarray(X[2:5]))+prod(pss[:,:,None],np.asarray(X[1:4])))
        table=np.empty((3,3,len(u),3))
        for a,jets in enumerate((pos,vel,acc)):
            factor=self.scale**(1-a)*self.src.metric.lam**a
            mapped=(jets[0],rc[:,None]*jets[1],
                    rc[:,None]**2*jets[2]-(upp[0]*rc**3)[:,None]*jets[1])
            for b,vec in enumerate(mapped):table[a,b]=factor*base.rotate_to_cyl(vec,u)
        table[0,0,:,2]+=self.height
        # The six actually prescribed traces have the original direct evaluator
        # as a separate implementation of the same physical chain rule.
        raw=self.point(self.s0,u)
        error=max(float(abs(table[a,b]-z).max()) for (a,b),z in zip(KEYS,raw))
        if error>5e-10:raise ArithmeticError(f"Native analytic six-jet disagreement: {error}")
        return table

    def target(self,t):
        s=self.s0+(self.s1-self.s0)*t
        f=np.asarray(self.src.metric.profile(np.asarray(s,dtype=joint.LD))[0],float)*self.scale
        x=t*self.L
        f+=(trans(np.minimum(x/self.width,1),0)*
            ((self.p-self.p0)*x+(self.mu2*self.f-self.c0/self.scale)*x*x/2))
        return np.stack((np.ones_like(f),f*f),axis=1)


class Connector(base.Field):
    def __init__(self,setup,t,u,spans,modes):
        self.t,self.u=t,u
        self.shape=(len(t),len(u))
        self.operator=False
        self.base,self.factors={},{}
        channels=[(axis,j*3) for j in range(modes+1) for axis in range(3) if axis!=1 or j]
        self.nn=base.radial(t,spans,0).shape[1]*len(channels)
        L=setup.L
        physical=np.stack([setup.point(setup.s0+(setup.s1-setup.s0)*tt,u) for tt in t])
        d=setup.diff
        rates=setup.rate*L*np.asarray(setup.modes)[:,1]
        b=d[1]*L+rates*d[0]
        c=d[2]*L*L+2*rates*L*d[1]+rates*rates*d[0]
        z=t[:,None]
        v=d[0]+z*b+z*z*c/2
        vp=b+z*c
        e=np.exp(-z*rates)
        h,hp,hpp=(trans(z,j) for j in range(3))
        field=(e*h*v,e*(hp*v+h*(vp-v*rates))/L,
               e*(hpp*v+2*hp*(vp-v*rates)+h*(c-2*rates*vp+rates*rates*v))/L**2)
        trace=setup.native_entrance(u)
        # The short physical Hermite packet removes the whole original angular
        # remainder, including any high mode not retained in the decaying lift.
        # Consequently the actual inlet field is exactly the fixed Fourier
        # representation of the projected ring and the outlet is the native map.
        cap=.095
        for i,(a,b) in enumerate(KEYS):
            ang=base.angular(setup.modes,u,b)
            lift=np.einsum("tk,uck->tuc",field[a],ang,optimize=True)
            native_hat=np.einsum("jk,uck->juc",setup.native_coef,ang,optimize=True)
            remainder=native_hat-trace[:,b]
            short=base.upper.polynomials(np.minimum(t/cap,1),a)[:,:3]*cap**(np.arange(3)-a)
            short[t>=cap]=0
            lift+=np.einsum("tr,ruc->tuc",short,remainder*L**np.arange(3)[:,None,None])/L**a
            self.base[a,b]=(physical[:,i]+lift).reshape(-1,3)
            self.factors[a,b]=(base.radial(t,spans,a)/L**a,base.angular(channels,u,b))


def solve(o):
    cfg=Setup(o)
    def make(nr,nu,shift):
        t=np.r_[0,(np.arange(nr)+shift)/nr,1]
        u=(np.arange(nu)+shift)*np.pi/(3*nu)
        return Connector(cfg,t,u,o.spans,o.modes),cfg.target(t)
    train,trg=make(o.radial,o.angles,.5)
    test,tst=make(o.radial+13,o.angles+17,.287)
    x=np.zeros(train.nn)
    identity=[o.start,o.end,o.width,o.shift,o.decay,o.inlet_modes]
    if o.seed:
        with np.load(o.seed,allow_pickle=False) as z:
            if str(z["ring_sha"])!=cfg.ring_sha or not np.array_equal(z["input"],identity):
                raise ValueError("Different source, metric or radial lift")
            rs,rm=int(z["spans"]),int(z["modes"])
            t=np.linspace(0,1,8*max(rs,o.spans)+1)
            v=base.radial(t,rs,0)@z["x"].reshape(rs-1,-1)
        nc=3*o.modes+2
        cnt=min(nc,v.shape[1])
        coeff=x.reshape(o.spans-1,nc)
        coeff[:,:cnt]=np.linalg.lstsq(base.radial(t,o.spans,0),v[:,:cnt],rcond=None)[0]
    ctrl=SimpleNamespace(peak_weight=o.weight,kappa=o.kappa,kw=o.kw,support=-1e3,sw=0.)
    damping=o.damping
    for step in range(o.steps+1):
        _,obs=band.objective(test,x,tst,np.ones(test.shape),ctrl)
        print(json.dumps(dict(step=step,**obs)),flush=True)
        np.savez_compressed(o.output,x=x,spans=o.spans,modes=o.modes,ring_sha=cfg.ring_sha,
                            input=identity,length=cfg.L,scale=cfg.scale)
        if step==o.steps:break
        H,g,w=band.normal_system(train,x,trg,ctrl)
        loss,_=band.objective(train,x,trg,w,ctrl)
        ok=False
        for _ in range(6):
            A=H.copy()
            A[0]+=damping*np.maximum(H[0],1e-4)
            try:delta=solveh_banded(A,-g,lower=True,check_finite=False)
            except LinAlgError:
                damping*=8
                continue
            for fraction in (1,.5,.25,.125,.0625):
                y=x+fraction*delta
                after,_=band.objective(train,y,trg,w,ctrl)
                if after<loss:
                    x=y
                    ok=True
                    damping=max(1e-9,damping*.4)
                    break
            if ok:break
            damping*=8
        if not ok:break


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for key in ("ring","data","output"):p.add_argument("--"+key,type=Path,required=True)
    p.add_argument("--seed",type=Path)
    for key,v in (("start",.77),("end",1.24),("shift",-.04),("width",.30),("decay",1.2),
                  ("kw",.02),("kappa",8.25),("weight",4.),("damping",.001)):
        p.add_argument("--"+key,type=float,default=v)
    for key,v in (("spans",14),("modes",10),("inlet-modes",200),("radial",51),("angles",61),("steps",30)):
        p.add_argument("--"+key,type=int,default=v)
    solve(p.parse_args())

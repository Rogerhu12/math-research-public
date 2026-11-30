"""Direct whole-shoulder E/F/G least squares, with actual core and cap two-jets.

Unlike the native marching formulation, all three Cartesian coefficient fields
are independent unknowns. The metric, material chart, entire material core and
native cap boundary are fixed throughout this solve. Numerical samples here
are explicitly not continuous certificates or an exact-existence proof.
"""
import os
for name in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):
    os.environ[name]="1"
import argparse, hashlib, json, math, sys, time
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import LinearOperator,lsmr
from numpy.polynomial.legendre import leggauss

ROOT=Path(__file__).resolve().parents[2]
sys.path[:0]=[str(ROOT/"resume_605683e0/q20"),str(ROOT)]
from smallcut_c2_representative import SharedJetQuintic
from family import Prefix
from representation import read_field
from regular_cap_factory import FIXED_R052_W030 as DISK
from regular_tensor_cap import accumulate,jacobi,F,endpoint,target

def digest(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def emit(value):print(json.dumps(value,allow_nan=False),flush=True)
def write(path,value):Path(path).write_text(json.dumps(value,indent=2,allow_nan=False)+"\n")

class Fourier:
    def __init__(self,odd,even,N):
        self.odd=np.asarray(odd,int);self.even=np.asarray(even,int)
        self.no=len(odd);self.iz=2*self.no;self.n=self.iz+1+len(even);self.N=N
        if max(max(odd),max(even))>=N//2:raise ValueError("Angular Nyquist insufficient")
        self.psi=2*np.pi*np.arange(N)/N
        self.axes=[np.zeros(self.no,int),np.ones(self.no,int),np.full(1+len(even),2,int)]
    def eval(self,c,d=0):
        # c[radial,coefficient]
        ft=np.zeros((len(c),3,self.N//2+1),complex)
        ft[:,0,self.odd]=c[:,:self.no]/2
        ft[:,1,self.odd]=-1j*c[:,self.no:self.iz]/2
        ft[:,2,0]=c[:,self.iz]
        ft[:,2,self.even]=c[:,self.iz+1:]/2
        if d:ft*=((1j*np.arange(self.N//2+1))**d)[None,None,:]
        return (np.fft.irfft(ft,n=self.N,axis=2)*self.N).transpose(0,2,1)
    def adjoint(self,z,d=0):
        ft=np.fft.rfft(z,axis=1)
        if d:ft*=((-1j*np.arange(self.N//2+1))**d)[None,:,None]
        return np.concatenate((ft[:,self.odd,0].real,-ft[:,self.odd,1].imag,
              ft[:,0:1,2].real,ft[:,self.even,2].real),axis=1)
    def bases(self):
        return [(np.cos(np.outer(self.odd,self.psi)),
                 -self.odd[:,None]*np.sin(np.outer(self.odd,self.psi))),
                (np.sin(np.outer(self.odd,self.psi)),
                 self.odd[:,None]*np.cos(np.outer(self.odd,self.psi))),
                (np.r_[np.ones((1,self.N)),np.cos(np.outer(self.even,self.psi))],
                 np.r_[np.zeros((1,self.N)),-self.even[:,None]*np.sin(np.outer(self.even,self.psi))])]

def raw_cap_polynomials(tensor,capstate,basis):
    q,rate,acc=target(tensor,radius=DISK.radius)
    with np.load(capstate) as z:
        if z["metric"].item()!=DISK.sha256:raise ValueError("Wrong native cap metric")
        b=z["b"];H=z["H"]
    with np.load(basis) as z:
        if z["tensor"].item()!=digest(tensor) or z["cap_state"].item()!=digest(capstate):
            raise ValueError("Native polynomial basis does not belong to this whole field")
        fit=z["fit"];modes=z["odd"];align=z["align"]
    ret={};R,W=F(DISK.radius),F(DISK.slope)
    for axis in range(2):
        for j,m0 in enumerate(modes):
            m=int(m0);row=[];ret[axis,m]=row
            if m==1:accumulate(row,1,int(align[axis])*R)
            for k,value in enumerate(fit[axis,j]):
                if value:jacobi(row,m,k,F(value))
    for j,Hm in enumerate(H):
        m=2*j;row=[];ret[2,m]=row
        if j==0:
            accumulate(row,0,q[2,0][0]+R*W*Q(11,16))
            for p,value in ((2,Q(15,16)),(4,Q(-5,16)),(6,Q(1,16))):
                accumulate(row,p,-R*W*value)
        if Hm:accumulate(row,m,-F(Hm))
        for k,value in enumerate(b[j]):
            if value:jacobi(row,m,k,-F(float(value)*math.sqrt(m+2*k+1)),True)
    return ret,rate,acc,float(H[0])

class Whole:
    def __init__(self,args):
        self.args=args;self.prefix=Prefix(args.tensor);z=self.prefix.data
        self.meta,self.obj,self.flow,self.sol,self.core=read_field(args.source.resolve(),args.packet)
        if digest(args.tensor)!=json.loads(args.provenance.read_text())["tensor_sha256"]:
            raise ValueError("Different exact whole field")
        polys,rate,acc,self.cap_H0=raw_cap_polynomials(args.tensor,args.capstate,args.basis)
        # The native cap contains genuine vertical modes beyond the shoulder's
        # original velocity truncation. Extend the correction space; never drop them.
        old_even=len(z["even"]);last=max(int(np.max(z["even"])),args.frequency+1,
                                       max(m for (axis,m),row in polys.items() if axis==2 and any(row)))
        last+=last%2
        z["even"]=np.arange(2,last+1,2)
        added=len(z["even"])-old_even
        if added:
            z["jets"]=np.pad(z["jets"],((0,0),(0,added),(0,0)))
            z["core_projection"]=np.pad(z["core_projection"],(0,added))
        self.prefix.P=z["core_projection"]
        self.rep=SharedJetQuintic(z["knots"],z["jets"]);self.alpha=self.prefix.amplitude;self.remcache={}
        self.odd=z["odd"].astype(int);self.even=z["even"].astype(int)
        self.no=len(self.odd);self.iz=2*self.no;self.n=self.rep.jets.shape[1]
        self.end=self.prefix.end;self.lift_start=.7*self.end;self.lift_width=self.end-self.lift_start
        self.lift_poly=np.array([[0,0,0,10,-15,6],
                                [0,0,0,-4,7,-3],
                                [0,0,0,.5,-1,.5]],float)
        tags=[(0,int(m))for m in self.odd]+[(1,int(m))for m in self.odd]+[(2,0)]+[(2,int(m))for m in self.even]
        wanted=np.zeros((3,self.n))
        for j,tag in enumerate(tags):
            e=endpoint(polys.get(tag,[]));v,vr,vrr=e[0],e[1]/F(DISK.radius),e[2]/F(DISK.radius)**2
            wanted[:,j]=float(v),float(vr*rate),float(vrr*rate**2+vr*acc)
        missing=[tag for tag,row in polys.items()if tag not in tags and any(row)]
        if missing:raise ValueError(("Cap modes outside whole tensor",missing))
        self.rim=wanted;self.boundary_delta=wanted-self.rep.jets[:,:,-1]
        if np.any(self.alpha.jets[...,-1]):raise ValueError("Material remainder at cut")
        # Fixed correction subset. Higher original coefficients remain in full.
        self.keep=np.r_[np.flatnonzero(self.odd<=args.frequency),
                        self.no+np.flatnonzero(self.odd<=args.frequency),
                        self.iz,self.iz+1+np.flatnonzero(self.even<=args.frequency+1)].astype(int)
        self.codd=self.odd[self.odd<=args.frequency];self.ceven=self.even[self.even<=args.frequency+1]
        self.nc=len(self.keep)
        essential=np.unique(np.r_[0.,self.end,self.flow.breaks,self.flow.spline.x*self.end,
                                  .5*self.flow.prefix_end,.9*self.flow.prefix_end,.75*self.end,self.lift_start])
        essential=essential[(essential>=0)&(essential<=self.end)]
        # These are correction-basis knots, not physical metric breakpoints.
        merged=[float(essential[0])]
        for x in essential[1:]:
            if x-merged[-1]<=64*np.spacing(max(1.,abs(float(x)))):
                if abs(x-self.end)<abs(merged[-1]-self.end):merged[-1]=float(x)
            else:merged.append(float(x))
        essential=np.asarray(merged)
        essential[0]=0.;essential[-1]=self.end
        raw=np.linspace(0,self.end,args.spans+1)
        sep=self.end/args.spans*.18
        raw=raw[np.min(abs(raw[:,None]-essential[None,:]),axis=1)>sep]
        self.breaks=np.sort(np.r_[essential,raw])
        if np.min(np.diff(self.breaks))<1e-9:raise ValueError("Degenerate physical cell")
        self.t=np.r_[np.repeat(0.,6),np.repeat(self.breaks[1:-1],3),np.repeat(self.end,6)]
        self.nb=len(self.t)-6
        self.basis=BSpline(self.t,np.eye(self.nb),5,extrapolate=False)
        self.free=np.arange(3,self.nb-3)
        self.c=np.zeros((len(self.free),self.nc))
    def fixed_lift(self,s,d=0):
        s=np.asarray(s,float);t=np.clip((s-self.lift_start)/self.lift_width,0,1)
        out=np.zeros((len(s),self.n))
        for j,c in enumerate(self.lift_poly):
            p=np.polynomial.polynomial.polyder(c,d)
            weight=np.polynomial.polynomial.polyval(t,p)*self.lift_width**(j-d)
            weight=np.where(s>=self.lift_start,weight,0.)
            out+=weight[:,None]*self.boundary_delta[j][None,:]
        return out
    def rem(self,ff,d):
        key=(ff.N,d)
        if key in self.remcache:return self.remcache[key]
        u=ff.psi-self.prefix.E0*np.sin(2*ff.psi)/2
        exact=self.prefix.curve.evaluate(u)
        rho=1-self.prefix.E0*np.cos(2*ff.psi);rp=2*self.prefix.E0*np.sin(2*ff.psi)
        field=(exact["F"],exact["Ft"]*rho[:,None],
               exact["Ftt"]*rho[:,None]**2+exact["Ft"]*rp[:,None])[d]
        value=field-ff.eval(self.prefix.P[None,:],d)[0]
        self.remcache[key]=value
        return value
    def evaluate(self,s,N,twojet=False,c=None):
        if c is None:c=self.c
        s=np.asarray(s,float);ff=Fourier(self.odd,self.even,N)
        cg=Fourier(self.codd,self.ceven,N)
        out=[]
        for dr,da in ([(0,0),(1,0),(2,0),(0,1),(0,2),(1,1)]if twojet else[(1,0),(0,1)]):
            val=ff.eval(self.rep(s,dr).T+self.fixed_lift(s,dr),da)
            val+=cg.eval(self.basis(s,dr)[:,self.free]@c,da)
            val+=self.alpha(s,dr)[0,:,None,None]*self.rem(ff,da)[None,:,:]
            out.append(val)
        return out
    def export(self,out,iteration):
        x=np.unique(np.r_[self.rep.x,self.breaks,self.lift_start])
        jets=[]
        for d in range(3):
            a=self.rep(x,d).T+self.fixed_lift(x,d)
            a[:,self.keep]+=self.basis(x,d)[:,self.free]@self.c
            jets.append(a.T)
        jets=np.asarray(jets)
        jets[:,:,0]=self.rep.jets[:,:,0]
        jets[:,:,-1]=self.rim
        data=dict(self.prefix.data);data.update(knots=x,jets=jets,
             alpha_jets=np.asarray([self.alpha(x,d)for d in range(3)]),
             radius_jets=np.asarray(self.flow.profile(x))[:,None,:])
        path=out/"corrected-tensor.npz";np.savez_compressed(path,**data)
        with np.load(self.args.basis) as z:base={k:z[k]for k in z.files}
        base["tensor"]=digest(path);np.savez_compressed(out/"corrected-cap-basis.npz",**base)
        np.savez_compressed(out/"direct-correction.npz",breaks=self.breaks,bspline_knots=self.t,
             free=self.free,keep=self.keep,coeff=self.c,boundary_delta=self.boundary_delta,
             original_tensor=digest(self.args.tensor),iteration=iteration)
        return digest(path)

class Residual:
    def __init__(self,whole,N,gl,irls=None):
        self.q=whole;self.ff=Fourier(whole.codd,whole.ceven,N)
        x,w=leggauss(gl);lo=whole.breaks[:-1];hi=whole.breaks[1:]
        self.s=((lo[:,None]+hi[:,None])/2+(hi-lo)[:,None]*x/2).ravel()
        wr=((hi-lo)[:,None]*w/2).ravel()/whole.end
        self.weight=np.sqrt(wr[:,None]/N)*np.ones((1,N))
        self.B0=csr_matrix(whole.basis(self.s,0)[:,whole.free])
        self.B1=csr_matrix(whole.basis(self.s,1)[:,whole.free])
        self.baseXs,self.baseXp=whole.evaluate(self.s,N,c=np.zeros_like(whole.c))
        geo=whole.flow.geo(self.s,N)
        self.v=geo["v"];self.ar=geo["rho"]*whole.flow.profile(self.s)[0][:,None]
        self.bases=self.ff.bases();self.shape=(len(self.s),N)
        self.scale=np.ones_like(whole.c)
        self.r0=None
    def fields(self,c):
        Xs=self.baseXs+self.ff.eval(self.B1@c)
        Xp=self.baseXp+self.ff.eval(self.B0@c,1)
        A=Xs-self.v[:,:,None]*Xp;B=Xp/self.ar[:,:,None]
        return A,B
    def residual(self,c,cache=False):
        A,B=self.fields(c)
        e=np.sum(A*A,axis=2)-1;f=np.sum(A*B,axis=2);h=np.sum(B*B,axis=2)-1
        r=np.stack((e,np.sqrt(2)*f,h),axis=-1)*self.weight[:,:,None]
        if cache:self.A,self.B,self.e,self.f,self.h=A,B,e,f,h
        return r.ravel()
    def stats(self,c):
        self.residual(c,True);e,f,h=self.e,self.f,self.h
        op=(abs(e+h)+np.sqrt((e-h)**2+4*f*f))/2
        k=np.unravel_index(np.argmax(op),op.shape)
        det=np.sum(self.A*self.A,axis=2)*np.sum(self.B*self.B,axis=2)-np.sum(self.A*self.B,axis=2)**2
        return dict(metric=float(op.max()),e=float(abs(e).max()),f=float(abs(f).max()),g=float(abs(h).max()),
                    radial=float(self.s[k[0]]),angle=float(self.ff.psi[k[1]]),
                    normalized_area_lower=float(np.sqrt(max(0,det.min()))))
    def scale_columns(self):
        cols=[]
        w=self.weight**2
        for axis,(p,dp)in enumerate(self.bases):
            a=self.A[:,:,axis];b=self.B[:,:,axis]
            U=4*a*a+2*b*b;V=2*a*b/self.ar
            W=(2*a*a+4*b*b)/self.ar**2
            P=(w*U)@(p*p).T
            Q0=(w*(-self.v*U+V))@(p*dp).T
            R=(w*(self.v*self.v*U-2*self.v*V+W))@(dp*dp).T
            diag=self.B1.power(2).T@P+2*self.B0.multiply(self.B1).T@Q0+self.B0.power(2).T@R
            cols.append(diag)
        diag=np.concatenate(cols,axis=1)
        floor=max(1e-20,float(np.max(diag))*1e-14)
        self.scale=1/np.sqrt(np.maximum(diag,floor))
    def operator(self):
        A,B=self.A.copy(),self.B.copy()
        sc=self.scale.copy();shape=self.q.c.shape;n=np.prod(shape)
        def mv(d):
            c=d.reshape(shape)*sc
            da=self.ff.eval(self.B1@c)-self.v[:,:,None]*self.ff.eval(self.B0@c,1)
            db=self.ff.eval(self.B0@c,1)/self.ar[:,:,None]
            y=np.stack((2*np.sum(A*da,axis=2),
                 np.sqrt(2)*(np.sum(B*da,axis=2)+np.sum(A*db,axis=2)),
                 2*np.sum(B*db,axis=2)),axis=-1)
            return (y*self.weight[:,:,None]).ravel()
        def rmv(y):
            y=y.reshape((*self.shape,3))*self.weight[:,:,None]
            da=2*y[:,:,0,None]*A+np.sqrt(2)*y[:,:,1,None]*B
            db=np.sqrt(2)*y[:,:,1,None]*A+2*y[:,:,2,None]*B
            dxp=-self.v[:,:,None]*da+db/self.ar[:,:,None]
            c=self.B1.T@self.ff.adjoint(da)+self.B0.T@self.ff.adjoint(dxp,1)
            return (c*sc).ravel()
        return LinearOperator((int(np.prod(self.shape)*3),int(n)),matvec=mv,rmatvec=rmv,dtype=float)

def actual_geometry(q,N=512,radial=2):
    lo=q.breaks[:-1];hi=q.breaks[1:]
    s=np.unique(np.r_[q.breaks,np.linspace(0,q.end,601),(lo+hi)/2])
    answer=dict(metric=0.,curvature=0.,radius=0.,support=1e99,area=1e99)
    for j in range(0,len(s),10):
        ss=s[j:j+10];X,Xs,Xss,Xp,Xpp,Xsp=q.evaluate(ss,N,True)
        geo=q.flow.geo(ss,N);a=q.flow.profile(ss)[0][:,None]
        A=Xs-geo["v"][:,:,None]*Xp;B=Xp/(a*geo["rho"])[:,:,None]
        dot=lambda x,y:np.sum(x*y,axis=2)
        e=dot(A,A)-1;f=dot(A,B);h=dot(B,B)-1
        op=(abs(e+h)+np.sqrt((e-h)**2+4*f*f))/2
        normal=np.cross(Xp,Xs);area=np.linalg.norm(normal,axis=2);normal/=area[:,:,None]
        E,F0,G=dot(Xs,Xs),dot(Xs,Xp),dot(Xp,Xp)
        L,M,Z=dot(normal,Xss),dot(normal,Xsp),dot(normal,Xpp)
        den=E*G-F0*F0;tr=(L*G+Z*E-2*M*F0)/den;det=(L*Z-M*M)/den
        K=(abs(tr)+np.sqrt(np.maximum(0,tr*tr-4*det)))/2
        if float(K.max())>answer["curvature"]:
            ik=np.unravel_index(np.argmax(K),K.shape)
            answer["curvature_s"]=float(ss[ik[0]])
            answer["curvature_psi"]=float(2*np.pi*ik[1]/N)
        answer["metric"]=max(answer["metric"],float(op.max()))
        answer["curvature"]=max(answer["curvature"],float(K.max()))
        answer["radius"]=max(answer["radius"],float(np.linalg.norm(X,axis=2).max()))
        answer["support"]=min(answer["support"],float(dot(X,normal).min()))
        answer["area"]=min(answer["area"],float(area.min()))
    return dict(**answer,radial=len(s),angles=N)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ("source","packet","tensor","provenance","capstate","basis","out"):
        p.add_argument("--"+key,type=Path,required=True)
    p.add_argument("--frequency",type=int,default=63);p.add_argument("--spans",type=int,default=80)
    p.add_argument("--angular",type=int,default=512);p.add_argument("--gauss",type=int,default=5)
    p.add_argument("--iterations",type=int,default=30);p.add_argument("--lsmr",type=int,default=180)
    p.add_argument("--damping",type=float,default=.03);p.add_argument("--seed",type=Path)
    a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True);beg=time.monotonic()
    q=Whole(a)
    if a.seed:
        with np.load(a.seed)as z:
            if not np.array_equal(z["bspline_knots"],q.t)or not np.array_equal(z["keep"],q.keep):
                raise ValueError("Explicit projection needed for a different correction space")
            q.c[:]=z["coeff"]
    rr=Residual(q,a.angular,a.gauss)
    r=rr.residual(q.c,True);rr.scale_columns();J=rr.operator()
    rng=np.random.default_rng(94320);d=rng.normal(size=J.shape[1]);d/=np.linalg.norm(d)
    z=rng.normal(size=J.shape[0]);z/=np.linalg.norm(z)
    jd=J@d;adj=abs(float(np.dot(jd,z)-np.dot(d,J.rmatvec(z))))/max(1e-14,abs(float(np.dot(jd,z))))
    tests=[]
    for eps in (1e-5,3e-6):
        c=eps*d.reshape(q.c.shape)*rr.scale
        fd=(rr.residual(q.c+c)-rr.residual(q.c-c))/(2*eps)
        tests.append(float(np.linalg.norm(fd-jd)/max(1e-30,np.linalg.norm(jd))))
    if max(tests)>2e-7 or adj>1e-8:raise ArithmeticError(("Original full EFG derivative mismatch",tests,adj))
    initial=dict(event="original_full_EFG_jacobian",rows=J.shape[0],columns=J.shape[1],
        derivative_relative=tests,adjoint_relative=adj,
        actual_boundary_twojet_change=np.max(abs(q.boundary_delta),axis=1).tolist(),
        native_cap_H0=q.cap_H0,metric=rr.stats(q.c),physical_metric_fixed=True,
        original_tensor=digest(a.tensor),cap_state=digest(a.capstate),
        source_summary=digest(a.packet/"summary.json"),source_native_lambda=q.meta["protection_homotopy"],actual_reference_exact_arc=q.prefix.arc)
    emit(initial);write(a.out/"initial.json",initial)
    history=[];damp=a.damping
    for iteration in range(a.iterations):
        r=rr.residual(q.c,True);rr.scale_columns();J=rr.operator();cost=float(np.dot(r,r)/2)
        solve=lsmr(J,-r,damp=damp,atol=2e-5,btol=2e-5,maxiter=a.lsmr)
        delta=solve[0].reshape(q.c.shape)*rr.scale
        accepted=False;trialcost=None;step=1.
        for back in range(12):
            nr=rr.residual(q.c+step*delta);trialcost=float(np.dot(nr,nr)/2)
            admissible=not hasattr(rr,"admissible")or rr.admissible(q.c+step*delta)
            if np.isfinite(trialcost)and trialcost<cost and admissible:
                q.c+=step*delta;accepted=True;break
            step*=.5
        stat=rr.stats(q.c)
        entry=dict(event="direct_EFG_update",iteration=iteration,cost_before=cost,cost_after=trialcost,
                   accepted=accepted,step=step,damping=damp,lsmr_stop=int(solve[1]),
                   lsmr_iterations=int(solve[2]),linear_residual=float(solve[3]),
                   max_coefficient_step=float(np.max(abs(step*delta))),**stat,
                   seconds=time.monotonic()-beg)
        history.append(entry);emit(entry)
        q.export(a.out,iteration);write(a.out/"iterations.json",history)
        if accepted:
            damp=max(1e-7,damp*(.5 if step>.75 else 1.5))
        else:damp*=10
        if stat["metric"]<1e-8 or damp>1e5:break
    check=Residual(q,2*a.angular,a.gauss+2).stats(q.c)
    geometry=actual_geometry(q,2*a.angular)
    sha=q.export(a.out,len(history))
    result=dict(scope=__doc__,initial=initial,independent_metric=check,independent_geometry=geometry,
        original_metric_and_chart_preserved=True,entire_core_preserved=True,
        exact_original_native_cap_boundary_preserved=True,corrected_tensor_sha256=sha,
        correction_sha256=digest(a.out/"direct-correction.npz"),
        numerical_target_met=check["metric"]<1e-6,continuous_certificate=False,
        total_seconds=time.monotonic()-beg)
    write(a.out/"direct-result.json",result);emit(result)
if __name__=="__main__":main()

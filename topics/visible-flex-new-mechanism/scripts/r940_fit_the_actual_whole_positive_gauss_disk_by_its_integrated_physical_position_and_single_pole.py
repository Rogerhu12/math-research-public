"""A positive, complete, semigeodesic normal-area chart for the actual rim and long radial metric."""
import hashlib
import json
import sys
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import solve
from scipy.integrate import cumulative_trapezoid
from scipy.special import gamma,gammaincc
from r940_solve_one_spherical_gauss_generating_function_for_the_entire_positive_chiral_disk import periodic,tangent
from r940_solve_one_spherical_gauss_generating_function_for_the_entire_positive_chiral_disk import Chart,Rim,Reference,TAU,trigonometric

def step(z):
    z=np.clip(z,0,1);return z**3*(10+z*(-15+6*z))

def step1(z):
    z=np.clip(z,0,1);return 30*z*z*(1-z)**2

def primitive(z,e):
    # Integral of (1-S5(t))*t**e from 0 to z.
    z=np.clip(z,0,1)
    return z**(1+e)/(1+e)-10*z**(4+e)/(4+e)+15*z**(5+e)/(5+e)-6*z**(6+e)/(6+e)

class Positive(Chart):
    def __init__(self,ref,rim,r,ng,cfg):
        super().__init__(ref,rim,r,ng,cfg)
        A,B,G=rim.C;T=rim.end;n=2*(len(A)-1);m=np.arange(len(A))
        # Uniform-in-phi FFT interpolant of the true contact traces. Spectral
        # sup bounds control the interpolation, including between angular nodes.
        us=1+np.fft.irfft(1j*m*B*n,n=n)
        slope=2*np.sum(abs(m*G))
        b=cfg["max_rim_fraction"]
        sigma=.15*us.min()/max(1e-12,1.5*slope)
        a=cfg["center_fraction"]
        x=np.clip(self.tau[:,0]/T,0,1);delta=np.maximum(0,T-self.tau[:,0])
        z=x/a;z1=(1-x)/b;w0=1-step(z);wb=1-step(z1);wm=1-w0-wb
        d0=-step1(z)/(a*T);db=step1(z1)/(b*T);dm=-d0-db
        i0=T*a*primitive(z,0);ib=T*b*(primitive(1,0)-primitive(z1,0))
        def IQ(z):
            z=np.clip(z,0,1); H=np.sqrt(T*b)/sigma; integ=np.zeros_like(z)
            for j,co in ((0,1),(3,-10),(4,15),(5,-6)):
                j2=2*j+2
                integ+=co*2*gamma(j2)/H**j2*(gammaincc(j2,H*np.sqrt(z))-gammaincc(j2,H))
            return sigma*T*b*(primitive(1,0)-primitive(z,0)-integ)
        ig=IQ(z1);root=np.sqrt(delta);sat=-sigma*np.expm1(-root/sigma)
        dsat=-.5*np.exp(-root/sigma)/np.maximum(1e-16,root)
        im=T*x-i0-ib
        I0=T*a*primitive(1,0);Ib=T*b*primitive(1,0);Ig=IQ(np.zeros(1))[0]
        Im=T-I0-Ib; center=np.zeros_like(A);center[0]=-rim.phase
        mid=(A-I0*center-Ib*B+1.5*Ig*G)/Im
        self.positive_meta=dict(center_fraction=a,rim_fraction=float(b),rim_slope_l1=float(slope),saturation=float(sigma),
                                angular_blend_interior_min=float(np.min(1+np.fft.irfft(1j*m*mid*n,n=n))),
                                angular_boundary_min=float(us.min()))
        self.base[:]=0.
        for m in range(len(A)):
            f=i0*center[m]+im*mid[m]+ib*B[m]-1.5*ig*G[m]
            ft=w0*center[m]+wm*mid[m]+wb*(B[m]-1.5*sat*G[m])
            ftt=d0*center[m]+dm*mid[m]+db*(B[m]-1.5*sat*G[m])+-wb*1.5*dsat*G[m]
            coeff=1 if m in (0,len(A)-1) else 2
            self.base+=coeff*trigonometric(m,1,f,ft,ftt,self.phi-rim.phi0)
        # The pole clock is fixed, and the regular free modes extend inward to the pole.
        # For the nonradial seed the C2 cutoff at x=0 contributes six powers of physical s beyond the tangent.
        return


def sample_field(arr,phi,rim,step):
    raw=(phi-rim)/step;center=np.floor(raw).astype(int);d=raw-center;N=arr.shape[0]
    result=0.
    for o,w in ((-1,-d*(d-1)*(d-2)/6),(0,(d+1)*(d-1)*(d-2)/2),(1,-(d+1)*d*(d-2)/2),(2,(d+1)*d*(d-1)/6)):
        result=result+w.reshape((len(d),)+(1,)*(arr.ndim-1))*arr[(center+o)%N]
    return result

class Physical(Positive):
    def integrals(self,x,jac,free):
        F,D,t,DD,U,V,L=self.state(x,1); nr,ng=D.shape
        if np.min(U)<.015 or np.min(t)<0 or np.max(t)>=1.98:return None
        nn=len(x) if free else self.nf
        n=self.angle_count;uu=(np.arange(n)+.271)*TAU/n
        pos=[];tan=[];dp=[];dt=[];rm=[];gc=self.GM;eta=gc@x[self.nf:]
        def cumul(a):return cumulative_trapezoid(a,x=self.r,axis=0,initial=0)
        v=cumul((1-self.tau[:,0])*np.expm1(-eta)*self.c/self.J[:,0]);rat=np.exp(v-v[-1])
        speed=self.c*rat*np.exp(-eta);J=self.J[:,0]*rat
        if jac and free:
            vv=cumul((-np.exp(-eta)*(1-self.tau[:,0])*self.c/self.J[:,0])[:,None]*gc)
            dlog=vv-vv[-1];dJ=J[:,None]*dlog;dsp=speed[:,None]*(dlog-gc)
        for i in range(nr):
            us=self.phi+D[i]
            if np.min(np.diff(us))<=0 or us[-1]>=us[0]+TAU:return None
            ph=uu+periodic(us,self.phi-us)(uu)
            q=lambda field:sample_field(field,ph,self.phi[0],TAU/ng)
            k,un,W,l=q(t[i]),q(U[i]),q(V[i]),q(L[i]);mu=np.sqrt(np.maximum(1e-18,k*(2-k)))
            if min(k)<=0 or min(un)<=.01:return None
            e,f=tangent(ph,1-k);N=np.cross(e,f);p=np.cos(l);b=np.sin(l)
            P=p[:,None]*e+b[:,None]*f;Q=-b[:,None]*e+p[:,None]*f
            pos.append(speed[i]*P);tan.append(J[i]*Q)
            if jac:
                ff,fr,fp=(q(self.fields[j,i]) for j in (0,1,2))
                da=-fr/un[:,None]; dk=fp+W[:,None]*da
                N1=p[:,None]*dk/mu[:,None]+(b*mu)[:,None]*da
                N2=-b[:,None]*dk/mu[:,None]+(p*mu)[:,None]*da
                addP=speed[i]*(Q[:,:,None]*ff[:,None,:]-N[:,:,None]*N1[:,None,:])
                addQ=J[i]*(-P[:,:,None]*ff[:,None,:]-N[:,:,None]*N2[:,None,:])
                if free:
                    addP=np.concatenate((addP,P[:,:,None]*dsp[i]),axis=2)
                    addQ=np.concatenate((addQ,Q[:,:,None]*dJ[i]),axis=2)
                dp.append(addP);dt.append(addQ)
        S=cumul(np.array(pos));X=self.rim.physical(uu)[None,:,:]+S-S[-1]
        def ang(z):
            shape=[1,z.shape[1]//2+1]+[1]*(z.ndim-2)
            return np.fft.irfft(np.fft.rfft(z,axis=1)*(1j*np.arange(shape[1])).reshape(shape),axis=1,n=n)
        Xu=ang(X); v=Xu-np.array(tan)
        # Denominator and integration weights depend only on the reference metric.
        wt=np.sqrt(np.gradient(self.r)*nr)[:,None,None]/(self.J[:,:,None]+.08)
        wp=5.*np.sqrt(nr)
        E=[(wt*v).ravel(),(wp*(X[0]-X[0].mean(0))).ravel()]
        if jac:
            SX=cumul(np.asarray(dp));dX=SX-SX[-1]
            dv=ang(dX)-np.asarray(dt)
            A=[(wt[:,:,:,None]*dv).reshape(-1,nn),(wp*(dX[0]-dX[0].mean(0))).reshape(-1,nn)]
        else:A=[]
        # Actual centered physical position constraint including the whole soft disk.
        rad=np.linalg.norm(X,axis=2);bad=rad>1.412;dr=3*(rad[bad]-1.412)
        if bad.any():
            E.append(dr)
            if jac:A.append(3*np.einsum("bc,bcp->bp",X[bad],dX[bad])/rad[bad,None])
        E=np.concatenate(E);near=self.r>.025;hor=np.sum(Xu*np.asarray(pos),axis=2)/(J*speed)[:,None]
        gu=np.sum(Xu**2,axis=2)/J[:,None]**2-1
        egram=.5*(abs(gu)+np.hypot(gu,2*hor))
        return E,np.vstack(A) if jac else None,dict(merit=float(E@E/(n*nr)),Umin=float(U.min()),
                pole=float(np.max(np.linalg.norm(X[0]-X[0].mean(0),axis=1))),D=float(2*rad.max()),
                gram=float(np.max(egram[near])),length=float(np.trapezoid(speed,self.r)),eta=float(abs(eta).max()))

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());base=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    p=next(base.rglob("actual-chiral-parabolic-port-for-the-positive-disk.npz"));pa=np.load(p)
    f=next(base.rglob("long-positive-chiral-reference-and-registered-parabolic-data.npz"));a=np.load(f)
    assert str(a["parent"])==hashlib.sha256(p.read_bytes()).hexdigest()
    old=next(base.rglob("actual-positive-angular-density-generating-function-and-whole-world.npz"));osh=np.load(old)["coefficients"]
    ref=Reference(float(a["meridional_k"]));rim=Rim(pa,cfg["terminal_Kprime"])
    def mesh(n,s):return np.r_[(1-np.cos(np.pi*(np.arange(n)+s)/n))/2,1.]
    tr=Physical(ref,rim,mesh(cfg["work"][0],.47),cfg["work"][1],cfg)
    ck=Physical(ref,rim,mesh(cfg["check"][0],.331),cfg["check"][1],dict(cfg,shift=.317))
    tr.angle_count=cfg["physical_angles"][0];ck.angle_count=cfg["physical_angles"][1]
    samples=[];best=None
    for amp in (0,1/16,.25,.5,1):
        v=amp*osh;r=tr.integrals(v,False,False);q=ck.integrals(v,False,False)
        if r is None or q is None:continue
        price=r[2]["merit"]+q[2]["merit"];samples.append(dict(amp=amp,work=r[2],independent=q[2]))
        if best is None or price<best[0]:best=(price,v.copy())
    if best is None:raise ValueError("all proposed mass charts failed")
    x=best[1];hist=[x.copy()];history=[]
    for it in range(cfg["iterations"]):
        free=it>=cfg["freeze_first"];E,A,g=tr.integrals(x,True,free);h=ck.integrals(x,False,free)[2];nf=A.shape[1]
        scale=np.maximum(1e-6,np.linalg.norm(A,axis=0));B=A/scale;M=B.T@B;M.flat[::nf+1]+=cfg["damping"]
        dx=solve(M,-B.T@E,assume_a="pos")/scale;d=np.zeros_like(x);d[:nf]=dx
        for j in range(16):
            y=x+2.**(-j)*d
            if max(abs(tr.GM@y[tr.nf:]))>1.15:continue
            st=tr.integrals(y,False,free)
            if st is None or st[2]["merit"]>=g["merit"] or st[2]["Umin"]<.04:continue
            q=ck.integrals(y,False,free)
            if q is None or q[2]["merit"]+st[2]["merit"]>=h["merit"]+g["merit"] or q[2]["Umin"]<.04:continue
            x=y;hist.append(x.copy());history.append(dict(step=it,alpha=2.**(-j),work=st[2],check=q[2]));break
        else:
            if it<cfg["freeze_first"]:continue
            break
    world=Physical(ref,rim,mesh(151,.37),214,dict(cfg,shift=.21));wv,mem=world.world(x)
    result=dict(parent=hashlib.sha256(old.read_bytes()).hexdigest(),seed=tr.positive_meta,prices=samples,real_steps=len(history),
                last=history[-1] if history else None,world=wv)
    np.savez_compressed(out/"actual-wide-gauss-clock-and-physical-pole-response.npz",history=hist,coefficients=x,**mem)
    (out/"actual-global-position-pole-and-integrated-gram-response.json").write_text(json.dumps(dict(result,history=history),indent=2))
    print(json.dumps(result),flush=True)
if __name__=="__main__":main()

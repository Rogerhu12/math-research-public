"""Recover the actual positive cap from an area-preserving spherical Gauss generating function."""
import hashlib
import json
import sys
from pathlib import Path
import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.interpolate import BSpline, CubicSpline
from scipy.linalg import solve
from r940_close_the_actual_chiral_parabolic_radial_metric_with_a_positive_rotational_disk_and_certify_its_reference_tube import Reference

TAU=2*np.pi

def periodic(phi,data):
    return CubicSpline(np.r_[phi,phi[0]+TAU],np.concatenate((data,data[:1]),axis=0),bc_type="periodic",axis=0)

def tangent(phi,z):
    h=np.sqrt(np.maximum(1e-15,1-z*z))
    shape=np.broadcast_shapes(phi.shape,z.shape)
    C,S=np.broadcast_to(np.cos(phi),shape),np.broadcast_to(np.sin(phi),shape)
    return np.stack((z*C,z*S,-h*np.ones(shape)),axis=-1),np.stack((-S,C,np.zeros(shape)),axis=-1)

def trigonometric(m,phase,r0,r1,r2,phi):
    e=np.exp(1j*m*phi)*phase
    return np.stack([(x[:,None]*y[None,:]).real for x,y in
                     ((r0,e),(r1,e),(r0,1j*m*e),(r2,e),(r1,1j*m*e),(r0,-m*m*e))])

class Rim:
    def __init__(self,pa,jprime):
        self.X=pa["terminal_six"][:,0]; self.T,self.V,ni=pa["terminal_frame"].transpose(1,0,2)
        self.n=-ni;self.k,self.m,_=pa["terminal_II"].T
        self.u=pa["u"]; self.J,p=pa["terminal_radial"];self.end=1+p
        phi=np.unwrap(np.arctan2(self.n[:,1],self.n[:,0])); assert np.min(np.diff(phi))>0
        self.phi0=phi[0]
        f=self.phi0+np.arange(len(phi))*TAU/len(phi)
        t=periodic(phi,1-self.n[:,2])(f)
        B=periodic(phi,self.u-phi)(f); q=periodic(phi,self.m/self.k)(f)
        self.area_defect=float(t.mean()-self.end)
        A=np.fft.rfft(t)/len(t); modes=np.arange(len(A))
        A[0]=0;A[1:]/=1j*modes[1:]
        self.C=np.stack((A,np.fft.rfft(B)/len(t),np.fft.rfft(2*q/(3*self.J*np.sqrt(self.J*jprime/2)))/len(t)))
        ea,eb=tangent(f,1-t);v=-periodic(phi,self.V)(f)
        local=np.arctan2(np.sum(eb*v,axis=1),np.sum(ea*v,axis=1))
        old=np.fft.irfft(A*len(t),n=len(t))+(1-self.end)*B
        self.phase=float(np.angle(np.mean(np.exp(1j*(local-old)))))
        self.rim_phase_error=float(np.max(abs(np.angle(np.exp(1j*(local-old-self.phase))))))
        self.physical=periodic(self.u,self.X)
        self.az=phi

class Chart:
    def __init__(self,ref,rim,r,ng,cfg,directions=True):
        self.ref=ref;self.rim=rim;self.r=r;self.ng=ng
        self.phi=rim.phi0+TAU*(np.arange(ng)+cfg.get("shift",0))/ng
        J,Z,p,s,k,l,c,lp,H,f0,bg=ref.values(r)
        self.J=J[:,None];self.c=c;self.kk=(l*k)[:,None]
        tau=(1+p)[:,None];self.tau=tau
        x=np.clip(tau[:,0]/rim.end,1e-18,1.)
        d=np.maximum(0.,rim.end-tau[:,0]);self.base=np.zeros((6,len(r),ng))
        self.face=abs(r-1)<1e-14
        self.base_raw=[]
        # All boundary modes, including the unrepresented high modes of the free interior field.
        for m,(a,b,v) in enumerate(rim.C.T):
            power=1+m/2 if m else 2.
            q=x**power;dq=power/rim.end*x**(power-1)
            ddq=power*(power-1)/rim.end**2*x**(power-2)
            g=a-d*(b-power/rim.end*a)+d**1.5*v
            dg=b-power/rim.end*a-1.5*np.sqrt(d)*v
            ddg=.75*v/np.sqrt(np.maximum(d,1e-22))
            A=q*g;D=dq*g+q*dg;DD=ddq*g+2*dq*dg+q*ddg
            fac=1 if m in (0,len(rim.C.T)-1) else 2
            self.base+=fac*trigonometric(m,1,A,D,DD,self.phi-rim.phi0)
        # Fix the true pole clock: horizontal radial primitive and polar Gauss derivative agree there.
        self.base[0]+=-rim.phase*(tau[:,0]*(1-x)**2)[:,None]
        self.base[1]+=-rim.phase*((1-x)*(1-3*x))[:,None]
        self.base[3]+=-rim.phase*((6*x-4)/rim.end)[:,None]
        self.fields=[];self.keys=[]
        knot=np.r_[np.zeros(4),cfg["knots"],np.ones(4)];n=len(knot)-4
        B=BSpline(knot,np.eye(n),3);P,R,RR=B(x),B(x,1),B(x,2)
        for m in range(0,cfg["angular_order"]+1,2):
            power=1+m/2 if m else 2.
            q=x**power*(1-x)**2
            dq=power*x**(power-1)*(1-x)**2-2*x**power*(1-x)
            ddq=power*(power-1)*x**(power-2)*(1-x)**2-4*power*x**(power-1)*(1-x)+2*x**power
            for j in range(n):
                a=q*P[:,j];b=(dq*P[:,j]+q*R[:,j])/rim.end
                v=(ddq*P[:,j]+2*dq*R[:,j]+q*RR[:,j])/rim.end**2
                for sg in range(2 if m else 1):
                    self.fields.append(trigonometric(m,1 if sg==0 else -1j,a,b,v,self.phi-rim.phi0))
                    self.keys.append((m,j,sg))
        self.fields=np.moveaxis(np.asarray(self.fields),0,-1)
        self.nf=len(self.keys)
        knots=np.r_[np.zeros(4),cfg["metric_knots"],np.ones(4)];n=len(knots)-4
        self.GM=(x*(1-x))[:,None]*BSpline(knots,np.eye(n),3)(x)
        self.nm=n
    def state(self,x,level):
        F,D,T,DD,U,V=level*self.base+np.einsum("druc,c->dru",self.fields,x[:self.nf],optimize=True)
        L=F+(1-self.tau)*D+level*self.rim.phase; t=self.tau+T
        return F,D,t,DD,1+U,V,L
    def evaluate(self,x,level,jac,free=True):
        F,D,t,H,U,V,L=self.state(x,level);a=np.sin(L);b=np.cos(L)
        h=t*(2-t);mu=np.sqrt(np.maximum(1e-8,h));eta=self.GM@x[self.nf:];C=self.kk*self.J**2*np.exp(eta[:,None])
        num=V*b+h*a+C*(a*U*U+H*(h*b-V*a))
        scale=np.maximum(.03,self.J*U*mu)
        res=num/scale;cr=self.J*np.maximum(U,.1)
        # True principal-curvature matrix in the connection-matched frame.
        nd1=(V*b/mu+mu*a)/cr;nd2=(-V*a/mu+mu*b)/cr
        md1=C/self.J*(U*b/mu-H*nd1*self.J)
        md2=C/self.J*(-U*a/mu-H*nd2*self.J)
        ex=lambda z:z[:,:,None]
        if jac:
            f,d,dt,dd,dU,dV=self.fields
            dl=f+ex(1-self.tau)*d;dh=ex(2*(1-t))*dt
            dnum=ex(b-C*H*a)*dV+ex(a+C*H*b)*dh+ex(C*(h*b-V*a))*dd+ex(2*C*a*U)*dU
            dnum+=ex(-V*a+h*b+C*(b*U**2+H*(-h*a-V*b)))*dl
            dscale=(ex(self.J*mu)*dU+ex(self.J*U/(2*mu)*(h>1e-8))*dh)*ex(self.J*U*mu>.03)
            dr=(dnum-ex(res)*dscale)/ex(scale)
            if free:
                dmetric=ex(C*(a*U*U+H*(h*b-V*a))/scale)*self.GM[:,None,:]
                dr=np.concatenate((dr,dmetric),axis=2)
        E=[res.ravel()]; M=[dr.reshape(-1,dr.shape[-1])] if jac else []
        for val,grad,w in [(0.08-U,-self.fields[4] if jac else None,5),
                           (.03*self.tau-t,-self.fields[2] if jac else None,7),
                           (t-1.96,self.fields[2] if jac else None,7)]:
            mask=val>0
            if mask.any():
                E.append(w*val[mask])
                if jac:
                    drow=w*grad[mask]
                    if free:drow=np.pad(drow,((0,0),(0,self.nm)))
                    M.append(drow)
        E=np.concatenate(E)
        return E,np.vstack(M) if jac else None,dict(rms=float(np.sqrt(np.mean(res**2))),max=float(abs(res).max()),
                merit=float(E@E/res.size),Umin=float(U.min()),tmin=float(t.min()),tmax=float(t.max()),
                maxshape=float(np.max(.5*(abs(md1+nd2)+np.hypot(md1-nd2,md2+nd1)))),
                maxraw=float(np.max(np.abs(nd1-md2))),eta=float(np.max(abs(eta))))
    def world(self,x):
        F,D,t,DD,U,V,L=self.state(x,1.);phi=self.phi;us=phi[None,:]+D
        if U.min()<=0 or np.min(t)<0 or np.max(t)>=2:return dict(valid=False),{}
        z=1-t;ea,eb=tangent(phi[None,:],z)
        E1=np.cos(L)[:,:,None]*ea+np.sin(L)[:,:,None]*eb
        E2=-np.sin(L)[:,:,None]*ea+np.cos(L)[:,:,None]*eb
        uu=np.arange(self.ng)*TAU/self.ng;one=[];two=[]
        for u,a,b in zip(us,E1,E2):
            if not np.all(np.diff(u)>0):return dict(valid=False),{}
            one.append(periodic(u,a)(uu)); two.append(periodic(u,b)(uu))
        one=np.asarray(one);two=np.asarray(two)
        eta=self.GM@x[self.nf:]
        dlog=(1-self.tau[:,0])*np.expm1(-eta)*self.c/self.J[:,0]
        trylog=cumulative_simpson(dlog,x=self.r,initial=0);ratio=np.exp(trylog-trylog[-1]);J=self.J*ratio[:,None]
        speed=self.c*ratio*np.exp(-eta)
        V=cumulative_simpson(one*speed[:,None,None],x=self.r,axis=0,initial=0)
        X=self.rim.physical(uu)[None,:,:]+V-V[-1]
        m=np.fft.rfftfreq(len(uu),1/len(uu)); Xu=np.fft.irfft(np.fft.rfft(X,axis=1)*(1j*m)[None,:,None],axis=1,n=len(uu))
        rel=Xu/J[:,:,None]-two
        sv=np.sum(one*Xu,axis=2)/J
        ss=np.sum((Xu/J[:,:,None])**2,axis=2)-1
        mask=self.r>.025
        gram=.5*(abs(ss)+np.sqrt(ss**2+4*sv**2))
        # All these interlaced derivatives now come from a single spline/Fourier position.
        rr=(self.r[:-1]+self.r[1:])/2;rr=rr[rr>.025]; spec=np.fft.rfft(X,axis=1)/self.ng
        rp=CubicSpline(self.r,spec,axis=0)
        ug=uu+.361*TAU/self.ng; freq=np.arange(spec.shape[1]);phase=np.exp(1j*ug[:,None]*freq)
        weights=np.full(len(freq),2.);weights[0]=1.;weights[-1]=1.
        def derivative(i,j):
            return np.einsum("rmc,um,m->ruc",rp(rr,i),phase,weights*(1j*freq)**j,optimize=True).real
        xr=derivative(1,0);xu=derivative(0,1);xrr=derivative(2,0);xru=derivative(1,1);xuu=derivative(0,2)
        dx=lambda a,b:np.sum(a*b,axis=2)
        aa=dx(xr,xr);bb=dx(xr,xu);cc=dx(xu,xu);nn=np.cross(xr,xu)
        norm=np.linalg.norm(nn,axis=2);nn/=np.maximum(1e-16,norm[:,:,None])
        aa2=-dx(nn,xrr);bb2=-dx(nn,xru);cc2=-dx(nn,xuu)
        det=np.maximum(1e-24,norm**2);trace=(aa*cc2+cc*aa2-2*bb*bb2)/det
        dg=trace**2-4*(aa2*cc2-bb2**2)/det;rad=np.sqrt(np.maximum(0,dg))
        sdot=CubicSpline(self.r,speed)(rr)[:,None];jr=CubicSpline(self.r,J[:,0])(rr)[:,None]
        A=aa/sdot**2;B=bb/(sdot*jr);G=cc/jr**2
        eps=.5*(abs(A+G-2)+np.hypot(A-G,2*B))
        location=dict(independent_full_gram=float(eps.max()),maximum_absolute_focal=float(.142*(abs(trace)+rad).max()),
                      least_oriented_kappa=float(np.min((trace-rad)/2)),min_immersion_area_ratio=float(np.min(norm/(sdot*jr))))
        return dict(valid=True,independent_single_position=location,differential_angular_error=float(np.max(np.linalg.norm(rel[mask],axis=2))),
                    gram_outside_pole=float(gram[mask].max()),pole_spread=float(np.max(np.linalg.norm(X[0]-np.mean(X[0],axis=0),axis=1))),
                    D=float(2*np.max(np.linalg.norm(X,axis=2))),length=float(np.trapezoid(speed,self.r)),
                    max_intrinsic_K=float(np.max(self.kk[:,0]*np.exp(eta)/ratio**2))),dict(world=X,angles=uu,radii=self.r)
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());base=Path(sys.argv[2]);out=Path(sys.argv[3])
    out.mkdir(exist_ok=True,parents=True)
    f=next(base.rglob("actual-chiral-parabolic-port-for-the-positive-disk.npz"));pa=np.load(f)
    af=next(base.rglob("long-positive-chiral-reference-and-registered-parabolic-data.npz"));a=np.load(af)
    assert str(a["parent"])==hashlib.sha256(f.read_bytes()).hexdigest()
    ref=Reference(float(a["meridional_k"]));rim=Rim(pa,cfg["terminal_Kprime"])
    def mesh(n,shift):return (1-np.cos(np.pi*(np.arange(n)+shift)/n))/2
    tr=Chart(ref,rim,mesh(cfg["work"][0],.5),cfg["work"][1],cfg)
    ck=Chart(ref,rim,mesh(cfg["check"][0],.37),cfg["check"][1],dict(cfg,shift=.279))
    x=np.zeros(tr.nf+tr.nm);hist=[];report=[]
    for tau,free,steps in cfg["steps"]:
        took=0
        for it in range(steps):
            E,B,old=tr.evaluate(x,tau,True,free);scale=np.maximum(1e-6,np.linalg.norm(B,axis=0))
            C=B/scale;M=C.T@C;M.flat[::len(scale)+1]+=cfg["damping"]
            dx=solve(M,-C.T@E,assume_a="pos")/scale
            for h in range(15):
                y=x.copy();y[:len(dx)]+=2.**(-h)*dx
                if np.max(abs(tr.GM@y[tr.nf:]))>1.15:continue
                _,_,cur=tr.evaluate(y,tau,False,free)
                if cur["merit"]<old["merit"]*(1-1e-7*2**(-h)):
                    x=y;took+=1;break
            else:break
        _,_,old=tr.evaluate(x,tau,False);_,_,curr=ck.evaluate(x,tau,False)
        report.append(dict(level=tau,radial_metric_free=free,accepted=took,work=old,independent=curr));hist.append(x.copy())
        print(json.dumps(report[-1]),flush=True)
    w=Chart(ref,rim,np.r_[mesh(111,.42),1.],174,dict(cfg,shift=.31))
    geo,mem=w.world(x)
    A0,B0,_=rim.C
    mode_test=[]
    for m in range(2,15,2):
        # Necessary only for the first variation at the rotational reference with smooth isotropic pole.
        gain=float((B0[m]*np.conj(A0[m])).real/max(abs(A0[m])**2,1e-30))
        mode_test.append([m,abs(A0[m]),abs(B0[m]),gain,abs(B0[m]-gain*A0[m])])
    meta=dict(linearized_reference_phase_tests=mode_test,port=hashlib.sha256(f.read_bytes()).hexdigest(),R=hashlib.sha256(af.read_bytes()).hexdigest(),
              rim_area_error=rim.area_defect,rim_frame_error=rim.rim_phase_error,
              stages=report,world=geo)
    np.savez_compressed(out/"actual-positive-normal-generating-function-and-integrated-cap.npz",
        coefficients=x,history=np.array(hist),keys=np.array(tr.keys),**mem)
    (out/"actual-one-scalar-gauss-map-and-whole-disk-closure.json").write_text(json.dumps(meta,indent=2))
    print(json.dumps({k:v for k,v in meta.items() if k!="stages"}),flush=True)
if __name__=="__main__":main()

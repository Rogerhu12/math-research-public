"""Both actual mirror lengths and the common profile length of a physical support cap."""
from pathlib import Path
import numpy as np
from scipy import sparse as sp
from scipy.interpolate import BSpline,CubicSpline
import hashlib,json,sys
import r940_solve_the_actual_horizontal_cap_with_a_direct_material_angle_curl as driver
a=driver.w.a
log=a.s.log

def gauss(knots,order):
    x,w=np.polynomial.legendre.leggauss(order)
    k=np.array(knots)
    return ((k[1:,None]+k[:-1,None])/2+np.diff(k)[:,None]*x/2).ravel(),(np.diff(k)[:,None]*w/2).ravel()

class Target:
    def __init__(self,cfg,order):
        self.cfg=cfg
        knots=np.array(cfg["profile_knots"])
        r,self.weights=gauss(np.sqrt(1-knots[::-1]),order)
        self.r=r;self.u=r*r
        spline=BSpline(np.r_[[0.]*5,knots,[1.]*5],np.eye(len(knots)+4)[:,3:-3],5)
        self.k=spline.c.shape[1]+1
        self.S=BSpline(1-spline.t[::-1],spline.c[::-1],5)(self.u)
        self.C=a.s.oval(cfg,0.,np.array([0.]))[0]
    def value(self,x,jac=False):
        A=x[0];C=self.C;cfg=self.cfg;u=self.u
        k=cfg["start_K"];kp=cfg["height"]**2/cfg["pole"]**4
        P=[10*C*C-k*A*A-12*A+3*kp*A*A,
            -15*C*C+2*k*A*A+16*A-3*kp*A*A,6*C*C-k*A*A-6*A+kp*A*A]
        PA=[-2*k*A-12+6*kp*A,4*k*A+16-6*kp*A,-2*k*A-6+2*kp*A]
        W=2*A*u-kp*(A*u)**2+self.S@x[1:self.k]
        Wa=2*u-2*kp*A*u*u
        for j,q,h in zip([3,4,5],P,PA):
            W+=q*u**j;Wa+=h*u**j
        if A<=0 or W.min()<=0:raise ValueError("common positive profile")
        length=2*A*(self.weights@(self.r/np.sqrt(W)))
        if not jac:return length
        factor=-A*self.weights*self.r/W**1.5
        derivative=np.r_[length/A+factor@Wa,factor@self.S]
        return length,derivative
    def all(self,x):
        L,dL=self.value(x,True)
        result=np.array([x[0],x[self.k],L,L])
        D=np.zeros((4,self.k+1));D[0,0]=D[1,-1]=1.
        D[2:,:-1]=dL
        return result,D

class Physical:
    def __init__(self,cfg,order):
        self.order=order
        self.y,self.weights=gauss(cfg["knots"],order)
        self.angles=np.array([0.,np.pi/2]);self.cfg=cfg
        _,O,B=a.support(cfg,0.,self.y,self.angles)
        self.ops=O[:2];self.base=B[:2]
        _,_,B1=a.support(cfg,1.,self.y,self.angles)
        self.motion=B1[:2]-self.base
        self.p=O[0].shape[1]
        self.zu=cfg["height"]*(np.pi/2)*np.cos(np.pi*self.y/2)
    def evaluate(self,h,t,jac=False,info=False):
        x=self.base+t*self.motion+np.stack([O@h for O in self.ops])
        H,U=x.reshape(2,-1,2)
        speed=np.hypot(U,self.zu[:,None])
        lengths=self.weights@speed
        if jac:
            J=np.stack([np.asarray(self.ops[1][i::2].T@(self.weights*U[:,i]/speed[:,i])).ravel()
                for i in range(2)])
            return lengths,J
        if info:
            outward=self.weights@np.maximum(0.,U)
            maximum=np.max(U/self.zu[:,None],axis=0)
            return dict(lengths=lengths.tolist(),outward=outward.tolist(),
                maximum_outward_slope=maximum.tolist(),max_support=H.max(axis=0).tolist())
        return lengths

class Four:
    def __init__(self,cfg,order,angular):
        self.global_integrals=driver.g.Integrals(cfg,order,angular)
        self.axes=Physical(cfg,order)
        self.target=Target(cfg,order)
        self.p=self.axes.p
    def value(self,h,t,jac=False):
        first=self.global_integrals.value(h,t,jac)
        second=self.axes.evaluate(h,t,jac)
        if not jac:return np.r_[first,second]
        return np.r_[first[0],second[0]],np.vstack([first[1],second[1]])
    def basis(self,h,t):
        v,J=self.value(h,t,True)
        degree=np.tile(2*np.arange(self.axes.cfg["modes"]+1),len(self.axes.cfg["knots"])-2)
        weight=(1.+(degree/5.)**4)**(-1)
        P=weight[:,None]*J.T
        B=P@np.linalg.inv(J@P)
        return B
    def correct(self,h,t,target,B,start=None):
        q=np.zeros(4) if start is None else start.copy()
        for j in range(35):
            v,J=self.value(h+B@q,t,True)
            err=v-target;M=J@B
            if np.max(abs(err))<4.e-13:return h+B@q,q,J,M,err
            if np.linalg.svd(M,compute_uv=False)[-1]<1.e-9:raise ValueError("singular four-target derivative")
            d=np.linalg.solve(M,-err)
            for i in range(14):
                trial=q+2.**(-i)*d
                try:e=self.value(h+B@trial,t)-target
                except ValueError:continue
                if e@e<err@err:q=trial;break
            else:raise ValueError("physical four-target line search")
        raise ValueError("no four-target correction")

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    source=cfg["sources"][0];file=Path(source["input"])
    assert hashlib.sha256(file.read_bytes()).hexdigest()==source["sha"]
    data=np.load(file,allow_pickle=False);x=data["X"];seed=data["seed"]
    old=driver.g.Integrals(cfg);old.B=data["B"];old.axes=data["axes"].tolist()
    coarse=Four(cfg,16,64);fine=Four(cfg,32,96)
    k=fine.target.k;p=fine.p
    policy=fine.target.all(x);target,D=policy
    coarse_length=coarse.target.value(x)
    ht=data["physical_times"] if "physical_times" in data else np.array([0.,1.])
    H=CubicSpline(ht,x[k+1:k+1+len(ht)*p].reshape(len(ht),p),axis=0)
    rng=np.random.default_rng(903)
    v=rng.normal(size=k);v/=np.linalg.norm(v)
    fd=[]
    for step in [1.e-4,1.e-5,1.e-6,1.e-7]:
        q=(fine.target.value(x[:k]+step*v)-fine.target.value(x[:k]-step*v))/(2*step)
        fd.append([step,float(q),float(D[2,:k]@v),float(abs(q-D[2,:k]@v))])
    log("ACTUAL_MIRROR_PROFILE",length=float(target[2]),length_difference=float(target[2]-coarse_length),
        derivative_audit=fd,profile_size=k)
    rows=[];physical=[];restored=[];lambdas=[];B=None
    for t in np.arange(17)/16:
        h,m,J,M,r=old.correct(H(t),t,target[:2])
        if B is None:B=fine.basis(h,t)
        obs=fine.axes.evaluate(h,t,info=True)
        numeric=fine.value(h,t)
        difference=numeric-coarse.value(h,t)
        e=np.abs((numeric[2:]/target[2])**2-1)
        eps_free=abs(numeric[2]**2-numeric[3]**2)/(numeric[2]**2+numeric[3]**2)
        row=dict(time=float(t),**obs,independent_difference=difference.tolist(),
            fixed_strain_lower_sample=e.tolist(),any_radial_strain_lower_sample=float(eps_free))
        physical.append(h)
        try:
            z,q,J,M,r=fine.correct(h,t,target,B)
            row.update(correction=q.tolist(),corrected_residual=r.tolist(),root_singular=float(np.linalg.svd(M,compute_uv=False)[-1]),
                corrected_coarse=(coarse.value(z,t)-target).tolist())
            restored.append(z);lambdas.append(q)
        except (ValueError,np.linalg.LinAlgError) as ex:
            row.update(correction_error=str(ex))
            restored.append(np.full_like(h,np.nan));lambdas.append(np.full(4,np.nan))
        rows.append(row)
    path=out/"actual-mirror-profile.npz"
    np.savez_compressed(path,X=x,seed=seed,B=data["B"],axes=data["axes"],B4=B,target=target,
        physical=np.stack(physical),restored=np.stack(restored),lambdas=np.stack(lambdas),
        times=np.arange(17)/16,physical_times=ht,scalar_times=data["scalar_times"])
    log("ACTUAL_MIRROR_LENGTHS",sha=hashlib.sha256(path.read_bytes()).hexdigest(),checks=rows)
    (out/"actual-mirror-profile.json").write_text(json.dumps(rows))
if __name__=="__main__":main()

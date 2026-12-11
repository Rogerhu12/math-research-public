"""The complete reconstructed Gram tensor and its integrated actual physical Jacobian."""
from pathlib import Path
import numpy as np
from scipy import sparse as sp
from scipy.interpolate import CubicSpline
import json,sys,hashlib
import r940_solve_the_actual_horizontal_cap_with_a_direct_material_angle_curl as driver
import r940_reconstruct_the_regular_material_angle_and_price_its_complete_actual_gram_tensor as chart
w=driver.w
gn=driver.gn
BasePatch=w.Patch
BaseFamily=w.Family
mul=gn.mul
proj=gn.proj

def integration_matrix(y):
    M=np.zeros((len(y),len(y)))
    for j in range(0,len(y)-1,4):
        step=(y[j+4]-y[j])/4
        assert np.max(abs(y[j:j+5]-y[j]-step*np.arange(5)))<1.e-12
        base=M[j].copy()
        M[j:j+5]=base[None,:]
        M[j:j+5,j:j+5]+=step*chart.PARTIAL
    return M

def grid(cfg):
    knots=np.unique(np.r_[0.,cfg["knots"],cfg["ys"],1.])
    n=cfg["registration_subdivisions"]
    assert n%4==0
    return np.r_[np.linspace(knots[0],knots[1],n+1),
        np.concatenate([np.linspace(a,b,n+1)[1:] for a,b in zip(knots[1:-1],knots[2:])])]

class Patch(BasePatch):
    def __init__(self,cfg,t,full,angles,seed):
        y=full[1:-1]
        super().__init__(cfg,t,y,angles,seed)
        self.full_y=full;self.time=t;self.angles=angles
        forward=integration_matrix(full)
        backward=integration_matrix(1-full[::-1])[::-1,::-1]
        rho=1-y;width=cfg["registration_pole_cutoff"]/2
        z=np.clip((rho-width)/width,0.,1.)
        tau=1-z*z*z*(10-15*z+6*z*z)
        tau_r=-30*z*z*(1-z)*(1-z)/width
        corrected=(1-tau[:,None])*forward[1:-1,1:-1]-tau[:,None]*backward[1:-1,1:-1]
        self.corrected=sp.kron(sp.csr_matrix(corrected),sp.eye(len(angles)),format="csr")
        pole=sp.csr_matrix(np.tile(forward[-1,1:-1],(len(y),1)))
        self.pole=sp.kron(pole,sp.eye(len(angles)),format="csr")
        self.cut_derivative=np.repeat(tau_r,len(angles))
        C,theta,_,_=w.a.s.oval(cfg,t,angles)
        self.angular_constant=np.tile(theta-angles,len(y))
        # The literal pole jets are X_h=(P*pi/2)*rho*n(a)+O_2(rho^3)
        # and Phi=A-(P*pi/2)^2*rho^2/2+O_2(rho^4).
        # They give omega_a,pole=1. The exact waist trace is rho_waist/C.

    def matrix(self,coeff):
        return self.g.assemble(coeff,None,None)[:,self.ids]

    def padded(self,M):
        return sp.hstack([sp.csr_matrix((self.n,self.k+1)),M,
            sp.csr_matrix((self.n,self.q))],format="csr")

    def scalar(self,pos):
        return sp.hstack([sp.csr_matrix(self.unit[pos,:,None]),
            sp.csr_matrix((self.n,self.k+self.p)),self.ops[pos]],format="csr")

    def angular_derivative(self,d):
        W=d["W0"];area=d["area"];wu=d["wu"]
        F=d["F"];G=d["G"];fa=d["zx"];fu=d["zy"]
        numerator=F*fu-G*fa
        one=mul(1/(W*area),mul(fu,d["V"])-mul(numerator,d["D1"]))
        two=mul(1/(W*area),mul(fu,d["U"])-mul(2*fa,d["V"])-mul(numerator,d["D2"]))
        physical=self.matrix({1:one,2:two})
        scalar=gn.p.weighted(self.ops[1],-G/(W*area))+gn.p.weighted(self.ops[2],F/(W*area))
        scalar-=gn.p.weighted(self.ops[0],wu*d["W1"]/W)
        first=(-G*self.unit[1]+F*self.unit[2])/(W*area)-wu*d["total0"]/W
        common=-(wu/W)[:,None]*d["Z0"]
        return sp.hstack([sp.csr_matrix(first[:,None]),sp.csr_matrix(common),physical,scalar],format="csr")

    def evaluate(self,x,jac=False,info=False):
        d=gn.fields(self,x)
        q=d["Q"]/d["W0"];root=np.sqrt(q)
        da=self.corrected@d["curl"]
        d0=self.angular_constant+self.pole@d["wu"]
        du=self.cut_derivative*d0
        A1=(d["q1"]*da+d["q2"]*du)/root
        A2=(d["zy"]*da-d["zx"]*du)/(root*d["area"])
        orientation=root*(root+A2)
        if np.min(root+A2)<=0:raise ValueError("registered angular orientation")
        u=q-1+A1*A1
        v=np.sqrt(2)*A1*(root+A2)
        z=q-1+2*root*A2+A2*A2
        if info:
            result=gn.evaluate(self,x,False,True,data=d)
            radius=np.hypot(u-z,np.sqrt(2)*v)
            hi=.5*(u+z+radius);lo=.5*(u+z-radius)
            spec=np.maximum(abs(hi/(1+hi)),abs(lo/(1+lo)))
            i=int(np.argmax(spec));iy,ia=divmod(i,len(self.angles))
            result.update(registered=float(spec[i]),registered_at=[float(self.g.y[iy]),float(self.angles[ia])],
                registered_jacobian=float(orientation.min()),
                pole_angle=float(np.max(abs(d0))),integrated_error=float(np.max(np.hypot(A1,A2))))
            return result
        raw=gn.evaluate(self,x,jac,False,data=d)
        price=self.cfg["registered"]
        if not jac:return np.r_[raw,price*u,price*v,price*z]
        f,J=raw;n=self.n
        Cj=J[-2*n:-n]/self.cfg["curl"];Qj=J[-n:]/self.cfg["norm"]
        Wj=self.angular_derivative(d)
        Da=self.corrected@Cj
        Du=gn.p.weighted(self.pole@Wj,self.cut_derivative)
        ia=d["ia"];ib=d["ib"];ic=d["ic"];grad=d["grad"]
        q1=d["q1"];q2=d["q2"];D1=d["D1"];D2=d["D2"]
        Phi1=self.scalar(1);Phi2=self.scalar(2)
        first=self.padded(self.matrix({1:-mul(ia,grad)-mul(q1,D1),
            2:-mul(ib,grad)-mul(q2,D1)}))
        first+=gn.p.weighted(Phi1,ia)+gn.p.weighted(Phi2,ib)
        second=self.padded(self.matrix({1:-mul(ib,grad)-mul(q1,D2),
            2:-mul(ic,grad)-mul(q2,D2)}))
        second+=gn.p.weighted(Phi1,ib)+gn.p.weighted(Phi2,ic)
        J1=gn.p.weighted(Da,q1/root)+gn.p.weighted(Du,q2/root)
        J1+=gn.p.weighted(first,da/root)+gn.p.weighted(second,du/root)-gn.p.weighted(Qj,A1/(2*q))
        J2=gn.p.weighted(Da,d["zy"]/(root*d["area"]))-gn.p.weighted(Du,d["zx"]/(root*d["area"]))
        J2+=gn.p.weighted(Phi2,da/(root*d["area"]))-gn.p.weighted(Phi1,du/(root*d["area"]))
        J2-=gn.p.weighted(Qj,A2/(2*q))
        area_jac=self.padded(self.matrix({1:D1,2:D2}))
        J2-=gn.p.weighted(area_jac,A2)
        Uj=Qj+gn.p.weighted(J1,2*A1)
        Vj=np.sqrt(2)*(gn.p.weighted(J1,root+A2)+gn.p.weighted(Qj,A1/(2*root))+gn.p.weighted(J2,A1))
        Zj=gn.p.weighted(Qj,1+A2/root)+gn.p.weighted(J2,2*(root+A2))
        whole=sp.vstack([J,price*Uj,price*Vj,price*Zj],format="csr")
        whole.eliminate_zeros()
        return np.r_[f,price*u,price*v,price*z],whole

class LocalFamily(BaseFamily):
    def __init__(self,cfg,times,seed):
        self.cfg=cfg;self.times=times
        full=grid(cfg)
        angles=np.unique(np.r_[0.,np.pi/2,np.pi/2*(np.arange(cfg["angles"])+cfg["shift"])/cfg["angles"],cfg["xs"]])
        self.obj=[Patch(cfg,t,full,angles,(1-t)*seed[0]+t*seed[1]) for t in times]
        o=self.obj[0]
        self.k=o.k+1;self.p=o.p;self.q=o.q;self.n=sum(z.n for z in self.obj)
        self.physical_times=np.array(cfg.get("physical_times",[0.,1.]))
        self.scalar_times=np.array(cfg.get("scalar_times",[0.,.5,1.]))
        self.total=self.k+len(self.physical_times)*self.p+len(self.scalar_times)*self.q
        self.maps=[self.mapping(t) for t in times]

    def mapping(self,t):
        k,p,q=self.k,self.p,self.q
        rows=list(range(k));cols=list(range(k));data=[1.]*k
        physical=CubicSpline(self.physical_times,np.eye(len(self.physical_times)),axis=0)(t)
        scalar=CubicSpline(self.scalar_times,np.eye(len(self.scalar_times)),axis=0)(t)
        for j,v in enumerate(physical):
            rows.extend(range(k,k+p));cols.extend(range(k+j*p,k+(j+1)*p));data.extend([v]*p)
        begin=k+len(physical)*p
        for j,v in enumerate(scalar):
            rows.extend(range(k+p,k+p+q));cols.extend(range(begin+j*q,begin+(j+1)*q));data.extend([v]*q)
        return sp.csr_matrix((data,(rows,cols)),shape=(k+p+q,self.total))

def refine_times(data,family):
    x=data["X"];k=family.k;p=family.p;q=family.q
    old_h=data["physical_times"] if "physical_times" in data else np.array([0.,1.])
    old_f=data["scalar_times"] if "scalar_times" in data else np.array([0.,.5,1.])
    new_h=family.f.physical_times;new_f=family.f.scalar_times
    nh=len(old_h);nf=len(old_f)
    assert len(x)==k+1+nh*p+nf*q
    H=x[k+1:k+1+nh*p].reshape(nh,p)
    F=x[k+1+nh*p:].reshape(nf,q)
    errors=[]
    def interpolate(times,values,knots):
        assert len(knots)>=len(times)
        for knot in times[2:-2]:
            if not np.any(abs(knots[2:-2]-knot)<1.e-14):
                raise ValueError("time refinement must preserve every effective cubic break")
        before=CubicSpline(times,values,axis=0)
        value=before(knots)
        after=CubicSpline(knots,value,axis=0)
        test=np.unique(np.r_[np.linspace(0.,1.,129),times,knots])
        row=[float(np.max(abs(before(test,j)-after(test,j)))) for j in range(3)]
        errors.append(row)
        if max(row)>2.e-9*max(1.,float(np.max(abs(values)))):
            raise ValueError("exact time prolongation check")
        return value.ravel()
    y=np.r_[x[:k+1],interpolate(old_h,H,new_h),interpolate(old_f,F,new_f)]
    w.a.s.log("EXACT_TIME_PROLONGATION",old_physical=old_h.tolist(),physical=new_h.tolist(),
        old_scalar=old_f.tolist(),scalar=new_f.tolist(),jet_discrepancies=errors,
        old_unknowns=len(x),unknowns=len(y))
    return y

def audit(o,x):
    f,J=o.evaluate(x,True);n=o.n
    v=np.random.default_rng(307).normal(size=len(x));v/=np.linalg.norm(v)
    ad=J@v;rows=[]
    for step in [1.e-5,1.e-6,1.e-7,1.e-8]:
        try:
            fd=(o.evaluate(x+step*v)-o.evaluate(x-step*v))/(2*step)
            rows.append(dict(step=step,complete=float(np.linalg.norm(fd-ad)/np.linalg.norm(ad)),
                registered=float(np.linalg.norm((fd-ad)[-3*n:])/np.linalg.norm(ad[-3*n:]))))
        except ValueError as e:rows.append(dict(step=step,error=str(e)))
    w.a.s.log("INTEGRATED_GRAM_DERIVATIVE",rows=rows)
    good=[r for r in rows if "registered" in r]
    if not good or min(r["registered"] for r in good)>2.e-5:raise ValueError("integrated actual Jacobian audit")

def checks(cfg,seed,x,integral):
    times=np.arange(9)/8
    fine=dict(cfg,angles=83,shift=.713,registration_subdivisions=max(8,2*cfg["registration_subdivisions"]))
    out=[]
    for t in times:
        o=driver.Family(fine,[t],seed,integral)
        local,lam,J,M,err=o.physical(x,0)
        v=o.f.obj[0].evaluate(local,info=True)
        out.append(dict(t=float(t),registered=v["registered"],registered_at=v["registered_at"],
            jacobian=v["registered_jacobian"],relative_norm=v["relative_norm"],
            curl=v["angle_curl"],hess=v["potential_hessian"],focus=v["focal"],
            nest=v["nest"],radius=v["radius"],pole_angle=v["pole_angle"],
            root_singular=float(np.linalg.svd(M,compute_uv=False)[-1]),root_residual=err.tolist(),
            area=float(x[0]),mean_curvature=float(x[o.k])))
    return out

def main():
    w.a.install();w.a.install_patch()
    gn.old_evaluate=BasePatch.evaluate
    w.Patch=Patch;w.Family=LocalFamily
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    file=Path(cfg["sources"][0]["input"])
    assert hashlib.sha256(file.read_bytes()).hexdigest()==cfg["sources"][0]["sha"]
    data=np.load(file,allow_pickle=False);seed=data["seed"];x=None
    integral=driver.g.Integrals(cfg);integral.B=data["B"];integral.axes=data["axes"].tolist()
    report=[]
    for j,stage in enumerate(cfg["schedule"]):
        cfg.update(stage);o=driver.Family(cfg,cfg["times"],seed,integral)
        if x is None:x=refine_times(data,o)
        if j==0:audit(o.f.obj[0],o.physical(x,0)[0])
        def checkpoint(z,iteration,cost,mu):
            target=out/"registered-cap-live.npz";temp=out/"registered-cap-live.tmp"
            with temp.open("wb") as handle:
                np.savez_compressed(handle,X=z,seed=seed,B=integral.B,axes=np.array(integral.axes),
                    implicit=True,quad=np.array([16,64]),physical_times=np.array(cfg.get("physical_times",[0.,1.])),
                    scalar_times=np.array(cfg.get("scalar_times",[0.,.5,1.])),
                    stage=j,iteration=iteration,cost=cost,mu=mu)
            temp.replace(target)
            w.a.s.log("PHYSICAL_CHECKPOINT",stage=j,iteration=iteration,cost=cost,mu=mu,
                sha=hashlib.sha256(target.read_bytes()).hexdigest())
        o.checkpoint=checkpoint
        checkpoint(x,0,float(o.evaluate(x)[0]),cfg["mu"])
        x=driver.clock.solve(o,x)
        file=out/f"registered-cap-{j}.npz"
        np.savez_compressed(file,X=x,seed=seed,B=integral.B,axes=np.array(integral.axes),
            implicit=True,quad=np.array([16,64]),physical_times=np.array(cfg.get("physical_times",[0.,1.])),
                    scalar_times=np.array(cfg.get("scalar_times",[0.,.5,1.])))
        del o
        result=checks(cfg,seed,x,integral)
        row=dict(stage=j,sha=hashlib.sha256(file.read_bytes()).hexdigest(),checks=result)
        report.append(row);w.a.s.log("ACTUAL_REGISTERED_CAP",**row)
        (out/"registered-cap.json").write_text(json.dumps(report))
        for r in result:
            for y,a in [r["registered_at"],r["focus"][1:3],r["nest"][1:3]]:
                if not np.any(np.isclose(cfg["ys"],y,atol=.0003)):cfg["ys"].append(y)
                if not np.any(np.isclose(cfg["xs"],a,atol=.001)):cfg["xs"].append(a)
if __name__=="__main__":main()

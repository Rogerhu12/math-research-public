"""Correct the actual spectral long-shoulder cap by pole-regular C2 physical fields."""
import hashlib
import json
import sys
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from scipy.sparse import bmat, csr_matrix, eye
import r940_evaluate_the_actual_spectrally_extended_chiral_cap_at_arbitrary_material_points as inherited
j=inherited.j
PI=np.pi
JETS=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))


class Directions:
    """Every column is an actual Cartesian scalar field, zero with two jets at y=b."""
    def __init__(self,b,n,frequency,degree=5):
        self.b=float(b);self.n=int(n);self.degree=int(degree);self.frequency=int(frequency)
        self.sb=1-self.b*self.b;self.free=self.n-3
        knots=np.r_[np.zeros(degree+1),np.arange(1,n-degree)/(n-degree),np.ones(degree+1)]
        self.spline=BSpline(knots,np.eye(n)[:,:self.free],degree,extrapolate=False)
        self.keys=[(m,s,a) for m in range(frequency+1) for s in range(2 if m else 1)
                   for a in ((0,1) if m%2 else (2,))]
        self.axes=np.repeat([a for m,s,a in self.keys],self.free)

    def basis(self,t,u,world=None):
        t=np.asarray(t);u=np.asarray(u);r=np.sin(t);y=np.cos(t)
        x=r*r/self.sb;active=x<1;xc=np.clip(x,0,1)
        xp=2*r*y/self.sb;xpp=2*(y*y-r*r)/self.sb
        B=self.spline(xc);B1=self.spline(xc,1)*xp[:,None]
        B2=self.spline(xc,2)*xp[:,None]**2+self.spline(xc,1)*xpp[:,None]
        B[~active]=0;B1[~active]=0;B2[~active]=0
        out=np.empty((6,len(t),len(self.axes)))
        for i,(m,tag,axis) in enumerate(self.keys):
            denom=self.sb**(m/2)
            if m==0:
                R=np.ones(len(t));R1=0*r;R2=0*r
            else:
                R=r**m/denom;R1=m*r**(m-1)*y/denom
                R2=-m*r**m/denom
                if m>=2:R2+=m*(m-1)*r**(m-2)*y*y/denom
            V=R[:,None]*B
            V1=R1[:,None]*B+R[:,None]*B1
            V2=R2[:,None]*B+2*R1[:,None]*B1+R[:,None]*B2
            if tag:h,h1=np.sin(m*u),m*np.cos(m*u)
            else:h,h1=np.cos(m*u),-m*np.sin(m*u)
            angular=(h,h1,-m*m*h);radial=(V,V1,V2)
            for k,(a,c) in enumerate(JETS):
                out[k,:,i*self.free:(i+1)*self.free]=radial[a]*angular[c][:,None]
        return out


class World:
    def __init__(self,seed,directions,coefficients):
        self.seed=seed;self.directions=directions;self.coefficients=np.asarray(coefficients)
        self.b=seed.b

    def jets(self,t,u):
        t,u=np.broadcast_arrays(np.asarray(t,float),np.asarray(u,float));t=t.ravel();u=u.ravel()
        chunks=[]
        for start in range(0,len(t),400):
            a=t[start:start+400];b=u[start:start+400]
            F=self.seed.jets(a,b);B=self.directions.basis(a,b)
            for axis in range(3):
                ids=np.flatnonzero(self.directions.axes==axis)
                F[:,:,axis]+=B[:,:,ids]@self.coefficients[ids]
            chunks.append(F)
        return np.concatenate(chunks,axis=1) if chunks else np.empty((6,0,3))


def constraints(F,C,cfg):
    # Principal curvatures are evaluated on the actual position two-jet.
    rho=cfg["radius"]
    val,J=j.physical.actual_constraints(F,C,rho,cfg["diameter_ceiling"],cfg["focal_goal"])
    X,U,V=F[:3];cross=np.cross(U,V);area=np.linalg.norm(cross,axis=1);N=cross/area[:,None]
    A=np.array([1.,1.,cfg["vertical_support_weight"]])
    support=np.sum(N*A*(X-rho*N),axis=1)
    val[2]=6*(cfg["support_floor"]-support)
    val[4]=2*(cfg["area_floor"]-area)
    if C is not None:
        dx,du,dv=C[:3]
        dot=lambda a,b:np.einsum("ni,ni->n",a,b)
        md=lambda a,b:np.einsum("ni,nip->np",a,b)
        a,b,c=dot(U,U),dot(U,V),dot(V,V)
        au=(c[:,None]*U-b[:,None]*V)/(area*area)[:,None]
        av=(a[:,None]*V-b[:,None]*U)/(area*area)[:,None]
        target=A*(X-2*rho*N)
        change=md(N*A,dx)-dot(au,target)[:,None]*md(N,du)-dot(av,target)[:,None]*md(N,dv)
        J[2]=-6*change
    return val,J


class Prepared(j.Prepared):
    def __init__(self,seed,directions,shape,offset):
        nr,nu=shape
        t=(np.arange(nr)+offset[0])*PI/(2*nr)
        u=(np.arange(nu)+offset[1])*2*PI/nu
        q=np.column_stack((np.repeat(t,nu),np.tile(u,nr)))
        self.q=q;self.shape=(nr,nu);self.axes=directions.axes
        self.base=seed.jets(q[:,0],q[:,1])
        self.B=directions.basis(q[:,0],q[:,1])
        self.ids=[np.flatnonzero(self.axes==i) for i in range(3)]
        self.B_axes=[np.ascontiguousarray(self.B[:,:,ids]) for ids in self.ids]
        # A fixed radial normalization changes neither generalized metric eigenvalue
        # nor principal curvature; it avoids a singular numerical area at the pole.
        E=np.sum(self.base[1]**2,axis=1).reshape(nr,nu).mean(axis=1)
        G=np.sum(self.base[2]**2,axis=1).reshape(nr,nu).mean(axis=1)
        self.sc=np.repeat(np.sqrt(np.column_stack((E,G))),nu,axis=0)
        self.J=np.broadcast_to(np.eye(2),(len(q),2,2)).copy()
        self.t0=self.B[1]/self.sc[:,0,None]
        self.t1=self.B[2]/self.sc[:,1,None]
        self.factor=np.stack((np.ones(len(q)),self.sc[:,0],self.sc[:,1],
                              self.sc[:,0]**2,self.sc.prod(axis=1),self.sc[:,1]**2))
        del self.B

    def geo(self,z,cfg,indices=None):
        F=self.state(z)
        if indices is None:
            return constraints(F/self.factor[:,:,None],None,cfg)[0]
        F=F[:,indices]/self.factor[:,indices,None]
        C=np.zeros((6,len(indices),3,len(z)))
        for axis,ids in enumerate(self.ids):
            tmp=C[:,:,axis,:]
            tmp[:,:,ids]=self.B_axes[axis][:,indices]/self.factor[:,indices,None]
        return constraints(F,C,cfg)

    def summary(self,z,cfg):
        metric=self.metric(z)[2];v=self.geo(z,cfg)
        q=self.q[int(v[:2].max(axis=0).argmax())]
        return {"metric":metric,"focal":float(v[:2].max()+cfg["focal_goal"]),
                "support":float(cfg["support_floor"]-v[2].max()/6),
                "D":float(cfg["diameter_ceiling"]+v[3].max()/3),
                "scaled_area":float(cfg["area_floor"]-v[4].max()/2),
                "physical_violation":float(v.max()),"worst_focal_y_u":[float(np.cos(q[0])),float(q[1])]}


def active_indices(values,shape,keep):
    n,m=shape;out=[]
    for a in values:
        surf=a.reshape(n,m)
        top=np.argpartition(a,-min(keep,len(a)))[-min(keep,len(a)):]
        rings=np.arange(n)*m+surf.argmax(axis=1)
        sectors=[]
        for g in np.array_split(np.arange(m),24):
            i,k=np.unravel_index(surf[:,g].argmax(),(n,len(g)))
            sectors.append(i*m+g[k])
        out.append(np.unique(np.r_[top,rings,sectors]))
    return out


def proposal(vm,Am,vg,Ag,phase,metric_ceiling,trust):
    if phase=="geometry":
        objective_v=vg[:2].reshape(-1)
        objective_A=Ag[:2].reshape(-1,Am.shape[1])
        hard_v=np.r_[vg[2:].reshape(-1),vm-metric_ceiling]
        hard_A=np.vstack((Ag[2:].reshape(-1,Am.shape[1]),Am))
    else:
        objective_v,objective_A=vm,Am
        hard_v,hard_A=vg.reshape(-1),Ag.reshape(-1,Am.shape[1])
    n=Am.shape[1]
    scale=np.maximum(.03,np.maximum(np.max(abs(objective_A),axis=0),np.max(abs(hard_A),axis=0)))
    I=eye(n)
    M=bmat([[csr_matrix(objective_A/scale),None,csr_matrix(-np.ones((len(objective_v),1)))],
            [csr_matrix(hard_A/scale),None,None],
            [I,-I,None],[-I,-I,None],[None,csr_matrix(np.ones((1,n))),None]],format="csr")
    rhs=np.r_[-objective_v,-hard_v,np.zeros(2*n),trust]
    cost=np.r_[np.zeros(n),np.full(n,2e-5),1.]
    result=linprog(cost,A_ub=M,b_ub=rhs,bounds=[(-.18,.18)]*n+[(0,.18)]*n+[(-.025,None)],method="highs")
    if not result.success:return None,{"status":int(result.status),"message":result.message}
    return result.x[:n]/scale,{"predicted":float(result.x[-1]),"l1":float(result.x[n:2*n].sum())}


def save(out,label,z,directions,seed_sha,parent_sha,extra=None):
    f=out/(label+".npz")
    np.savez_compressed(f,physical_coefficients=z,radial_basis=directions.n,degree=directions.degree,
                       frequency=directions.frequency,protected_y=directions.b,seed_member_sha=seed_sha,
                       original_world_sha=parent_sha)
    return {"file":f.name,"sha256":hashlib.sha256(f.read_bytes()).hexdigest(),"bytes":f.stat().st_size,
            "state":extra}


def derivative_gate(work,z,cfg):
    v,J,p=work.metric(z,True)
    direction=np.sin(.731*np.arange(len(z))+1)
    direction/=max(1.,np.max(abs(J@direction)))*3
    h=2e-6
    fd=(work.metric(z+h*direction)[0]-work.metric(z-h*direction)[0])/(2*h)
    gap=abs(v[0]+v[1])>2e-5
    em=float(np.max(abs(fd-J@direction)[:,gap]))
    ids=np.unique(np.r_[np.linspace(0,len(work.q)-1,157,dtype=int),work.geo(z,cfg).argmax(axis=1)])
    g,D=work.geo(z,cfg,ids)
    fp=work.geo(z+h*direction,cfg)[:,ids];fm=work.geo(z-h*direction,cfg)[:,ids]
    eg=float(np.max(abs((fp-fm)/(2*h)-D@direction)))
    if max(em,eg)>3e-5:raise ArithmeticError(("actual full metric/normal constraint derivatives",em,eg))
    return {"metric":em,"geometry":eg,"step":h,"directions":len(z)}


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3])
    out.mkdir(exist_ok=True,parents=True)
    sf=next(root.rglob("spectrally-extended-physical-chiral-cap-and-waist-terminal.npz"))
    pf=next(root.rglob("chiral-closed-cap-with-a-developed-periodic-negative-strip.npz"))
    ss=hashlib.sha256(sf.read_bytes()).hexdigest();ps=hashlib.sha256(pf.read_bytes()).hexdigest()
    if cfg.get("seed_member_sha") and ss!=cfg["seed_member_sha"]:raise ArithmeticError("changed spectral seed")
    if ps!=cfg["parent_member"]:raise ArithmeticError("changed old literal world")
    seed=inherited.Evaluator(np.load(sf),np.load(pf),cfg)
    directions=Directions(seed.b,cfg["physical_basis_count"],cfg["physical_frequency"],cfg["physical_degree"])
    z=np.zeros(len(directions.axes))
    work=Prepared(seed,directions,cfg["physical_work"],(.317,.719))
    guard=Prepared(seed,directions,cfg["physical_guard"],(.783,.193))
    before=guard.summary(z,cfg);gate=derivative_gate(work,z,cfg)
    initial=save(out,"actual-initial-spectral-cap",z,directions,ss,ps,before)
    print("INITIAL "+json.dumps({"sha":initial,"guard":before,"derivative":gate}),flush=True)
    ceiling=max(cfg["metric_ceiling"],before["metric"]["peak"]+.035)
    history=[];trials=[];bank=np.empty(0,dtype=int);attempt=0
    for step in range(cfg["physical_steps"]):
        v,J,wp=work.metric(z,True);gp=guard.summary(z,cfg);wg=work.geo(z,cfg)
        phase="geometry" if max(wg[:2].max(),gp["focal"]-cfg["focal_goal"])>0 else "metric"
        ids=active_indices(v,work.shape,cfg["metric_contacts"])
        vm=np.concatenate([a[ix] for a,ix in zip(v,ids)])
        Am=np.vstack([a[ix] for a,ix in zip(J,ids)])
        sel=active_indices(wg,work.shape,cfg["geometry_contacts"])
        bank=np.unique(np.r_[bank,*sel]);vg,Ag=work.geo(z,cfg,bank)
        accepted=False
        for trust in cfg["physical_trust"]:
            dz,pred=proposal(vm,Am,vg,Ag,phase,ceiling,trust)
            if dz is None:
                trials.append({"step":step,"trust":trust,"phase":phase,"proposal":pred})
                continue
            for half in range(cfg["physical_halvings"]):
                q=z+2.**(-half)*dz
                wm=work.metric(q)[2];wv=work.geo(q,cfg)
                candidate={"step":step,"trust":trust,"half":half,"phase":phase,"prediction":pred,
                           "work_metric":wm,"work_physical":float(wv.max())}
                attempt+=1
                physical_ok=wv[2:].max()<=2e-7
                if phase=="geometry":
                    improve=wv[:2].max()<wg[:2].max()-max(1e-7,1e-5*abs(wg[:2].max()))
                    ok=physical_ok and improve and wm["peak"]<ceiling
                else:
                    ok=physical_ok and wv[:2].max()<=2e-7 and wm["peak"]<wp["peak"]-1e-8
                if ok:
                    cg=guard.summary(q,cfg);candidate["guard"]=cg
                    ok=cg["support"]>=cfg["support_floor"]-4e-8 and cg["D"]<=cfg["diameter_ceiling"]+7e-8
                    ok=ok and cg["scaled_area"]>=cfg["area_floor"]-1e-7
                    if phase=="geometry":
                        ok=ok and cg["focal"]<gp["focal"]-1e-7 and cg["metric"]["peak"]<ceiling
                    else:
                        ok=ok and cg["focal"]<=cfg["focal_goal"]+2e-7 and cg["metric"]["peak"]<gp["metric"]["peak"]-1e-8
                candidate["accepted"]=bool(ok)
                candidate["state"]=save(out,("accepted" if ok else "rejected")+"-%04d"%attempt,q,directions,ss,ps)
                trials.append(candidate)
                if ok:
                    z=q;history.append(candidate);accepted=True
                    print("ACCEPT "+json.dumps(candidate),flush=True);break
                bank=np.unique(np.r_[bank,wv.argmax(axis=1)])
            if accepted:break
        if not accepted:
            print("NO_ACCEPT "+json.dumps({"step":step,"phase":phase,"work":wp,"guard":gp}),flush=True)
            break
    after=guard.summary(z,cfg)
    final=save(out,"actual-final-physical-spectral-cap",z,directions,ss,ps,after)
    del work,guard
    audit=Prepared(seed,directions,cfg["physical_independent"],(.491,.827))
    independent0=audit.summary(np.zeros_like(z),cfg);independent=audit.summary(z,cfg)
    # A local finite difference of the actual position verifies the derivative labels
    # on both sides of the fixed collar as well as inside the moving cap.
    w=World(seed,directions,z);q=np.arange(39);tt=.017+1.53*np.mod(.181+.61803399*q,1)
    uu=2*PI*np.mod(.417+.713973*q,1);h=1e-6
    F=w.jets(tt,uu);dt=(w.jets(tt+h,uu)-w.jets(tt-h,uu))/(2*h)
    du=(w.jets(tt,uu+h)-w.jets(tt,uu-h))/(2*h)
    fd=[float(np.max(abs(v))) for v in (dt[0]-F[1],du[0]-F[2],dt[1]-F[3],du[1]-F[4],dt[2]-F[4],du[2]-F[5])]
    report={"seed_member":ss,"original_world":ps,"basis":[directions.n,directions.degree,directions.frequency],
            "directions":len(z),"accepted":len(history),"initial":before,"final":after,
            "independent_before":independent0,"independent_after":independent,"full_derivative_gate":gate,
            "actual_position_differentials":fd,"final_member":final,"history":history,"trials":trials,
            "scope":"sampled actual coordinate corrections; no interval tube, no common-g time family"}
    (out/"complete-physical-spectral-cap-correction.json").write_text(json.dumps(report,indent=2)+"\n")
    print("FINAL "+json.dumps({k:v for k,v in report.items() if k not in ("history","trials")}),flush=True)


if __name__=="__main__":main()

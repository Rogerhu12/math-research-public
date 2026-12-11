"""The actual free Cartesian angular field uses its own waist clock of period eight."""
from pathlib import Path
import numpy as np
from scipy import sparse as sp
from scipy.interpolate import BSpline
import json,sys,hashlib
import r940_continue_the_actual_cartesian_cap_with_panel_integrals_and_material_angle_curl as cart
import r940_free_the_actual_material_angle_with_its_necessary_waist_jet_and_optimize_three_relative_gram_components as free
gn=cart.gn
p=cart.p
a=cart.a
c=cart.c
mul=gn.mul
proj=gn.proj
weighted=gn.p.weighted
BasePatch=p.Patch

class Patch(BasePatch):
    def __init__(self,cfg,t,y,idx,seed):
        super().__init__(cfg,t,y,idx,seed)
        angle=idx*8./self.rim.n*p.W
        knots=cfg["angle_knots"]
        spline=BSpline(np.r_[[0.]*5,knots,[1.]*5],np.eye(len(knots)+4)[:,3:-2],5)
        modes=2*np.arange(1,cfg["angle_modes"]+1)
        self.angle_base=np.stack([np.tile(angle,len(y)),np.full(self.n,p.W),np.zeros(self.n)])
        self.angle_ops=[]
        for i,j in [(0,0),(1,0),(0,1)]:
            H=(p.W*modes)**i*np.sin(angle[:,None]*modes[None,:]+i*np.pi/2)
            self.angle_ops.append(sp.kron(sp.csr_matrix(spline(y,j)),sp.csr_matrix(H),format="csr"))
        self.nphi=self.q;self.nangle=self.angle_ops[0].shape[1]
        self.q+=self.nangle
    def split(self,x):
        return super().split(x[:-self.nangle])
    def evaluate(self,x,jac=False,info=False):
        d=gn.fields(self,x)
        cfg=self.cfg;W=d["W0"];Wp=d["W1"]
        if d["A"]<=0 or min(np.min(d["z"]),np.min(d["delta"]),np.min(d["zy"]))<=0:
            raise ValueError("signed physical potential")
        theta,ta,tu=self.angle_base+np.stack([O@x[-self.nangle:] for O in self.angle_ops])
        orient=(ta*d["zy"]-tu*d["zx"])/d["area"]
        if orient.min()<=0:raise ValueError("physical angular graph")
        a1=d["ia"]*ta+d["ib"]*tu;a2=d["ib"]*ta+d["ic"]*tu
        V=mul(a1,d["U"])+mul(a2,d["V"])
        norm=proj(V,V)
        q=d["Q"]/W
        cross=d["q1"]*ta+d["q2"]*tu
        z=W*norm
        mid=.5*(q+z);gap=np.hypot(.5*(q-z),cross)
        high=mid+gap;low=orient*orient/high
        upper=1-1/high;lower=1/low-1
        spec=np.maximum(upper,lower)
        if info:
            raw=self.domain.evaluate(d["h"],info=True)
            j=int(np.argmax(spec));iy,ia=divmod(j,len(self.g.ix))
            return dict(registered=float(spec[j]),registered_at=[float(self.g.y[iy]),float(self.g.ix[ia]*8/self.rim.n)],
                jacobian=float(orient.min()),relative_norm=float(np.max(abs(q-1))),
                angle_cross=float(np.max(abs(cross))),angle_norm=float(np.max(abs(z-1))),
                upper=float(upper.max()),lower=float(lower.max()),focus=raw["focal"],
                radius=float(np.max(p.norm(d["X"]))),area=raw["area"],pole=raw["pole"],
                monotone=float(d["zy"].min()))
        raw=self.domain.evaluate(d["h"],jac,False)
        price=cfg["registered"];target=cfg["strain_goal"];penalty=cfg["strain_weight"]
        sharp=cfg["strain_sharp"]
        n=self.n;k=self.k+1
        values=[raw[0] if jac else raw,price*(q-1),price*np.sqrt(2)*cross,price*(z-1)]
        if jac:
            geometry=sp.hstack([sp.csr_matrix((len(raw[0]),k)),raw[1][:,self.ids],
                sp.csr_matrix((len(raw[0]),self.q))],format="csr")
            q1=d["q1"];q2=d["q2"];grad=d["grad"]
            O=self.ops;T=self.angle_ops
            def row(first,common,one,two,scalar,angle):
                H=self.g.assemble({1:one,2:two},None,None)[:,self.ids]
                return sp.hstack([sp.csr_matrix(first[:,None]),sp.csr_matrix(common),
                    H,scalar,angle],format="csr")
            Qj=row((2*q1*self.unit[1]+2*q2*self.unit[2]-q*d["total0"])/W,
                -(q/W)[:,None]*d["Z0"],mul(-2*q1/W,grad),mul(-2*q2/W,grad),
                weighted(O[1],2*q1/W)+weighted(O[2],2*q2/W)-weighted(O[0],q*Wp/W),
                sp.csr_matrix((n,self.nangle)))
            Cj=row(a1*self.unit[1]+a2*self.unit[2],np.zeros((n,self.k)),
                -mul(q1,V)-mul(a1,grad),-mul(q2,V)-mul(a2,grad),
                weighted(O[1],a1)+weighted(O[2],a2),weighted(T[1],q1)+weighted(T[2],q2))
            Zj=row(norm*d["total0"],norm[:,None]*d["Z0"],
                mul(-2*W*a1,V),mul(-2*W*a2,V),weighted(O[0],norm*Wp),
                weighted(T[1],2*W*a1)+weighted(T[2],2*W*a2))
            matrices=[geometry,price*Qj,price*np.sqrt(2)*Cj,price*Zj]
            alpha=.5*np.arctan2(2*cross,q-z)
        if penalty>0:
            for sign,e,lam in [(1,upper,high),(-1,lower,low)]:
                excess=np.maximum(e-target,0.)
                values.append(penalty*np.where(excess<sharp,excess*excess/(2*sharp),excess-sharp/2))
                if jac:
                    c=np.cos(alpha);s=np.sin(alpha)
                    if sign<0:c,s=-s,c
                    weight=sign*penalty*np.minimum(excess/sharp,1.)/(lam*lam)
                    matrices.append(weighted(Qj,weight*c*c)+weighted(Cj,2*weight*c*s)+weighted(Zj,weight*s*s))
        if not jac:return np.concatenate(values)
        A=sp.vstack(matrices,format="csr");A.eliminate_zeros()
        return np.concatenate(values),A


def initialize(data,cfg,seed):
    X=data["X"]
    if "cartesian_free_angle" in data:return X.copy()
    check=dict(cfg,angles=13,off=[.3],ys=[.0001,.9999],xs=[0.])
    old=a.regular.joined.Joined(check,[0.],seed)
    y=old.expanded(X[:-1])
    p.Patch=Patch
    new=a.regular.joined.Joined(check,[0.],seed)
    n=new.obj[0].nangle
    k=old.k;d=old.d
    assert new.d==d+n
    expanded=np.r_[y[:k+d],np.zeros(n),y[k+d:],np.zeros(n)]
    result=np.r_[new.pack(expanded),X[-1]]
    recovered=new.expanded(result[:-1])
    error=float(np.max(abs(recovered-expanded)))
    p.log("CARTESIAN_ANGLE_INCLUSION",before=len(X),after=len(result),discrepancy=error,zero_angle_terms=n)
    assert error<1.e-12
    return result

def checks(cfg,x,integral,seed):
    fine=a.Integrals(cfg,seed,24,128)
    compact=dict(cfg,angles=11,off=[.291],ys=[.01,.97],xs=[0.])
    y=np.unique(np.r_[p.hits(np.array(cfg["knots"]),[.037,.219,.427,.657,.883]),.00001,.0002,.998,.99997])
    n=cfg["nodes"];idx=np.unique(np.r_[0,n//4,3:n//4:17]).astype(int)
    rows=[]
    for t in np.arange(9)/8:
        o=c.Family(compact,[t],seed,integral)
        local,lam,J,M,err=o.physical(x,0)
        values=[]
        for yy in np.array_split(y,8):
            z=Patch(cfg,t,yy,idx,(1-t)*seed[0]+t*seed[-1])
            values.append(z.evaluate(local,info=True))
        worst=max(values,key=lambda v:v["registered"])
        error=fine.value(local[o.k:o.k+o.p],t)-np.array([x[0],x[-1]])
        row=dict(t=float(t),registered=worst["registered"],registered_at=worst["registered_at"],
            root_singular=float(np.linalg.svd(M,compute_uv=False)[-1]),root_residual=err.tolist(),
            independent_integral_error=error.tolist(),target=[float(x[0]),float(x[-1])])
        for key in ["relative_norm","angle_cross","angle_norm","focus","radius","upper","lower"]:
            row[key]=max(v[key] for v in values)
        for key in ["monotone","jacobian","area"]:row[key]=min(v[key] for v in values)
        rows.append(row)
    return rows

def main():
    p.inactive_geometry()
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    file=Path(cfg["sources"][0]["input"])
    assert hashlib.sha256(file.read_bytes()).hexdigest()==cfg["sources"][0]["sha"]
    data=np.load(file,allow_pickle=False);seed=data["seed"]
    integral=a.Integrals(cfg,seed);integral.B=data["B"];integral.axes=data["axes"].tolist()
    x=None;rows=[]
    def save(path,z,**kw):
        temp=out/"cart-angle.tmp"
        with temp.open("wb") as handle:
            np.savez_compressed(handle,X=z,seed=seed,B=integral.B,axes=np.array(integral.axes),
                cartesian_implicit=True,cartesian_free_angle=True,quad=np.array([12,16]),nodes=cfg["nodes"],
                angle_modes=cfg["angle_modes"],**kw)
        temp.replace(path)
        return hashlib.sha256(path.read_bytes()).hexdigest()
    for j,stage in enumerate(cfg["schedule"]):
        cfg.update(stage)
        if x is None:x=initialize(data,cfg,seed)
        p.Patch=Patch
        o=c.Family(cfg,cfg["phases"],seed,integral)
        assert len(x)==o.total
        if j==0:
            u=o.physical(x,0)[0]
            free.audit(o.f.obj[0],u)
            p.log("CARTESIAN_REGISTERED_INPUT",actual=o.f.obj[0].evaluate(u,info=True),
                sha=save(out/"cart-angle-input.npz",x))
        def checkpoint(z,iteration,cost,mu):
            sha=save(out/"cart-angle-live.npz",z,stage=j,iteration=iteration,cost=cost,mu=mu)
            p.log("PHYSICAL_CHECKPOINT",stage=j,iteration=iteration,cost=cost,mu=mu,sha=sha)
        o.checkpoint=checkpoint
        checkpoint(x,0,float(o.evaluate(x)[0]),cfg["mu"])
        x=c.clock.solve(o,x)
        sha=save(out/f"cart-angle-{j}.npz",x)
        del o
        r=checks(cfg,x,integral,seed)
        row=dict(stage=j,sha=sha,checks=r)
        rows.append(row);p.log("CARTESIAN_REGISTERED_GRAM",**row)
        (out/"cart-angle.json").write_text(json.dumps(rows))
        for b in r:
            for y,x0 in [b["registered_at"],b["focus"][1:3]]:
                if not np.any(np.isclose(cfg["ys"],y,atol=.0004)):cfg["ys"].append(y)
                if not np.any(np.isclose(cfg["xs"],x0,atol=.001)):cfg["xs"].append(x0)
if __name__=="__main__":main()

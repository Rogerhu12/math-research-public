"""Fit the two scalar equations that determine the entire metric from its true geodesic waist."""
from pathlib import Path
import numpy as np
from scipy import sparse as sp
import json,sys,hashlib
import r940_solve_the_full_cartesian_area_potential_with_two_implicit_global_invariants as c
a=c.a;p=a.p;mul=p.mul;proj=p.proj
old_evaluate=None

def evaluate(self,x,jac=False,info=False):
    cfg=self.cfg;n=self.n;k=self.k
    B,h,b=self.split(x);A=B[0]
    if not .25<A<3.4:raise ValueError("potential range")
    raw=old_evaluate(self,x,info=True) if info else self.domain.evaluate(h,jac,False)
    jet=np.stack([O@b for O in self.ops])+self.base+A*self.unit
    z,zx,zy=jet[:3];v=z/A
    if not 0<v.min() or not v.max()<1 or not zy.min()>0:raise ValueError("potential coordinate")
    X,U,V,Uu,Uv,Vv=self.g.jets(h)[0]
    E=proj(U,U);F=proj(U,V);G=proj(V,V);det=E*G-F*F
    if det.min()<=0:raise ValueError("Gram")
    N=np.cross(U,V)/np.sqrt(det[:,None])
    ia=G/det;ib=-F/det;ic=E/det
    D1=mul(ia,U)+mul(ib,V);D2=mul(ib,U)+mul(ic,V)
    q1=ia*zx+ib*zy;q2=ib*zx+ic*zy
    grad=mul(q1,U)+mul(q2,V)
    b11=-proj(N,Uu);b12=-proj(N,Uv);b22=-proj(N,Vv)
    K=(b11*b22-b12*b12)/det
    W0=self.profile(A,B[1:],v)
    W1=self.profile(A,B[1:],v,1)/A
    W2=self.profile(A,B[1:],v,2)/(A*A)
    if W0.min()<=0:raise ValueError("profile")
    curvature=K+.5*W2
    if info:
        i=int(np.argmax(abs(curvature)));iy,ix=divmod(i,len(self.g.ix))
        raw.update(gauss=float(np.max(abs(curvature))),gauss_scaled=float(cfg["R"]**2*np.max(abs(curvature))),
            gauss_at=[float(self.g.y[iy]),float(8*self.g.ix[ix]/self.rim.n) if hasattr(self,"rim") else float(self.g.ix[ix])],
            gaussian_range=[float(K.min()),float(K.max())],
            target_curvature_range=[float((-.5*W2).min()),float((-.5*W2).max())])
        return raw
    values=[raw[0] if jac else raw];matrices=[]
    if jac:
        Q=raw[1][:,self.ids]
        matrices.append(sp.hstack([sp.csr_matrix((len(raw[0]),k+1)),Q,sp.csr_matrix((len(raw[0]),self.q))],format="csr"))
        W3=self.profile(A,B[1:],v,3)/A**3
        if hasattr(self,"profile_A"):
            dW2=self.profile_A(A,v,2)/(A*A)-2*W2/A-v*W3
            dW0=self.profile_A(A,v,0)-W1*v
        else:
            dW2=(-4*cfg["start_K"]*A*p.cap.parent.piece(v,2,2)+2*p.cap.parent.piece(1-v,1,2))/(A*A)-2*W2/A-v*W3
            dW0=-4*cfg["start_K"]*A*p.cap.parent.piece(v,2)+2*p.cap.parent.piece(1-v,1)-W1*v
    rate=cfg["gauss"]*cfg["R"]**2
    values.append(rate*curvature)
    if jac:
        c11=b22/det;c12=-b12/det;c22=b11/det
        L=mul(c11,Uu)+mul(2*c12,Uv)+mul(c22,Vv)
        Q=self.g.assemble({1:mul(proj(D1,L),N)-mul(2*K,D1),
            2:mul(proj(D2,L),N)-mul(2*K,D2),
            3:mul(-c11,N),4:mul(-2*c12,N),5:mul(-c22,N)},None,None)[:,self.ids]
        first=.5*(dW2+W3*self.unit[0])
        common=sp.hstack([sp.csr_matrix(first[:,None]),sp.csr_matrix(.5*self.spline(v,2)/(A*A))],format="csr")
        scalar=p.weighted(self.ops[0],.5*W3)
        matrices.append(rate*sp.hstack([common,Q,scalar],format="csr"))
    rate=cfg["norm"]/self.z**2
    values.append(rate*(proj(grad,grad)-W0))
    if jac:
        Q=self.g.assemble({1:mul(-2*q1,grad),2:mul(-2*q2,grad)},None,None)[:,self.ids]
        scalar=p.weighted(self.ops[1],2*q1)+p.weighted(self.ops[2],2*q2)-p.weighted(self.ops[0],W1)
        first=2*q1*self.unit[1]+2*q2*self.unit[2]-W1*self.unit[0]-dW0
        common=sp.hstack([sp.csr_matrix(first[:,None]),sp.csr_matrix(-self.spline(v))],format="csr")
        matrices.append(rate*sp.hstack([common,Q,scalar],format="csr"))
        J=sp.vstack(matrices,format="csr");J.eliminate_zeros()
        return np.concatenate(values),J
    return np.concatenate(values)

class Family(c.Family):
    def evaluate(self,x,jac=False,info=False):
        if not info:return super().evaluate(x,jac,False)
        rows=[]
        for i,o in enumerate(self.f.obj):
            local,q,J,M,r=self.physical(x,i)
            v=o.evaluate(local,info=True)
            rows.append([v["gauss_scaled"],v["potential_norm"],v["potential_hessian"],v["focal"][0]])
        return rows

def inspect_family(cfg,seed,x,integral):
    y=p.hits(np.array(cfg["knots"]),[.043,.297,.573,.814,.967])
    y=np.unique(np.r_[y,.00001,.0002,.998,.99997])
    n=cfg["nodes"];idx=np.unique(np.r_[0,n//4,5:n//4:16]).astype(int)
    times=np.arange(9)/8;o=Family(cfg,times,seed,integral)
    fine=a.Integrals(cfg,seed,24,128);rows=[]
    for i,t in enumerate(times):
        local,q,J,M,r=o.physical(x,i);checks=[];maxrad=0.
        for yy in np.array_split(y,12):
            z=p.Patch(cfg,t,yy,idx,(1-t)*seed[0]+t*seed[1])
            v=z.evaluate(local,info=True);_,h,_=z.split(local)
            maxrad=max(maxrad,float(np.max(p.norm(z.g.jets(h)[0][0]))));checks.append(v)
        h=max(checks,key=lambda z:z["potential_hessian"]);f=max(checks,key=lambda z:z["focal"][0])
        g=max(checks,key=lambda z:z["gauss"])
        error=fine.value(local[o.k:o.k+o.p],t)-np.array([x[0],x[-1]])
        rows.append(dict(t=float(t),gauss=g["gauss"],gauss_scaled=g["gauss_scaled"],gauss_at=g["gauss_at"],
            hess=h["potential_hessian"],hess_at=h["potential_at"],norm=max(v["potential_norm"] for v in checks),
            focus=f["focal"],radius=maxrad,monotone=min(v["potential_monotone"] for v in checks),
            area=float(x[0]),mean_curvature=float(x[-1]),pole=h["pole"],root=q.tolist(),
            root_residual=r.tolist(),root_singular=float(np.linalg.svd(M,compute_uv=False)[-1]),
            independent_integral_error=error.tolist()))
    return rows

def derivative_audit(o,x):
    f,J=o.evaluate(x,True);v=np.random.default_rng(81).normal(size=len(x));v/=np.linalg.norm(v)
    dv=J@v;n=o.n;base=len(f)-2*n;rows=[]
    for h in [1.e-5,1.e-6,1.e-7,1.e-8]:
        try:
            fd=(o.evaluate(x+h*v)-o.evaluate(x-h*v))/(2*h)
            rows.append(dict(h=h,gauss=float(np.linalg.norm((fd-dv)[base:base+n])/np.linalg.norm(dv[base:base+n])),
                norm=float(np.linalg.norm((fd-dv)[base+n:])/np.linalg.norm(dv[base+n:])),
                full=float(np.linalg.norm(fd-dv)/np.linalg.norm(dv))))
        except ValueError as e:rows.append(dict(h=h,error=str(e)))
    p.log("GAUSS_NORM_DERIVATIVE",rows=rows)

def main():
    global old_evaluate
    a.regular.joined.locate();p.inactive_geometry()
    old_evaluate=p.Patch.evaluate;p.Patch.evaluate=evaluate
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    file=Path(cfg["sources"][0]["input"])
    assert hashlib.sha256(file.read_bytes()).hexdigest()==cfg["sources"][0]["sha"]
    data=np.load(file,allow_pickle=False);seed=data["seed"];X=data["X"]
    integral=a.Integrals(cfg,seed);integral.B=data["B"];integral.axes=data["axes"].tolist()
    x=None;rows=[]
    for j,stage in enumerate(cfg["schedule"]):
        cfg.update(stage);o=Family(cfg,cfg["phases"],seed,integral)
        if x is None:
            if "cartesian_implicit" in data:x=X.copy()
            else:
                target=data["target"];x=np.r_[o.f.pack(X),target[1]];x[0]=target[0]
                try:o.evaluate(x)
                except ValueError:
                    x[0]=X[0];o.warm=[None]*len(o.times);o.evaluate(x)
            local=o.physical(x,0)[0];derivative_audit(o.f.obj[0],local)
        p.log("GAUSS_NORM_START",stage=j,actual=o.evaluate(x,info=True),unknowns=len(x),sites=o.N)
        x=c.clock.solve(o,x)
        file=out/f"gauss-norm-{j}.npz"
        np.savez_compressed(file,X=x,seed=seed,B=integral.B,axes=np.array(integral.axes),
            cartesian_implicit=True,quad=np.array([12,64]))
        checks=inspect_family(cfg,seed,x,integral)
        row=dict(stage=j,sha=hashlib.sha256(file.read_bytes()).hexdigest(),checks=checks)
        rows.append(row);p.log("GAUSS_NORM_METRIC",**row)
        (out/"gauss-norm.json").write_text(json.dumps(rows))
        for q in checks:
            for y,angle in [q["gauss_at"],q["hess_at"],q["focus"][1:3]]:
                if not np.any(np.isclose(cfg["ys"],y,atol=.0003)):cfg["ys"].append(y)
                if not np.any(np.isclose(cfg["xs"],angle,atol=.001)):cfg["xs"].append(angle)
if __name__=="__main__":main()

"""Exact Cartesian derivatives of two global integrals and audits on the attained full cap."""
from pathlib import Path
import json,sys,hashlib
import numpy as np
from scipy import sparse as sp
import r940_cancel_the_artificial_cubic_area_potential_jet_while_leaving_the_whole_physical_cap_free as regular
p=regular.p
mul=p.mul
proj=p.proj

class Integrals:
    def __init__(self,cfg,seed,radial=12,angular=64):
        self.cfg=cfg;self.seed=seed;self.cache={};self.order=[]
        kn=np.array(cfg["knots"])
        z,w=np.polynomial.legendre.leggauss(radial)
        self.y=((kn[:-1,None]+kn[1:,None])/2+np.diff(kn)[:,None]*z/2).ravel()
        wy=(np.diff(kn)[:,None]*w/2).ravel()
        self.idx=np.rint(np.linspace(0,cfg["nodes"]//4,angular+1)).astype(int)
        x=self.idx*8/cfg["nodes"]
        wx=np.r_[np.diff(x)[0]/2,(x[2:]-x[:-2])/2,np.diff(x)[-1]/2]
        self.weights=(2/np.pi)*np.outer(wy,wx).ravel()
        self.B=None;self.axes=None
    def grid(self,t):
        if t not in self.cache:
            if len(self.cache)>=3:del self.cache[self.order.pop(0)]
            r=p.Rim(self.cfg,t)
            g=p.Grid(r,self.cfg,self.y,self.idx,True)
            ids=np.r_[0:3,g.nu:g.total]
            self.cache[t]=(g,ids);self.order.append(t)
        return self.cache[t]
    def value(self,h,t,jac=False,variation=False):
        g,ids=self.grid(t)
        a=(1-t)*self.seed[0]+t*self.seed[-1];a=a.copy();a[ids]=h
        X,U,V,Uu,Uv,Vv=g.jets(a)[0]
        E=proj(U,U);F=proj(U,V);G=proj(V,V);det=E*G-F*F
        if det.min()<=1.e-24:raise ValueError("global degenerate Gram")
        area=np.sqrt(det);N=np.cross(U,V)/area[:,None]
        ia=G/det;ib=-F/det;ic=E/det
        D1=mul(ia,U)+mul(ib,V);D2=mul(ib,U)+mul(ic,V)
        b11=-proj(N,Uu);b12=-proj(N,Uv);b22=-proj(N,Vv)
        T=ia*b11+2*ib*b12+ic*b22
        val=np.array([self.weights@area,self.weights@(T*area)])
        if not jac:return val
        A=g.assemble({1:mul(area,D1),2:mul(area,D2)},None,None)
        j1=np.asarray(A.T@self.weights).ravel()[ids]
        del A
        L=mul(ia,Uu)+mul(2*ib,Uv)+mul(ic,Vv)
        B11=ia*ia*b11+2*ia*ib*b12+ib*ib*b22
        B12=ia*ib*b11+(ia*ic+ib*ib)*b12+ib*ic*b22
        B22=ib*ib*b11+2*ib*ic*b12+ic*ic*b22
        c1=mul(area,mul(proj(D1,L),N)-2*mul(B11,U)-2*mul(B12,V)+mul(T,D1))
        c2=mul(area,mul(proj(D2,L),N)-2*mul(B12,U)-2*mul(B22,V)+mul(T,D2))
        A=g.assemble({1:c1,2:c2,3:mul(-area*ia,N),4:mul(-2*area*ib,N),5:mul(-area*ic,N)},None,None)
        j2=np.asarray(A.T@self.weights).ravel()[ids]
        del A
        J=np.stack([j1,j2])
        if not variation:return val,J
        K=(b11*b22-b12*b12)/det
        A=g.assemble({0:mul(area*T,N)},None,None)
        v1=np.asarray(A.T@self.weights).ravel()[ids]
        del A
        A=g.assemble({0:mul(2*area*K,N)},None,None)
        v2=np.asarray(A.T@self.weights).ravel()[ids]
        return val,J,np.stack([v1,v2])
    def prepare(self,h):
        val,J=self.value(h,0.,True)
        det=J[0,3:,None]*J[1,None,3:]-J[1,3:,None]*J[0,None,3:]
        i,j=np.unravel_index(np.argmax(abs(det)),det.shape);i+=3;j+=3
        d=np.linalg.det(J[:,[i,j]])
        if abs(d)<1.e-8:raise ValueError("global physical correction has deficient rank")
        B=np.eye(len(h))[:,[i,j]]
        self.axes=[int(i),int(j)]
        if self.cfg.get("correction_basis")=="distributed":
            Q=J[:,3:]
            self.B=np.vstack([np.zeros((3,2)),Q.T@np.linalg.inv(Q@Q.T)])
        else:self.B=B@np.linalg.inv(J@B)
        p.log("GLOBAL_CARTESIAN_RANK",axes=self.axes,determinant=float(d),values=val.tolist(),
            singular=np.linalg.svd(J[:,3:],compute_uv=False).tolist(),
            basis_norm=np.linalg.norm(self.B,axis=0).tolist(),basis=self.cfg.get("correction_basis","two coefficients"))
        return self.B
    def correct(self,h,t,target,start=None,tol=3.e-13):
        B=self.B;q=np.zeros(2) if start is None else start.copy()
        for step in range(28):
            z=h+B@q;f,J=self.value(z,t,True);r=f-target;M=J@B
            if np.max(abs(r))<tol:return z,q,J,M,r
            if np.linalg.svd(M,compute_uv=False)[-1]<1.e-8:raise ValueError("global physical root singular")
            d=np.linalg.solve(M,-r);cost=float(r@r)
            ok=False
            for j in range(15):
                v=q+2.**(-j)*d
                try:e=self.value(h+B@v,t)-target
                except ValueError:continue
                if e@e<cost:q=v;ok=True;break
            if not ok:
                if np.max(abs(r))<2.e-11:return z,q,J,M,r
                raise ValueError("global physical root line search")
        raise ValueError("global physical root iteration")

def block_audit(o,x):
    r,J=o.evaluate(x,True)
    v=np.random.default_rng(37).normal(size=len(x));v/=np.linalg.norm(v)
    dv=J@v;n=o.n;g=len(r)-4*n
    cuts=[("geometry",0,g),("curvature",3*n,5*n),("position",5*n,8*n),
        ("hessian",g,g+3*n),("norm",g+3*n,len(r))]
    rows=[]
    for h in [1.e-5,1.e-6,1.5e-7,3.e-8,5.e-9,1.e-9]:
        try:
            fd=(o.evaluate(x+h*v)-o.evaluate(x-h*v))/(2*h)
            row=dict(h=h,all=float(np.linalg.norm(fd-dv)/max(np.linalg.norm(dv),1.e-20)))
            for name,a,b in cuts:
                d=fd[a:b]-dv[a:b];j=int(np.argmax(abs(d)))
                row[name]=dict(relative=float(np.linalg.norm(d)/max(np.linalg.norm(dv[a:b]),1.e-20)),
                    maximum=float(np.max(abs(d))),row=int(a+j),analytic=float(dv[a+j]),finite=float(fd[a+j]))
            rows.append(row)
        except ValueError as e:rows.append(dict(h=h,error=str(e)))
    return rows

def main():
    regular.joined.locate();p.inactive_geometry()
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    file=Path(cfg["sources"][0]["input"])
    assert hashlib.sha256(file.read_bytes()).hexdigest()==cfg["sources"][0]["sha"]
    data=np.load(file,allow_pickle=False);seed=data["seed"];X=data["X"]
    cfg.update(cfg["schedule"][-1])
    f=regular.joined.Joined(cfg,[0.,1.],seed);x=f.pack(X);Y=f.expanded(x)
    report={}
    for i in ([] if cfg.get("skip_block_audit") else [0,1]):
        local=f.maps[i]@Y
        audit=block_audit(f.obj[i],local)
        p.log("CARTESIAN_BLOCK_DERIVATIVE",t=float(i),audit=audit)
        report["derivative_"+str(i)]=audit
        (out/"block-derivatives.json").write_text(json.dumps(report))
    o=Integrals(cfg,seed);k=f.k;d=f.d;np_=f.obj[0].p
    h=np.stack([Y[k:k+np_],Y[k+d:k+d+np_]])
    o.prepare(h[0]);values=np.stack([o.value(v,t) for t,v in zip([0.,1.],h)])
    target=values.mean(axis=0)
    p.log("CARTESIAN_GLOBAL_TARGET",target=target.tolist(),old_values=values.tolist())
    np.savez_compressed(out/"cartesian-global-start.npz",X=X,seed=seed,B=o.B,axes=np.array(o.axes),target=target)
    fine=Integrals(cfg,seed,24,128)
    rng=np.random.default_rng(9);dh=rng.normal(size=np_);dh[:3]=0;dh/=np.linalg.norm(dh)
    dv=np.array([.11,-.08])
    rows=[];actual=[]
    for t in np.arange(9)/8:
        raw=(1-t)*h[0]+t*h[1]
        v0,J0=o.value(raw,t,True);ad=J0@dh;baseline_fd=[]
        for e in [1.e-4,1.e-5,1.e-6]:
            diff=(o.value(raw+e*dh,t)-o.value(raw-e*dh,t))/(2*e)
            baseline_fd.append(float(np.linalg.norm(diff-ad)/np.linalg.norm(ad)))
        p.log("CARTESIAN_INTEGRAL_DERIVATIVE",t=float(t),relative=baseline_fd)
        q=None
        try:
            for fraction in np.linspace(0,1,13)[1:]:
                z,q,J,M,r=o.correct(raw,t,v0+fraction*(target-v0),q)
        except ValueError as e:
            p.log("CARTESIAN_ROOT_FAILURE",t=float(t),error=str(e),fraction=float(fraction),
                previous=q.tolist() if q is not None else None)
            rows.append(dict(t=float(t),failure=str(e),fraction=float(fraction)))
            continue
        dz=dh+o.B@np.linalg.solve(M,dv-J@dh)
        fd=[]
        for e in [1.e-4,3.e-5,1.e-5]:
            plus=o.correct(raw+e*dh,t,target+e*dv,q)[0]
            minus=o.correct(raw-e*dh,t,target-e*dv,q)[0]
            fd.append(float(np.linalg.norm((plus-minus)/(2*e)-dz)/np.linalg.norm(dz)))
        v,J0,V0=o.value(z,t,True,True)
        fixed=[]
        for e in [1.e-4,1.e-5,1.e-6]:
            ad=J0@dh;diff=(o.value(z+e*dh,t)-o.value(z-e*dh,t))/(2*e)
            fixed.append(float(np.linalg.norm(diff-ad)/np.linalg.norm(ad)))
        vf,Jf,Vf=fine.value(z,t,True,True)
        row=dict(t=float(t),root=q.tolist(),residual=r.tolist(),independent=(vf-target).tolist(),
            singular=float(np.linalg.svd(M,compute_uv=False)[-1]),correction_derivative=fd,
            integral_derivative=fixed,variation_quadrature_coarse=np.max(abs(J0[:,3:]-V0[:,3:]),axis=1).tolist(),
            variation_quadrature_fine=np.max(abs(Jf[:,3:]-Vf[:,3:]),axis=1).tolist())
        rows.append(row);actual.append(z);p.log("CARTESIAN_GLOBAL_PHASE",**row)
        (out/"cartesian-phases.json").write_text(json.dumps(rows))
    file=out/"cartesian-global-fields.npz"
    np.savez_compressed(file,X=X,seed=seed,B=o.B,axes=np.array(o.axes),target=target,
        physical=np.stack(actual) if actual else np.empty((0,np_)),times=np.array([row["t"] for row in rows if "failure" not in row]))
    report.update(target=target.tolist(),old_values=values.tolist(),axes=o.axes,rows=rows,
        sha=hashlib.sha256(file.read_bytes()).hexdigest())
    (out/"cartesian-global.json").write_text(json.dumps(report))
    p.log("CARTESIAN_GLOBAL_FIELDS",target=target.tolist(),old_values=values.tolist(),axes=o.axes,sha=report["sha"])
if __name__=="__main__":main()

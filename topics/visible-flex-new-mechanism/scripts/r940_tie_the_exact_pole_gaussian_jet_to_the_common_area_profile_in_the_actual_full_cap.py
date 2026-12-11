"""In the affine-time mirror class a nonzero constant pole determinant forces both pole entries to be common."""
from pathlib import Path
import numpy as np
from scipy import sparse as sp
import json,sys,hashlib,inspect,textwrap
import r940_an_area_potential_and_one_common_profile_solve_the_full_closed_physical_oval_without_longitude_unknowns as p

def locate():
    s=textwrap.dedent(inspect.getsource(p.Patch.evaluate))
    s=s.replace("raw.update(potential_hessian=",'''j=int(np.argmax(np.max(abs(np.stack(values)),axis=0)));iy,ix=divmod(j,len(self.g.ix))
        raw.update(potential_at=[float(self.g.y[iy]),float(8*self.g.ix[ix]/self.rim.n)],potential_hessian=''')
    g=p.__dict__.copy();exec(s,g);p.Patch.evaluate=g["evaluate"]
    s=inspect.getsource(p.inspect)
    s=s.replace('focus=max(q[\'focal\'][0] for q in r),','focus=max(q[\'focal\'][0] for q in r),focus_at=max(r,key=lambda z:z["focal"][0])["focal"][:3],hess_at=max(r,key=lambda z:z["potential_hessian"])["potential_at"],')
    exec(s,p.__dict__)

class Joined(p.Family):
    def __init__(self,cfg,times,seed):
        super().__init__(cfg,times,seed)
        k,d=self.k,self.d;n=k+2*d
        self.drop=[k-1,k+d+1,k+d+2]
        self.keep=np.array([i for i in range(n) if i not in self.drop])
        index={i:j for j,i in enumerate(self.keep)}
        index[k+d+1]=index[k+1];index[k+d+2]=index[k+2]
        rows=np.array([i for i in range(n) if i!=k-1])
        cols=np.array([index[i] for i in rows])
        self.map=sp.csr_matrix((np.ones(len(rows)),(rows,cols)),shape=(n,len(self.keep)))
        last=self.obj[0].spline([1.],2)[0]
        assert max(abs(last[:-1]))<1.e-10 and abs(last[-1])>1
        self.second=last[-1]
    def pack(self,x):
        y=x.copy()
        k,d=self.k,self.d
        y[k+1:k+3]=.5*(y[k+1:k+3]+y[k+d+1:k+d+3])
        return y[self.keep]
    def expanded(self,x,jac=False):
        k=self.k
        y=self.map@x;A,a,b=y[0],y[k+1],y[k+2];D=self.second
        y[k-1]=-2*A*A*a*b/D
        if not jac:return y
        M=self.map.tolil()
        M[k-1,:]=(-4*A*a*b/D)*self.map[0]+(-2*A*A*b/D)*self.map[k+1]+(-2*A*A*a/D)*self.map[k+2]
        return y,M.tocsr()
    def evaluate(self,x,jac=False,info=False):
        if jac:
            y,T=self.expanded(x,True);f,J=super().evaluate(y,True,False)
            return f,J@T
        return super().evaluate(self.expanded(x),False,info)

def main():
    locate();p.inactive_geometry()
    cfg=json.loads(Path(sys.argv[1]).read_text());dest=Path(sys.argv[2]);dest.mkdir(exist_ok=True)
    f=Path(cfg["sources"][0]["input"])
    assert hashlib.sha256(f.read_bytes()).hexdigest()==cfg["sources"][0]["sha"]
    v=np.load(f,allow_pickle=False);seed=v["seed"];X=v["X"];rows=[]
    for j,stage in enumerate(cfg["schedule"]):
        cfg.update(stage)
        o=Joined(cfg,cfg["phases"],seed);x=o.pack(X)
        p.log("JOINED_START",stage=j,actual=o.evaluate(x,info=True),sites=o.n)
        x=p.solve(o,x,cfg);X=o.expanded(x)
        f=dest/f"joined-potential-{j}.npz";np.savez_compressed(f,X=X,seed=seed)
        checks=p.inspect(cfg,seed,X)
        row=dict(stage=j,sha=hashlib.sha256(f.read_bytes()).hexdigest(),checks=checks)
        p.log("JOINED_POTENTIAL",**row);rows.append(row)
        (dest/"joined.json").write_text(json.dumps(rows))
        for q in checks:
            for y,a in [q["hess_at"],q["focus_at"][1:]]:
                if not np.any(np.isclose(cfg["ys"],y,atol=.0003)):cfg["ys"].append(y)
                if not np.any(np.isclose(cfg["xs"],a,atol=.001)):cfg["xs"].append(a)
if __name__=='__main__':main()

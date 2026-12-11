"""Constrain the actual endpoint Hessian determinant of the full time-polynomial physical family."""
import numpy as np
from pathlib import Path
import json,sys,hashlib
import r940_couple_the_true_material_fourier_tensor_to_a_global_cubic_family_of_physical_caps as maincap
from r940_couple_the_true_material_fourier_tensor_to_a_global_cubic_family_of_physical_caps import log,hits,CubicSpline

def gaussian(cfg):
    # The reference radial metric is exactly quintic on its last knot span.
    h=.8*(1.-cfg["knots"][-2]);s=np.linspace(0,1,9)
    rim=maincap.sh.Rim(cfg,0.)
    g=maincap.sh.Grid(rim,cfg,1-h*s,np.array([0]),False)
    J,D=g.jets(maincap.sh.seeds[0])[1:]
    a=np.polynomial.polynomial.polyfit(s,J,5)
    d=np.polynomial.polynomial.polyfit(s,D,5)
    assert max(abs(np.polynomial.polynomial.polyval(s,a)-J))<2e-13
    assert abs(a[0])<2e-13 and abs(a[2])<2e-11 and abs(d[1])+abs(d[2])<2e-10
    K=-6*a[3]/(h**3*maincap.sh.W*cfg["scale"]**3)
    log("TARGET_POLAR_JET",curvature=float(K),linear=float(a[1]/h),
        transverse=float(d[0]),width=float(h))
    return K

class Pole(maincap.Block):
    def __init__(self,cfg,y,idx,K):
        super().__init__(cfg,y,idx);self.curvature=K
    def evaluate(self,x,jac=False):
        ret=super().evaluate(x,jac)
        if jac:c,w,g,H=ret
        else:c,w=ret
        X=x[self.k:].reshape(4,self.d)
        for p in self.P:
            v=p@X
            a,b,s=v[1],v[2],v[-1]
            e=a*b-.25*s*s-self.curvature
            q=self.cfg["pole_weight"]*np.sqrt(self.n)
            c+=(q*e)**2
            if jac:
                d=np.zeros(self.d);d[1]=b;d[2]=a;d[-1]=-.5*s
                J=np.r_[np.zeros(self.k),(p[:,None]*d).ravel()]*q
                g+=q*e*J
                H+=np.outer(J,J)
        if jac:return c,w,g,H
        return c,w

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());dest=Path(sys.argv[2]);dest.mkdir(exist_ok=True)
    f=Path(cfg['sources'][0]['input'])
    assert hashlib.sha256(f.read_bytes()).hexdigest()==cfg['sources'][0]['sha']
    v=np.load(f,allow_pickle=False);maincap.sh.seeds=v['seed']
    x=np.r_[v['M'],v['X'].ravel()];K=gaussian(cfg);rows=[]
    for j,st in enumerate(cfg['schedule']):
        cfg.update(st)
        y=hits(np.array(cfg['knots']),cfg['off']);y=np.unique(np.r_[y,cfg["ys"]])
        n=cfg["nodes"];a=n//2*cfg['offset']/cfg["angles"]
        idx=np.unique(np.r_[0,n//4,np.rint((n//2*np.arange(cfg["angles"])/cfg["angles"]+a)%(n//2)),np.rint(np.array(cfg["xs"])*n/8)]).astype(int)
        obj=Pole(cfg,y,idx,K)
        x=maincap.solve(obj,x)
        M=x[:obj.k];X=x[obj.k:].reshape(4,-1);times=obj.times
        del obj
        f=dest/f"pole-cubic-{j}.npz"
        np.savez_compressed(f,X=X,M=M,seed=maincap.sh.seeds,times=times)
        V,b=maincap.inspect(cfg,np.arange(9)/8,CubicSpline(times,X,axis=0)(np.arange(9)/8),16,M)
        Z=CubicSpline(times,X,axis=0)(np.linspace(0,1,1025))
        variation=float(max(abs(Z[:,1]*Z[:,2]-.25*Z[:,-1]**2-K)))
        row=dict(stage=j,sha=hashlib.sha256(f.read_bytes()).hexdigest(),det=b,checks=V,pole_gap=variation,curvature=float(K))
        rows.append(row);log("POLE_CUBIC",**row)
        (dest/"pole-cubic.json").write_text(json.dumps(rows))
        for key in ['spec','focus']:
            for _,y,p in sorted([w[key] for w in V],reverse=True)[:4]:
                cfg["ys"].append(y);cfg["xs"].append(p)
if __name__=='__main__':main()

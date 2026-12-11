"""Integrate each physical spline panel separately while refining the same analytic rim Fourier representation."""
from pathlib import Path
import numpy as np
import json,sys,hashlib
import r940_exact_cartesian_area_and_total_mean_curvature_with_two_physical_corrections as a

class Integrals(a.Integrals):
    def __init__(self,cfg,seed,radial=12,angular=4):
        self.cfg=cfg;self.seed=seed;self.cache={};self.order=[]
        kn=np.unique(np.r_[cfg["knots"],cfg["literal"]])
        z,w=np.polynomial.legendre.leggauss(radial)
        self.y=((kn[:-1,None]+kn[1:,None])/2+np.diff(kn)[:,None]*z/2).ravel()
        wy=(np.diff(kn)[:,None]*w/2).ravel()
        cells=cfg["na"];count=cells*angular
        assert angular%4==0 and (cfg["nodes"]//4)%count==0
        self.idx=np.arange(count+1)*(cfg["nodes"]//4//count)
        wa=np.zeros(count+1);step=2/count
        for j in range(0,count,4):wa[j:j+5]+=step*np.array([14,64,24,64,14])/45
        self.weights=(2/np.pi)*np.outer(wy,wa).ravel()
        self.B=None;self.axes=None
    def grid(self,t):
        if t not in self.cache:self.cache={};self.order=[]
        return super().grid(t)

def compare_rim(cfg,seed,h,t):
    old=dict(cfg,nodes=cfg["previous_nodes"])
    r0=a.p.Rim(old,t);r1=a.p.Rim(cfg,t)
    y=np.unique(np.r_[a.p.hits(np.array(cfg["knots"]),[.113,.517,.881]),cfg["literal"],.00001,.99999])
    alpha=np.arange(0,1025,13)*2/1024
    g0=a.p.Grid(r0,old,y,np.rint(alpha*old["nodes"]/8).astype(int),False)
    g1=a.p.Grid(r1,cfg,y,np.rint(alpha*cfg["nodes"]/8).astype(int),False)
    x=(1-t)*seed[0]+t*seed[1];x=x.copy();ids=np.r_[0:3,g0.nu:g0.total];x[ids]=h
    Y0=g0.jets(x)[0];Y1=g1.jets(x)[0]
    return np.max(abs(Y0-Y1),axis=(1,2)).tolist()

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    file=Path(cfg["sources"][0]["input"])
    assert hashlib.sha256(file.read_bytes()).hexdigest()==cfg["sources"][0]["sha"]
    data=np.load(file,allow_pickle=False);seed=data["seed"];X=data["X"]
    fields=data["physical"];times=data["times"];target=data["target"]
    levels=[Integrals(cfg,seed,12,4),Integrals(cfg,seed,24,8),Integrals(cfg,seed,32,16)]
    o=levels[0];o.B=data["B"];o.axes=data["axes"].tolist()
    report=[];actual=[]
    for t,h in zip(times,fields):
        z,q,J,M,r=o.correct(h,float(t),target)
        vals=[v.value(z,float(t)) for v in levels]
        row=dict(t=float(t),root=q.tolist(),residual=r.tolist(),
            singular=float(np.linalg.svd(M,compute_uv=False)[-1]),
            coarse=vals[0].tolist(),fine=vals[1].tolist(),finest=vals[2].tolist(),
            change_1=(vals[1]-vals[0]).tolist(),change_2=(vals[2]-vals[1]).tolist())
        if float(t) in [0.,.5,1.]:row["fourier_refinement"]=compare_rim(cfg,seed,z,float(t))
        report.append(row);actual.append(z)
        a.p.log("CARTESIAN_PANEL_INTEGRAL",**row)
        (out/"cartesian-panel.json").write_text(json.dumps(report))
    file=out/"cartesian-panel-fields.npz"
    np.savez_compressed(file,X=X,seed=seed,B=o.B,axes=np.array(o.axes),target=target,
        physical=np.stack(actual),times=times,quad=np.array([12,4]),nodes=cfg["nodes"])
    a.p.log("CARTESIAN_PANEL_FIELDS",sha=hashlib.sha256(file.read_bytes()).hexdigest(),
        target=target.tolist(),nodes=cfg["nodes"],levels=[[12,4],[24,8],[32,16]])
if __name__=="__main__":main()

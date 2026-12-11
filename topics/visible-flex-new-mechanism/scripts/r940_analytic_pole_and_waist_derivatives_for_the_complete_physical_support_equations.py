"""Holomorphic shape jets and explicit chain rules through both physical spectral excesses."""
import numpy as np
from scipy import sparse as sp
from math import comb
from pathlib import Path
import json,sys,hashlib,inspect,re
import r940_release_both_pole_curvatures_and_all_gap_preserving_waist_modes_of_the_closed_horizontal_sphere as phys
from r940_release_both_pole_curvatures_and_all_gap_preserving_waist_modes_of_the_closed_horizontal_sphere import Disk,review,log,piece,l,solve,hits

# Real domain checks are made by the original method before differentiating.
real_data=phys.data
s=inspect.getsource(real_data).replace("def data(","def holo(")
s=re.sub(r"    if not \(.+?raise ValueError\(\"polar controls\"\)\n","",s,flags=re.S)
s=re.sub(r"    if not \(.+?raise ValueError\(\"waist modes\"\)\n","",s,flags=re.S)
s=re.sub(r"    if min\(rh\[0\]\)<.+?\n","",s)
s=s.replace("np.arctan2(B*s,A*c)","np.arctan(B/A*np.tan(a))")
s=s.replace("for i in j])","for i in j],dtype=np.result_type(G))")
exec(s)

def residual(o,G,x,frames=None,base=None):
    save=phys.data
    phys.data=holo
    try:o.bind(G)
    finally:phys.data=save
    block=np.split(x,np.cumsum(o.sizes)[:-1])
    a=np.stack([M@block[j] for j,M in o.ops])+o.fixed
    H,Hu,Ha,Huu,Hua,Haa,v,vu,va,tu,ta=a
    C=o.C;L=o.cfg["length"];K=o.cfg["start_K"]
    if base is None:
        q=v
        basis=o.spline(v)@block[0]
    else:
        q=base
        basis=o.spline(q)@block[0]+(v-q)*(o.spline(q,1)@block[0])
    B=C*piece(v,0)-K*C*L*L*piece(v,2)+L*piece(1-v,1)+basis
    rho=H+Haa
    z=o.z;zu=o.zu;zuu=o.zuu
    w=np.sqrt(zu*zu+Hu*Hu);R=o.cfg["R"];cfg=o.cfg
    c=zu/(rho*w);b=Hua/w;tau=(Hu*zuu-Huu*zu)/w**3
    k12=-c*b;k22=tau+c*b*b
    p=L*va/rho;q=L*(vu-Hua*va/rho)/w
    r=B*ta/rho;s=B*(tu-Hua*ta/rho)/w
    g=p*p+r*r;e=q*q+s*s;f=p*q+r*s
    rad=np.sqrt(z*z+H*H+Ha*Ha)
    price=cfg["metric"]
    vals=[price*(g-1),price*(e-1),price*np.sqrt(2)*f]
    if frames is None:
        theta=.5*np.arctan2(2*f.real,g.real-e.real)
        psi=.5*np.arctan2(2*k12.real,c.real-k22.real)
        frames=[theta,psi]
    def soft(z,h,eps):
        sign=np.where(z.real>0,1.,-1.)
        return h*(np.where(z.real>0,z,0)+eps*np.log1p(np.exp(-sign*z/eps)))
    if cfg["excess"]>0:
        for sign in [1,-1]:
            m,n=np.cos(frames[0]),np.sin(frames[0])
            if sign<0:m,n=-n,m
            val=(p*m+q*n)**2+(r*m+s*n)**2
            vals.append(soft(sign*(val-1)-cfg["limit"],cfg["excess"],cfg["eps"]))
    for sign in [1,-1]:
        m,n=np.cos(frames[1]),np.sin(frames[1])
        if sign<0:m,n=-n,m
        val=c*(m-b*n)**2+tau*n*n
        vals.append(soft(sign*R*val-cfg["focus"],cfg["bend"],.008))
        vals.append(soft(sign*R*tau-cfg["focus"],cfg["bend"],.008))
    vals.append(soft(rad-cfg["outer"],cfg["price"]*(1. if o.time==0 else .18),.002))
    return np.concatenate(vals),frames,v.real

class Stable(phys.SolveAll):
    def evaluate(self,X,jac=False,info=False):
        G=X[:self.size];x=X[self.size:]
        if not jac:return self.at(G,x,False,info)
        f,A=self.at(G,x,True)
        columns=[]
        for o,y in zip(self.objs,self.split(x)):
            selfG=G.astype(complex)
            ref,frames,v=residual(o,G,y)
            J=[]
            for i in range(self.size):
                g=selfG.copy();g[i]+=1.e-23j
                r,_,_=residual(o,g,y,frames,v)
                J.append(r.imag/1.e-23)
            columns.append(np.column_stack(J))
        B=np.vstack(columns)
        return f,sp.hstack([sp.csr_matrix(B),A],format="csr")

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());dest=Path(sys.argv[2]);dest.mkdir(exist_ok=True)
    f=Path(cfg['sources'][0]['input'])
    assert hashlib.sha256(f.read_bytes()).hexdigest()==cfg['sources'][0]['sha']
    v=np.load(f,allow_pickle=False)
    X=np.r_[v["G"],v["X"]];rows=[]
    for j,level in enumerate(cfg['schedule']):
        cfg.update(level)
        y=hits(np.array(cfg["knots"]),cfg["off"]);y=np.unique(np.r_[y,cfg["ys"]])
        a=np.unique(np.r_[0.,l,l*(np.arange(cfg['angles'])+cfg['shift'])/cfg['angles'],cfg["xs"]])
        obj=Stable(cfg,[0.,1.],y,a)
        log("STABLE_START",stage=j,initial=obj.evaluate(X,info=True),sites=obj.n)
        X=solve(obj,X,cfg);G=X[:obj.size];J=X[obj.size:];fields=obj.split(J)
        f=dest/f"stable-support-{j}.npz"
        np.savez_compressed(f,G=G,X=J,k=obj.k,times=[0.,1.],knots=cfg["knots"],modes=cfg["modes"])
        checks={}
        for t in (0.,1.,.25,.5,.75):
            b=review(cfg,t,G,(1-t)*fields[0]+t*fields[1]);checks[str(t)]=b
            if t in (0.,1.):
                for name in ['spec','focal','nest','radius']:
                    _,p,q=b[name];cfg["ys"].append(p);cfg["xs"].append(q)
        C,r,h,rh,*_=real_data(cfg,0.,np.linspace(0,l,501),G)
        row=dict(stage=j,sha=hashlib.sha256(f.read_bytes()).hexdigest(),checks=checks,controls=G[:5].tolist(),C=float(C),
                 gap=float(h[0][0]-h[0][-1]),minimum=float(min(rh[0])),maximum=float(max(rh[0])))
        rows.append(row);log("STABLE_SUPPORT",**row)
        (dest/"stable.json").write_text(json.dumps(rows))
if __name__=="__main__":main()

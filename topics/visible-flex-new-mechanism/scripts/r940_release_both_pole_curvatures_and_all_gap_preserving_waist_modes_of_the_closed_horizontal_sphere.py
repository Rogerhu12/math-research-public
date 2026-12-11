"""Vary the common initial curvature law, physical pole Hessian, and complete geometry of the upper disk."""
import numpy as np
from scipy import sparse as sp
from math import comb
from pathlib import Path
import json,sys,hashlib
from r940_horizontally_convex_sections_with_the_exact_same_moving_oval_waist_and_one_intrinsic_chart import Body,Coupled,solve,piece,log,hits,l

def data(cfg,t,a,G):
    H,P,Q,L,K=G[:5]
    if not (.9<H<1.81 and .4<min(P,Q) and max(P,Q)<3.6 and 1.3<L<4 and -1.25<K<-.004):
        raise ValueError("polar controls")
    j=np.arange(1,cfg["modes"]+1)
    p=cfg["power"]
    M=cfg['gap']/(4**p/((2*p+1)*comb(2*p,p))-1/(2*p+1))
    r=np.array([2*M*(-1.)**i*comb(2*p,p+i)/4**p for i in j])
    C=cfg['base']+M*comb(2*p,p)/4**p+G[5]
    dr=np.r_[0.,G[6:]]
    dr[0]=3*np.sum(dr[::2]/(1-4*j[::2]**2))
    r+=dr
    r[[1,3,5]]+=cfg['motion']*t*np.array([25.,-168.,143.])/336
    if not (.72<C<1.5 and r[0]<-.3):raise ValueError("waist modes")
    u=2*j[:,None]*a
    def modes(n,d):
        return (C if n==0 else 0.)+((2*j)**n*r/d)@np.cos(u+n*l)
    h=[modes(n,1-4*j*j) for n in range(3)]
    rh=[modes(n,1) for n in range(3)]
    alpha=(r/(2*j*C))@np.sin(u)
    if min(rh[0])<.28:raise ValueError("waist curvature")
    c,s=np.cos(a),np.sin(a)
    A=P*P;B=Q*Q
    g=np.sqrt(A*c*c+B*s*s)
    d=(B-A)*s*c/g
    z=A*A*c*c+B*B*s*s
    f=np.sqrt(z)/g
    df=f*((B*B-A*A)*s*c/z-d/g)
    qa=np.arctan2(B*s,A*c)-a
    return C,r,h,rh,[alpha,rh[0]/C-1],[g,d,A*B/g**3-g],[f,df],[qa,A*B/z-1]

class Disk(Body):
    def __init__(self,cfg,t,y,a):
        super().__init__(dict(cfg),t,y,a)
        self.Y=y;self.A=a
        self.tables={}
        for j in range(3):
            for i in range(3):
                self.tables[j,i]=[piece(y,i,j),piece(1-y,i,j)*(-1)**j]
        self.fade=np.stack([np.exp(-cfg['fade']*y)*sum(comb(j,i)*(-cfg['fade'])**(j-i)*piece(y,2,i) for i in range(j+1)) for j in range(3)])
    def bind(self,G):
        H,P,Q,L,K=G[:5]
        self.cfg.update(length=L,start_K=K,height=H)
        self.C,r,h,rh,alpha,g,f,ang=data(self.cfg,self.time,self.A,G)
        self.z=H*np.sin(l*self.u);self.zu=l*H*np.cos(l*self.u);self.zuu=-l*l*self.z
        def M(x,y):return np.outer(x,y).ravel()
        b=self.tables
        off=[]
        for j,i in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]:
            off.append(M(b[j,0][0],h[i])-K*(H*l)**2*M(self.fade[j],rh[i])+l*M(b[j,1][1],g[i]))
        for j,i in [(0,0),(1,0),(0,1)]:
            q=(b[j,0][1]+H*l/L*b[j,1][0])*(1-i)
            off.append(np.repeat(q,len(self.A))-l/L*M(b[j,1][1],f[i]))
        for j,i in [(1,0),(0,1)]:
            off.append(M(b[j,0][0],alpha[i])+M(b[j,0][1],ang[i])+i)
        self.fixed=np.stack(off)

class SolveAll(Coupled):
    def __init__(self,cfg,times,y,a):
        self.objs=[Disk(cfg,t,y,a) for t in times]
        
        self.n=sum(q.n for q in self.objs)
        self.k=self.objs[0].k
        self.d=self.objs[0].total-self.k
        self.size=5+cfg["modes"]
    def at(self,G,x,jac=False,info=False):
        for o in self.objs:o.bind(G)
        return super().evaluate(x,jac,info)
    def evaluate(self,X,jac=False,info=False):
        G=X[:self.size];x=X[self.size:]
        if not jac:return self.at(G,x,False,info)
        f,A=self.at(G,x,True)
        # The profile and the pole affect all equations. Differentiate the small
        # dense block by centered differences of the actual nonlinear residual.
        e=1.e-6
        J=[]
        for z in np.eye(len(G)):
            J.append((self.at(G+e*z,x)-self.at(G-e*z,x))/(2*e))
        return f,sp.hstack([sp.csr_matrix(np.column_stack(J)),A],format="csr")

def review(cfg,t,G,x):
    y=hits(np.array(cfg['knots']),np.linspace(.016,.988,13))
    y=np.unique(np.r_[y,.000005,.0001,.001,.99999])
    a=np.linspace(0,l,191);result=[]
    for yy in np.array_split(y,19):
        o=Disk(cfg,t,yy,a);o.bind(G)
        result.append(o.evaluate(x,info=True))
    return {k:max([h[k] for h in result]) if k in ['spec','focal','nest','radius'] else
           sum(h[k] for h in result) if k=="sites" else min(h[k] for h in result) for k in result[0] if k!='chart'}

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());dest=Path(sys.argv[2]);dest.mkdir(exist_ok=True)
    f=Path(cfg['sources'][0]['input']);assert hashlib.sha256(f.read_bytes()).hexdigest()==cfg['sources'][0]['sha']
    v=np.load(f,allow_pickle=False)
    assert int(v['modes'])==cfg["modes"] and np.all(v['knots']==cfg["knots"])
    G=np.r_[cfg['height'],cfg['pole'],cfg['pole'],cfg['length'],cfg['start_K'],np.zeros(cfg["modes"])]
    X=np.r_[G,v["X"]];rows=[]
    for j,level in enumerate(cfg['schedule']):
        cfg.update(level)
        y=hits(np.array(cfg["knots"]),cfg["off"])
        y=np.unique(np.r_[y,cfg["ys"]])
        a=np.unique(np.r_[0.,l,l*(np.arange(cfg['angles'])+cfg['shift'])/cfg['angles'],cfg["xs"]])
        obj=SolveAll(cfg,[0.,1.],y,a)
        log("ELLIPTIC_START",stage=j,initial=obj.evaluate(X,info=True),sites=obj.n)
        X=solve(obj,X,cfg)
        G=X[:obj.size];J=X[obj.size:];fields=obj.split(J)
        f=dest/f"elliptic-{j}.npz"
        np.savez_compressed(f,G=G,X=J,k=obj.k,times=[0.,1.],knots=cfg["knots"],modes=cfg["modes"])
        sha=hashlib.sha256(f.read_bytes()).hexdigest()
        checks={}
        for t in (0.,1.,.25,.5,.75):
            b=review(cfg,t,G,(1-t)*fields[0]+t*fields[1]);checks[str(t)]=b
            if t in (0.,1.):
                for name in ['spec','focal','nest','radius']:
                    _,p,q=b[name];cfg["ys"].append(p);cfg["xs"].append(q)
        C,r,h,rh,*_=data(cfg,0.,np.linspace(0,l,501),G)
        row=dict(stage=j,sha=sha,checks=checks,controls=G[:5].tolist(),C=float(C),
                 gap=float(h[0][0]-h[0][-1]),minimum=float(min(rh[0])),maximum=float(max(rh[0])))
        rows.append(row);log("ELLIPTIC_SUPPORT",**row)
        (dest/"elliptic.json").write_text(json.dumps(rows))
if __name__=="__main__":main()

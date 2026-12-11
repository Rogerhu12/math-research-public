"""Propagate the full moving negative-curvature shoulder, then attach the corresponding free disk."""
import numpy as np
import json,sys,hashlib
from pathlib import Path
from scipy import sparse as sp
from scipy.signal import resample
from scipy.spatial import cKDTree
import r940_continuous_time_polar_controls_and_two_spectral_hinges_on_the_moving_analytic_oval as cap
from r940_continuous_time_polar_controls_and_two_spectral_hinges_on_the_moving_analytic_oval import mul,log,W,norm,solve
Original=cap.Rim

def shoulder(cfg,t,n,count):
    b=Original(dict(cfg,nodes=n),t)
    C=b.C
    X,V=b.Z[0,:2]
    T=b.Z[1,0]/(C*W);N=np.cross(T,V)
    rho=(C*W)**2/norm(b.Z[2,0])
    y=np.vstack([np.tile(np.arctan(.5*rho),(2,1)),X.T,T.T,V.T,N.T])
    k=1j*np.fft.rfftfreq(n,d=1/n)/C
    def der(Z,p=1):return np.fft.irfft(np.fft.rfft(Z)*k**p,n=n)
    def field(r,U):
        f=np.cosh(r*.5);d=.5*np.sinh(r*.5)
        A,B=U[:2];P=np.tan(A);Q=np.tan(B)
        u,v=der(U[:2])
        m=.5*(P-Q)/(P+Q);l=-P*Q/(P+Q)
        V=U[8:11];N=U[11:14]
        return np.vstack([Q*(d-u)/f,P*(d+v)/f,V,-m*N,-l*N,m*U[5:8]+l*V])
    width=cfg["width"];step=width/count;cloud=[]
    for i in range(count+1):
        r=step*i
        if i%(count//cfg["rows"])==0:
            cloud.append(np.column_stack((y[2:5].T,y[11:14].T))[::max(1,n//cfg['sampling'])])
        if i==count:break
        z1=field(r,y)
        z2=field(r+.5*step,y+.5*step*z1)
        z3=field(r+.5*step,y+.5*step*z2)
        z4=field(r+step,y+step*z3)
        y+=step/6*(z1+2*(z2+z3)+z4)
    f=np.cosh(width*.5);d=.5*np.sinh(width*.5)
    X,T,V,N=[y[j:j+3].T for j in range(2,14,3)]
    P,Q=np.tan(y[:2])
    m=.5*(P-Q)/(P+Q);l=-P*Q/(P+Q);u=1/(P+Q)
    errors=[float(np.max(abs(der(X.T).T-f*T))),
            float(np.max(abs(der(T.T).T+d*V+mul(f*u,N)))),
            float(np.max(abs(der(V.T).T-d*T+mul(f*m,N)))),
            float(np.max(abs(np.cross(T,V)-N)))]
    J=C*W;Tx=-J*(d*V+mul(f*u,N))
    Vx=J*(d*T-mul(f*m,N));Nx=f*J*(mul(u,T)+mul(m,V))
    ux,mx,lx=J*der(np.array([u,m,l]))
    Nxx=f*J*(mul(ux,T)+mul(u,Tx)+mul(mx,V)+mul(m,Vx))
    Z=np.stack([[X,V,-mul(l,N)],
                [J*f*T,Vx,-mul(lx,N)-mul(l,Nx)],
                [J*f*Tx,J*(d*Tx-f*mul(mx,N)-f*mul(m,Nx)),
                  -mul(J**2*der(l,2),N)-2*mul(lx,Nx)-mul(l,Nxx)]])
    return dict(Z=Z,N=N,C=f*C,q=d*C,cloud=np.concatenate(cloud),errors=errors,
                directions=[float(u.min()),float(u.max()),float(abs(m).max()),float(l.min()),float(l.max())])

cache={}
class Neck(Original):
    def __init__(self,cfg,t):
        self.cfg=cfg;n=self.n=cfg['nodes']
        if t not in cache:
            mm=cfg['space'];steps=cfg['steps_along']
            A=shoulder(cfg,t,mm//2,steps//2)
            P=shoulder(cfg,t,mm,steps)
            e=np.max(abs(P['Z'][:,:,::2]-A['Z']),axis=(2,3))
            assert max(P['errors'])<2.e-6 and np.isfinite(e).all(), (P['errors'],e)
            P['Z']=resample(P['Z'],n,axis=2)
            P['N']=resample(P['N'],n,axis=0)
            cache[t]=P
            log("CONTINUED_SHOULDER",t=t,frame=P['errors'],change=e.tolist(),coarse=A['errors'],
                C=P['C'],q=P['q'],curvatures=P['directions'],axes=P["Z"][0,0,[0,n//4]].tolist())
        data=cache[t]
        self.Z=data['Z'];self.C=data['C'];self.q=data['q']
        self.X=self.Z[0,0,:n//4+1];self.N=data['N'][:n//4+1]
        self.cloud=data['cloud']
        self.k=(np.fft.rfftfreq(n)*n*W)[:,None]
        self.f=f=np.fft.rfft(self.Z[0],axis=1)
        self.s=(cfg['filter']*self.k)**2
        self.f[2]+=self.s*f[0]

def trees(rim):
    X=rim.cloud[:,:3];N=rim.cloud[:,3:];R=rim.cfg["R"]
    return [(h,cKDTree(X-h*N)) for h in [R,-R]]

class Cover(cap.Domain):
    def __init__(self,rim,cfg,y,ix):
        super().__init__(rim,cfg,y,ix);self.neck=trees(rim)
    def evaluate(self,x,jac=False,info=False):
        raw=super().evaluate(x,jac,info)
        if info:return raw
        o=self.touch.grid;X,E,F=o.jets(x)[0][:3]
        V=np.cross(E,F);n2=(V*V).sum(axis=1);N=V/np.sqrt(n2[:,None])
        R=self.cfg["R"];weight=self.cfg["edge_price"]*np.sqrt(self.n/len(X))
        for h,tree in self.neck:
            P=X+h*N;d,j=tree.query(P)
            v=weight*np.maximum(R-d*d/(4*R),0.)
            if not jac:
                raw=np.r_[raw,v]
                continue
            L=P-tree.data[j]
            a=-h*(L*np.cross(F,V)).sum(axis=1)/n2
            b=-h*(L*np.cross(V,E)).sum(axis=1)/n2
            J=o.assemble({0:L,1:mul(a,N),2:mul(b,N)},None,None)
            W=J.multiply((-weight/(2*R)*(v>0))[:,None])
            raw=np.r_[raw[0],v],sp.vstack([raw[1],W],format='csr')
        return raw

cap.Rim=Neck
cap.Domain=Cover
def review(cfg,t,x):
    report=cap.review(cfg,t,x)
    rim=Neck(cfg,t)
    q=cap.Grid(rim,cfg,np.unique(np.r_[np.linspace(.00043,.996,79),.00003,.0012,.004]),
                np.linspace(0,rim.n//4,89).astype(int),False)
    X,N=q.evaluate(x,points=True)
    report["centers"]=[float(tree.query(X+h*N)[0].min()) for h,tree in trees(rim)]
    return report

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    dest=Path(sys.argv[2]);dest.mkdir(exist_ok=True)
    f=Path(cfg['sources'][0]['input']);assert hashlib.sha256(f.read_bytes()).hexdigest()==cfg['sources'][0]['sha']
    V=np.load(f,allow_pickle=False)
    X=V["X"][[0,-1]].copy()
    assert int(V['na'])==cfg['na'] and np.all(V['knots']==cfg['knots'])
    out=[]
    for stage,level in enumerate(cfg['schedule']):
        cfg.update(level)
        times=cfg["phases"]
        F=cap.Family(cfg,times)
        a=F.pack(X)
        log("OVAL_INITIAL",stage=stage,sites=F.n,before=F.evaluate(a,info=True))
        a=solve(F,a,cfg);X=F.fields(a)[[0,-1]]
        k=F.k
        del F
        assert np.max(abs(X[:,3:3+k]-X[0,3:3+k]))==0
        f=dest/f'hyperbolic-{stage}.npz'
        np.savez_compressed(f,X=X,times=[0.,1.],knots=cfg['knots'],na=cfg['na'],k=k)
        sha=hashlib.sha256(f.read_bytes()).hexdigest()
        row=[]
        selected=set(times)
        for t in [0.,1.,.5,.25,.75,.125,.375,.625,.875]:
            x=(1-t)*X[0]+t*X[1];x[3:3+k]=X[0,3:3+k]
            rep=review(cfg,t,x)
            row.append(rep)
            log("OVAL_FIT" if t in selected else "OVAL_MIDDLE",stage=stage,sha=sha,t=t,result=rep)
        for key in ["spec","focal"]:
            for _,y,p,_ in sorted([a[key] for a in row],reverse=True):
                if not np.any(np.isclose(np.array(cfg['ys']),y,atol=.0002)):
                    cfg['ys'].append(y)
                if not np.any(np.isclose(np.array(cfg['xs']),p,atol=.002)):
                    cfg['xs'].append(p)
        out.append(row)
        (dest/'ovals.json').write_text(json.dumps(out))
if __name__=='__main__':main()

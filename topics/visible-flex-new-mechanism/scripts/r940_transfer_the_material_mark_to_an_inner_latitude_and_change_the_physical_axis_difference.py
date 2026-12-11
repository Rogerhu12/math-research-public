"""Solve for four parameters of the horizontal projection simultaneously with the full signed waist waves and both physical disks."""
from scipy.integrate import quad,cumulative_simpson
from scipy.interpolate import CubicSpline
import json,sys,hashlib
from pathlib import Path
import numpy as np
Q=np.pi/2
from scipy import sparse as sp
from scipy.sparse.linalg import splu
from math import comb
import r940_impose_meridian_parallel_transport_and_angular_rotation_of_the_darboux_frame_on_the_lid_with_an_open_swept_sector as parent
from r940_impose_meridian_parallel_transport_and_angular_rotation_of_the_darboux_frame_on_the_lid_with_an_open_swept_sector import disk,both,seat,Chart,Rim,log,solve

class Corrugated(parent.Smooth):
    outline=np.zeros(4)
    def __init__(self,count=32768):
        self.rb,self.w,self.width,self.lam=np.array([.345,.27,.335,2.2])+type(self).outline
        if self.rb<.303:raise ValueError("small radius")
        self.beta=.115*type(self).current;self.incline=.115*type(self).current;self.vend=Q-self.w-.015
        self.r=.2948;self.a1=Q-self.w-self.width
        points=[self.a1,self.a1+.13*self.width,self.a1+.5*self.width,self.a1+.87*self.width,Q-self.w,self.vend]
        def integrate(fun):
            return quad(fun,0,Q,points=sorted(points),epsrel=2e-13,epsabs=2e-13,limit=150)[0]
        I=integrate(lambda x:self.shape(x)[0]*np.sin(x));J=integrate(lambda x:self.shape(x)[0]*np.cos(x))
        self.M=(.8845+type(self).gap)/(I-J);self.major=self.rb+self.M*I;self.minor=self.rb+self.M*J
        a=np.unique(np.r_[np.linspace(0,Q,count+1),points])
        rho=self.rb+self.M*self.shape(a)[0];p=self.slope(a)[0]
        rows=np.stack((-rho*np.sin(a),rho*np.cos(a),rho*p,rho*np.hypot(1,p)),axis=1)
        D=cumulative_simpson(rows,x=a,axis=0,initial=0)
        D[:,0]+=self.major;D[:,2]-=D[-1,2]
        D[0,:2]=self.major,0;D[-1,:2]=0,self.minor
        self.P4=D[-1,-1];self.C=self.P4/Q;self.q=self.beta*self.C
        self.xi=CubicSpline(a,D,axis=0);self.angle=CubicSpline(D[:,-1],a)

    additions=np.zeros(3)
    def deriv(self,a,n):
        t=np.clip(a/self.vend,0.,1.)
        poly=np.polynomial.Polynomial([1,0,0,0,0,-126,420,-540,315,-70])
        def wave(l):
            z=-self.incline*np.sin(a+l*np.pi/2)
            for v,m in zip(self.additions,[1,3,5]):
                z=z+v*m**l*np.sin(m*a+l*np.pi/2)
            return z
        return [sum(comb(i,j)*wave(i-j)*poly.deriv(j)(t)/self.vend**j for j in range(i+1)) for i in range(n+1)]

seat.Smooth=Corrugated
disk.Source=Corrugated
both.Grid=Chart
disk.Grid=seat.Grid
disk.log=lambda *args,**kw:None
seat.log=lambda *args,**kw:None
def rings(cfg,z):
    if np.any(np.abs(z)>np.array(cfg['bounds'])) or z[4]>-.025:raise ValueError("outside shape")
    Corrugated.current=float(z[0])
    Corrugated.additions=z[1:4].copy()
    Corrugated.outline=z[5:9].copy()
    Corrugated.gap=z[9]
    pr=[dict(s,**{k:v for k,v in cfg.items() if k!='profiles'}) for s in cfg["profiles"]]
    for s in pr:s.update(start_K=float(z[4]))
    with np.errstate(invalid="raise",divide="raise",over="raise"):
        rims=[Rim(s) for s in pr]
    return rims

def orbit_fields(X,H):
    x,y,z=np.moveaxis(X,-1,0)
    u,v,w=x[...,::-1],y[...,::-1],z[...,::-1]
    h=(z-w)**2
    m=x*v+y*u
    s=x*x+y*y+u*u+v*v
    e2=(x-v)**2+(y-u)**2+h
    pl=s-2*abs(m)+h
    pr=np.sqrt(np.maximum(0.,pl/(1.+np.maximum(0.,h-2*abs(m))/H**2)))
    im=np.sqrt((s+h)/(1.+(h+2*abs(m))/H**2))
    return np.sqrt(e2),pr,im,np.minimum(pr,im),2*m-h

def find(cfg,z,x):
    H=x[0]+x[len(x)//2]
    winner=None;result=[]
    for j,(r,u) in enumerate(zip(rings(cfg,z),np.split(x,2))):
        ix=np.arange(0,r.n//4+1,16)
        y=np.unique(np.r_[np.linspace(.001,.402,93),np.linspace(.406,.994,60),.00001,.0002,.0005])
        X=[]
        for t in np.array_split(y,8):
            g=Chart(r,r.cfg,t,ix,False)
            X.append(g.jets(u)[0][0].reshape(len(t),len(ix),3))
        X=np.concatenate(X)
        e,pr,im,m,marg=orbit_fields(X,H)
        def best(v):
            a,b=np.unravel_index(np.argmax(v),v.shape)
            return [float(y[a]),int(ix[b]),float(e[a,b]),float(pr[a,b]),float(im[a,b]),float(m[a,b]),float(marg[a,b]),
                    X[a,b].tolist(),X[a,-1-b].tolist()]
        rr=[best(e),best(m),best(np.where((y[:,None]>=cfg["min_latitude"])&(marg>.001),m,-1.))]
        result.append(rr)
        p=rr[2]
        if p[-3]>.001 and (winner is None or p[5]>winner[0]):
            winner=(p[5],j,p[0],p[1])
    if winner is None:raise ValueError("no usable interior witness")
    log('LID_ORBIT',separation=float(H),gap=.8845+float(z[-1]),values=result,winner=winner)
    return winner

class Locked(both.Joint):
    def __init__(self,rims,cfg):
        super().__init__(rims,cfg)
        _,j,y,a=cfg['locked']
        ix=np.array([a,rims[j].n//4-a],int)
        self.guard=Chart(rims[j],rims[j].cfg,np.array([y]),ix,True)
        self.index=j
    def evaluate(self,x,jac=False,info=False):
        raw=super().evaluate(x,jac,info)
        if info:return raw
        r=self.guard
        p=np.split(x,2)[self.index]
        X=r.jets(p)[0][0]
        A,B=X
        d=A-B[[1,0,2]]
        l=np.linalg.norm(d)
        g=d/l
        pr=self.cfg['lock_price']
        q=(self.cfg['required']-l)/.00065
        t=pr*.00065*np.logaddexp(q,0.)
        if not jac:return np.r_[raw,t]
        v,Z=raw
        K=r.assemble({0:np.array([g,-g[[1,0,2]]])},None,None)
        G=-pr*np.exp(-np.logaddexp(-q,0.))*(K.getrow(0)+K.getrow(1))
        zero=sp.csr_matrix(G.shape)
        W=sp.hstack([G,zero] if self.index==0 else [zero,G])
        return np.r_[v,t],sp.vstack([Z,W],format='csr')

def joint(cfg,z):return Locked(rings(cfg,z),cfg)

def residual(cfg,z,x):return joint(cfg,z).evaluate(x)

def full_step(cfg,x,z,mu):
    v=joint(cfg,z)
    f,J=v.evaluate(x,True)
    n=v.n;del v
    cost=f@f
    trial=[]
    for i,rate in enumerate(cfg["rates"]):
        e=np.eye(len(z))[i]*rate
        u=2.e-5
        p=residual(cfg,z+u*e,x)
        m=residual(cfg,z-u*e,x)
        trial.append((p-m)/(2*u))
    T=np.stack(trial,axis=1)
    H=(J.T@J).tocsc();g=J.T@f
    B=J.T@T;M=T.T@T;h=T.T@f
    del J,T,trial
    rates=np.array(cfg["rates"])
    diag=np.maximum(H.diagonal(),n*1.e-4)
    floor=np.maximum(M.diagonal(),n*.0005)
    for i in range(6):
        S=splu(H+sp.diags(diag*mu,format="csc"),permc_spec="MMD_AT_PLUS_A",diag_pivot_thresh=0.)
        Y=S.solve(np.column_stack([g,B]))
        del S
        b=Y[:,0];C=Y[:,1:]
        a=np.linalg.solve(M+mu*np.diag(floor)-B.T@C,B.T@b-h)
        d=-b-C@a;w=rates*a
        pred=float(-(g@d+h@a)+mu*(diag@(d*d)+floor@(a*a)))
        for j in range(7):
            alpha=2.**(-j)
            p=x+alpha*d;q=z+alpha*w
            try:
                r=residual(cfg,q,p)
                score=r@r
            except (ValueError,AssertionError,FloatingPointError):continue
            if score<cost:
                gain=(cost-score)/max(1.e-20,pred)
                log("WAIST_STEP",old=float(cost),new=float(score),mu=mu,ratio=float(gain),alpha=alpha,
                    shape=q.tolist(),direction=w.tolist(),eigen=float(np.linalg.eigvalsh(M+mu*np.diag(floor)-B.T@C).min()))
                return p,q,max(1.e-7,mu*(.55 if gain>.67 else 1.2 if gain>.21 else 4))
        mu*=6
    log("WAIST_STEP",retained=True,shape=z.tolist())
    return x,z,mu

def check(cfg,x,z,dest,k):
    f=dest/f'latitude-{k}.npz'
    np.savez_compressed(f,x=x,z=z,knots=cfg['knots'],na=cfg['na'])
    sha=hashlib.sha256(f.read_bytes()).hexdigest()
    rims=rings(cfg,z)
    pair=np.split(x,2)
    reports=[];sectors=[]
    for r,u in zip(rims,pair):
        w=disk.check(r,r.cfg,u)
        w['transport']=parent.inspect(r,u)
        reports.append(w)
        for key in ['spec','focal']:
            _,y,a,_=w[key]
            cfg['ys'].append(y);cfg['xs'].append(a)
        sectors.append(seat.verify(r,cfg,u)['spec'][0])
    result=dict(stage=k,shape=z.tolist(),sha=sha,north=reports[0],south=reports[1],
        C=rims[0].C,margin=rims[0].margin,sector=sectors,parts=both.measure(rims,pair,cfg))
    log('BOTH_LIDS',**result)
    return result

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    dest=Path(sys.argv[2]);dest.mkdir(exist_ok=True)
    par=cfg['sources'][0]
    assert hashlib.sha256(Path(par['input']).read_bytes()).hexdigest()==par['sha']
    v=np.load(par['input'],allow_pickle=False)
    x=v['x'].copy()
    z=np.r_[v['z'],np.zeros(5)] if len(v['z'])==5 else v['z'].copy()
    assert int(v['na'])==cfg['na'] and np.all(v['knots']==cfg['knots'])
    rows=[]
    for k,st in enumerate(cfg['schedule']):
        cfg.update(st);mu=cfg['mu']
        cfg["locked"]=find(cfg,z,x)
        for j in range(cfg['waves']):
            x,z,mu=full_step(cfg,x,z,mu)
        x=solve(joint(cfg,z),x,cfg)
        decision=find(cfg,z,x)
        rows.append(check(cfg,x,z,dest,k))
        rows[-1]["winner"]=decision;rows[-1]["protected"]=cfg["locked"]
        (dest/'results.json').write_text(json.dumps(rows))

if __name__=='__main__':main()

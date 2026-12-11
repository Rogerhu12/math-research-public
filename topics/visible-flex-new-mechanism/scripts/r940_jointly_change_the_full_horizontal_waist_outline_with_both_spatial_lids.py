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
        self.M=.8845/(I-J);self.major=self.rb+self.M*I;self.minor=self.rb+self.M*J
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
    pr=[dict(s,**{k:v for k,v in cfg.items() if k!='profiles'}) for s in cfg["profiles"]]
    for s in pr:s.update(start_K=float(z[4]))
    with np.errstate(invalid="raise",divide="raise",over="raise"):
        rims=[Rim(s) for s in pr]
    return rims

def joint(cfg,z):return both.Joint(rings(cfg,z),cfg)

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
    f=dest/f'outline-{k}.npz'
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
    z=np.r_[v['z'],np.zeros(4)] if len(v['z'])==5 else v['z'].copy()
    assert int(v['na'])==cfg['na'] and np.all(v['knots']==cfg['knots'])
    rows=[]
    for k,st in enumerate(cfg['schedule']):
        cfg.update(st);mu=cfg['mu']
        for j in range(cfg['waves']):
            x,z,mu=full_step(cfg,x,z,mu)
        x=solve(joint(cfg,z),x,cfg)
        rows.append(check(cfg,x,z,dest,k))
        (dest/'results.json').write_text(json.dumps(rows))

if __name__=='__main__':main()

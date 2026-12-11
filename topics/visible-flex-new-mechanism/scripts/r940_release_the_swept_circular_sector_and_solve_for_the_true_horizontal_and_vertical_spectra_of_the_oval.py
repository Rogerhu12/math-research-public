"""Release the actual angular curvature and slope over the old circular reserve and both complete lids."""
from scipy.interpolate import BSpline
from r940_join_the_alternating_flat_screw_strip_to_two_true_poles_and_solve_the_signed_closed_metric_in_physical_positions import proj,piece
from r940_put_an_open_circular_sweep_in_the_actual_tilted_two_lid_seam_with_analytic_spatial_second_derivatives import Jet,parameter,smooth5,weighted,W,norm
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
        if rho.min()<.29 or self.M<=0:raise ValueError("radius")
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
        return [sum(x*m**i*np.sin(m*a+i*Q) for m,x in zip([2,4,6],self.vertical))+sum(comb(i,j)*wave(i-j)*poly.deriv(j)(t)/self.vend**j for j in range(i+1)) for i in range(n+1)]

    def factor(self,a,j):
        return (1 if j==0 else 0)+sum(x*m**j*np.cos(m*a+j*Q) for m,x in zip([2,4,6],self.horizontal))
    def shape(self,a):
        x,y=super().shape(a);g=self.factor(a,0)
        return x*g,y*g+x*self.factor(a,1)
    def curvatures(self,a,K):
        t=(a-self.a1)/self.width
        eps=.13;u,u1=parameter(t,eps)
        z=np.clip(np.minimum(t,1-t)/eps,0.,1.)
        _,d1,d2=smooth5(z)
        u2=d1*np.sign(.5-t)/(eps*(1-eps));u3=d2/(eps*eps*(1-eps))
        b=self.lam/self.width
        f=self.M/np.expm1(self.lam);g=f*np.exp(self.lam*u)
        x=self.rb+g-f
        y=g*b*u1
        z=g*((b*u1)**2+b*u2/self.width)
        w=g*((b*u1)**3+3*b*b*u1*u2/self.width+b*u3/self.width**2)
        u=x-self.rb
        k,l,m,n=[self.factor(a,i) for i in range(4)]
        x,y,z,w=self.rb+u*k,y*k+u*l,z*k+2*y*l+u*m,w*k+3*z*l+3*y*m+u*n
        rho=Jet(x,y,z);dr=Jet(y,z,w)
        u=self.deriv(a,4);p=Jet(*u[:3]);s=Jet(*u[1:4]);d=Jet(*u[2:])
        G=1+p*p;A=G+s*s
        kappa=A**.5/(rho*G**1.5)
        dk=s*(p+d)/A-dr/rho-3*p*s/G
        st=-self.beta/kappa;ct=(1-st*st)**.5;speed=rho*G**.5
        k=kappa*ct;m=-st*dk/(speed*ct)-(p+d)/(rho*A)
        n=(m*m+K)/k
        def scale(f):
            a=(W*self.C)/speed.x
            return f.x,a*f.u,a*a*(f.v-f.u*speed.u/speed.x)
        return scale(k),scale(m),scale(n)


class Released(Rim):
    def __init__(self,cfg):
        self.src=Corrugated()
        disk.Rim.__init__(self,cfg)
        self.j=self.C*W;self.h=cfg["side"]
        self.turn=self.h*self.src.beta
        assert np.max(abs(self.tail(np.arange(0,self.n//4+1,7)))[0])<1.e-6

class Chart(disk.Grid):
    def __init__(self,rim,cfg,y,ix,jac):
        super().__init__(rim,cfg,y,ix,jac)
        R=rim;L=cfg['scale']
        r=np.array(cfg['knots'])
        S=BSpline(np.r_[[0.]*5,r,[1.]*5],np.eye(len(r)+4)[:,3:-3],5)
        j=lambda d:W*(R.C*piece(y,0,d)+R.q*L*piece(y,1,d)-
            R.C*cfg['start_K']*L**2*piece(y,2,d)+(-1.)**d*L*piece(1.-y,1,d))
        self.dJ0=j(1)
        self.dB=S(y,1)
        self.db=sp.csr_matrix(self.dB.repeat(len(ix),axis=0))

    def connection(self,x,jac=False,info=False):
        jets,J,D=self.jets(x)
        X,X1,X2,A,B,C=jets
        e=norm(X1);T=X1/e[:,None]
        b=proj(X2,T);Y=X2-b[:,None]*T
        v=norm(Y);V=Y/v[:,None];N=np.cross(T,V)
        q=(self.dJ0+self.dB@x[3:3+self.k]).repeat(len(self.ix))/D
        vals=[];mats=[];report={}
        for H,key,p,h in [(A,'angular',3,q),(B,'mixed',4,np.zeros_like(q))]:
            c=-proj(H,V)/e;g=c-h
            if info:
                i=abs(g).argmax();a0,b0=divmod(i,len(self.ix))
                report[key]=[float(g[i]),float(self.y[a0]),float(8.*self.ix[b0]/self.rim.n),float(h[i])]
                report[key+'_rms']=float(np.mean(g*g)**.5)
                continue
            weight=self.cfg['connection'][p-3]
            vals.append(weight*g)
            if jac:
                wn=proj(N,H)/(v*e)
                dx=(proj(T,H)/e**2)[:,None]*V+(b*wn/e)[:,None]*N-(c/e)[:,None]*T
                dy=-wn[:,None]*N
                M=self.assemble({1:dx,2:dy,p:-V/e[:,None]},None,h/D if p==3 else None)
                if p==3:
                    M=M-sp.hstack([sp.csr_matrix((self.n,3)),weighted(self.db,1/D),
                       sp.csr_matrix((self.n,self.total-3-self.k))],format="csr")
                mats.append(M*weight)
        if info:return report
        if jac:return np.concatenate(vals),sp.vstack(mats,format="csr")
        return np.concatenate(vals)
    def evaluate(self,x,jac=False,info=False,points=False):
        z=super().evaluate(x,jac,info,points)
        if points:return z
        q=self.connection(x,jac,info)
        if info:return dict(z,**q)
        if jac:
            M=sp.vstack([z[1],q[1]],format='csr');M.eliminate_zeros()
            return np.r_[z[0],q[0]],M
        return np.r_[z,q]

def inspect(r,x):
    # Offset angular samples in the interior, with both ends present.
    cfg=r.cfg;n=r.n
    t=np.array(cfg["knots"])
    yy=disk.hits(t,[.063,.24,.423,.681,.818,.934])
    result=[]
    for a,y in enumerate(np.array_split(yy,14)):
        ix=np.unique(np.r_[0,n//4,np.arange((5*a+1)%8,n//4,8)])
        o=Chart(r,cfg,y,ix,False)
        result.append(o.connection(x,info=True))
    return {k:max([u[k] for u in result],key=lambda t:abs(t[0]) if isinstance(t,list) else t) for k in result[0]}


seat.Smooth=Corrugated
disk.Source=Corrugated
both.Grid=Chart

disk.log=lambda *args,**kw:None
seat.log=lambda *args,**kw:None
def rings(cfg,z):
    if np.any(np.abs(z)>np.array(cfg['bounds'])) or z[4]>-.025:raise ValueError("outside shape")
    Corrugated.current=float(z[0])
    Corrugated.additions=z[1:4].copy()
    Corrugated.outline=z[5:9].copy()
    Corrugated.horizontal=z[9:12];Corrugated.vertical=z[12:15]
    pr=[dict(s,**{k:v for k,v in cfg.items() if k!='profiles'}) for s in cfg["profiles"]]
    for s in pr:s.update(start_K=float(z[4]))
    with np.errstate(invalid="raise",divide="raise",over="raise"):
        rims=[Released(s) for s in pr]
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
    f=dest/f'unreserved-{k}.npz'
    np.savez_compressed(f,x=x,z=z,knots=cfg['knots'],na=cfg['na'])
    sha=hashlib.sha256(f.read_bytes()).hexdigest()
    rims=rings(cfg,z)
    pair=np.split(x,2)
    reports=[];sectors=[]
    for r,u in zip(rims,pair):
        w=disk.check(r,r.cfg,u)
        w['transport']=inspect(r,u)
        reports.append(w)
        for key in ['spec','focal']:
            _,y,a,_=w[key]
            cfg['ys'].append(y);cfg['xs'].append(a)
        ix=np.arange(0,r.n//4+1,5)
        sections=r.src.at(np.linspace(0,Q,601),K=float(z[4]))
        sectors.append([float(np.ptp(sections[k][-80:])) for k in ["k","m","n"]])
    result=dict(stage=k,shape=z.tolist(),sha=sha,north=reports[0],south=reports[1],
        C=rims[0].C,released_variation=sectors,parts=both.measure(rims,pair,cfg))
    log('BOTH_LIDS',**result)
    return result

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    dest=Path(sys.argv[2]);dest.mkdir(exist_ok=True)
    par=cfg['sources'][0]
    assert hashlib.sha256(Path(par['input']).read_bytes()).hexdigest()==par['sha']
    v=np.load(par['input'],allow_pickle=False)
    x=v['x'].copy()
    z=np.r_[v['z'],np.zeros(6)] if len(v['z'])==9 else v['z'].copy()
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

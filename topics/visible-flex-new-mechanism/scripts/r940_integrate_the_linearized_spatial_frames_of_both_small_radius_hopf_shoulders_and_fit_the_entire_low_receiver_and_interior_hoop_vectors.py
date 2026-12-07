"""Constrained Fourier transport and a spatial meridian solve on compact radial metrics."""
from pathlib import Path
import hashlib,importlib,json,sys,time
import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import null_space
from scipy.optimize import least_squares
base=importlib.import_module('r940_transport_every_periodic_hopf_mode_from_its_stable_end_and_develop_both_complete_lengthened_angular_mean_shoulders_from_the_large_enneper_disk_to_the_lower_flat_pole')
area=importlib.import_module('r940_exclude_both_developed_large_enneper_shoulders_by_the_complete_closed_normal_tube_area_and_enclose_two_smaller_intrinsic_radius_profiles')
from fractions import Fraction as F

class Metric:
    def __init__(self,L):
        full=area.metric_points(F(str(L)))
        self.knots=np.array([float(p[0]) for p in full])
        self.coeff=[np.array(area.hermite(a,b),float) for a,b in zip(full,full[1:])]
    def eval(self,t):
        t=np.asarray(t);x=t.ravel()
        p=np.empty(len(x));ps=np.empty(len(x));pp=np.empty(len(x))
        ix=np.clip(np.searchsorted(self.knots,x,side='right')-1,0,len(self.coeff)-1)
        for i,c in enumerate(self.coeff):
            ids=(ix==i);width=self.knots[i+1]-self.knots[i];y=(x[ids]-self.knots[i])/width
            p[ids]=base.bernstein(c,y)
            d=5*np.diff(c)/width;ps[ids]=base.bernstein(d,y)
            pp[ids]=base.bernstein(4*np.diff(d)/width,y)
        return tuple(a.reshape(t.shape) for a in (p,ps,pp))

class Compact(base.Integral):
    def __init__(self,L,ns,na,nbase,maxmode):
        self.input_length=L;self.L=L;self.angle=2*np.pi*np.arange(na)/na;self.metric=Metric(L)
        self.spline=np.r_[np.zeros(4),np.linspace(0,1,nbase-2)[1:-1],np.ones(4)]
        raw=sorted(np.r_[np.linspace(0,L,ns//2+1),self.metric.knots,L*self.spline])
        ends=np.array([v for i,v in enumerate(raw) if i==0 or v-raw[i-1]>1.e-11])
        self.s=np.empty(2*len(ends)-1);self.s[::2]=ends;self.s[1::2]=.5*(ends[1:]+ends[:-1])
        s=self.s;ds=np.diff(s);self.p,self.ps,pp=self.metric.eval(s);self.K=-pp/self.p
        self.profile=np.array(self.metric.coeff);g,w=np.polynomial.legendre.leggauss(8)
        u=(g+1)/2;w=w/2;points=s[:-1,None]+ds[:,None]*u
        psq,pdsq,_=self.metric.eval(points);self.v=np.r_[0,np.cumsum(ds*(1/psq@w))]
        sub=s[:-1,None,None]+(ds[:,None]*u)[:,:,None]*u
        pq=self.metric.eval(sub)[0]
        vq=self.v[:-1,None]+ds[:,None]*u*(1/pq@w)
        self.B=self.basis(s);Bq=self.basis(points);self.width=self.B.shape[1]
        self.modes=np.arange(0,maxmode+1,2);self.size=len(self.modes)*self.width
        self.Hcoef=[];self.hopf=[];A=[];rhs=[]
        for j,n in enumerate(self.modes):
            self.Hcoef.append(self.B)
            for sg in ([0] if n==0 else [n,-n]):
                force=psq[:,:,None]*(sg-pdsq)[:,:,None]*Bq
                integ=np.zeros_like(self.B)
                if sg>0:
                    step=np.einsum('ig,igk,g->ik',np.exp(sg*(self.v[:-1,None]-vq)),force,w)*ds[:,None]
                    decay=np.exp(-sg*np.diff(self.v))
                    for i in range(len(s)-2,-1,-1):integ[i]=decay[i]*integ[i+1]-step[i]
                else:
                    step=np.einsum('ig,igk,g->ik',np.exp(sg*(self.v[1:,None]-vq)),force,w)*ds[:,None]
                    decay=np.exp(sg*np.diff(self.v))
                    for i in range(len(s)-1):integ[i+1]=decay[i]*integ[i]+step[i]
                qo=self.p[:,None]**2/2*self.B+integ
                self.hopf.append((sg,j,qo))
                row=np.zeros(self.size);row[j*self.width:(j+1)*self.width]=qo[0 if sg>0 else -1]
                nr=np.linalg.norm(row);A.append(row/nr);rhs.append((base.QDISK**2 if sg==2 else 0.)/nr)
        self.h,self.qr,self.qi=self.operators(self.angle);self.shape=self.h.shape[:2]
        self.e0,self.e90=self.operators(np.array([0,np.pi/2]))[:2]
        # Simpson weights on each interval. The two lifted meridian angles are
        # full-circle constraints and must survive the spatial pose residual.
        wr=np.zeros(len(s));d=s[2::2]-s[:-2:2]
        wr[:-2:2]+=d/6;wr[1::2]+=2*d/3;wr[2::2]+=d/6
        turns=np.einsum('s,saj->aj',wr,self.e0+self.e90)
        for row,tar in zip(turns,[-np.pi-base.CHI,-np.pi+base.CHI]):
            nr=np.linalg.norm(row);A.append(row/nr);rhs.append(tar/nr)
        self.A=np.array(A);self.rhs=np.array(rhs)
        self.c0=np.linalg.lstsq(self.A,self.rhs,rcond=1.e-12)[0];self.Z=null_space(self.A)
        assert np.max(abs(self.A@self.c0-self.rhs))<1.e-9
    def basis(self,x):
        return BSpline.design_matrix(np.clip(x.reshape(-1)/self.L,0,1),self.spline,3).toarray()[:,1:-1].reshape(x.shape+(-1,))

def cross_matrix(w):
    skew=np.zeros(w.shape[:1]+(3,3))
    skew[:,0,1]=-w[:,2];skew[:,0,2]=w[:,1]
    skew[:,1,0]=w[:,2];skew[:,1,2]=-w[:,0]
    skew[:,2,0]=-w[:,1];skew[:,2,1]=w[:,0]
    return skew

def rotation_jac(w):
    t=np.linalg.norm(w,axis=-1);S=cross_matrix(w);S2=S@S
    a=np.sinc(t/np.pi);b=.5*np.sinc(.5*t/np.pi)**2
    c=np.empty_like(t);short=t<1.e-3;c[short]=1/6-t[short]**2/120
    c[~short]=(1-a[~short])/t[~short]**2
    return np.eye(3)+a[:,None,None]*S+b[:,None,None]*S2,np.eye(3)+b[:,None,None]*S+c[:,None,None]*S2

def cross_columns(X,y):
    return np.cross(X.swapaxes(1,2),y[:,None,:]).swapaxes(1,2)

class Shooting:
    def __init__(self,problem,angles):
        self.p=problem;self.u=2*np.pi*np.arange(angles)/angles;op,ar,ai=problem.operators(self.u)
        self.lk=op+ar;self.mk=-ai;Z=problem.Z
        self.domega=np.stack((self.mk@Z,-(self.lk@Z),np.zeros_like(self.lk@Z)),axis=2)
        self.er=np.stack((np.cos(self.u),np.sin(self.u),np.zeros(angles)),axis=-1)
        self.et=np.stack((-np.sin(self.u),np.cos(self.u),np.zeros(angles)),axis=-1)
        self.target=base.POLE_RADIUS*self.er+np.array([0,0,base.POLE_Z])
        self.active=set(np.linspace(2,len(problem.s)-1,8).astype(int)//2*2)
    def evaluate(self,c):
        p=self.p;u=self.u;na=len(u);Z=p.Z;nv=Z.shape[1]
        x,v,t=base.circle_native(u,base.QDISK);R=np.stack((v,t,np.cross(v,t)),axis=-1)
        eta=np.zeros((na,3,nv));dx=np.zeros_like(eta)
        rhs=[];jac=[];l=self.lk@c;m=self.mk@c
        for i in range(1,len(p.s)-1,2):
            step=p.s[i+1]-p.s[i-1];omega=step*np.stack((m[i],-l[i],np.zeros(na)),axis=1)
            dw=step*self.domega[i]
            half,Jhalf=rotation_jac(.5*omega);full,Jfull=rotation_jac(omega)
            em=eta+.5*(R@Jhalf@dw);vm=(R@half)[:,:,0]
            x=x+step*vm;dx=dx+step*cross_columns(em,vm)
            eta=eta+R@Jfull@dw;R=R@full
            if i+1 in self.active:
                t=R[:,:,1];dt=cross_columns(eta,t);den=p.p[i+1]
                scale=.55/np.sqrt(len(self.active)*na)
                rhs.append(scale*(base.angle_diff(x,1)/den-t))
                jac.append(scale*(base.angle_diff(dx,1)/den-dt))
        wt=1./np.sqrt(na)
        for vv,dd,tar,scale in [(x,dx,self.target,1.),(R[:,:,0],cross_columns(eta,R[:,:,0]),-self.er,.7),(R[:,:,1],cross_columns(eta,R[:,:,1]),self.et,.7)]:
            rhs.append(wt*scale*(vv-tar));jac.append(wt*scale*dd)
        return np.concatenate([a.ravel() for a in rhs]),np.concatenate([a.reshape(-1,nv) for a in jac])

def optimize(obj,cfg):
    shooter=Shooting(obj,cfg['shooting_angles']);Z=obj.Z;h0=obj.h@Z;z0=obj.qr@Z;w0=obj.qi@Z
    weight=np.sqrt((base.trap(obj.s)*obj.p)[:,None]/(np.dot(base.trap(obj.s),obj.p)*len(obj.angle)))
    last=None;values=None;history=[]
    def joint(v):
        nonlocal last,values
        if last is not None and np.array_equal(v,last):return values
        c=obj.c0+Z@v;h,z,w,g,a=obj.quantities(c)
        da=(z[:,:,None]*z0+w[:,:,None]*w0)/np.maximum(1.e-14,a[:,:,None])
        dg=2*(h[:,:,None]*h0-z[:,:,None]*z0-w[:,:,None]*w0)
        high=np.maximum(0.,h+a-base.BOUND);low=np.maximum(0.,-h+a-base.BOUND)
        r,J=shooter.evaluate(c)
        def rs(x):return (weight*x).ravel()
        def js(x):return (weight[:,:,None]*x).reshape(-1,len(v))
        f=np.r_[rs(g),rs(high),rs(low),r,.0004*v]
        d=np.vstack((js(dg),js((high>0)[:,:,None]*(h0+da)),js((low>0)[:,:,None]*(-h0+da)),J,.0004*np.eye(len(v))))
        history.append([float(np.linalg.norm(f)),float(np.max(abs(g))),float(np.linalg.norm(r))])
        last=v.copy();values=f,d;return values
    v0=np.zeros(Z.shape[1])
    # Verify a true direction of the entire spatial residual before accepting an update.
    v=np.cos(np.arange(len(v0))+.3);v/=np.linalg.norm(v)
    d0=joint(v0)[1]@v;step=4.e-7
    fd=(joint(v0+step*v)[0]-joint(v0-step*v)[0])/(2*step)
    err=np.linalg.norm(d0-fd)/max(1.,np.linalg.norm(fd));assert err<1.e-6,err
    result=least_squares(lambda v:joint(v)[0],v0,jac=lambda v:joint(v)[1],max_nfev=cfg['max_evaluations'],
                         xtol=2.e-9,ftol=2.e-9,gtol=2.e-9,method='trf')
    c=obj.c0+Z@result.x
    return c,dict(status=result.status,nfev=result.nfev,njev=result.njev,cost=result.cost,
                  optimality=result.optimality,starting_norm=history[0][0],directional_check=err),np.array(history)

def main(out,cfg):
    cfg=json.loads(Path(cfg).read_bytes());out.mkdir(exist_ok=True);results=[];begin=time.perf_counter()
    for tag,L in [('compact62',6.2),('compact645',6.45)]:
        start=time.perf_counter();basic=[cfg['basis'],cfg['max_even_mode']]
        model=Compact(L,cfg['work_s'],cfg['work_u'],*basic)
        c,detail,history=optimize(model,cfg)
        held=Compact(L,cfg['held_s'],cfg['held_u'],*basic)
        fields,world=base.develop(held,c);balls=base.ball_sample(fields,.49)
        file=out/(tag+'-complete-shooting-corrected-periodic-shoulder.npz')
        np.savez_compressed(file,**fields,mean_curvature_coefficients=c,finite_linear_rows=model.A,
                            finite_linear_targets=model.rhs,work_grid=model.s,held_grid=held.s,
                            work_model_history=history,radial_spline=model.spline,angular_modes=model.modes)
        row=dict(name=tag,input_L=L,fit=detail,work=model.summary(c),held=held.summary(c),
                 developed=world,ball_cloud=balls,seconds=time.perf_counter()-start,
                 member=file.name,bytes=file.stat().st_size,sha256=hashlib.sha256(file.read_bytes()).hexdigest())
        results.append(row);print('COMPACT_FULL_SHOOTING_RETURN',json.dumps(row),flush=True)
        (out/'summary.json').write_text(json.dumps(dict(models=results,seconds=time.perf_counter()-begin),indent=2)+'\n')
if __name__=='__main__':main(Path(sys.argv[3]),sys.argv[1])

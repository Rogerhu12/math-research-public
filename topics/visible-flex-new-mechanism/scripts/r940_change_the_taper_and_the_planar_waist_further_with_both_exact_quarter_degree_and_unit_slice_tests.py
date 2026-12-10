"""Change the entering waist and both developed metric bands against the cap-area tests."""
import numpy as np, json, sys, hashlib
from pathlib import Path
from scipy.optimize import least_squares
import r940_recompute_the_entire_cauchy_wave_inside_the_signed_shoulder_update_with_all_six_real_jets as front
import r940_fit_the_second_physical_saddle_by_two_smooth_signed_degree_charges_and_the_actual_roll_inequalities as tail
import r940_test_both_unit_rotation_slices_and_redevelop_the_newly_created_signed_saddle_after_the_018_port as checks
pi=np.pi
def sq(a):return np.linalg.norm(a,axis=-1)
def pos(x,scale):return scale*np.logaddexp(0.,x/scale)
def budget(v,w,eps=.001):return w*pos(v,eps).ravel()/np.sqrt(np.size(v))
class WaistControl:
    def __init__(self,cfg,n):
        self.cfg=cfg;self.n=n
        self.base=front.Waist(cfg)
        self.arc=front.Arc(self.base,np.linspace(0.,pi/2,n//4+1))
        theta=np.arange(n)*2*pi/n
        u=np.arange(n)%(n//2)
        self.q=np.minimum(u,n//2-u)
        self.sign=np.sign(np.column_stack([np.cos(theta),np.sin(theta)])+1e-14)
        self.t=np.linspace(.016,2,41)
        self.calls=0
    def terms(self,x,record=False):
        self.calls+=1
        cfg=self.cfg;R=cfg["R"];n=self.n
        # e is the first cell duration, mu the actual circular acceleration ratio.
        e,mu=x[:2];delta=x[2:-7];post=x[-7:]
        _,_,_,_,geom=self.arc.curve(np.r_[delta,1.])
        rx,ry=geom['intercepts'];C=cfg['mark']/(rx-ry)
        if not .80<C<1.15:raise ArithmeticError("waist diameter")
        c,_,Y,_,meta=self.arc.curve(np.r_[delta,C])
        weak=meta['weak_curvature']
        if weak<=0 or meta['min_k']<.03:raise ArithmeticError("waist loses convexity")
        W=np.zeros((n,14))
        W[:,2:4]=Y[0,self.q]*self.sign;W[:,4]=cfg['halfdepth']
        W[:,5:7]=Y[1,self.q]*self.sign[:,::-1]/C
        W[:,10]=1.
        W[:,11:]=np.cross(W[:,8:11],W[:,5:8])
        W[:,0]=np.einsum('ij,ij->i',Y[2,self.q]*self.sign,W[:,11:13])/c
        init=W.copy()
        t=self.t
        z=np.empty((len(t),n,14))
        status=front.wave(n,len(t),e,C,weak,mu,t,W,z)
        if status:raise ArithmeticError('front')
        s=e*t;p=np.maximum(0.,1-t)
        k=C*weak*mu
        J=C+k*(s*s/2-e*s/4+e*e*(1-p**5)/20)
        q=k*(s-e/4+e*p**4/4)
        dd=k*(1-p**3)
        b=z[:,:,1]/J[:,None]**2;v=z[:,:,0]/J[:,None]
        a=(b*b-(dd/J)[:,None])/v
        fm=R*(abs(a+v)+np.hypot(a-v,2*b))*.5
        X=z[:,:,2:5];N=z[:,:,11:14]
        flow=np.sum(-N*np.array(cfg['axis'])*(X+R*N),axis=2)
        cut=dict(J=J[-1],Jp=q[-1],field=z[-1,:,:2],spatial=z[-1,:,2:])
        obj=tail.Second(dict(cfg,dd=k),cut,n)
        # Working grid is recomputed at every trial; the second stage
        # uses the exact incoming acceleration, with the last control zero.
        f=obj.apply(post)
        f[0]*=3.5
        turn=np.r_[weak,weak+delta/C]
        g=np.hstack([budget(fm-.965,60.),budget(sq(X)-1.459,150.),
            budget(.023-flow,12.),budget(turn-3.291,32.),budget(.078-turn,25.),
            budget(.063-v,5.),.002*np.diff(delta),.001*(post[1:]-k)])
        if not np.isfinite(f).all():raise ArithmeticError("post")
        if not record:return np.r_[f,g]
        phase,ar=obj.apply(post,True)
        # Exact starting value from planar quadrature of c^2 p - c.
        kw=init[:,0]/C
        pp=-np.einsum('ij,ij->i',init[:,2:5],init[:,11:14])
        cost=pi*C*C*(C*np.mean(kw*kw*pp)-1.)
        ar.update(lead=z,initial=init,lead_times=t,waist_delta=delta,
                 cell=e,mu=mu,C=C,all_controls=x,leading_J=J,leading_j=q)
        phase.update(waist=meta,C=C,profile=x.tolist(),first_focal=float(fm.max()),
                    Kp=float(k),first_radius=float(sq(X).max()),first_flow=float(flow.min()),
                    initial_gap=float(-cost),total=float(sq(np.r_[f,g])),steps=self.calls)
        return phase,ar
    def solve(self,x,count):
        f=self.terms(x);par=x.copy()
        def apply(q):
            try:return self.terms(q)
            except (ArithmeticError,ValueError):return np.full_like(f,1.)
        lo=np.r_[.088,1.35,np.full(14,-.64),.00003,np.full(6,.0005)]
        hi=np.r_[.137,3.1,np.full(14,4.35),.154,np.full(6,2.3)]
        lc=least_squares(apply,par,bounds=(lo,hi),diff_step=1.0e-5,
                          ftol=1.e-8,max_nfev=count,x_scale='jac')
        return lc.x
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());dest=Path(sys.argv[2]);dest.mkdir(exist_ok=True)
    f=Path(cfg["input"]);assert hashlib.sha256(f.read_bytes()).hexdigest()==cfg['sha']
    x=np.load(f,allow_pickle=False)['all_controls']
    front.compile_wave();tail.compile_wave()
    report=[]
    for n,niter in cfg['schedule']:
        obj=WaistControl(cfg,n)
        before=obj.terms(x,True)[0]
        print("CONTROL_START",n,json.dumps(before),flush=True)
        if niter:x=obj.solve(x,niter)
        diag,data=obj.terms(x,True)
        m,d=data['field'].T;J=data['J'];jp=data['Jp']
        info=checks.mirror(*np.split(data['spatial'],4,axis=1),J,jp,m/J,d/J**2,cfg['R'],1.47)
        print('FULL_CHECK',n,json.dumps(info),flush=True)
        fn=dest/f'achieved-physical-{n}.npz'
        np.savez_compressed(fn,**data)
        entry=dict(n=n,diagnostics=diag,sha=hashlib.sha256(fn.read_bytes()).hexdigest())
        report.append(entry);(dest/'real-control.json').write_text(json.dumps(report,indent=2))
        print('WAIST_CONTROL',json.dumps(entry),flush=True)
if __name__=='__main__':main()

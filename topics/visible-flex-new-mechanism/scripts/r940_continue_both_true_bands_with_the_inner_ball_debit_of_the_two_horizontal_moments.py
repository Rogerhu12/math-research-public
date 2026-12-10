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
from r940_fit_the_second_physical_saddle_by_two_smooth_signed_degree_charges_and_the_actual_roll_inequalities import norm, price, positive
class Rolling(tail.Second):
    def apply(self,x,keep=False):
        self.calls+=1
        L=x[0];coef=self.M@x[1:]+self.cfg["dd"]*np.array([1,-7,21,-35,35,-21,7,-1])
        T=self.ts;n=self.n
        packet=self.initial.copy()
        z=np.empty((len(T),n,14))
        code=tail.wave(n,len(T),L,self.J0,self.q0,coef,T,packet,z)
        if code:raise ArithmeticError(('wave',code))
        a=np.arange(8)
        s=L*T
        J=self.J0+s*self.q0+s*s*np.polynomial.polynomial.polyval(T,coef/((1+a)*(2+a)))
        j=self.q0+s*np.polynomial.polynomial.polyval(T,coef/(1+a))
        d2=np.polynomial.polynomial.polyval(T,coef)/J
        W=z[:,:,0]/J[:,None];m=z[:,:,1]/J[:,None]**2
        A=(m*m-d2[:,None])/W
        fc=self.cfg['R']*.5*(abs(A+W)+np.hypot(A-W,2*m))
        X,E,V,N=np.split(z[:,:,2:],4,axis=2)
        axis=np.array(self.cfg['axis'])
        flow=np.sum((X+self.cfg['R']*N)*(-N)*axis,axis=2)
        rad=norm(X)
        omega=J[-1]*(W[-1,:,None]*V[-1]-m[-1,:,None]*E[-1])+j[-1]*N[-1]
        t=J[-1]*E[-1]-np.cross(omega,X[-1])
        K=n//4+1
        vertical=np.column_stack([omega[:K,2],t[:K,2]])
        h=X[-1,:,2].min()
        hor=np.column_stack([t[:K,1]-h*omega[:K,0],-t[:K,0]-h*omega[:K,1]])
        v0=price(np.vstack([vertical,vertical[0]]),self.cfg['vertical'])
        v1=-price(np.vstack([hor,[0.,0.],hor[0]]),self.cfg['horizontal'])

        # Check both real-plane support directions. One charge is on nearest
        # azimuths, one on more remote pairs. No co-rotational closure correction.
        Y=X[-1]+self.cfg['R']*N[-1]
        ids=np.arange(0,n,max(1,n//192))
        d=Y[ids][None,:,:]-Y[ids][:,None,:]
        ref=np.einsum("ik,ijk->ij",N[-1,ids],d)
        dist=np.einsum('ijk,ijk->ij',d,d)
        rolled=(ref+np.eye(len(ids)))/np.maximum(1e-12,dist)
        zn=N[-1,:,2]
        curve=np.hypot(N[-1,:,0],N[-1,:,1])
        ang=np.unwrap(np.arctan2(-N[-1,:,1],-N[-1,:,0]))
        speed=np.diff(np.r_[ang,ang[0]+2*pi])*n/(2*pi)
        cen=norm(Y)
        # These inequalities are charged on the changed rim, and do not
        # certify the unknown cap that would continue this mouth.
        j0=J[-1];q0=j[-1]
        vel=omega[:K]

        def ls(x,scale,eps=.002):
            return scale*positive(np.asarray(x),eps).ravel()/np.sqrt(np.size(x))
        def form(f,g):
            return .5*(f@np.roll(g,-1)-g@np.roll(f,-1))
        h=X[-1,:,2].max()
        tr=t+h*np.column_stack([omega[:,1],-omega[:,0],np.zeros(n)])
        sums=np.array([form(omega[:,i],tr[:,i]) for i in range(3)])
        budget=.5*sums.sum();horizontal=budget-sums[:2]
        area=-form(tr[:,0],tr[:,1]);gap=(1.47-h)*budget-area
        moment=np.r_[gap-self.cfg["debit"]*horizontal.sum(),horizontal,budget,area,gap]
        residual=np.hstack([ls(.006-moment,.21,.015),ls(fc-.963,36.),ls(rad-1.461,100.),ls(.025-flow,8.),
            ls(.023-rolled,8.),ls(.016-zn,10.),ls(.035-speed,3.),
            ls(cen-1.165,18.),ls(.075-W,6.),
            ls(.002-v0,1.7,.003),ls(.002-v1,1.7,.003),
            self.cfg["shape_weight"]*np.diff(x[1:]),
            self.cfg["length_weight"]*(L-self.cfg['depth']),
            self.cfg["slope_weight"]*(q0-self.cfg['rate'])])
        if keep:
            diag=dict(moment=moment.tolist(),control=x.tolist(),focus=float(fc.max()),peak_radius=float(rad.max()),
                flow=float(flow.min()),turn=float(speed.min()),latitude=float(zn.min()),maximum_center=float(cen.max()),
                min_k=float(W.min()),exposure=float(rolled.min()),v0=v0.tolist(),v1=v1.tolist(),
                J=float(j0),q=float(q0),rms=float(norm(residual)),steps=self.calls)
            fields=dict(field=z[-1,:,:2],spatial=z[-1,:,2:],s=L,angle=np.arange(n)*2*pi/n,
                    J=j0,Jp=q0,control=x,values=z)
            return diag,fields
        return residual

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
        obj=Rolling(dict(cfg,dd=k),cut,n)
        # Working grid is recomputed at every trial; the second stage
        # uses the exact incoming acceleration, with the last control zero.
        f=obj.apply(post)
        f[0]*=2.45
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
        lo=np.r_[.079,1.18,np.full(len(x)-9,-.64),.00003,np.full(6,.0005)]
        hi=np.r_[.156,3.43,np.full(14,4.35),.154,np.full(6,2.3)]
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
        fn=dest/f'rolling-margin-{n}.npz'
        np.savez_compressed(fn,**data)
        entry=dict(n=n,diagnostics=diag,sha=hashlib.sha256(fn.read_bytes()).hexdigest())
        report.append(entry);(dest/'real-control.json').write_text(json.dumps(report,indent=2))
        print('WAIST_CONTROL',json.dumps(entry),flush=True)
if __name__=='__main__':main()

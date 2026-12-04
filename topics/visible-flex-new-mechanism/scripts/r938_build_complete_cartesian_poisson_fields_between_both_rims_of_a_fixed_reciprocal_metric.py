"""Complete Cartesian forcing columns from both full rims, with actual rigid core poses and all clamped two-jets."""
import math
import numpy as np
from scipy.interpolate import BPoly,CubicSpline
from scipy.optimize import minimize_scalar
from scipy.spatial.transform import Rotation
from r938_change_the_complete_smaller_core_position_on_its_frozen_independent_radial_metric import FrozenLapseField
from r938_select_reciprocal_lapses_under_full_latitude_and_two_hard_end_mean_constraints import ReciprocalClock
from r938_refine_actual_gauss_and_the_common_positive_sign_of_the_frozen_small_core_world import ActualGaussLayout
from r938_refine_the_saved_long_polar_position_using_the_actual_metric_and_ordered_normal_balls import positive_spectra
from r938_register_the_two_polar_mirror_jets_and_vary_the_entire_cartesian_disk import TAU,norm

def harmonic(k,y,T):
    y=np.asarray(y)
    if k==0:return 1-y/T,y/T,np.full_like(y,-1/T),np.full_like(y,1/T)
    den=-np.expm1(-2*k*T)
    def rise(x):
        e=np.exp(-k*(T-x))
        return e*(-np.expm1(-2*k*x))/den,k*e*(1+np.exp(-2*k*x))/den
    a,ap=rise(T-y);b,bp=rise(y)
    return a,b,-ap,bp

def green(k,y,z,T,derivative=False):
    lo=np.minimum(y,z);hi=np.maximum(y,z)
    if k==0:
        return np.where(y<z,-(T-z)/T,z/T) if derivative else -lo*(T-hi)/T
    den=-np.expm1(-2*k*T)
    if derivative:
        left=-.5*np.exp(k*(y-z))*(1+np.exp(-2*k*y))*(-np.expm1(-2*k*(T-z)))/den
        right=.5*np.exp(k*(z-y))*(-np.expm1(-2*k*z))*(1+np.exp(-2*k*(T-y)))/den
        return np.where(y<z,left,right)
    return -np.exp(-k*(hi-lo))*(-np.expm1(-2*k*lo))*(-np.expm1(-2*k*(T-hi)))/(2*k*den)

class FixedReciprocalClock(ReciprocalClock):
    def __init__(self,row,state,cfg):
        super().__init__(row,state,cfg)
        if not np.array_equal(self.js.t,state['inverse_lapse_knots']):raise ValueError('Changed inverse lapse knots')
        self.jcontrol=state['inverse_lapse_control'].copy()
        if len(self.jcontrol)!=self.jn:raise ValueError('Changed inverse lapse dimension')

class Conformal:
    def __init__(self,g,order):
        self.g=g;self.r0=np.sqrt(g.cut);self.knots=np.unique(np.r_[self.r0,g.knots,1.])
        self.order=order;self.nodes,self.weights=np.polynomial.legendre.leggauss(order)
        self.T=float(self.coordinate(np.array([self.r0]))[0])
        r=[];w=[]
        for a,b in zip(self.knots[:-1],self.knots[1:]):
            r.extend((a+b)/2+(b-a)*self.nodes/2);w.extend((b-a)*self.weights/2)
        self.r=np.asarray(r);w=np.asarray(w);self.y=self.coordinate(self.r)
        self.P,self.v,self.K=g.geometry(self.r)
        self.mass=w*self.P*self.P/(self.r*np.sqrt(g.jjet(self.r*self.r)[0]))
    def coordinate(self,r):
        r=np.atleast_1d(r);ans=np.zeros_like(r,dtype=float)
        for left,right in zip(self.knots[:-1],self.knots[1:]):
            a=np.maximum(np.clip(r,self.r0,1.),left);b=np.maximum(np.clip(r,self.r0,1.),right)
            half=(b-a)/2;x=(a+b)[:,None]/2+half[:,None]*self.nodes
            ans+=half*np.sum(self.weights/(x*np.sqrt(self.g.jjet(x*x)[0])),axis=-1)
        return ans
    def derivatives(self,r):
        r=np.asarray(r);j,jx,_=self.g.jjet(r*r)
        return -1/(r*np.sqrt(j)),1/(r*r*np.sqrt(j))+jx/j**1.5

def radial_jets(X,g,r):
    r=np.asarray(r);q,qx,_=g.jet(r*r);j,jx,_=g.jjet(r*r)
    speed=q*np.sqrt(j);derivative=2*r*(qx*np.sqrt(j)+q*jx/(2*np.sqrt(j)))
    return np.stack((X[0],-X[1]/speed[:,None,None],
        (X[3]+derivative[:,None,None]*X[1])/speed[:,None,None]**2))

def fft_rows(A,modes):
    return np.fft.rfft(A,axis=-2)[...,:modes+1,:]/A.shape[-2]

class PoseField:
    def __init__(self,parent,control,O,omega,pole,cfg):
        self.parent=parent;self.control=control;self.g=parent.g;self.sh=parent.sh
        self.r0=parent.r0;self.core=parent.position.core;self.oldpole=np.array([0.,0.,parent.height])
        self.O=np.asarray(O);self.omega=float(omega);self.pole=np.asarray(pole)
        self.pole_normal=self.O@np.array([0.,0.,1.]);self.height=float(self.pole[2])
        self.w=parent.w;self.width=parent.width;self.traces=None
        self.beta=parent.position.beta;self.end=cfg['pose_cutoff_end']
        self.chi=BPoly.from_derivatives([self.r0,self.end],[[1.,0.,0.],[0.,0.,0.]])
    def extension(self,r,u):
        r=np.asarray(r);v=np.maximum(0.,(r-self.r0)/self.beta);t=np.tanh(v)
        arg=np.where(r<=self.r0,r,self.r0+self.beta*t);d=1-t*t;dd=-2*t*d/self.beta
        Z=self.core.raw(arg,u)
        Z[3]=Z[3]*d[:,None,None]**2+Z[1]*dd[:,None,None]
        Z[4]*=d[:,None,None];Z[1]*=d[:,None,None]
        q,qx,_=self.g.jet(r*r);j,jx,_=self.g.jjet(r*r)
        speed=q*np.sqrt(j);sr=2*r*(qx*np.sqrt(j)+q*jx/(2*np.sqrt(j)))
        return np.array([Z[0],-speed[:,None,None]*Z[1],Z[2],
            speed[:,None,None]**2*Z[3]+(speed*sr)[:,None,None]*Z[1],
            -speed[:,None,None]*Z[4],Z[5]])
    def base(self,r,u):
        X=self.parent.jets(r,u,self.control)
        if np.max(abs(self.O-np.eye(3)))<1e-15 and abs(self.omega)<1e-15 and np.max(abs(self.pole-self.oldpole))<1e-15:return X
        old=self.extension(r,u);right=self.extension(r,np.asarray(u)+self.omega)
        right[0]-=self.oldpole
        right=np.einsum('ij,aruj->arui',self.O,right);right[0]+=self.pole
        D=right-old
        c=np.zeros((3,len(r)));inside=(r>self.r0)&(r<self.end);c[0,r<=self.r0]=1
        for a in range(3):c[a,inside]=self.chi(r[inside],nu=a)
        q,qx,_=self.g.jet(r*r);j,jx,_=self.g.jjet(r*r);speed=q*np.sqrt(j)
        sr=2*r*(qx*np.sqrt(j)+q*jx/(2*np.sqrt(j)))
        cs=-speed*c[1];css=speed*speed*c[2]+speed*sr*c[1]
        X+=c[0][None,:,None,None]*D
        X[1]+=cs[:,None,None]*D[0];X[3]+=2*cs[:,None,None]*D[1]+css[:,None,None]*D[0]
        X[4]+=cs[:,None,None]*D[2]
        return X
    def complete_core(self,r,u):
        X=self.core.physical(r,np.asarray(u)+self.omega);X[0]-=self.oldpole
        X=np.einsum('ij,aruj->arui',self.O,X);X[0]+=self.pole
        return X

class TwoRimBudget:
    def __init__(self,parent,control,cfg):
        self.parent=parent;self.control=control;self.g=parent.g;self.cfg=cfg
        self.coordinate=Conformal(self.g,cfg['harmonic_quadrature']);self.T=self.coordinate.T
        self.degree=cfg['harmonic_modes'];self.angles=cfg['new_harmonic_angles']
        u=TAU*np.arange(self.angles)/self.angles
        self.ends=parent.jets(np.array([1.,parent.r0]),u,control)
        self.fourier=fft_rows(self.ends,self.degree)
        self.P=self.g.geometry(np.array([1.,parent.r0]))[0]
        self.X=self.fourier[0];self.V=self.P[:,None,None]*self.fourier[1]
        self.mass=self.coordinate.mass;self.y=self.coordinate.y;self.Q=[];self.Qrho=[]
        for k in range(self.degree+1):
            a,b,_,_=harmonic(k,self.y,self.T);phi=np.stack((a,b))
            self.Q.append((phi*self.mass)@phi.T)
            self.Qrho.append((phi*(self.mass*(self.y/self.T)*(1-self.y/self.T)))@phi.T)
        self.area=TAU*float(self.mass.sum())
        _,v,_=self.g.geometry(np.array([1.,parent.r0]))
        self.Gamma=TAU*float(v[1]-v[0])
        self.bound=TAU*float(np.sum(self.mass*(cfg['shape_cap']+self.coordinate.K/cfg['shape_cap'])**2))
    def pairs(self,k,pole):
        _,_,dl,dr=harmonic(k,np.array([0.,self.T]),self.T)
        d=-dl[0];a=dr[0];XL=self.X[0,k];VR=self.V[1,k];VL=self.V[0,k];XR=self.X[1,k].copy()
        if k==0:
            XR-=np.array([0.,0.,self.parent.height])
            U=np.stack((-d*XL-VL+a*pole,a*XL-d*pole))
        else:U=np.stack((-d*XL-VL,a*XL))
        W=np.stack((a*XR,VR-d*XR))
        return U,W
    def energy(self,O,omega,pole):
        total=0.;moments=[]
        for k in range(self.degree+1):
            U,W=self.pairs(k,pole);b=U+np.exp(1j*k*omega)*np.einsum('ij,aj->ai',O,W)
            c=np.linalg.solve(self.Q[k],b)
            val=TAU*(1 if k==0 else 2)*float(np.sum((c.conj()*b).real))
            total+=val;moments.append(val)
        return total,moments
    def best_rotation(self,omega,pole):
        C=np.zeros((3,3));constant=0.
        for k in range(self.degree+1):
            U,W=self.pairs(k,pole);inv=np.linalg.inv(self.Q[k]);mult=TAU*(1 if k==0 else 2)
            constant+=mult*float(np.sum((np.einsum('ab,bi->ai',inv,U).conj()*U).real)
                +np.sum((np.einsum('ab,bi->ai',inv,W).conj()*W).real))
            C+=mult*np.real(np.exp(1j*k*omega)*np.einsum('ab,bi,aj->ij',inv,W,U.conj()))
        U,S,V=np.linalg.svd(C);d=np.linalg.det(V.T@U.T)
        O=V.T@np.diag([-1.,-1.,1. if d>=0 else -1.])@U.T
        actual,parts=self.energy(O,omega,pole)
        predicted=constant+2*np.trace(O@C)
        if abs(actual-predicted)>2e-7*(1+abs(actual)):raise ValueError('Pose SVD energy identity mismatch')
        return O,actual,parts
    def poses(self):
        oldpole=np.array([0.,0.,self.parent.height]);ans=[dict(O=np.eye(3),omega=0.,pole=oldpole,
            label='retained whole-core pose',energy=self.energy(np.eye(3),0.,oldpole)[0],core_valid=True)]
        search=[]
        for height in self.cfg['new_pole_heights']:
            pole=np.array([0.,0.,height]);phases=TAU*np.arange(self.cfg['phase_candidates'])/self.cfg['phase_candidates']
            values=[self.best_rotation(w,pole)[1] for w in phases];i=int(np.argmin(values));step=TAU/len(phases)
            local=minimize_scalar(lambda w:self.best_rotation(w,pole)[1],bounds=(phases[i]-step,phases[i]+step),
                method='bounded',options={'xatol':2e-8})
            omega=float(local.x);O,energy,parts=self.best_rotation(omega,pole)
            search.append(dict(pole=pole,omega=omega,energy=energy,O=O,angular_tests=len(phases),refining_calls=local.nfev))
            rot=Rotation.from_matrix(O).as_rotvec()
            for amount in self.cfg['new_pose_fractions']:
                R=Rotation.from_rotvec(amount*rot).as_matrix();w=amount*omega;C=oldpole+amount*(pole-oldpole)
                f=PoseField(self.parent,self.control,R,w,C,self.cfg)
                r=np.linspace(.0001,self.parent.r0,33);u=TAU*np.arange(97)/97;X=f.complete_core(r,u)[0]
                radius=float(np.max(norm(X)));zmin=float(np.min(X[...,2]));val,_=self.energy(R,w,C)
                ans.append(dict(O=R,omega=w,pole=C,label='harmonic rigid-core interpolation',
                    parent_height=height,amount=amount,energy=val,core_radius=radius,core_height_min=zmin,
                    core_valid=radius<=self.cfg['origin_bound'] and zmin>=self.cfg['minimum_free_height']))
        valid=sorted([a for a in ans[1:] if a['core_valid']],key=lambda a:a['energy'])
        selected=ans[:1]+valid[:self.cfg['new_spatial_poses']-1]
        return selected,dict(T=self.T,area=self.area,total_gauss=self.Gamma,
            finite_exact_bending_upper=self.bound,pose_search=search,all_interpolated_poses=ans,
            selected_labels=[x['label'] for x in selected],
            scope='Actual proper rigid motions of the entire core plus one material phase. The bounded candidate list is a finite search on this genuinely new metric; no old 480-pose scan is repeated. A finite harmonic budget is only necessary.')

def source_target(X,g,r,B):
    p,ps,K=g.geometry(r);ps=-ps
    N=np.cross(X[2],X[1]);N/=np.maximum(norm(N),1e-14)[...,None]
    lap=X[3]+(ps/p)[:,None,None]*X[1]+X[5]/p[:,None,None]**2
    trace=np.sum(lap*N,axis=-1);bound=B+K/B
    value=np.clip(trace,-bound[:,None],bound[:,None])
    positive=K>0
    value[positive]=-np.clip(-trace[positive],2*np.sqrt(K[positive])[:,None],bound[positive,None])
    value=np.where((~positive[:,None])&(value>0),value*np.minimum(1.,np.maximum(0.,-K[:,None]/.25)),value)
    return value[...,None]*N

class GlobalForcingField:
    def __init__(self,posed,budget,cfg):
        self.posed=posed;self.g=posed.g;self.sh=posed.sh;self.r0=posed.r0
        self.pole=posed.pole;self.pole_normal=posed.pole_normal;self.height=posed.height
        self.w=posed.w;self.width=posed.width;self.traces=None;self.degree=budget.degree
        self.groups=[(0,),(1,),(2,),(3,),tuple(range(4,7)),tuple(range(7,self.degree+1))]
        self.n=2*len(self.groups);self.cfg=cfg;C=budget.coordinate
        r=np.unique(np.r_[np.linspace(self.r0,1.,cfg['global_profile_rings']),self.g.knots])
        u=TAU*np.arange(cfg['new_harmonic_angles'])/cfg['new_harmonic_angles']
        X=posed.base(r,u);R=radial_jets(X,self.g,r);old=fft_rows(R,self.degree)
        ends=np.array([len(r)-1,0]);endX=fft_rows(X[:,ends],self.degree)
        P,ps,_=self.g.geometry(r[ends]);ps=-ps
        endV=P[:,None,None]*endX[1]
        endYY=P[:,None,None]**2*endX[3]+(ps*P)[:,None,None]*endX[1]
        Y=C.coordinate(r);yr,yrr=C.derivatives(r)
        target_grid=fft_rows(source_target(X,self.g,r,cfg['shape_cap']),self.degree)
        Z=posed.base(C.r,u);target_quad=fft_rows(source_target(Z,self.g,C.r,cfg['shape_cap']),self.degree)
        allr=np.r_[r,C.r];order=np.argsort(allr)
        continuous_target=CubicSpline(allr[order],np.concatenate((target_grid,target_quad),axis=0)[order],axis=0)
        splits=[]
        for ir,rr in enumerate(r):
            cell=int(np.searchsorted(C.knots,rr,side='right')-1)
            if cell<0 or cell>=len(C.knots)-1:continue
            a,b=C.knots[cell:cell+2]
            if min(rr-a,b-rr)<1e-13:continue
            sr=[];sw=[]
            for aa,bb in ((a,rr),(rr,b)):
                sr.extend((aa+bb)/2+(bb-aa)*C.nodes/2);sw.extend((bb-aa)*C.weights/2)
            sr=np.asarray(sr);sw=np.asarray(sw);sy=C.coordinate(sr);sp=self.g.geometry(sr)[0]
            sm=sw*sp*sp/(sr*np.sqrt(self.g.jjet(sr*sr)[0]))
            splits.append((ir,np.arange(cell*C.order,(cell+1)*C.order),sr,sy,sm))
        delta=np.zeros((2,3,len(r),self.degree+1,3),complex);mode_reads=[]
        for k in range(self.degree+1):
            ql,qr,_,_=harmonic(k,C.y,C.T);qphi=np.stack((ql,qr))
            gl,gr,gdl,gdr=harmonic(k,Y,C.T);gphi=np.stack((gl,gr))
            _,_,dl,dr=harmonic(k,np.array([0.,C.T]),C.T)
            XL,XR=endX[0,:,k];VL,VR=endV[:,k]
            dh0=dl[0]*XL+dr[0]*XR;dh1=dl[1]*XL+dr[1]*XR
            b=np.stack((dh0-VL,VR-dh1));co=np.linalg.solve(budget.Q[k],b)
            f0q=qphi.T@co;f0g=gphi.T@co
            wanted=(endYY[:,k]-k*k*endX[0,:,k])/P[:,None]**2
            for family,(baseq,baseg,baseend) in enumerate(((f0q,f0g,co),
                    (target_quad[:,k],target_grid[:,k],target_grid[ends,k]))):
                mismatch=wanted-baseend
                wq=(1-C.y/C.T)[:,None]*mismatch[0]+(C.y/C.T)[:,None]*mismatch[1]
                wg=(1-Y/C.T)[:,None]*mismatch[0]+(Y/C.T)[:,None]*mismatch[1]
                moment=qphi@(C.mass[:,None]*(baseq+wq))-b
                correction=np.linalg.solve(budget.Qrho[k],moment)
                fq=baseq+wq-((C.y/C.T)*(1-C.y/C.T))[:,None]*(qphi.T@correction)
                fg=baseg+wg-((Y/C.T)*(1-Y/C.T))[:,None]*(gphi.T@correction)
                forcing=C.mass[:,None]*fq
                A=gl[:,None]*XL+gr[:,None]*XR
                Ay=gdl[:,None]*XL+gdr[:,None]*XR
                for start in range(0,len(C.y),256):
                    z=C.y[start:start+256][None,:]
                    A+=green(k,Y[:,None],z,C.T)@forcing[start:start+256]
                    Ay+=green(k,Y[:,None],z,C.T,True)@forcing[start:start+256]
                largest_split_gradient_change=0.
                for ir,idx,sr,sy,sm in splits:
                    al,ar,_,_=harmonic(k,sy,C.T);ph=np.stack((al,ar))
                    fb=ph.T@co if family==0 else continuous_target(sr)[:,k]
                    fw=(1-sy/C.T)[:,None]*mismatch[0]+(sy/C.T)[:,None]*mismatch[1]
                    ff=fb+fw-((sy/C.T)*(1-sy/C.T))[:,None]*(ph.T@correction)
                    newforce=sm[:,None]*ff
                    dy=(green(k,Y[ir],sy,C.T,True)@newforce
                        -green(k,Y[ir],C.y[idx],C.T,True)@forcing[idx])
                    A[ir]+=green(k,Y[ir],sy,C.T)@newforce-green(k,Y[ir],C.y[idx],C.T)@forcing[idx]
                    Ay[ir]+=dy;largest_split_gradient_change=max(largest_split_gradient_change,float(np.max(abs(dy))))
                p=self.g.geometry(r)[0];Ayy=k*k*A+p[:,None]**2*fg
                raw=np.stack((A,yr[:,None]*Ay,yr[:,None]**2*Ayy+yrr[:,None]*Ay))
                diff=raw-old[:,:,k]
                trace_error=float(np.max(abs(diff[:,ends])))
                # The computed source moments pay the first derivative. The archive is
                # one explicit C2 polynomial and retains exact homogeneous end jets.
                diff[:,ends]=0.
                delta[family,:,:,k]=diff
                mode_reads.append(dict(mode=k,family=family,end_radial_trace_discrepancy=trace_error,
                    moment_error=float(np.max(abs(qphi@forcing-b))),
                    original_unsplit_gradient_change=largest_split_gradient_change,
                    actual_forcing_L2=TAU*(1 if k==0 else 2)*float(np.sum(C.mass*np.sum(abs(fq)**2,axis=1)))))
        self.breaks=r;self.profiles=[]
        for family in range(2):
            self.profiles.append(BPoly.from_derivatives(r,[list(delta[family,:,i]) for i in range(len(r))]))
        self.read=dict(radial_nodes=len(r),modes=self.degree,new_end_transform_angles=len(u),families=self.groups,
            mode_reads=mode_reads,split_radial_sites=len(splits),
            largest_repaired_Green_gradient_change=max(x['original_unsplit_gradient_change'] for x in mode_reads),
            maximum_unclamped_end_error=max(x['end_radial_trace_discrepancy'] for x in mode_reads),
            maximum_moment_error=max(x['moment_error'] for x in mode_reads),
            retained_high_modes='The full posed old Cartesian field is retained. Only explicit low-mode polynomials are added; their six endpoint traces vanish exactly. No discarded original angular complement or old FFT is recomputed.',
            force_scope='The normal-clipped source is corrected to both moments and both end forces. The correction can exceed its pointwise force bound; only the actual reconstructed positions and derivatives decide acceptance.')
        if self.read['maximum_unclamped_end_error']>cfg['reconstruction_end_tolerance']:
            raise ValueError('New all-six-trace source reconstruction missed an endpoint')
    def base(self,r,u):return self.posed.base(r,u)
    def factors(self,r,u):
        r=np.asarray(r);u=np.asarray(u);out=np.zeros((6,len(r),len(u),3,self.n))
        take=(r>self.r0)&(r<1.)
        if not np.any(take):return out
        rr=r[take];q,qx,_=self.g.jet(rr*rr);j,jx,_=self.g.jjet(rr*rr)
        speed=q*np.sqrt(j);sr=2*rr*(qx*np.sqrt(j)+q*jx/(2*np.sqrt(j)))
        for family,profile in enumerate(self.profiles):
            raw=[profile(rr,nu=a) for a in range(3)]
            phys=[raw[0],-speed[:,None,None]*raw[1],
                speed[:,None,None]**2*raw[2]+(speed*sr)[:,None,None]*raw[1]]
            for group,modes in enumerate(self.groups):
                k=np.array(modes,int)
                if not len(k):continue
                angular=np.exp(1j*k[:,None]*u);weight=np.where(k==0,1.,2.)
                for jet,(a,b) in enumerate(((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))):
                    wave=weight[:,None]*(1j*k[:,None])**b*angular
                    out[jet,take,:,:,family*len(self.groups)+group]=np.einsum('rkc,ku->ruc',phys[a][:,k],wave).real
        return out
    def apply(self,base,fac,z):return base+np.einsum('arucj,j->aruc',fac,z,optimize=True)
    def jets(self,r,u,z):return self.apply(self.base(r,u),self.factors(r,u),z)

class ForceLayout(ActualGaussLayout):
    def row(self,ids,weights):
        r,u=np.asarray(ids)//self.nu,np.asarray(ids)%self.nu
        return np.einsum('api,apij->pj',weights,self.fac[:,r,u],optimize=True)
    def cloud(self,X,G):
        P,N,s,u,ids,flip=super().cloud(X,G)
        upper=self.size # locate the fixed pole from the construction, not from its coordinates
        i=len(self.pid)+len(self.fixed_X);n0=i+1
        P[i]=self.f.pole;N[i]=self.f.pole_normal
        # Every original positive-s point, including the pole, is reflected in order.
        original_positive=np.flatnonzero(s[:n0]>0);at=np.flatnonzero(original_positive==i)
        if len(at):
            j=n0+int(at[0]);P[j]=self.f.pole*np.array([1.,1.,-1.]);N[j]=self.f.pole_normal*np.array([1.,1.,-1.])
        return P,N,s,u,ids,flip
    def assess(self,z,jac=False):
        merit,read,linear=super().assess(z,jac)
        X=self.f.apply(self.base,self.fac,z);gap=(self.f.cfg['minimum_free_height']-X[0,...,2]).ravel()/self.radius
        ix=int(np.argmax(gap));read['height_above_reflected_waist']=dict(excess=float(gap[ix]),r=float(self.r[ix//self.nu]),u=float(self.u[ix%self.nu]))
        if jac:
            ids=np.argsort(gap)[-self.count:];weights=np.zeros((6,len(ids),3));weights[0,:,2]=-1/self.radius
            v,J=linear;linear=(np.r_[v,gap[ids]],np.vstack((J,self.row(ids,weights))))
        values=np.maximum([r['excess'] for r in read.values()],0.)
        merit=float(max(values)+.10*np.linalg.norm(values))+(10 if read['normal_balls']['duplicate_distinct'] else 0)
        return merit,read,linear

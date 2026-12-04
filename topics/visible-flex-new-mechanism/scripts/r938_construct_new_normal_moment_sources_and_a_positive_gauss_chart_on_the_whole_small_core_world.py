"""New bounded normal-force moments and true positions on the retained complete reciprocal target."""
import math,time,json
import numpy as np
from scipy.interpolate import BPoly,CubicSpline
from scipy.optimize import minimize
from r938_build_complete_cartesian_poisson_fields_between_both_rims_of_a_fixed_reciprocal_metric import (
    GlobalForcingField,PoseField,Conformal,harmonic,green,fft_rows)
from r938_register_the_two_polar_mirror_jets_and_vary_the_entire_cartesian_disk import TAU,norm,archive

def raw_profile(profile,g,r,u):
    r=np.asarray(r);u=np.asarray(u);out=np.zeros((6,len(r),len(u),3))
    inside=(r>np.sqrt(g.cut))&(r<1.)
    if not np.any(inside):return out
    rr=r[inside];q,qx,_=g.jet(rr*rr);j,jx,_=g.jjet(rr*rr)
    speed=q*np.sqrt(j);sr=2*rr*(qx*np.sqrt(j)+q*jx/(2*np.sqrt(j)))
    raw=[profile(rr,nu=i) for i in range(3)]
    physical=[raw[0],-speed[:,None,None]*raw[1],speed[:,None,None]**2*raw[2]+(speed*sr)[:,None,None]*raw[1]]
    k=np.arange(raw[0].shape[1]);wave=np.exp(1j*k[:,None]*u);weights=np.where(k==0,1.,2.)
    for i,(a,b) in enumerate(((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))):
        out[i,inside]=np.einsum('rkc,ku->ruc',physical[a],weights[:,None]*(1j*k[:,None])**b*wave,optimize=True).real
    return out

def collapse(profiles,groups,z):
    c=np.zeros_like(profiles[0].c);ng=len(groups)
    for i,p in enumerate(profiles):
        for j,modes in enumerate(groups):
            c[:,:,list(modes)]+=z[i*ng+j]*p.c[:,:,list(modes)]
    return BPoly(c,profiles[0].x)

class RetainedPosition:
    def __init__(self,posed,chain):
        self.posed=posed;self.chain=chain;self.g=posed.g;self.sh=posed.sh;self.r0=posed.r0
        self.pole=posed.pole;self.pole_normal=posed.pole_normal;self.height=posed.height
        self.w=posed.w;self.width=posed.width
    def base(self,r,u):
        X=self.posed.base(r,u)
        for profile in self.chain:X+=raw_profile(profile,self.g,r,u)
        return X

def restore_paid_force(parent,old_control,force,state,cfg):
    posed=PoseField(parent,old_control,force['O'],float(force['material_phase']),force['pole'],cfg)
    profiles=[BPoly(force[key],force['r']) for key in ('harmonic_coefficients','normal_coefficients')]
    degree=profiles[0].c.shape[-2]-1
    groups=[(0,),(1,),(2,),(3,),tuple(range(4,7)),tuple(range(7,degree+1))]
    z=state['control']
    if len(z)!=2*len(groups):raise ValueError('Saved force controls have changed')
    return RetainedPosition(posed,[collapse(profiles,groups,z)])

def normal_and_force(X,g,r):
    P,v,K=g.geometry(r);ps=-v
    N=np.cross(X[2],X[1]);area=norm(N)
    if np.min(area)<1e-11:raise ValueError('Incoming source direction has a degenerate actual tangent plane')
    N=N/area[...,None]
    F=X[3]+(ps/P)[:,None,None]*X[1]+X[5]/P[:,None,None]**2
    return N,F,P,K

def smooth01(x):
    x=np.clip(x,0.,1.)
    return x*x*x*(10+x*(-15+6*x))

class DirectionField:
    def __init__(self,position,cfg,kind,stage):
        self.position=position;self.g=position.g;self.cfg=cfg;self.kind=kind
        self.center=cfg['normal_patch_center'];self.frame=np.eye(3)
        if kind=='positive_target_Gauss_chart':
            u=TAU*(np.arange(cfg['moment_angles'])+.371)/cfg['moment_angles']
            N,_,_,_=normal_and_force(position.base(np.array([self.center]),u),self.g,np.array([self.center]))
            A=np.stack((np.mean(N[0]*np.cos(u)[:,None],axis=0),np.mean(N[0]*np.sin(u)[:,None],axis=0)),axis=1)
            U,_,V=np.linalg.svd(A,full_matrices=False);Q=U@V
            self.frame=np.column_stack((Q[:,0],Q[:,1],np.cross(Q[:,0],Q[:,1])))
            self.center_v=float(self.g.geometry(np.array([self.center]))[1][0])
        self.read=dict(kind=kind,center=self.center,frame=self.frame.tolist(),stage=stage,
            convention='N = X_u cross X_s; y increases from shoulder to pole. In the unmixed core patch theta=u and Z_y=K P^2, hence n dot (n_u cross n_y)=K P^2.')
    def evaluate(self,r,u,X=None):
        r=np.asarray(r);u=np.asarray(u)
        if X is None:X=self.position.base(r,u)
        old,F,P,K=normal_and_force(X,self.g,r)
        if self.kind=='current_actual_normal':return old,F,P,K
        left,inner_left,inner_right,right=self.cfg['normal_patch_edges']
        weight=smooth01((r-left)/(inner_left-left))*smooth01((right-r)/(right-inner_right))
        take=np.flatnonzero(weight>0);new=old.copy()
        if not len(take):return new,F,P,K
        centerN,_,_,_=normal_and_force(self.position.base(np.array([self.center]),u),self.g,np.array([self.center]))
        z0=self.cfg['normal_chart_latitude_scale']*np.tanh((centerN[0]@self.frame[:,2])/self.cfg['normal_chart_latitude_scale'])
        v=self.g.geometry(r[take])[1]
        Z=z0[None,:]+v[:,None]-self.center_v
        if np.max(abs(Z))>=.97:raise ValueError('The explicit positive-Jacobian chart leaves its latitude window')
        radius=np.sqrt(1-Z*Z)
        chart=np.stack((radius*np.cos(u),radius*np.sin(u),Z),axis=-1)@self.frame.T
        mixed=(1-weight[take,None,None])*old[take]+weight[take,None,None]*chart
        length=norm(mixed)
        if np.min(length)<.15:raise ValueError('The normal transition approaches its antipodal singularity')
        new[take]=mixed/length[...,None]
        self.read.update(sample_max_chart_abs_height=float(np.max(abs(Z))),
            sample_min_mixed_length=float(np.min(length)),
            sample_min_old_new_normal_dot=float(np.min(np.sum(new[take]*old[take],axis=-1))))
        return new,F,P,K

class BoundedMomentFit:
    def __init__(self,position,cfg,kind,tangent_width,stage):
        start=time.perf_counter_ns();self.position=position;self.g=position.g;self.cfg=cfg
        self.direction=DirectionField(position,cfg,kind,stage)
        self.degree=cfg['moment_modes'];self.C=Conformal(self.g,cfg['moment_quadrature'])
        self.tangent_width=tangent_width
        self.u=TAU*np.arange(cfg['moment_angles'])/cfg['moment_angles']
        r=self.C.r;u=self.u;N,F,P,K=self.direction.evaluate(r,u)
        frame=self.axes(N)
        mid,width=self.window(K)
        scalar=np.sum(F*N,axis=-1)
        self.read=dict(kind=kind,tangent_width=tangent_width,direction=self.direction.read,
            radial_quadrature=len(r),angular_quadrature=len(u),real_moments=6*(2*self.degree+1))
        feature=self.tests(self.C.y,u)
        # Rows are the real Cartesian harmonic tests, columns are points and force axes.
        V=np.einsum('aruc,rucd->arud',feature,frame,optimize=True).reshape(feature.shape[0],-1)
        chi=self.cutoff(r)
        normal_width=np.broadcast_to(width[:,None],scalar.shape)
        widths=np.stack((normal_width,np.full_like(scalar,tangent_width),np.full_like(scalar,tangent_width)),axis=-1)
        measure=(self.C.mass[:,None]*np.ones((1,len(u)))/len(u))
        weights=(measure[...,None]*chi[:,None,None]*widths).reshape(-1)
        target=np.einsum('aruc,ruc,ru->a',feature,F-mid[:,None,None]*N,measure*chi[:,None],optimize=True)
        baseline=np.einsum('ruc,rucd->rud',F-mid[:,None,None]*N,frame)
        bias=np.arctanh(np.clip(np.divide(baseline,widths,out=np.zeros_like(baseline),where=widths>0),-.95,.95)).reshape(-1)
        keep=weights>0;V=V[:,keep];weights=weights[keep];bias=bias[keep]
        gram=(V*weights)@V.T;eig,U=np.linalg.eigh(gram)
        supported=eig>max(float(eig[-1])*cfg['moment_rank_tolerance'],1e-14)
        transform=U[:,supported].T/np.sqrt(eig[supported])[:,None]
        A=transform@V;b=transform@target
        unsupported=target-U[:,supported]@(U[:,supported].T@target)
        def loss(z):
            value=bias+A.T@z
            val=float(weights@(np.logaddexp(value,-value)-math.log(2))-b@z)
            grad=A@(weights*np.tanh(value))-b
            return val,grad
        result=minimize(loss,np.zeros(len(b)),method='L-BFGS-B',jac=True,
            options={'maxiter':cfg['moment_max_iterations'],'maxls':35,'ftol':2e-13,'gtol':cfg['moment_gradient_tolerance'],'maxcor':20})
        self.theta=transform.T@result.x
        if not np.all(np.isfinite(self.theta)) or not np.isfinite(result.fun):raise ValueError('Nonfinite bounded-source dual')
        value=bias+V.T@self.theta
        residual=V@(weights*np.tanh(value))-target
        self.read.update(elapsed_ns=time.perf_counter_ns()-start,rank=int(np.sum(supported)),
            unsupported_target=float(np.max(abs(unsupported))),success=bool(result.success),message=str(result.message),
            iterations=int(result.nit),calls=int(result.nfev),dual_value=float(result.fun),
            maximum_discrete_moment_residual=float(np.max(abs(residual))),dual_norm=float(norm(self.theta)),
            fitted_moments_pass=bool(np.max(abs(residual))<cfg['moment_residual_tolerance']),
            scope='Positive quadrature bounded-force dual only. The generated actual position receives a separate exact endpoint clamp and full geometry checks. Failure for a direction field or finite grid is not a continuous obstruction.')
    def axes(self,N):
        # A smooth tangent basis where the fixed z-axis would be singular is avoided by
        # deriving both axes from the same actual angular tangent and projecting it.
        # The stable algebraic Householder frame below is used away from its south pole.
        # Choosing its reference from the mean N makes this a candidate-domain condition.
        a=np.zeros_like(N);a[...,0]=1.
        b=a-np.sum(a*N,axis=-1)[...,None]*N
        bad=norm(b)<.2
        a2=np.zeros_like(N);a2[...,1]=1.
        b2=a2-np.sum(a2*N,axis=-1)[...,None]*N
        # This finite piecewise basis is only used to define a square tangent window.
        # The physical source polynomial, not this basis, is the final C2 object.
        b=np.where(bad[...,None],b2,b);b/=np.maximum(norm(b),1e-14)[...,None]
        c=np.cross(N,b)
        return np.stack((N,b,c),axis=-1)
    def window(self,K):
        B=self.cfg['shape_cap'];bound=B+K/B
        low=-bound
        high=np.where(K>0,-2*np.sqrt(np.maximum(K,0)),bound*np.minimum(1,np.maximum(-K,0)/self.cfg['negative_trace_transition']))
        if np.min(high-low)<-1e-10:raise ValueError('No shape-compatible scalar trace window')
        return (low+high)/2,np.maximum(0.,(high-low)/2)
    def cutoff(self,r):
        a=self.position.r0;b=1.;width=self.cfg['source_end_collar']
        return smooth01((np.asarray(r)-a)/width)*smooth01((b-np.asarray(r))/width)
    def tests(self,y,u):
        trig=[(0,0)]+[(k,j) for k in range(1,self.degree+1) for j in (0,1)]
        rows=[]
        for side in (0,1):
            for k,sine in trig:
                phi=harmonic(k,y,self.C.T)[side]
                wave=np.sin(k*u) if sine else np.cos(k*u)
                f=phi[:,None]*wave[None,:]
                for xyz in range(3):
                    z=np.zeros(f.shape+(3,));z[...,xyz]=f;rows.append(z)
        return np.stack(rows)
    def vector_potential(self,y,u):
        result=np.zeros((len(y),len(u),3));theta=self.theta.reshape(2,2*self.degree+1,3)
        for side in (0,1):
            index=0
            for k in range(self.degree+1):
                phi=harmonic(k,y,self.C.T)[side]
                for sine in ((0,) if k==0 else (0,1)):
                    wave=np.sin(k*u) if sine else np.cos(k*u)
                    result+=phi[:,None,None]*wave[None,:,None]*theta[side,index]
                    index+=1
        return result
    def force_difference(self,r,u):
        r=np.asarray(r);u=np.asarray(u);N,F,P,K=self.direction.evaluate(r,u)
        frame=self.axes(N);mid,width=self.window(K)
        scalar=np.sum(F*N,axis=-1)
        widths=np.stack((np.broadcast_to(width[:,None],scalar.shape),
            np.full_like(scalar,self.tangent_width),np.full_like(scalar,self.tangent_width)),axis=-1)
        base=np.einsum('ruc,rucd->rud',F-mid[:,None,None]*N,frame)
        bias=np.arctanh(np.clip(np.divide(base,widths,out=np.zeros_like(base),where=widths>0),-.95,.95))
        potential=self.vector_potential(self.C.coordinate(r),u)
        argument=bias+np.einsum('ruc,rucd->rud',potential,frame)
        force=mid[:,None,None]*N+np.einsum('rud,rucd->ruc',widths*np.tanh(argument),frame)
        return self.cutoff(r)[:,None,None]*(force-F)

def reconstruct_delta(fit,cfg,out,label):
    start=time.perf_counter_ns();C=fit.C;g=fit.g;degree=fit.degree
    r=np.unique(np.r_[np.linspace(np.sqrt(g.cut),1.,cfg['normal_profile_rings']),g.knots,cfg['normal_patch_edges'],cfg['normal_patch_center']])
    u=fit.u
    dq=fft_rows(fit.force_difference(C.r,u),degree)
    dg=fft_rows(fit.force_difference(r,u),degree)
    allr=np.r_[r,C.r];order=np.argsort(allr)
    if np.min(np.diff(allr[order]))<=0:raise ValueError('Source spline nodes coincide')
    spline=CubicSpline(allr[order],np.concatenate((dg,dq),axis=0)[order],axis=0)
    y=C.coordinate(r);yr,yrr=C.derivatives(r);P=g.geometry(r)[0]
    delta=np.zeros((3,len(r),degree+1,3),complex);reads=[]
    splits=[]
    for i,rr in enumerate(r):
        cell=int(np.searchsorted(C.knots,rr,side='right')-1)
        if cell<0 or cell>=len(C.knots)-1:continue
        a,b=C.knots[cell:cell+2]
        if min(rr-a,b-rr)<1e-13:continue
        sr=[];sw=[]
        for lo,hi in ((a,rr),(rr,b)):
            sr.extend((lo+hi)/2+(hi-lo)*C.nodes/2);sw.extend((hi-lo)*C.weights/2)
        sr=np.asarray(sr);sy=C.coordinate(sr);p=g.geometry(sr)[0]
        mass=np.asarray(sw)*p*p/(sr*np.sqrt(g.jjet(sr*sr)[0]))
        splits.append((i,np.arange(cell*C.order,(cell+1)*C.order),sr,sy,mass))
    for k in range(degree+1):
        phi=np.stack(harmonic(k,C.y,C.T)[:2]);rho=(C.y/C.T)*(1-C.y/C.T)
        Q=(phi*(C.mass*rho))@phi.T
        mismatch=phi@(C.mass[:,None]*dq[:,k]);correction=np.linalg.solve(Q,mismatch)
        fq=dq[:,k]-rho[:,None]*(phi.T@correction)
        gp=np.stack(harmonic(k,y,C.T)[:2]);grho=(y/C.T)*(1-y/C.T)
        fg=dg[:,k]-grho[:,None]*(gp.T@correction)
        weighted=C.mass[:,None]*fq
        A=green(k,y[:,None],C.y[None,:],C.T)@weighted
        Ay=green(k,y[:,None],C.y[None,:],C.T,True)@weighted
        maxsplit=0.
        for i,idx,sr,sy,mass in splits:
            ph=np.stack(harmonic(k,sy,C.T)[:2]);rh=(sy/C.T)*(1-sy/C.T)
            f=spline(sr)[:,k]-rh[:,None]*(ph.T@correction);mw=mass[:,None]*f
            A[i]+=green(k,y[i],sy,C.T)@mw-green(k,y[i],C.y[idx],C.T)@weighted[idx]
            change=green(k,y[i],sy,C.T,True)@mw-green(k,y[i],C.y[idx],C.T,True)@weighted[idx]
            Ay[i]+=change;maxsplit=max(maxsplit,float(np.max(abs(change))))
        Ayy=k*k*A+P[:,None]**2*fg
        raw=np.stack((A,yr[:,None]*Ay,yr[:,None]**2*Ayy+yrr[:,None]*Ay))
        error=float(np.max(abs(raw[:,[0,-1]])));raw[:,[0,-1]]=0.
        delta[:,:,k]=raw
        reads.append(dict(k=k,source_moment_defect=float(np.max(abs(mismatch))),
            corrected_moment_defect=float(np.max(abs(phi@weighted))),clamped_end_correction=error,
            source_correction_max=float(np.max(norm(rho[:,None]*(phi.T@correction)))),
            split_gradient_change=maxsplit))
    profile=BPoly.from_derivatives(r,[list(delta[:,i]) for i in range(len(r))])
    rec=archive(out,label,r=r,coefficients=profile.c,theta=fit.theta,frame=fit.direction.frame)
    return profile,dict(object=rec,modes=reads,elapsed_ns=time.perf_counter_ns()-start,
        maximum_endpoint_clamp=max(x['clamped_end_correction'] for x in reads),
        maximum_extra_source=max(x['source_correction_max'] for x in reads),
        scope='Zero-Dirichlet new source with both zero transverse moments and explicit homogeneous second jets. Any numerical moment correction and interpolation price are exposed; the actual finite C2 spatial polynomial is tested independently.')

class NormalMomentField(GlobalForcingField):
    def __init__(self,position,profiles,cfg):
        self.current=position;self.posed=position.posed
        for key in ('g','sh','r0','pole','pole_normal','height','w','width'):setattr(self,key,getattr(position,key))
        self.traces=None;self.cfg=cfg;self.degree=profiles[0].c.shape[-2]-1
        self.profiles=profiles;self.groups=[(k,) for k in range(self.degree+1)]
        self.n=len(profiles)*len(self.groups);self.breaks=profiles[0].x
    def base(self,r,u):return self.current.base(r,u)
    def jets(self,r,u,z):
        return self.base(r,u)+raw_profile(collapse(self.profiles,self.groups,z),self.g,r,u)
    def retain(self,z):
        return RetainedPosition(self.posed,self.current.chain+[collapse(self.profiles,self.groups,z)])

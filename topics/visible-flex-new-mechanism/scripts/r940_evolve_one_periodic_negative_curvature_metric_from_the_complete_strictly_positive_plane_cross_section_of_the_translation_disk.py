"""Develop a closed periodic transverse curve from true translation material, then evolve one fixed negative-curvature metric."""
import json
import sys
import time
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.integrate import cumulative_simpson
from scipy.spatial.transform import Rotation
import r940_evaluate_a_whole_flat_outer_annulus_and_four_planar_open_seats_on_a_finitely_bending_mixed_curvature_translation_disk as disk

P=np.tanh(.99*3.2)
M=1/np.cosh(.99*3.2)
LENGTH=3.65
RAMP=.3
YMAX=.8
GG,WW=np.polynomial.legendre.leggauss(24)

def material(y,lam):
    q=.004/.3*np.tanh(.3*y)
    qp=.004/np.cosh(.3*y)**2; qpp=-.6*np.tanh(.3*y)*qp
    p=np.sqrt(1-(P*q)**2); t=lam**-2; b=np.sqrt(1-t*q*q)
    m=np.sqrt(t-P**2)
    k=m*qp/(b*p**3)
    kw=m*(qpp/(b*p**3)+t*q*qp**2/(b**3*p**3)+3*P**2*q*qp**2/(b*p**5))/p
    return p,k,kw,np.arctan2(m*q,b)

fine=np.linspace(-YMAX,YMAX,12001)
arc=cumulative_simpson(material(fine,1)[0],x=fine,initial=0)
arc-=arc[len(arc)//2]
HALF=arc[-1]
INVERSE=CubicSpline(arc,fine)
PER=2*HALF+LENGTH

def ramp(u):
    v=np.clip(u/RAMP,0,1); one=1-v
    val=v**3*(10+v*(-15+6*v))
    deriv=30*v*v*one*one/RAMP
    primitive=RAMP*v**4*(2.5-3*v+v*v)+np.maximum(0,u-RAMP)
    d=RAMP*v*one**4
    dp=one**3*(1-5*v)
    # Integral of s*(1-s/delta)^4 on the clipped interval.
    dint=RAMP**2*v*v*(.5+v*(-4/3+v*(1.5+v*(-.8+v/6))))
    return val,deriv,primitive,d,dp,dint

def soft(u,lam):
    _,ke,de,alpha=material(YMAX,lam)
    amp=(np.pi-2*alpha-ke*LENGTH-de*(RAMP**2/15))/(LENGTH-RAMP)
    left=ramp(u);right=ramp(LENGTH-u)
    step=np.minimum(left[0],right[0]);dstep=left[1]-right[1]
    primitive=np.where(u<=LENGTH/2,left[2],LENGTH-RAMP-right[2])
    dint=left[5]+RAMP**2/30-right[5]
    theta=alpha+ke*u+de*dint+amp*primitive
    return ke+de*(left[3]+right[3])+amp*step,de*(left[4]-right[4])+amp*dstep,theta

def profile(w,lam):
    w=np.asarray(w)%PER
    issoft=(w>HALF)&(w<HALF+LENGTH)
    y=INVERSE(np.clip(np.where(w<=HALF,w,w-PER),-HALF,HALF))
    _,k,d,t=material(y,lam)
    kk,dd,tt=soft(np.clip(w-HALF,0,LENGTH),lam)
    return np.where(issoft,kk,k),np.where(issoft,dd,d),np.where(issoft,tt,np.where(w<=HALF,t,np.pi+t))

def half_rise(lam):
    m=np.sqrt(lam**-2-P*P)
    _,fv,*_=disk.planar_generator(np.array(YMAX),.85,.3,.004/.3)
    add=0.
    for l,r in [(0,RAMP),(RAMP,LENGTH-RAMP),(LENGTH-RAMP,LENGTH)]:
        w=(r+l)/2+(r-l)/2*GG
        add+=(r-l)/2*np.dot(WW,np.sin(soft(w,lam)[2]))
    return 2*m*fv+add

class Turn:
    def __init__(self,omega):
        self.omega=omega
        from numpy.polynomial import Polynomial as Pol
        phase=Pol([0,0,0,-omega*.12,omega*.06])
        self.primitive=(phase-phase**3/6+phase**5/120-phase**7/5040+phase**9/362880).integ()*.12
        self.first=self.primitive(1)
    def __call__(self,s):
        v=min(s/.12,1.)
        ang=-self.omega*(.12*(v**3-v**4/2)+max(0.,s-.12))
        f=self.primitive(v) if s<=.12 else self.first+(np.cos(ang)-np.cos(self.omega*.06))/self.omega
        return f,np.sin(ang),-self.omega*v*v*(3-2*v)*np.cos(ang)

def limit(a,b):
    return np.where(a*b>0,np.sign(a)*np.minimum(abs(a),abs(b)),0.)

class Closed:
    def __init__(self,lam,n,omega):
        self.lam=lam;self.n=n;self.dw=PER/n
        self.w=np.arange(n)*self.dw
        self.k,self.dk,_=profile(self.w,lam);self.ref,self.dref,_=profile(self.w,1.)
        self.ratio=self.ref/self.k
        self.dratio=(self.dref*self.k-self.ref*self.dk)/self.k**2
        self.turn=Turn(omega)
        ax,az,c,d,*_=disk.planar_generator(np.array(3.27),3.2,.99,lam)
        self.L=np.array([c,0,d]);self.T=np.array([0.,1.,0.]);self.N=np.array([-d,0,c])
        self.origin=np.array([ax,0,az]);self.halfshift=half_rise(lam)
    def coefficients(self,s,U):
        F,fp,fpp=self.turn(s)
        r=1-self.ref*F;rs=-self.ref*fp;rw=-self.dref*F
        c2=1-(self.ratio*fp)**2
        if np.min(c2)<=0:raise ArithmeticError('Auxiliary split lost its positive root')
        c=np.sqrt(c2);mb=self.k*c
        m=mb+U[0];p=U[1];b=p/(r*r)
        if not np.all(np.isfinite(U)) or np.min(m/self.k)<.015:
            raise ArithmeticError(f'Positive transverse curvature chart stopped at s={s:.10g}, ratio={np.min(m/self.k):.8g}')
        ab=self.ratio*fpp/c
        da=(r*b*b-ab*U[0])/m
        a=ab+da
        speed=(np.abs(b)+np.sqrt(np.maximum(0.,-self.ref*fpp/r)))/m
        return m,b,a,da,r,rs,rw,speed,fpp,c
    def rhs(self,s,U):
        m,b,a,da,r,rs,rw,speed,fpp,c=self.coefficients(s,U)
        # U_s=flux_w+source; positive dissipative sign agrees with this convention.
        flux=np.array([b,r*da])
        l=lambda X:np.roll(X,1,axis=-1)
        rr=lambda X:np.roll(X,-1,axis=-1)
        dU=limit(U-l(U),rr(U)-U)
        dF=limit(flux-l(flux),rr(flux)-flux)
        S=np.maximum(speed,rr(speed))+.0001
        right=(flux+.5*dF+rr(flux-.5*dF)+S*(rr(U-.5*dU)-(U+.5*dU)))/2
        src=np.array([rs*da,r*fpp*self.dratio/c**3-rw*da])
        return (right-l(right))/self.dw+src,speed.max(),a[0],b[0]
    def reconstruct(self,s,U,anchor):
        m,b,a,da,r,rs,rw,speed,fpp,c=self.coefficients(s,U)
        gamma=m/r
        off=self.dw*np.stack([m,-r*b,rs],axis=1)
        off=(off+np.roll(off,-1,axis=0))/2
        Q=Rotation.from_rotvec(off).as_matrix()
        v=np.zeros_like(off);v[:,1]=self.dw*(r+np.roll(r,-1))/2
        om=np.linalg.norm(off,axis=1)
        s1=.5*np.sinc(om/(2*np.pi))**2
        s2=np.where(om>1e-3,(1-np.sinc(om/np.pi))/np.maximum(om**2,1e-100),1/6-om**2/120)
        dv=v+s1[:,None]*np.cross(off,v)+s2[:,None]*np.cross(off,np.cross(off,v))
        X=np.zeros((self.n+1,3));R=np.zeros((self.n+1,3,3));X[0],R[0]=anchor
        for i in range(self.n):
            X[i+1]=X[i]+R[i]@dv[i];R[i+1]=R[i]@Q[i]
        O=2*np.outer(self.L,self.L)-np.eye(3)
        goal=self.origin+self.halfshift*self.N+O@(X[0]-self.origin)
        Xe=X[-1];Re=R[-1];X=X[:-1];R=R[:-1]
        V,T,N=R[:,:,0],R[:,:,1],R[:,:,2]
        W=np.stack([X,V,r[:,None]*T,a[:,None]*N,rs[:,None]*T+(r*b)[:,None]*N,
                    -(r*rs)[:,None]*V+rw[:,None]*T+(r*m)[:,None]*N],axis=0)
        cur=np.linalg.eigvalsh(np.stack([a,b,b,gamma],axis=1).reshape(-1,2,2))
        return W,r,cur,float(np.linalg.norm(Xe-goal)),float(abs(Re-O@R[0]).max()),float(speed.max())
    def run(self,out,length):
        t=0.;it=0;U=np.zeros((2,self.n));X=self.origin.copy()
        R=np.column_stack((self.L,self.T,self.N))
        rows=[];fields=[];targets=[];curvs=[];saved=[];error=None
        try:
            for end in np.linspace(0,length,49):
                while t<end-1e-12:
                    k,v,a,b=self.rhs(t,U)
                    dt=min(end-t,.002,.32*self.dw/max(v,.2))
                    for retry in range(12):
                        try:k2,v2,a2,b2=self.rhs(t+dt,U+dt*k)
                        except ArithmeticError:
                            dt*=.45;continue
                        if dt*v2<.58*self.dw:break
                        dt*=.5
                    else:raise ArithmeticError('Periodic characteristic step underflow')
                    U+=dt*(k+k2)/2
                    # Propagate the true time-frame at material w=0.
                    om=dt*np.array([(b+b2)/2,-(a+a2)/2,0.])
                    q=Rotation.from_rotvec(om).as_matrix()
                    X+=dt*(R@(Rotation.from_rotvec(om/2).as_matrix()[:,0]))
                    R=R@q;t+=dt;it+=1
                    if it>180000:raise ArithmeticError('Registered step budget reached')
                W,r,K,dx,df,v=self.reconstruct(t,U,(X,R))
                rows.append([t,dx,df,float(abs(K).max()),v]);fields.append(W);targets.append(r);curvs.append(K);saved.append(U.copy())
        except ArithmeticError as exc:error=str(exc)
        Xs=np.array(fields)[:,0]
        direct=None
        if len(rows)>3:
            # Half-turn continuation at the w cut uses the original fixed Euclidean isometry.
            O=2*np.outer(self.L,self.L)-np.eye(3)
            other=self.origin+self.halfshift*self.N+(Xs-self.origin)@O.T
            xx=np.concatenate([Xs,other],axis=1)
            ts=np.array(rows)[:,0];S=np.gradient(xx,ts,axis=0,edge_order=2)
            T=(np.roll(xx,-1,axis=1)-np.roll(xx,1,axis=1))/(2*self.dw)
            rr=np.tile(np.array(targets),(1,2));T=T/rr[:,:,None]
            vals=np.stack([np.sum(S*S,axis=-1),np.sum(S*T,axis=-1),np.sum(S*T,axis=-1),np.sum(T*T,axis=-1)],axis=-1)
            D=np.linalg.eigvalsh(vals.reshape(*xx.shape[:2],2,2))-1
            direct=dict(all_stencils=float(abs(D).max()),away_from_two_seams=float(abs(D[:,2:self.n-2]).max()))
            # Read the actual sampled Cartesian immersion independently of prescribed connection fields.
            Pw=T*rr[:,:,None]; NN=np.cross(S,Pw); NN/=np.linalg.norm(NN,axis=2)[:,:,None]
            SS=np.gradient(S,ts,axis=0,edge_order=2)
            SW=(np.roll(S,-1,axis=1)-np.roll(S,1,axis=1))/(2*self.dw)
            WW=(np.roll(xx,-1,axis=1)-2*xx+np.roll(xx,1,axis=1))/(self.dw**2)
            PP=np.stack((S,Pw),axis=2); Gactual=PP@np.swapaxes(PP,-1,-2)
            bss=np.sum(NN*SS,axis=2);bsw=np.sum(NN*SW,axis=2);bww=np.sum(NN*WW,axis=2)
            bf=np.stack((bss,bsw,bsw,bww),axis=-1).reshape(*rr.shape,2,2)
            Li=np.linalg.inv(np.linalg.cholesky(Gactual));Ka=np.linalg.eigvalsh(Li@bf@np.swapaxes(Li,-1,-2))
            direct['actual_cartesian_curvature_all_stencils']=float(abs(Ka).max())
            direct['actual_cartesian_curvature_interior']=float(abs(Ka[1:-1,2:self.n-2]).max())
        report=dict(lam=self.lam,n_half=self.n,omega=self.turn.omega,reached=float(t),steps=it,last_complete=float(rows[-1][0]),
                    stopped=error,maximum_curvature=float(np.max(np.array(rows)[:,3])),half_seam_position=float(np.max(np.array(rows)[:,1])),
                    half_seam_rotation=float(np.max(np.array(rows)[:,2])),position_metric_check=direct,half_period=PER,return_displacement=self.halfshift)
        np.savez_compressed(out/f'periodic-{self.lam}-{self.n}-{self.turn.omega}.npz',w=self.w,diagnostics=rows,full_six_jets=np.asarray(fields),
                            reference_scale=targets,curvatures=curvs,corrections=np.array(saved),L=self.L,N=self.N,origin=self.origin,half_shift=self.halfshift)
        return report

def curvature_certificate():
    # Bounds use q <= .004*.8 via tanh(x)<=x. All ratios hold for .02<=lambda<=1.
    from fractions import Fraction as F
    Q=lambda s:F(str(s))
    Mlo=Q(.083) # follows from the cosh-series proof in the registered full-band evaluator
    p=Q(.99999);b=Q(.987)
    q=Q(.0032);qp=Q(.004)
    assert p*p<1-q*q and b*b<1-2500*q*q
    kl=Mlo*qp*(1-Q(.24)**2);ku=50*qp/(b*p**3)
    ratio=(Q(.6)*Q(.24)+2500*q*qp/(b*b)+3*q*qp/(p*p))/p
    de=ratio*ku
    delta=Q(.3);L=Q(3.65)
    lowerA=(3-2*50*q/b-ku*L-de*delta**2/15)/(L-delta)
    # d(z)=z(1-z/delta)^4 has maximum .08192*delta; its two supports are disjoint.
    lower=kl*(1-ratio*delta/10)
    upper=(F(22,7)+de*delta**2/15)/(L-delta)+de*delta/10
    assert lowerA>0 and lower>Q(.00030) and max(upper,ku)<Q(.94)
    return dict(lower_exact=str(lower),upper_exact=str(max(upper,ku)),radius_lower_exact=str(1/max(upper,ku)))

def main(cfg,out):
    out.mkdir(exist_ok=True);reports=[]
    cert=curvature_certificate()
    (out/'initial-periodic-curve-certificate.json').write_text(json.dumps(cert)+'\n')
    print('CLOSED_CURVATURE_CERTIFICATE',cert,flush=True)
    for lam in cfg['phases']:
        for omega in cfg['turn_rates']:
            for n in cfg['half_sizes']:
                start=time.perf_counter()
                report=Closed(lam,n,omega).run(out,cfg['length'])
                report['seconds']=time.perf_counter()-start;reports.append(report)
                print('CLOSED_NEGATIVE_K',json.dumps(report),flush=True)
                (out/'summary.json').write_text(json.dumps(reports)+'\n')

if __name__=='__main__':
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))

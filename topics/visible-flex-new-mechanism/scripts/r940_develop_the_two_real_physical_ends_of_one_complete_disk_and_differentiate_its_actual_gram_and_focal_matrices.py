"""Two genuine boundary developments give one physical disk with movable bend controls."""
import argparse,json
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline,CubicSpline,BPoly
from scipy.optimize import minimize
from scipy.signal import resample
from r940_match_one_actual_darboux_disk_at_finite_amplitude_to_the_entire_preserved_circular_seat_shoulder import shoulder
from r940_solve_the_two_entire_boundary_traces_and_the_interior_codazzi_equations_on_a_short_physical_polar_cap import BudgetMeridian


def periodic(v,j=1):
    n=v.shape[1];spec=np.fft.rfft(v,axis=1);freq=(1j*np.arange(spec.shape[1]))**j
    if j%2:freq[-1]=0
    return np.fft.irfft(spec*freq.reshape((1,-1)+(1,)*(v.ndim-2)),n=n,axis=1)


def spin(q):
    a,b,c=q
    return np.array([[0.,-c,b],[c,0.,-a],[-b,a,0.]])


def mats(v):
    out=np.zeros((*v.shape[:-1],3,3));out[...,0,2]=v[...,0];out[...,1,2]=v[...,1]
    out[...,2,:2]=-v
    return out


def cayley(K):
    eye=np.eye(3);left=np.linalg.inv(eye-K/2)
    return left@(eye+K/2),left


def renorm(v):
    return v/np.linalg.norm(v,axis=-1,keepdims=True)


def transfer(om,ls,X0,R0):
    N=om.shape[1];k=len(ls);RR=np.empty((k,N,3,3));XX=np.empty((k,N,3))
    RR[0]=R0;XX[0]=X0
    h=np.diff(ls);P,L=cayley(mats(.5*(om[1:]+om[:-1]))*h[:,None,None,None])
    for i,ds in enumerate(h):
        RR[i+1]=RR[i]@P[i]
        XX[i+1]=XX[i]+ds/2*(RR[i,:,:,1]+RR[i+1,:,:,1])
    return XX,RR,P,L


def adjtransfer(physical,ls,dX,dR):
    X,R,Q,L=physical
    dom=np.zeros((*X.shape[:2],2))
    for i in range(len(ls)-2,-1,-1):
        h=ls[i+1]-ls[i];xp=dX[i+1];b=dR[i+1].copy()
        b[:,:,1]+=h/2*xp;dX[i]+=xp;dR[i,:,:,1]+=h/2*xp
        dR[i]+=b@Q[i].transpose(0,2,1)
        q=R[i].transpose(0,2,1)@b
        g=h/2*L[i].transpose(0,2,1)@q@(np.eye(3)+Q[i]).transpose(0,2,1)
        a=g[:,:2,2]-g[:,2,:2]
        dom[i]+=.5*a;dom[i+1]+=.5*a
    return dom,dX[0],dR[0]


class Disk:
    def __init__(self,cfg,case,old,phys,mat,M,nrows,angular,radial):
        self.M=M;self.r=cfg['r'];self.Dcap=9.52905
        self.A=np.array([30545.,148552.,2966631.])/2**20
        self.H=BudgetMeridian(mat,case['budget_meridian'],case['knots'])
        dep=old['physical_depth'];N=int(old['angle_nodes']);L=len(dep);u=old['unknowns'];nu=int(old['control_count'])
        params=u[-nu:];states=u[:-nu].reshape(L-2,2,N)
        mb=self.H;v=params[-mb.count:]
        llo=phys['knots'];start=len(llo)-L;lo=llo[start:]-llo[start];self.l=np.linspace(0.,lo[-1],nrows)
        to=lambda a:resample(a,M,axis=-2)
        self.lpolar=llo[:start+1];self.polar=[to(phys[k][:start+1]) for k in ('world_position','world_velocity','world_acceleration')]
        X0=self.polar[0][-1];V0=renorm(self.polar[1][-1]);T0=renorm(periodic(X0[None])[0]-V0*np.sum(periodic(X0[None])[0]*V0,axis=1)[:,None])
        N0=np.cross(T0,V0)
        if np.median(np.sum(N0*self.polar[2][-1],axis=1))>0:N0=-N0
        self.X0=X0;self.R0=np.stack([T0,V0,N0],axis=-1)
        self.X1=to(mat['X']);V1=renorm(to(mat['V']));T1=renorm(to(mat['T'])-V1*np.sum(to(mat['T'])*V1,axis=1)[:,None])
        N1=np.cross(T1,V1)
        if np.mean(np.sum(N1*to(mat['N']),axis=1))<0:N1=-N1
        self.R1=np.stack([T1,V1,N1],axis=-1)
        self.origin=X0.mean(axis=0)
        def res(v):return resample(v,M,axis=1)
        f=mb.spline(dep/mb.D)+mb.basis(dep/mb.D)@v
        h=(mb.spline(dep/mb.D,1)+mb.basis(dep/mb.D,1)@v)/mb.D
        fpp=(mb.spline(dep/mb.D,2)+mb.basis(dep/mb.D,2)@v)/mb.D**2
        K=-fpp/(f*(1+h*h)**2)
        # The polar polar-angle connection is evaluated from the single restored
        # physical position, velocity and signed normal.
        vraw=self.polar[1][-1]
        m0=-np.sum(N0*periodic(vraw[None])[0],axis=1)/(np.linalg.norm(vraw,axis=1)*f[0])
        n0=-np.sum(self.polar[2][-1]*N0,axis=1)
        mi=res(states[:,1]);ki=np.exp(res(states[:,0]));ni=np.clip((K[1:-1,None]+mi*mi)/ki,-1.07,1.07)
        ends=np.stack([resample(mat['m'],M),resample(mat['n'],M)],axis=-1)
        original=np.concatenate([np.stack([m0,n0],axis=-1)[None],np.stack([mi,ni],axis=-1),ends[None]])
        self.om=CubicSpline(lo,original,axis=0)(self.l)
        self.waist=mat;self.length=self.l[-1];s=self.l/self.length;self.s=s
        B=BSpline(np.r_[np.zeros(4),np.linspace(0,1,radial-2)[1:-1],np.ones(4)],np.eye(radial),3,axis=0)
        self.P=B(s)[:,1:-1];self.angular=angular
        self.U=resample(np.eye(angular),M,axis=0);self.rc=self.P.shape[1];self.mn=2*self.rc*angular
        # Construct the initial target in actual arclength. Both prescribed end
        # two-jets are exact constants of the specific radial disk and shoulder.
        self.fbase=CubicSpline(lo,f)(self.l)
        self.F=BSpline(np.r_[np.zeros(6),np.linspace(0,1,8)[1:-1],np.ones(6)],np.eye(12),5,axis=0)
        self.fd=self.F(s)[:,3:-3];self.fdd=self.F(s,nu=2)[:,3:-3]/self.length**2
        lim0=mb.B**2/(1-mb.a**2)**4;f1=f[-1]
        fl0=h[0]/np.hypot(1,h[0]);fl1=mat['fd']
        fo=-lim0*f[0];fe=-mat['K']*f1
        from scipy.interpolate import make_interp_spline
        fixed=make_interp_spline([0.,1.],[f[0],f1],k=5,bc_type=([(1,self.length*fl0),(2,self.length**2*fo)],
                                                        [(1,self.length*fl1),(2,self.length**2*fe)]))
        oldbasis=self.F(lo/self.length)[:,3:-3]
        bv=np.linalg.lstsq(oldbasis,f-fixed(lo/self.length),rcond=1e-11)[0]
        self.initial_density_coefficients=bv
        self.fbase=fixed(s)+self.fd@bv
        self.fddbase=fixed(s,nu=2)/self.length**2+self.fdd@bv
        # All equality of physical jets at the two collars follows from smooth
        # flat-ended blending of actual positions. The soft interval is the whole shell.
        self.ch=(10*s**3-15*s**4+6*s**5)[:,None,None]
        self.cp=(30*s**2-60*s**3+30*s**4)[:,None,None]/self.length
        self.cpp=(60*s-180*s*s+120*s**3)[:,None,None]/self.length**2
        self.total=self.mn+6+self.fd.shape[1]

    def unpack(self,z):
        c=z[:self.mn].reshape(2,self.rc,self.angular)
        om=self.om+np.einsum('ji,cik,uk->juc',self.P,c,self.U,optimize=True)
        q=z[self.mn:self.mn+3];p=z[self.mn+3:self.mn+6]
        Q,W=cayley(spin(q));x=(self.X0-self.origin)@Q.T+self.origin+p;rr=Q@self.R0
        f=self.fbase+self.fd@z[self.mn+6:]
        return om,Q,W,x,rr,f

    def objective(self,z,world=False):
        om,Q,W,x,rr,f=self.unpack(z);Kzz=self.fddbase+self.fdd@z[self.mn+6:]
        plus=transfer(om,self.l,x,rr);minus=transfer(om[::-1],self.l[::-1],self.X1,self.R1)
        Xu,Ru=plus[:2];Xw,Rw=minus[0][::-1],minus[1][::-1]
        V0,V1=Ru[:,:,:,1],Rw[:,:,:,1];N0,N1=Ru[:,:,:,2],Rw[:,:,:,2];ch,cp,cpp=self.ch,self.cp,self.cpp
        X=(1-ch)*Xu+ch*Xw;V=(1-ch)*V0+ch*V1+cp*(Xw-Xu)
        mix=(1-ch)*N0+ch*N1;acc=-om[:,:,1,None]*mix+2*cp*(V1-V0)+cpp*(Xw-Xu)
        f3=f[:,None,None];T=periodic(X)/f3;TT=periodic(X,2)/f3**2;TV=periodic(V)/f3
        cross=np.cross(T,V);rank=np.maximum(np.linalg.norm(cross,axis=2),1e-10);N=cross/rank[:,:,None]
        dot=lambda a,b:np.einsum('...i,...i->...',a,b)
        g=np.stack([dot(T,T),dot(T,V),dot(T,V),dot(V,V)],axis=-1).reshape(*rank.shape,2,2)
        st=np.stack([dot(N,TT),dot(N,TV),dot(N,TV),dot(N,acc)],axis=-1).reshape(g.shape)
        if world:return X,V,acc,f,g,st,om,N,plus,minus
        weight=np.ones((len(self.l),1))/(self.M*(len(self.l)-1));weight[[0,-1]]/=2
        wg=weight[:,:,None,None];delta=g-np.eye(2)
        value=float(np.sum(.5*wg*delta**2));G=wg*delta;S=np.zeros_like(G)
        for sign in (-1,1):
            h=g+sign*self.r*st;e,E=np.linalg.eigh(h);neg=np.minimum(e-.01,0.)
            value+=float(1.5*np.sum(weight[:,:,None]*neg**2))
            load=3*wg*((E*neg[...,None,:])@E.swapaxes(-2,-1));G+=load;S+=sign*self.r*load
        # Penalize intrinsic radial targets outside the exact reach-curvature range.
        maxneg=np.maximum(abs(Kzz)-f/self.r**2,0.);wv=weight[:,0]*self.M
        value+=.25*np.sum(wv*maxneg**2)
        gF=.5*(self.fdd.T@(wv*maxneg*np.sign(Kzz))-self.fd.T@(wv*maxneg)/self.r**2)
        scalar=lambda a:a[:,:,None]
        NT=scalar(S[:,:,0,0])*TT+2*scalar(S[:,:,0,1])*TV+scalar(S[:,:,1,1])*acc
        extra=np.zeros_like(X);AX=X*self.A
        support=dot(N,AX)-self.r*dot(N,N*self.A)
        sv=np.minimum(support-.015,0);value+=float(.25*np.sum(weight*sv**2))
        NT+=scalar(.5*weight*sv)*(AX-2*self.r*N*self.A);extra+=scalar(.5*weight*sv)*(N*self.A)
        norms=np.maximum(np.linalg.norm(X,axis=2),1e-12);over=np.maximum(2*norms-self.Dcap,0)
        value+=float(.5*np.sum(weight*over**2));extra+=scalar(2*weight*over/norms)*X
        FC=(NT-N*scalar(dot(N,NT)))/rank[:,:,None]
        GT=2*(scalar(G[:,:,0,0])*T+scalar(G[:,:,0,1])*V)+np.cross(V,FC)
        GV=2*(scalar(G[:,:,1,1])*V+scalar(G[:,:,0,1])*T)+np.cross(FC,T)
        GU=scalar(S[:,:,0,0])*N;GM=2*scalar(S[:,:,0,1])*N;ga=scalar(S[:,:,1,1])*N
        gf=-(dot(GT,T)+2*dot(GU,TT)+dot(GM,TV)).sum(axis=1)/f
        GX=extra-periodic(GT)/f3+periodic(GU,2)/f3**2
        GV-=periodic(GM)/f3
        gp=(1-ch)*GX-cp*GV-cpp*ga;gw=ch*GX+cp*GV+cpp*ga
        gRu=np.zeros_like(Ru);gRw=np.zeros_like(Rw)
        gRu[:,:,:,1]=(1-ch)*GV-2*cp*ga;gRw[:,:,:,1]=ch*GV+2*cp*ga
        gRu[:,:,:,2]=-(1-ch)*om[:,:,1,None]*ga;gRw[:,:,:,2]=-ch*om[:,:,1,None]*ga
        go,px,pr=adjtransfer(plus,self.l,gp,gRu)
        h,_,_=adjtransfer(minus,self.l[::-1],gw[::-1].copy(),gRw[::-1].copy())
        go+=h[::-1];go[:,:,1]-=dot(ga,mix)
        gctrl=np.einsum('ji,juc,uk->cik',self.P,go,self.U,optimize=True).ravel()
        gq=px.T@(self.X0-self.origin)+(pr@self.R0.swapaxes(-2,-1)).sum(axis=0)
        qload=.5*W.T@gq@(np.eye(3)+Q).T
        qgrad=np.array([qload[2,1]-qload[1,2],qload[0,2]-qload[2,0],qload[1,0]-qload[0,1]])
        return float(value),np.r_[gctrl,qgrad,px.sum(axis=0),gF+self.fd.T@gf]


def physical_report(model,z):
    X,V,acc,f,g,st,om,N,plus,minus=model.objective(z,world=True)
    rank=np.sqrt(np.maximum(np.linalg.det(g),0.));inv=np.linalg.inv(np.linalg.cholesky(g))
    Q,_=cayley(spin(z[model.mn:model.mn+3]));p=z[model.mn+3:model.mn+6]
    original=model.polar[0];polar=(original-model.origin)@Q.T+model.origin+p
    fdd=model.fddbase+model.fdd@z[model.mn+6:]
    Dshell=2*np.linalg.norm(X,axis=-1).max();Dpolar=2*np.linalg.norm(polar,axis=-1).max()
    Es=X*model.A-model.r*N*model.A
    whole=dict(angular=model.M,radial=len(model.l),peak_gram=float(abs(np.linalg.eigvalsh(g)-1).max()),
               rms_gram=float(np.sqrt(np.mean((g-np.eye(2))**2))),
               focal=float(model.r*abs(np.linalg.eigvalsh(inv@st@inv.swapaxes(-1,-2))).max()),
               min_metric_area=float(rank.min()),support=float((N*Es).sum(axis=-1).min()),
               radial_K_range=[float(np.min(-fdd/f)),float(np.max(-fdd/f))],
               two_centered_radius_shell=float(Dshell),two_centered_radius_polar=float(Dpolar),
               frames_at_polar=float(np.linalg.det(model.R0).mean()),frames_at_waist=float(np.linalg.det(model.R1).mean()),
               state_disagreement=float(np.linalg.norm(plus[0]-minus[0][::-1],axis=-1).max()),
               position_at_hard_waist=float(np.linalg.norm(X[-1]-model.X1,axis=1).max()),
               position_at_polar_rim=float(np.linalg.norm(X[0]-polar[-1],axis=1).max()))
    return whole,dict(real_position=X,real_velocity=V,real_acceleration=acc,arclength=model.l,
                      comparison_radius=f,bending_controls=om,polar_position=polar,polar_l=model.lpolar)


def main():
    ap=argparse.ArgumentParser();ap.add_argument('cfg');ap.add_argument('state');ap.add_argument('out',type=Path)
    args=ap.parse_args();cfg=json.loads(Path(args.cfg).read_text());case=cfg['cases'][0]
    data=np.load(cfg['shoulders'][-1]);mat=shoulder(data,cfg['depth']);out=args.out;out.mkdir(exist_ok=True,parents=True)
    zrow=np.asarray(data['z']);W=data['six_u_z'][:,0]
    hard=2*np.linalg.norm(W,axis=-1).max(axis=1)
    print('ORIGINAL_EXACT_NINETEENTH_WAIST_SAMPLED_WORLD_SAME_UNITS',json.dumps(dict(
        core_to_043=float(hard[zrow<=cfg['depth']+1e-12].max()),hard_at_zero=float(hard[0]),hard_at_043=float(hard[np.argmin(abs(zrow-cfg['depth']))]),
        core_to_045=float(hard.max()),gamma_horizontal_diameter_centered=float(2*np.linalg.norm(W[0,:,[0,2]],axis=0).max()),
        y_range_on_true_cylinder=W[0,:,1].min().item())),flush=True)
    name=Path(args.state)/'case-0'
    old=np.load(name/'two-boundary-Codazzi-state-1.npz');ph=np.load(name/'complete-two-boundary-physical-disk-1.npz')
    prm=cfg['direct_grid'];model=Disk(cfg,case,old,ph,mat,*prm)
    z=np.zeros(model.total);report,field=physical_report(model,z)
    value,grad=model.objective(z)
    rng=np.random.default_rng(4126);test=rng.normal(size=len(z));test/=max(1.,abs(test).max())
    fd=[]
    for ep in [2e-6,8e-7]:
        actual=(model.objective(z+ep*test)[0]-model.objective(z-ep*test)[0])/(2*ep)
        fd.append(float(abs(actual-grad@test)/max(1,abs(actual),abs(grad@test))))
    print('EXACT_REVERSE_TWO_WORLDS',json.dumps(dict(fd=fd,initial=report,energy=value)),flush=True)
    if min(fd)>5e-5:raise RuntimeError('whole actual world gradient audit failed')
    history=[];iteration=0
    def write(z,it):
        r,files=physical_report(model,z);v=model.objective(z)[0]
        row=dict(iteration=it,energy=v,**r);history.append(row)
        (out/'summary.json').write_text(json.dumps(history,indent=2))
        np.savez_compressed(out/'latest-physical-cap-and-two-developed-worlds.npz',variables=z,
            density_baseline=model.initial_density_coefficients,fd_check=fd,**files)
        print('REAL_COMPLETE_TWO_DEVELOPMENT_CAP',json.dumps(row),flush=True)
    write(z,0)
    def cb(zz):
        nonlocal iteration
        iteration+=1
        if iteration==1 or iteration%10==0:write(zz,iteration)
    bounds=[(-2.2,2.2)]*model.mn+[(-.95,.95)]*3+[(-1.4,1.4)]*3+[(-.35,.35)]*(model.total-model.mn-6)
    fit=minimize(model.objective,z,jac=True,method='L-BFGS-B',bounds=bounds,
                 options=dict(maxiter=cfg['iterations'],maxcor=12,gtol=3e-8,ftol=3e-13,maxls=24),callback=cb)
    z=fit.x;write(z,'final')
    for M,L in cfg['checks']:
        mm=Disk(cfg,case,old,ph,mat,M,L,*prm[2:])
        r,fl=physical_report(mm,z);row=dict(iteration='independent',energy=mm.objective(z)[0],**r);history.append(row)
        print('INDEPENDENT_FULL_ACTUAL_DISK',json.dumps(row),flush=True)
    (out/'summary.json').write_text(json.dumps(history,indent=2))


if __name__=='__main__':main()

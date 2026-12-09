"""A globally defined rotational target and two monotone material shears on the frozen nonconvex sphere."""
import sys,json
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog,lsq_linear,brentq
from scipy.special import comb,hyp2f1
from r940_continue_the_changed_elliptic_meridians_directly_from_the_true_shoulder_with_focal_support_and_full_angular_metric_cuts import Ellipse,Developed,ShoulderEnd,Bank

def open_knots(degree,spans):
    return np.r_[[0.]*(degree+1),np.arange(1,spans)/spans,[1.]*(degree+1)]

def bfun(n,p):
    return BSpline(n,np.eye(len(n)-p-1),p,extrapolate=False)

def material_basis(s,u,knots,p):
    b=bfun(knots,3)
    B=b(s)[:,3:-3];Bs=b(s,nu=1)[:,3:-3];n=len(p)//2;R,T=np.split(p,[n]);R=R.reshape(B.shape[1],-1);T=T.reshape(B.shape[1],-1)
    K=2*np.arange(1,T.shape[1]+1);a=u[:,None]*K;sn,cs=np.sin(a),np.cos(a)
    TB=B@T;SB=Bs@T
    th=u+np.sum(TB*sn,axis=1);ts=np.sum(SB*sn,axis=1);tu=1+np.sum(TB*cs*K,axis=1)
    K=2*np.arange(R.shape[1]);a=th[:,None]*K;cr,sr=np.cos(a),np.sin(a);rb=B@R
    rv=np.sum(rb*cr,axis=1);rs=np.sum((Bs@R)*cr,axis=1);rt=-np.sum(rb*sr*K,axis=1)
    return th,ts,tu,rv,rs,rt

def monotone(knots,p,vs):
    n=(len(knots)-4)-6;R,T=[c.reshape(n,-1) for c in np.split(p,2)]
    K=2*np.arange(1,T.shape[1]+1);dt=1-np.max(abs(T)@K)
    nc=len(knots)-4;full=np.pad(R,((3,3),(0,0)))
    der=3*np.diff(full,axis=0)/(knots[4:-1]-knots[1:-4])[:,None]
    dr=min(vs)-np.max(np.sum(abs(der),axis=1))
    return float(dt),float(dr)

def physical(E,S,P,x,cc,mm,s,u):
    b=Bank(E,S,P,s,u,cc,mm);w=b.eval(x);del b
    W=w[:,:,1:3];g=W@W.swapaxes(-1,-2)
    r,v=np.meshgrid(s,u,indexing='ij')
    return r.ravel(),v.ravel(),g.reshape(-1,2,2)

class RadialTarget:
    def __init__(self,E,P,ds,v,ns=21):
        self.k0=open_knots(3,19);b=bfun(self.k0,3);X=b(ds);n=X.shape[1]
        self.vs=np.zeros(n);self.vs[:2]=10*P[21];self.vs[-2:]=10*P[22]
        fit=lsq_linear(X[:,2:-2],v-X@self.vs,bounds=(.5,12.),tol=1e-12)
        self.vs[2:-2]=fit.x
        self.vel=BSpline(self.k0,self.vs,3);self.ell=self.vel.antiderivative()
        self.L=float(self.ell(1.)-self.ell(0.));self.kt=open_knots(5,ns);self.b=bfun(self.kt,5)
        z=brentq(lambda w:w*hyp2f1(.25,.5,1.25,-.12**2*w**4/6)-.08,.08,.081)
        J=(1+.12**2*z**4/6)**.5
        self.eq=np.array([self.b(0),self.b(0,nu=1)/self.L,self.b(0,nu=2)/self.L**2,
                          self.b(1),self.b(1,nu=1)/self.L,self.b(1,nu=2)/self.L**2])
        self.eqv=np.array([E.R*J,E.R*.12**2*z**3/3,E.R*.12**2*z**2*J,.30,-1.,0.])
        # Both signs on full quintic Bernstein pieces independently of sampling.
        t=np.arange(6)/5
        BB=np.array([[comb(5,j)*s**j*(1-s)**(5-j) for j in range(6)] for s in t])
        cb=[];cbb=[];k=.985/.95**2;z0=np.unique(self.kt)
        for a,e in zip(z0[:-1],z0[1:]):
            z=a+(e-a)*t
            cb.extend(np.linalg.solve(BB,self.b(z)));cbb.extend(np.linalg.solve(BB,self.b(z,nu=2))/self.L**2)
        self.cb=np.array(cb);self.cbb=np.array(cbb)
        self.ineq=np.vstack([self.cbb-k*self.cb,-self.cbb-k*self.cb,-self.cb])
        self.cap=np.r_[np.full(2*len(cb),-2e-7),np.full(len(cb),-.285)]
    def base(self,s):
        return self.ell(s)-self.ell(0.),self.vel(s)

def intrinsic(t,s,u,k,p):
    th,ts,tu,rv,rs,rt=material_basis(s,u,k,p)
    ell,vel=t.base(s);xs=vel+rs+rt*ts;xu=rt*tu
    return (ell+rv)/t.L,xs,xu,ts,tu

def orthmetric(g,xs,xu,ts,tu):
    ds=xs*tu-xu*ts
    g0,g1,g2=g[:,0,0],g[:,0,1],g[:,1,1]
    a=(g0*tu**2-2*g1*tu*ts+g2*ts**2)/ds**2
    b=(-g0*tu*xu+g1*(tu*xs+ts*xu)-g2*ts*xs)/ds**2
    c=(g0*xu**2-2*g1*xu*xs+g2*xs**2)/ds**2
    return a,b,c

def evaluate(t,si,ui,g,k,p,cp):
    rr,xs,xu,ts,tu=intrinsic(t,si,ui,k,p)
    if np.min(rr)<-1e-11 or np.max(rr)>1.+1e-11:return None
    rr=np.clip(rr,0,1)
    j=BSpline(t.kt,cp,5)(rr)
    a,b,c=orthmetric(g,xs,xu,ts,tu);b/=j;c/=j**2
    z=.5*(a+c);d=np.hypot(.5*(a-c),b)
    return z+d-1,1-z+d

def fit_initial(t,ss,uu,g,k,p):
    rs,xs,xu,ts,tu=intrinsic(t,ss,uu,k,p)
    a,b,c=orthmetric(g,xs,xu,ts,tu);r,inds=np.unique(np.clip(rs,0,1),return_inverse=True)
    Br=t.b(r)
    def solve(e):
        d=a-1+e;h=1+e-a
        if min(d.min(),h.min())<=0:return None
        low=(c+b*b/h)/(1+e);high=(c-b*b/d)/(1-e)
        if high.min()<=0:return None
        lo=np.full(len(r),0.);hi=np.full(len(r),1e100)
        np.maximum.at(lo,inds,low);np.minimum.at(hi,inds,high)
        if np.any(lo>hi):return None
        ans=linprog(np.zeros(Br.shape[1]),A_ub=np.vstack([Br,-Br,t.ineq]),
              b_ub=np.r_[np.sqrt(hi),-np.sqrt(lo),t.cap],A_eq=t.eq,b_eq=t.eqv,
              bounds=(.275,7.),method='highs')
        return ans.x if ans.success else None
    lo=0.;hi=.995;cp=solve(hi)
    if cp is None:raise ValueError('initial curvature-compatible reach screen found no target below .995')
    for _ in range(27):
        mid=(lo+hi)*.5;ans=solve(mid)
        if ans is None:lo=mid
        else:hi=mid;cp=ans
    return cp,hi

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());d=np.load(sys.argv[2]);src=np.load(sys.argv[3]);out=Path(sys.argv[4]);out.mkdir(exist_ok=True,parents=True)
    E=Ellipse(d['shape']);S=ShoulderEnd(E,Developed(d['meridian_arclength'],d['angle'],d['position_radial_jet']))
    P=src['base_coefficients'];x=src['physical_coefficients'];cc=int(src['radial_count']);mm=int(src['modes'])
    s=np.unique(np.r_[np.linspace(0,1,89),np.arange(1,cc+4)/(cc+4)]);u=np.linspace(0,np.pi/2,55)
    sf=np.unique(np.r_[s,(.381+np.arange(143))/143]);uf=np.unique(np.r_[u,(.553+np.arange(87))*np.pi/174])
    train=physical(E,S,P,x,cc,mm,s,u);fine=physical(E,S,P,x,cc,mm,sf,uf)
    av=np.sqrt(np.trapezoid(train[2][:,0,0].reshape(len(s),len(u)),u,axis=1)/(np.pi/2))
    t=RadialTarget(E,P,s,av,cfg['curvature_spans'])
    km=open_knots(3,cfg['material_spans']);n=(len(km)-4)-6;nm=cfg['angular_modes']
    p=np.zeros(2*n*nm);cp,ep=fit_initial(t,*train,km,p)
    nctl=len(cp);records=[];history=[set(),set()];last=0
    def record(i,f):
        pm=monotone(km,p,t.vs)
        errs=[];sigs=[]
        for ss,uu,gg in [train,fine]:
            z=evaluate(t,ss,uu,gg,km,p,cp);errs.append([float(np.max(y)) for y in z])
            vx=t.cb@cp;acc=t.cbb@cp;sigs=[float(vx.min()),float(np.max(abs(acc)/vx))]
        rr=dict(step=i,alpha=f,three_gram_extrema=errs,whole_triangular_lower=pm,
                positive_radius_min=sigs[0],bernstein_max_absK=sigs[1],total_intrinsic_length=t.L)
        print('GLOBAL_CURVATURE_COMPATIBLE_ELLIPTIC_TARGET',json.dumps(rr),flush=True);records.append(rr)
        np.savez_compressed(out/'actual-reach-compatible-elliptic-cap-target-and-two-material-shears.npz',
          base_coefficients=P,world_coefficients=x,velocity_knots=t.k0,velocity_coefficients=t.vs,
          curvature_knots=t.kt,radius_controls=cp,material_knots=km,shear_controls=p,nm=nm,physical_D=src['D'],
          physical_A=src['A'],meridian_L=t.L,angular_R=E.R)
        (out/'summary.json').write_text(json.dumps(records,indent=2))
    record(0,0.)
    for it in range(cfg['iterations']):
        z=evaluate(t,*train,km,p,cp);err=max(map(np.max,z));i0=[np.union1d(np.argpartition(v,-120)[-120:],np.array(list(history[k]),int)) for k,v in enumerate(z)]
        ix=np.union1d(*i0);ix0=[np.searchsorted(ix,v) for v in i0];sub=tuple(v[ix] for v in train)
        def cut(pp,cc):
            v=evaluate(t,*sub,km,pp,cc)
            return np.r_[v[0][ix0[0]],v[1][ix0[1]]]
        vv=cut(p,cp);jac=np.empty((len(vv),len(p)+nctl))
        for i in range(len(p)):
            pp=p.copy();pp[i]+=1e-6;jac[:,i]=(cut(pp,cp)-vv)/1e-6
        for j in range(nctl):
            cc0=cp.copy();cc0[j]+=1e-6
            jac[:,len(p)+j]=(cut(p,cc0)-vv)/1e-6
        nn=len(p);nb=nctl+nn
        M=np.c_[jac,-np.ones(len(vv))];cur=np.c_[np.zeros((len(t.ineq),nn)),t.ineq,np.zeros(len(t.ineq))]
        eq=np.c_[np.zeros((6,nn)),t.eq,np.zeros(6)]
        ans=linprog(np.r_[np.zeros(nb),1.],A_ub=np.vstack([M,cur]),
               b_ub=np.r_[-vv,t.cap-t.ineq@cp],A_eq=eq,b_eq=t.eqv-t.eq@cp,
               bounds=[(-.035,.035)]*(nn//2)+[(-.010,.010)]*(nn//2)+[(-.045,.045)]*nctl+[(0,None)],method='highs')
        if not ans.success:print('MATERIAL_SOLVE_STOP',ans.message,flush=True);break
        accepted=False;oldsum=sum(map(len,history))
        for f in (1.,.65,.4,.25,.125,.0625,.03125,.015625,.0078125,.00390625):
            pp=p+f*ans.x[:nn];cc0=cp+f*ans.x[nn:nb]
            if min(monotone(km,pp,t.vs))<.05:continue
            actual=evaluate(t,*train,km,pp,cc0)
            if actual is None:continue
            if max(map(np.max,actual))<err-1.e-7:
                p=pp;cp=cc0;last+=1;record(last,f);accepted=True;break
            for j,v in enumerate(actual):history[j].update(map(int,np.argpartition(v,-6)[-6:]))
        if not accepted and sum(map(len,history))==oldsum:
            print('MATERIAL_NO_NEW_DIRECTION',it,flush=True);break
if __name__=='__main__':main()

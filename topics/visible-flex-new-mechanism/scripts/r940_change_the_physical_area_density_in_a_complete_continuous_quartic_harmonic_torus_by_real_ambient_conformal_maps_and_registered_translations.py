"""Alter the area of each marked harmonic region by an actual ambient conformal map with a free continuous translation."""
from pathlib import Path
import itertools,json,subprocess
import numpy as np
from scipy.optimize import minimize
import geometry as E
import spline
from harmonic_world import grid,normalize_density,covlower
from mobius import image,coordinates,extrema
from sections import signed_witness
def norm(v):return np.linalg.norm(v,axis=-1)
def tr(v):return v.swapaxes(-1,-2)
def data(W):
    T=W[:,1:3];A=np.cross(T[:,0],T[:,1]);J=norm(A);N=A/J[:,None];G=T@tr(T)
    S=W[:,[3,4,4,5]].reshape(-1,2,2,3);B=np.einsum('pi,pabi->pab',N,S)
    Q=np.linalg.inv(np.linalg.cholesky(G));K=np.linalg.eigvalsh(Q@B@tr(Q));I=np.linalg.inv(G)
    grad=np.einsum('pab,pbi,paji->pj',I,T,S)
    return J,N,G,K,grad
def translation_jets(X,T,b,scale,db):
    d,dbD=coordinates(b,X);g=2*((b@b)*X-b);x2=(X*X).sum(axis=1)
    Y=image(X,b);I=np.eye(3)[None]
    Jx=(I-2*b[None,:,None]*X[:,None,:]-Y[:,:,None]*g[:,None,:])/d[:,None,None]
    Jb=(-x2[:,None,None]*I-Y[:,:,None]*dbD[:,None,:])/d[:,None,None]
    return scale*Y,np.concatenate([scale*(Jb+Y[:,:,None]*db[None,None,:]),scale*(Jx@tr(T))],axis=2)
class Family:
    def __init__(self,p):
        self.W=np.fromfile(p/'canonical-period-world-knots.bin','<f8').reshape(-1,81,89,3)
        tab=np.load(p/'physical-quartic-predictor-and-intrinsic-period-data.npz')
        self.times=tab['times'];self.A=tab['predictors'][:,6:].reshape(-1,5,3,3)
    def at(self,t):
        i=np.clip(np.searchsorted(self.times,t,side='right')-1,0,len(self.times)-2)
        s=(t-self.times[i])/(self.times[i+1]-self.times[i]);w=np.arange(5)/4
        ell=np.array([np.prod((s-w[np.arange(5)!=k])/(w[k]-w[np.arange(5)!=k])) for k in range(5)])
        return self.W[i]@np.einsum('i,ijk->jk',ell*(1-w),self.A[i]).T+self.W[i+1]@np.einsum('i,ijk->jk',ell*w,self.A[i]).T
def diameter_program():
    src=spline.CPP.replace('constexpr int n=81,m=73','constexpr int n=81,m=89').replace('world/world-time-spline-sites.bin','previous/canonical-period-world-knots.bin')
    # Run the original full Bernstein-pair diameter argument only at the new initial shape.
    Path('canonical_diameter.cpp').write_text(src)
    subprocess.run(['g++','-O3','-std=c++17','-fno-fast-math','-ffp-contract=off','canonical_diameter.cpp','-o','canonical_diameter'],check=True)
    subprocess.run(['./canonical_diameter','0','0','0','spatial'],check=True)
    cap=float(Path('world/certified-spline-radius.txt').read_text().split()[1]);return np.ceil((cap+1e-10)*1e5)/1e5
class Station:
    def __init__(self,C,sample,z,rad,A0=None):
        self.C=C;self.z=z;W=sample.jets(C);self.X=W[:,0];J,self.N,G,cur,_=data(W)
        self.J=J;self.A0=J.mean() if A0 is None else A0;self.rad=rad;self.ext=extrema(self.X,self.N,cur);self.cur=cur
    def state(self,q,z=None):
        if z is None:z=self.z
        b=q[:3];xs=self.X;ds,da=coordinates(b,xs);mass=self.J/ds**2
        s=np.sqrt(self.A0/mass.mean());dl=np.average(da/ds[:,None],weights=mass,axis=0)
        W=E.Basis(z+q[3:],81,89,2).jets(self.C);j,n,g,k,ga=data(W);x=W[:,0]
        dm,ad=coordinates(b,x);mu=np.log(s*s*j/dm**2);wd=2*((b@b)*x-b)
        grad=np.c_[2*(dl-ad/dm[:,None]),ga-2*np.einsum('pi,pji->pj',wd,W[:,1:3])/dm[:,None]]
        y,JY=translation_jets(x,W[:,1:3],b,s,dl)
        shift=2*np.einsum('pi,pi->p',(b@b)*xs-b,self.N);sg=np.array([1.,-1.])
        ball=self.rad*(ds[:,None]*self.ext+shift[:,None]*sg)/s
        dn=2*(2*(xs*self.N).sum(1)[:,None]*b-self.N)
        gb=self.rad*(self.ext[:,:,None]*da[:,None,:]+sg[None,:,None]*dn[:,None,:])/s-ball[:,:,None]*dl
        f=self.rad*abs(ds[:,None]*self.cur+shift[:,None])/s
        G=(s/dm)[:,None,None]**2*g
        return mu,grad,y,JY,ball,gb,G,float(f.max()),float(s)
def rigid(X,Y,w,sign):
    a=w@X;b=w@Y;u,s,v=np.linalg.svd((X-a).T@(w[:,None]*(Y-b)));T=(u*np.array([1.,1.,sign*np.sign(np.linalg.det(u@v))]))@v
    residual=Y-(X-a)@T-b;v=np.sqrt(w@(residual*residual).sum(1))
    return v,(w[:,None]*residual)/max(v,1e-15)
def improve(st,initial,mu0,X0,cap,mac=False,maxit=65):
    saved=[None,None]
    active=[]
    if mac:
       y=st.state(initial)[2]
       for sg in (1,-1):
           wt=signed_witness(X0,y,sg);ids=wt['labels'];w=np.array(wt['weights']);w/=sum(w);active.append((sg,ids,w))
    def values(p):
        if saved[0] is not None and np.array_equal(p,saved[0]):return saved[1]
        mu,G,Y,J,bo,gb,_,_,_=st.state(p);e=mu-mu0
        # A smooth spatial term and the largest actual density errors retain global and worst-point loads.
        m=np.abs(e).max();t=np.exp(10*(np.abs(e)-m));t/=t.sum()
        cost=.5*np.mean(e**2)+.18*(m+np.log(np.mean(np.exp(10*(abs(e)-m))))/10)
        jac=np.mean(e[:,None]*G,axis=0)+.18*(t*np.sign(e))@G
        i,j=np.unravel_index(bo.argmax(),bo.shape)
        g=[.9994-bo[i,j]];dg=[np.r_[-gb[i,j],0.,0.]]
        for sign,ids,w in active:
            v,adj=rigid(X0[ids],Y[ids],w,sign);g.append(v/cap-.303);dg.append(np.einsum('pi,pik->k',adj,J[ids])/cap)
        saved[:]=[p.copy(),(float(cost),jac,np.array(g),np.array(dg))];return saved[1]
    r=minimize(lambda p:values(p)[:2],initial,jac=True,method='SLSQP',bounds=[(-.08,.08)]*3+[(-.5,.5)]*2,
               constraints=[dict(type='ineq',fun=lambda p:values(p)[2],jac=lambda p:values(p)[3])],
               options=dict(ftol=3e-9,maxiter=maxit))
    cand=[initial,r.x]
    return min(cand,key=lambda p:(max(0.,-min(values(p)[2]))>1e-5,
                    values(p)[0] if min(values(p)[2])>-1e-5 else -min(values(p)[2]))).copy(),[bool(r.success),int(r.nit),str(r.message)]
def matrixerr(G):
    target=G[0];Q=np.linalg.inv(np.linalg.cholesky(target));vl=np.linalg.eigvalsh(Q@G@tr(Q));return max(float(1/vl.min()),float(vl.max()))
def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);cap=diameter_program();fam=Family(p);rad=cap/10
    z=grid(25,29,.252).reshape(-1,2);g0=E.Basis(grid(71,77,.192).reshape(-1,2),81,89,2)
    first=Station(fam.at(0.),g0,z,rad);mu0,_,x0,*_=first.state(np.zeros(5));end=Station(fam.at(1.),g0,z,rad,first.A0)
    # The full macros are measured after signed rigid fitting. Use both low-density proposals and the previous moving gauge.
    trials=[]
    for u in np.arange(-6,7)/13:
        for v in np.arange(-6,7)/13:
            b=np.r_[0.,0.,0.,u,v];mu,_,y,*_=end.state(b)
            trials.append((float(np.mean((mu-mu0)**2)),min(covlower(x0,y))/cap,u,v))
    candidates=sorted(trials)[:9]+sorted(trials,key=lambda r:-r[1])[:4]+sorted([r for r in trials if r[1]>.28])[:8]
    proposals=[np.r_[0.,0.,0.,v[2:]] for v in candidates]+[np.r_[0.,0.,0.,5/17,6/17]]
    solutions=[]
    for q in proposals:
        if any(np.all(q==old) for old,_,_,_,_ in solutions):continue
        qq,meta=improve(end,q,mu0,x0,cap,True,50);mu,_,y,_,ball,*_=end.state(qq)
        macro=[signed_witness(x0,y,i)['lower']/cap for i in (1,-1)]
        loss=float(np.mean((mu-mu0)**2))
        solutions.append([q,qq,macro,[float(ball.max()),loss],meta])
    best=min(solutions,key=lambda t:(max(.302-min(t[2]),t[3][0]-.9997,0.)>2e-4,
              t[3][1]+200*max(.302-min(t[2]),t[3][0]-.9997,0.)))
    final=best[1];knots=np.unique(np.r_[np.arange(33)/32,fam.times]);qq=[];history=[]
    for i,t in enumerate(knots):
        st=first if t==0 else end if t==1 else Station(fam.at(t),g0,z,rad,first.A0)
        if t==0:q=np.zeros(5);stats=[]
        elif t==1:q=final;stats=[]
        else:
            init=final*t if i==1 else qq[-1]+(final-qq[-1])*(t-knots[i-1])/(1-knots[i-1])
            q,stats=improve(st,init,mu0,x0,cap,False,36)
        qq.append(q);history.append(stats)
        if i%12==0:print('new actual physical density and translation control',i,t,q,stats,flush=True)
    qq=np.array(qq);np.savez_compressed(o/'physical-conformal-and-harmonic-translation-every-control.npz',times=knots,coeff=qq,diameter_cap=cap)
    # Independent chart grid, curvature grid and midpoint clock yield new physical measurements.
    z=grid(43,51,.37).reshape(-1,2);fine=E.Basis(grid(109,119,.32).reshape(-1,2),81,89,2)
    ts=np.unique(np.r_[knots,(knots[1:]+knots[:-1])/2]);rows=[];R=[];G=[];a0=None
    for t in ts:
        c=np.array([np.interp(t,knots,a) for a in qq.T]);st=Station(fam.at(t),fine,z,rad,a0)
        if a0 is None:a0=st.A0
        mu,_,y,_,bo,_,g,fc,ss=st.state(c)
        if t==0:xx=y.copy()
        if t==1:macro=[signed_witness(xx,y,i)['lower']/cap for i in (1,-1)]
        R.append(mu);G.append(g);rows.append([t,float(bo.max()),fc,ss])
    span=np.ptp(np.array(R),axis=0);g=np.array(G);v=matrixerr(g);a=np.array(rows)
    summary=dict(diameter_cap=cap,radius=rad,control_times=len(knots),independent_times=len(ts),
           maximum_ball_focal=float(a[:,1].max()),maximum_focal=float(a[:,2].max()),ball_worst_time=float(ts[np.argmax(a[:,1])]),
           signed=macro,largest_log_density_range=float(span.max()),rms_log_density_span=float(np.mean(span**2)**.5),
           density_only_common_relative=float(np.tanh(.5*span.max())),largest_eigen_ratio_to_initial=v,
           physical_controls_maxnorm=float(max(norm(qq[:,:3]))),endpoint=final.tolist(),optimizers=history)
    print('actual canonical whole torus conformal density and tube', {k:v for k,v in summary.items() if k!='optimizers'},flush=True)
    (o/'actual-physical-conformal-regional-area-controls-and-tube.json').write_text(json.dumps([summary,rows,solutions],default=lambda x:x.tolist() if isinstance(x,np.ndarray) else x.item()))
if __name__=='__main__':main()

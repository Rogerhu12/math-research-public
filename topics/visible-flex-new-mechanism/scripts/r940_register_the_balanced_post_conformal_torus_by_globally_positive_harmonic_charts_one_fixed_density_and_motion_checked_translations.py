"""Register the saved post-conformal signed parallel using whole material charts.

The world controls are unchanged. A chart is a periodic dyadic quintic
displacement of the identity. An exact derivative hull certifies every
space and time before the metric is evaluated at the inverse material point.
"""
from pathlib import Path
import json
import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import spline_filter, minimum_filter, maximum_filter
from scipy.spatial import cKDTree
from geometry import Basis
from exact_periods import Periods
from shoot_actual_periods_and_project_contact import Base,Station,sync,material
from gauss_support_on_two_period_return import Section,physical
from constant_area_parallel_repair import report

Q=2**36
HULL=2**18
WORK=(25,29)
HARM=(41,49)
REF=(47,57)

def points(shape,off=0.):
    return np.stack(np.meshgrid(*[(np.arange(n)+off)/n for n in shape],indexing='ij'),axis=-1).reshape(-1,2)

def gram(T):
    return T@T.swapaxes(-1,-2)

def coeff(x):
    return np.stack([spline_filter(x[:,:,j],order=5,mode='grid-wrap') for j in range(x.shape[2])],axis=-1)

def mix(ts,t,C):
    i=np.clip(np.searchsorted(ts,t,side='right')-1,0,len(ts)-2)
    u=(t-ts[i])/(ts[i+1]-ts[i]);u=u*u*(3-2*u)
    return (1-u)*C[i]+u*C[i+1]

class PhysicalWorld:
    def __init__(self,p):
        self.base=Base(p)
        sh=np.load(p/'period_shooting_and_geometry_on_the_released_torus.npz')
        su=np.load(p/'exactly_area_neutral_gauss_supports_after_the_two_period_return.npz')
        mo=np.load(p/'complete_special_conformal_torus_with_fixed_area_and_both_marked_periods.npz')
        pp=np.load(p/'balanced_signed_parallel_after_the_conformal_marked_period_return.npz')
        self.times=pp['times']
        self.yf=PchipInterpolator(sh['times'],sh['controls'],axis=0)
        self.sf=PchipInterpolator(su['time'],su['control'],axis=0)
        self.cf=PchipInterpolator(self.times,pp['beta_and_d'],axis=0)
        self.axis=su['axes'];self.span=float(mo['global_control_span'])
        meta=json.loads((p/'globally-bounded-initial-and-terminal-areas-of-the-direct-cartesian-torus.json').read_text())
        self.marks=np.array(meta['exact_material_labels'])
        self.quad=material(REF,.447)
        self.area=np.sqrt(np.linalg.det(gram(self.base.fields(0.,self.quad)))).mean()
    def at(self,t):
        self.t=t;self.y=self.yf(t)
        points=np.vstack((self.quad,self.marks[:1]))
        st=Station(self.base,t,REF,points,self.area,None)
        s=Section(st,self.y,self.axis);self.scale=s.s;self.c=s.proj@self.sf(t)
        X=s.x+np.einsum('nkd,k->nd',s.Z,self.c)
        T=s.T+np.einsum('nksd,k->nsd',s.B,self.c)
        self.origin=X[-1].copy();X-=self.origin
        u,_=sync(t)
        bound=2*s.s*np.exp(np.linalg.norm(self.y[:5]))*(self.base.f.scales[u]*self.span+abs(self.y[5]))+.26
        c=self.cf(t);self.b=c[:3]/bound;self.d=c[3]
        w,gn,_=self.mobius(X,s.N);n=len(self.quad)
        G=gram(T[:n]);area=np.sqrt(np.linalg.det(G))/n
        H=np.trace(np.linalg.solve(G,T[:n]@s.D[:n].swapaxes(1,2)),axis1=1,axis2=2)/2
        self.gamma=np.sqrt(area.sum()/(area/w[:n]**2).sum())
        M=self.gamma*(area@(H/w[:n]-gn[:n]/w[:n]**2))
        self.sigma=np.sqrt(area.sum()/(area.sum()+2*self.d*M))
    def mobius(self,X,N):
        b=self.b;q=b@b;d2=(X*X).sum(axis=1)
        w=1-2*X@b+q*d2
        gn=-2*N@b+2*q*(X*N).sum(axis=1)
        return w,gn,(X-d2[:,None]*b)/w[:,None]
    def world(self,q):
        st=Station(self.base,self.t,(len(q),1),q,self.area,None)
        X,T,N,D,s=physical(st,self.y)
        X*=self.scale/s;T*=self.scale/s
        axis=self.axis[:,:3];cut=self.axis[:,3];k=N@axis.T
        z=np.maximum(0.,(k-cut)/(1-cut))
        f=(1-cut)*z**4/8;df=z**3/2;dd=1.5*z*z/(1-cut)
        # h n+grad_S h=(h-kh')n+h'axis.
        common=(f-k*df)@self.c
        X+=common[:,None]*N+(df*self.c)@axis
        T+=common[:,None,None]*D
        outer=np.einsum('nk,nsk,nkj->nsj',dd*self.c,D@axis.T,axis[None,:,:]-k[:,:,None]*N[:,None,:],optimize=True)
        T+=outer
        X-=self.origin;w,gn,Y=self.mobius(X,N)
        N1=N-2*(X*N).sum(axis=1)[:,None]*self.b-Y*gn[:,None]
        # T0 is in the preconformal orthogonal frame, with the metric exact.
        T0=self.sigma*((self.gamma-self.d*gn)[:,None,None]*T/w[:,None,None]+self.d*D)
        return self.sigma*(self.gamma*Y+self.d*N1),T0

def lower_jacobian(P):
    # For the centered quintic spline the x derivative is a convex sum of
    # grid-scaled neighboring control differences. Nine wrapped indices in
    # each direction include every contributing endpoint in the knot cell.
    lower=[];upper=[]
    for ax,n in enumerate(HARM):
        diff=n*(np.roll(P,-1,axis=ax+1)-P)
        lo=minimum_filter(diff,size=(1,9,9,1),mode='wrap')
        hi=maximum_filter(diff,size=(1,9,9,1),mode='wrap')
        lo=np.minimum(lo[:-1],lo[1:])//(Q//HULL)
        hi=-((-np.maximum(hi[:-1],hi[1:]))//(Q//HULL))
        lo[...,ax]+=HULL;hi[...,ax]+=HULL
        lower.append(lo);upper.append(hi)
    if max(np.max(abs(x)) for x in lower+upper)>2**28:raise ArithmeticError('integer multiplication range')
    def product(i,k,j,l):
        z=[a[...,k]*b[...,l] for a in (lower[i],upper[i]) for b in (lower[j],upper[j])]
        return np.minimum.reduce(z),np.maximum.reduce(z)
    return int((product(0,0,1,1)[0]-product(0,1,1,0)[1]).min())

def jets(C,q):
    a=Basis(q,*HARM,1).jets(C)
    return q+a[:,0],np.eye(2)+a[:,1:3].swapaxes(1,2)

def inverse(C,z):
    q=points(HARM);F,_=jets(C,q)
    _,k=cKDTree(np.mod(F,1.),boxsize=1.).query(np.mod(z,1.))
    q=q[k].copy()
    for _ in range(18):
        F,J=jets(C,q)
        d=(F-z+.5)%1.-.5
        err=abs(d).max(axis=1)
        if err.max()<2e-12:return q%1.,J,float(err.max())
        step=np.linalg.solve(J,d[...,None])[...,0]
        left=err>1.99e-12
        for a in (1.,.5,.25,.125,.0625):
            idx=np.flatnonzero(left)
            if not len(idx):break
            trial=(q[idx]-a*step[idx])%1.
            val=trial+Basis(trial,*HARM,0).jets(C)[:,0]
            ok=np.max(abs((val-z[idx]+.5)%1.-.5),axis=1)<err[idx]
            q[idx[ok]]=trial[ok];left[idx[ok]]=False
        if np.any(left):raise ArithmeticError('registered inverse did not decrease')
    raise ArithmeticError('registered inverse not resolved')

def pull(w,C,z,Q0):
    q,J,err=inverse(C,z)
    X,T=w.world(q);T=np.linalg.solve(J.swapaxes(1,2),T)
    return X,np.linalg.eigvalsh(gram(Q0@T)),err,np.min(np.linalg.det(J))

def motion(X,Y,sign,steps=13):
    w=np.full(len(X),1./len(X));record=(0.,w.copy())
    for j in range(steps+1):
        x=X-w@X;y=Y-w@Y
        U,sv,Vt=np.linalg.svd((x*w[:,None]).T@y)
        U[:,-1]*=sign*np.linalg.slogdet(U@Vt)[0]
        err=((x@(U@Vt)-y)**2).sum(axis=1);v=np.sqrt(w@err)/2.65521983
        if v>record[0]:record=(v,w.copy())
        a=1./(j+5);w*=1-a;w[np.argmax(err)]+=a
    return record

def shift(a,s):
    return np.roll(a,(-int(s[0]),-int(s[1])),axis=(0,1))

def bestpath(cost,allowed):
    nt,n,m=cost.shape
    prev=np.full((n,m),np.inf);prev[0,0]=cost[0,0,0]
    steps=np.array([(x,y) for x in (-1,0,1) for y in (-1,0,1)])
    pred=[]
    for i in range(1,nt):
        planes=np.stack([np.roll(prev,tuple(v),axis=(0,1)) for v in steps])
        k=planes.argmin(0);pred.append(k)
        prev=cost[i]+np.take_along_axis(planes,k[None],axis=0)[0]
    prev[~allowed]=np.inf
    if not np.isfinite(prev).any():raise ArithmeticError('no phase path to an allowable end')
    s=np.array(np.unravel_index(prev.argmin(),(n,m)));seq=[s.copy()]
    for k in pred[::-1]:
        s=s-steps[k[tuple(s%[n,m])]];seq.append(s.copy())
    seq=np.array(seq[::-1]);return seq-seq[0]

def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    w=PhysicalWorld(p);ts=w.times
    zz=points(HARM);raw=[];matrix=[]
    for t in ts:
        w.at(t);_,T=w.world(zz)
        h=Periods(T.reshape(*HARM,2,3))
        pot=h.U-zz.reshape(*HARM,2)-np.array([.125,0.])
        raw.append(coeff(pot));matrix.append(h.H)
    raw=np.array(raw);matrix=np.array(matrix)
    for num in range(64,0,-1):
        P=np.rint(raw*(num/64)*Q).astype(np.int64);lb=lower_jacobian(P)
        if lb>HULL**2//100:break
    if lb<=0:raise ArithmeticError('material chart missing exact positive bound')
    Cs=P/Q
    H0=matrix[0]/np.sqrt(np.linalg.det(matrix[0]))
    W0=np.linalg.inv(np.linalg.cholesky(np.linalg.inv(H0)))
    n,m=WORK;z=points(WORK)
    values=[];ends=[];residual=0.
    for j,t in enumerate(ts):
        w.at(t);X,e,r,_=pull(w,Cs[j],z,W0)
        residual=max(residual,r);values.append(e.reshape(n,m,2))
        if j in (0,len(ts)-1):ends.append(X.reshape(n,m,3))
    values=np.array(values);ss=np.stack(np.unravel_index(np.arange(n*m),WORK),axis=1)
    X0=ends[0].reshape(-1,3);signed=[]
    for s in ss:
        Y=shift(ends[1],s).reshape(-1,3)
        signed.append([motion(X0,Y,j)[0] for j in (1.,-1.)])
    signed=np.array(signed).reshape(n,m,2);allowed=signed.min(axis=2)>.302
    met=bool(allowed.any())
    if not met:allowed=signed.min(axis=2)>=signed.min(axis=2).max()-1e-10
    density=(values[:,:,:,0].min(0)+values[:,:,:,1].max(0))/2
    archive=[]
    for it in range(4):
        penalty=np.empty((len(ts),n,m))
        for s in ss:
            e=shift(values.transpose(1,2,0,3),s).transpose(2,0,1,3)
            err=np.maximum(1-e[...,0]/density,e[...,1]/density-1)
            # The exponential price approximates the temporal supremum and
            # a second term also charges the finite spatial tail.
            emax=err.max(axis=(1,2))
            penalty[:,s[0],s[1]]=np.exp(np.minimum(50.,14*emax))+0.02*np.mean(np.exp(np.minimum(50.,14*err)),axis=(1,2))
        path=bestpath(penalty,allowed)
        arr=np.stack([shift(e,s) for e,s in zip(values,path)])
        lo=arr[...,0].min(axis=0);hi=arr[...,1].max(axis=0)
        density=(lo+hi)/2
        archive.append([float(np.max((hi-lo)/(hi+lo))),path.copy(),density.copy()])
    peak,path,density=min(archive,key=lambda v:v[0])
    dctrl=coeff(np.log(density)[...,None]);trans=path/np.array(WORK)
    held=points((39,47),.574);phi=Basis(held,n,m,0).jets(dctrl)[:,0,0]
    ht=np.unique(np.r_[ts,(ts[:-1]+ts[1:])/2,(np.arange(83)+.427)/83]);rows=[]
    for t in ht:
        w.at(t);C=mix(ts,t,Cs);b=mix(ts,t,trans)
        _,e,r,jac=pull(w,C,held+b,W0)
        vals=e/np.exp(phi[:,None])
        rows.append([vals[:,0].min(),vals[:,1].max(),jac,r])
        residual=max(residual,r)
    rows=np.array(rows);s=path[-1];Y=shift(ends[1],s).reshape(-1,3)
    proofs=[motion(X0,Y,k) for k in (1.,-1.)]
    # Reevaluate all endpoint points at the selected translated coordinates.
    w.at(1.);Y1,e,rr,dd=pull(w,Cs[-1],z+trans[-1],W0)
    mg=np.max(abs(Y-Y1));limit=np.array([motion(X0,Y1,k)[0] for k in (1.,-1.)])
    result=dict(chart_nodes=len(ts),chart_grid=HARM,work=WORK,independent_times=len(ht),independent_sites=len(held),
        chart_multiplier=num/64,exact_det_numerator=lb,exact_det_denominator=HULL**2,
        held_eigenvalue_interval=[rows[:,0].min(),rows[:,1].max()],peak_at_nodes=peak,
        held_det=rows[:,2].min(),inverse_residual=residual,terminal_motion_signed=limit.tolist(),
        terminal_matching_error=mg,qualifying_shift_count=int(np.sum(signed.min(axis=2)>.302)),
        endpoint_feasible=met,translation=trans[-1].tolist())
    print('positive harmonic material atlas on the post-parallel return',result,flush=True)
    np.savez_compressed(o/'whole_harmonic_material_atlas_and_positive_common_density_on_the_balanced_parallel.npz',
        time=ts,control=P,denominator=Q,shift=trans,target_log=dctrl,H0=H0,held=ht,prices=rows,
        motion_weights=np.array([a[1] for a in proofs]),signed_by_shift=signed,periods=matrix)
    report(o,'physical_spectra_and_both_registered_motions_in_the_positive_harmonic_atlas.json',result)
if __name__=='__main__':main()

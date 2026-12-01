"""Height-dependent ambient rotations of the actual B11 shell and its two entire cap packets."""
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from r940c_exact_spherical_latitude_twists_and_principal_curvature_rate_intervals import (
    raw, rotate, evaluate)
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def smooth(x):
    u=np.clip(x,0.,1.)
    return u**3*(10.+u*(-15.+6.*u))


class Profile:
    """The first coefficient is the total turn. The remaining control functions have zero end two-jets."""
    def __init__(self,lo,hi):
        self.lo=float(lo);self.width=float(hi-lo)
        if not np.isfinite(self.width) or self.width<=0.:
            raise ValueError('cap heights overlap on this axis')
        knots=np.r_[np.zeros(3),np.linspace(0.,1.,9),np.ones(3)]
        self.spline=BSpline(knots,np.eye(len(knots)-4)[:,3:-3],3,extrapolate=False)
        self.count=1+self.spline.c.shape[1]
    def matrix(self,z):
        u=np.clip((np.asarray(z)-self.lo)/self.width,0.,1.)
        inside=(u>0.)&(u<1.)
        fixed=(smooth(u),30.*u*u*(1.-u)**2,60.*u*(1.-u)*(1.-2.*u))
        return tuple(np.column_stack((a,self.spline(u,nu=j)*inside[:,None]))/self.width**j for j,a in enumerate(fixed))


def physical_rows(Y,origin,axis):
    Z=Y.copy();Z[:,0]-=origin
    z=Z@axis;K=np.cross(axis,Z)
    v=K[:,0];T=Z[:,1:3];ds=z[:,1:3];H=Z[:,3:6]
    du=ds[:,:,None]*v[:,None];left=(0,0,1);right=(0,1,1)
    l=ds[:,left];r=ds[:,right];h=(l*r)[:,:,None]
    H1=l[:,:,None]*K[:,(1,2,2)]+r[:,:,None]*K[:,(1,1,2)]+z[:,3:6,None]*v[:,None]
    return dict(Z=Z,s=z[:,0],axis=axis,ds=ds,T=T,Dt=du,H=H,H1=H1,Ha=h*v[:,None],
                H2=h*np.cross(axis,v)[:,None],W=np.cross(T[:,0],T[:,1]),
                DW=np.cross(du[:,0],T[:,1])+np.cross(T[:,0],du[:,1]))


def transformed(Y,origin,axis,profile,coeff):
    d=physical_rows(Y,origin,axis);F,S,J=profile.matrix(d['s'])
    T,H=raw(d,S@coeff,J@coeff)
    z=d['Z'];z[:,1:3]=T;z[:,3:]=H
    result=rotate(z,axis,F@coeff);result[:,0]+=origin
    return result


def cap_blocks(n=30):
    # Both outer shoulders extend well beyond their small stationary end disks.
    annuli=[]
    for name in ('upper','lower'):
        annuli.append([(name,t,float(2*np.pi*j/n)) for t in (.045,.26,.48) for j in range(n)])
    return annuli


def packet_certificate(X,Y,groups):
    weights=np.repeat(1./len(groups),len(groups));A=0.;H=np.zeros((3,3))
    for ix,w in zip(groups,weights,strict=True):
        x=X[ix]-X[ix].mean(axis=0);y=Y[ix]-Y[ix].mean(axis=0)
        A+=w*np.mean(np.sum(x*x+y*y,axis=1));H+=w*(y.T@x)/len(ix)
    u,s,v=np.linalg.svd(H);sg=1 if np.linalg.det(u@v)>=0 else -1
    bound=[]
    for det in (1,-1):
        support=s[0]+s[1]+det*sg*s[2]
        bound.append(float(np.sqrt(max(0.,A-2.*support))))
    return dict(absolute_lower=min(bound),per_handedness_plus_minus=bound,
                group_sizes=list(map(len,groups)),singular_values=s,centered_square_sum=A)


def axis_parameters(Y,groups,tilt,shift):
    x=Y[:,0];a,b=(x[ix].mean(axis=0) for ix in groups)
    axis=a-b;axis/=np.linalg.norm(axis)
    z=np.eye(3)[np.argmin(abs(axis))];z-=axis*(z@axis);z/=np.linalg.norm(z)
    axis=np.cos(tilt)*axis+np.sin(tilt)*z
    v=np.cross(axis,z);v/=np.linalg.norm(v)
    origin=(a+b)/2.+shift*np.linalg.norm(a-b)*z
    loc=(x-origin)@axis
    lo=np.max(loc[groups[1]]);hi=np.min(loc[groups[0]])
    # Padding keeps both entire finite packets strictly inside their constant-profile regions.
    span=hi-lo;profile=Profile(lo+.015*span,hi-.015*span)
    return origin,axis,v,profile


def phase(t,hold=.8):
    if t<=hold:return float(smooth(t/hold)),0.
    if t<.9:return 1.,float(smooth((t-hold)/(.9-hold)))
    return 1.,float(1.-2.*smooth((t-.9)/.1))


class MovingAxis:
    def __init__(self,origin,axis,v,profile,co,sweep):
        self.origin=origin;self.axis=axis;self.v=v;self.profile=profile;self.co=co;self.sweep=float(sweep)
    def apply(self,Y,t):
        s,l=phase(t)
        if s==0.:return Y
        o=self.origin+self.sweep*l*self.v
        return transformed(Y,o,self.axis,self.profile,s*self.co)


def scalar_component(polys):
    # Each polynomial is nonnegative at step zero. Split at all real roots and retain the
    # connected feasible interval through zero, including cases with both unbounded tails.
    roots=[]
    for p0,p1,p2 in polys:
        if not np.isfinite([p0,p1,p2]).all() or p0 < -1.e-9:return None
        if abs(p2)<1.e-14*max(1.,abs(p0),abs(p1)):
            if p1:roots.append(-p0/p1)
            continue
        disc=p1*p1-4.*p2*p0
        if disc<0.:continue
        q=-.5*(p1+np.copysign(np.sqrt(disc),p1))
        roots.extend((q/p2,p0/q) if q else (0.,))
    rr=np.unique(np.r_[roots,0.]);iz=int(np.searchsorted(rr,0.))
    def feasible(x):return all(c+b*x+a*x*x>=-2.e-10 for c,b,a in polys)
    low=high=iz
    while low>0 and feasible(.5*(rr[low]+rr[low-1])):low-=1
    while high<len(rr)-1 and feasible(.5*(rr[high]+rr[high+1])):high+=1
    l=rr[low] if low or not feasible(rr[0]-abs(rr[0])-1.) else -np.inf
    h=rr[high] if high<len(rr)-1 or not feasible(rr[-1]+abs(rr[-1])+1.) else np.inf
    return l,h


def exact_scalar_cuts(d,g,profile,q,s,tau,eta_cap,curv_cap,ids):
    # The rate interval controls the finite Gram directly. The acceleration interval is exact
    # at the present rate and is used as a local model when both controls subsequently move.
    _,speed,acc=profile.matrix(d['s']);w=s*speed@q;v=s*acc@q
    T,H=raw(d,w,v);W=d['W']+w[:,None]*d['DW'];n=W/np.linalg.norm(W,axis=1)[:,None]
    II=np.einsum('nkd,nd->nk',H,n)[:,[0,1,1,2]].reshape(-1,2,2)
    cuts=[];rhs=[];counts=[0,0]
    def append(row,lo,up):
        if np.isfinite(up):cuts.append(np.r_[row,0.]);rhs.append(up)
        if np.isfinite(lo):cuts.append(np.r_[-row,0.]);rhs.append(-lo)
    for i in ids:
        L=np.linalg.inv(np.linalg.cholesky(g[i]))
        b=L@d['ds'][i];bn=np.linalg.norm(b)
        if bn<1.e-14:continue
        direction=b/bn
        Q=np.stack((np.array((-direction[1],direction[0])),direction))@L
        t=Q@T[i];dt=Q@d['Dt'][i]
        G=t@t.T;E=G[1,1];F=G[0,1];C=G[0,0]
        lp=1.-eta_cap;hp=1.+eta_cap;c=C-lp;h=hp-C
        if min(c,h)>1.e-10:
            df=t[0]@dt[1];ed=2.*(t[1]@dt[1]);e2=dt[1]@dt[1]
            interval=scalar_component(((E-lp-F*F/c,ed-2*F*df/c,e2-df*df/c),
                (hp-E-F*F/h,-ed-2*F*df/h,-e2-df*df/h)))
            if interval is not None:append(s*speed[i,1:],*interval);counts[0]+=1
        second=Q@II[i]@Q.T
        alpha=bn*bn*(n[i]@np.cross(d['axis'],d['Z'][i,0]))
        plus=curv_cap*G/tau+second;minus=curv_cap*G/tau-second
        if min(plus[0,0],minus[0,0])>1.e-12 and abs(alpha)>1.e-12:
            k0=(plus[0,1]**2/plus[0,0]-plus[1,1])/alpha
            k1=(minus[1,1]-minus[0,1]**2/minus[0,0])/alpha
            if alpha<0.:k0,k1=k1,k0
            if k0<=1.e-9 and k1>=-1.e-9:append(s*acc[i,1:],k0,k1);counts[1]+=1
    return cuts,rhs,counts


@measured('B11_complete_physical_height_rate_and_curvature_optimization_with_the_old_two_cap_packets')
def fit_rate(records,axis,origin,sweep_vector,profile,start,tau,rounds=5):
    data=[];co=np.array(start,float);penalty=np.array([2.5,2.5,1.,1.]);target=np.array([1.,1.,0.,0.])
    for Y,g,t in records:
        s,l=phase(t);d=physical_rows(Y,origin+l*sweep_vector,axis);data.append((s,d,g))
    def assess(q,gradient=False):
        vv=[];jj=[[] for j in range(4)]
        for s,d,g in data:
            v,J=evaluate(d,g,profile,s*q,tau,gradient);vv.append(v)
            if gradient:
                for i,k in enumerate(J):jj[i].append(s*k)
        return np.vstack(vv),[np.vstack(u) for u in jj] if gradient else None
    def score(val):return float(np.max((val-target)*penalty))
    trace=[]
    for turn in range(rounds):
        value,jac=assess(co,True);old=score(value);cuts=[];rhs=[]
        for i in range(4):
            inds=np.argsort(value[:,i])[-90:]
            cuts.append(np.column_stack((penalty[i]*jac[i][inds,1:],-np.ones(len(inds)))))
            rhs.extend(penalty[i]*(target[i]-value[inds,i]))
        eta_cap=max(.0002,float(np.max(value[:,2:]))+.003)
        curv_cap=max(1.0002,float(np.max(value[:,:2]))+.002)
        offset=0;exact_counts=np.zeros(2,int)
        for s,d,g in data:
            local=value[offset:offset+len(g)];offset+=len(g)
            ids=np.unique(np.r_[np.argsort(np.max(local[:,:2],axis=1))[-32:],np.argsort(np.max(local[:,2:],axis=1))[-32:]])
            extra,ub,ncuts=exact_scalar_cuts(d,g,profile,co,s,tau,eta_cap,curv_cap,ids)
            if extra:cuts.append(np.vstack(extra));rhs.extend(ub)
            exact_counts+=ncuts
        sol=linprog(np.r_[np.zeros(len(co)-1),1.],A_ub=np.vstack(cuts),b_ub=np.asarray(rhs),
                    bounds=[(-.22,.22)]*(len(co)-1)+[(0.,None)],method='highs')
        if not sol.success:
            trace.append(dict(model_status=sol.message));break
        best=None
        for gain in (1.,.5,.2,.08,.025):
            nextq=co+gain*np.r_[0.,sol.x[:-1]]
            vv,_=assess(nextq);cost=score(vv)
            if best is None or cost<best[0]:best=cost,nextq,float(gain)
        trace.append(dict(previous=old,trial=best[0],gain=best[2],scalar_interval_counts=exact_counts.tolist()))
        if best[0]>=old-2.e-9:break
        co=best[1]
    return co,trace


def volume_inertia(Y,weights,orientation,basis=None):
    """A signed quadrature of the same material chart, including its measure in both variations."""
    pos=Y[:,0];area=np.cross(Y[:,1],Y[:,2])*(weights*orientation)[:,None]
    origin=pos.mean(axis=0);rel=pos-origin;prod=np.einsum('ni,ni->n',rel,area)
    vol=prod.sum()/3.
    if vol<=0.:raise ArithmeticError('outward closed volume quadrature lost orientation')
    m=origin+(prod@rel)/(4.*vol)
    rel=pos-m;rr=np.einsum('ni,ni->n',rel,rel);p=np.einsum('ni,ni->n',rel,area)
    I=float(np.dot(rr,p)/(5.*vol))
    result=dict(volume=float(vol),centroid=m,centered_second_moment=I)
    if basis is not None:
        # The same scalar modes carry three independently variable Cartesian coefficients.
        result['cartesian_derivative']=basis.T@(((rr-I)/vol)[:,None]*area)
    return result

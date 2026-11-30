"""Positive three-moment angular registration for unit tangent fields with no fourfold covariance."""
from functools import lru_cache
from math import factorial
import numpy as np
from r859_material_two_jets_with_variations import Jet
from r938_registered_positive_axis_and_both_directed_hard_collar_frames import base,columns,PHI,EPS,L
from r938_registered_darboux_shooting_and_true_enneper_frames import gram_radius
from r938_periodic_darboux_whole_first_bridge_and_physical_six import hard_derivatives

LABELS=[('balanced_registered_angle',name,j) for name in ('six_turn','two_turn','one_turn','latitude') for j in range(9)]
VERSION='R938-positive-three-angular-moment-clock-and-original-R924-whole-shell-v1'
N=128
ZERO=(0,0,0)
YGRID=np.arange(N)*(2*np.pi/N)


def avg(a,count):
    return Jet(coefficients={k:np.broadcast_to(v,(count,N)).mean(axis=1,keepdims=True) for k,v in a.c.items()})


def dot(a,b):
    return sum((u*v for u,v in zip(a,b,strict=True)),Jet(0.))


def cross(a,b):
    return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]


def spin(u,n,a):
    si,co=a.sincos();w=cross(n,u);proj=dot(u,n)
    return [co*v+si*z+(1-co)*proj*k for v,z,k in zip(u,w,n,strict=True)]


def adj(C):
    a,b,c=C[0];_,d,e=C[1];_,_,f=C[2]
    A=d*f-e*e;B=c*e-b*f;C0=b*e-c*d
    return [[A,B,C0],[B,a*f-c*c,b*c-a*e],[C0,b*c-a*e,a*d-b*b]],a*A+b*B+c*C0


def series(a,count,degree,constant=None):
    out={}
    for key,v in a.c.items():
        raw=np.fft.rfft(np.broadcast_to(v,(count,N)),axis=1)[:,:degree+1]/N
        raw=raw.copy()
        if constant is not None:raw[:,0]=constant if key==ZERO else 0.
        out[key]=raw
    return out


@lru_cache(maxsize=48)
def bank(sb,qb,db):
    s=np.frombuffer(sb,'<f8');q=np.frombuffer(qb,'<f8')
    d=np.zeros(36) if db is None else np.frombuffer(db,'<f8')
    gamma,D,G,r,weights,bump=base(sb);xs=[]
    for row,dd in zip(q.reshape(4,9),d.reshape(4,9),strict=True):
        f=Jet(0.)
        for a,b,w in zip(row,dd,weights,strict=True):
            if a!=0. or b!=0.:f+=Jet(coefficients={ZERO:a,(0,0,1):b})*w
        xs.append(f)
    r=r*(.18*xs[3]).exp();z=YGRID[None,:];p=PHI+z;den=1+r*r
    t=[(-np.sin(p)+r*r*np.sin(3*p))/den,(np.cos(p)+r*r*np.cos(3*p))/den,-2*r*np.sin(2*p)/den]
    a=.20*bump+xs[0];a=.68*a/(1+a*a).sqrt()
    t=spin(t,[np.cos(6*z),np.sin(6*z),0.],a)
    ct=[[avg(i*j,len(s)) for j in t] for i in t]
    _,det=adj(ct);l=4*det
    if np.any(l.value<=0.):raise ValueError('rank deficient base tangent distribution')
    delta=.8*l/(1+2*l.sqrt())
    den=(2*(1+xs[1]*xs[1]+xs[2]*xs[2])).sqrt()
    t=spin(t,[np.cos(2*z),np.sin(2*z),0.],delta*xs[1]/den)
    t=spin(t,[0.,np.cos(z),np.sin(z)],delta*xs[2]/den)
    m=[avg(i,len(s)) for i in t];v=[u-k for u,k in zip(t,m,strict=True)]
    cv=[[avg(i*j,len(s)) for j in v] for i in v];cof,covdet=adj(cv)
    if np.any(covdet.value<=0.):raise ValueError('indefinite full three-moment covariance')
    mul=[dot(row,m)/covdet for row in cof]
    rho=1-dot(mul,v);rw=[rho*x for x in t]
    bound=1-(1+delta.value)*delta.value/(np.sqrt(l.value)-delta.value)**2
    clock_mean=avg(rho,len(s)).value
    moments=[avg(x,len(s)).value for x in rw]
    defect=max(float(np.max(abs(a))) for a in [clock_mean-1,*moments])
    units=np.sqrt(sum(np.broadcast_to(x.value,(len(s),N))**2 for x in t))
    diagnostics=dict(lower_density=float(np.min(bound)),sampled_density=float(np.min(rho.value)),
       raw_covariance_determinant=float(np.min(covdet.value)),max_raw_unit_error=float(np.max(abs(units-1))),
       max_constant_mode_debt=defect,max_unbalanced_mean=float(np.max(np.linalg.norm(np.concatenate([x.value for x in m],axis=1),axis=1))))
    if (not np.isfinite(list(diagnostics.values())).all() or diagnostics['lower_density']<=0 or
        diagnostics['sampled_density']+1.e-11<diagnostics['lower_density'] or defect>2.e-12 or diagnostics['max_raw_unit_error']>2.e-12):
        raise ArithmeticError('actual angular moment, positivity or finite rotation accuracy failed')
    return series(rho,len(s),21,1.),[series(x,len(s),42,0.) for x in rw],diagnostics


def basis(y,degree):
    return np.exp(1j*y[:,:,None]*np.arange(1,degree+1))


def eval_coeff(c,y,e,j):
    d=c.shape[1]-1;k=1j*np.arange(1,d+1)
    if j==-1:
        part=2*(c[:,1:]/k)
        return c[:,:1].real*y+np.einsum('ipk,ik->ip',e[:,:,:d]-1,part,optimize=False).real
    z=np.einsum('ipk,ik->ip',e[:,:,:d],2*c[:,1:]*k**j,optimize=False).real
    return z+c[:,:1].real if j==0 else z


@lru_cache(maxsize=64)
def inverse(sb,qb,pk):
    rho,_,_=bank(sb,qb,None);c=rho[ZERO];target=np.mod(np.frombuffer(pk,'<f8')-PHI,2*np.pi)[None,:]
    y=np.broadcast_to(target,(len(c),target.shape[1])).copy()
    lo=np.zeros_like(y);hi=np.full_like(y,2*np.pi)
    for _ in range(60):
        e=basis(y,21);defect=eval_coeff(c,y,e,-1)-target
        if np.max(abs(defect))<6.e-15:break
        v=eval_coeff(c,y,e,0)
        if np.any(v<=0.):raise ArithmeticError('nonpositive finite clock during inversion')
        lo=np.where(defect<0,y,lo);hi=np.where(defect>0,y,hi)
        step=y-defect/v;good=(step>=lo)&(step<=hi)
        y=np.where(abs(defect)<4.e-15,y,np.where(good,step,(lo+hi)/2))
    final=float(np.max(abs(eval_coeff(c,y,basis(y,21),-1)-target)))
    if not np.isfinite(final) or final>4.e-13:raise ArithmeticError('unresolved positive material-angle root')
    return y,final


def compose(coeff,y,e,argument,derivative,order):
    # Taylor composition in s and the selected shape direction, at the actual material inverse.
    inc=Jet(coefficients={k:v for k,v in argument.c.items() if k!=ZERO})
    terms=[Jet(coefficients={key:eval_coeff(v,y,e,derivative+j)/factorial(j) for key,v in coeff.items()}) for j in range(order+1)]
    out=terms[-1]
    for v in reversed(terms[:-1]):out=v+inc*out
    return out


def evaluate(s,p,q,d):
    sb,qb,pk=columns(s),columns(q),columns(p)
    db=None if d is None else columns(d);variation=d is not None
    rho,rw,report=bank(sb,qb,db);y,error=inverse(sb,qb,pk);e=basis(y,42)
    theta=Jet(y);order=3 if variation else 2
    for _ in range(2):
        a=compose(rho,y,e,theta,-1,order)
        rem=Jet(coefficients={k:z for k,z in a.c.items() if k!=ZERO})
        theta-=rem/compose(rho,y,e,theta,0,order)
    gamma,D,G,_,_,_=base(sb)
    f=compose(rho,y,e,theta,0,order);fp=compose(rho,y,e,theta,1,order)
    I=[compose(c,y,e,theta,-1,order) for c in rw]
    v=[compose(c,y,e,theta,0,order)/f for c in rw]
    a=[(compose(c,y,e,theta,1,order)-u*fp)/(f*f) for c,u in zip(rw,v,strict=True)]
    def transform(z):
        return [D*dot(row,z) for row in G]
    X=transform(I);X=[u+v for u,v in zip(X,gamma,strict=True)];v=transform(v);a=transform(a)
    out=np.array([np.stack([np.broadcast_to(z.at(k,0,int(variation)),y.shape) for z in vec],axis=-1)
                  for vec,k in ((X,0),(X,1),(v,0),(X,2),(v,1),(a,0))])
    for i in np.flatnonzero((s<=EPS)|(s>=L-EPS)):
        if variation:out[:,i]=0.;continue
        h=[hard_derivatives(s[i],p,s[i]>=L-EPS,n) for n in range(3)]
        out[:,i]=[h[0][0],h[0][1],h[1][0],h[0][2],h[1][1],h[2][0]]
    if not np.isfinite(out).all():raise ArithmeticError('nonfinite material derivatives of the three-moment primitive')
    return out


@lru_cache(maxsize=48)
def cached(sb,pk,qb,db):
    return evaluate(np.frombuffer(sb,'<f8'),np.frombuffer(pk,'<f8'),np.frombuffer(qb,'<f8'),
                    None if db is None else np.frombuffer(db,'<f8'))


def field(s,p,q,d=None):
    s=np.asarray(s,float);p=np.asarray(p,float);q=np.asarray(q,float)
    if not np.isfinite(np.r_[s,p,q]).all() or np.any((s<-1.e-13)|(s>L+1.e-13)):raise ValueError('invalid three-moment label')
    s=np.clip(s,0.,L);p=np.mod(p,2*np.pi)
    if len(s)*len(p)<=1800:return cached(columns(s),columns(p),columns(q),None if d is None else columns(d))
    return evaluate(s,p,q,d)


def diagnostics(s,p,q):
    sb=columns(s);qb=columns(q);rho,rw,stats=bank(sb,qb,None)
    y,end=inverse(sb,qb,columns(p))
    ends=np.broadcast_to(np.array([0.,2*np.pi]),(len(s),2));e=basis(ends,42)
    clocks=eval_coeff(rho[ZERO],ends,e,-1)
    return dict(**stats,inverse_residual=end,period_error=float(np.max(abs(clocks[:,1]-clocks[:,0]-2*np.pi))),
         physical_primitive_closure=[float(np.max(abs(eval_coeff(a[ZERO],ends,e,-1)))) for a in rw],
         fixed_angular_metric=True,three_means_adjusted=True,continuous_full_shell_qualification=False)

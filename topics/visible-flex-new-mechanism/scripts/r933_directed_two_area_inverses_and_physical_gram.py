"""Directed both-marginal registration and each physical relative Gram at its actual fixed material label."""
from fractions import Fraction as Q
from r894_certified_mass_energy_on_registered_tangent_boxes import I,interval,PI
from r930_directed_full_orbit_gram_and_corrected_curvatures import Map as Cartesian,gram,pull,union,ZERO,ONE
from r933_directed_shared_hermite_and_fourier_density import (
    Piecewise,exact_density,scalar,coefficient_row,composition,pscale,product,total,real,scale,CZ,fourier)


def mean(f):return Piecewise(f.cuts,[coefficient_row(v) for v in f.fields])


def selector(m,e):
    shape={(3,0):real(10),(4,0):real(-15),(5,0):real(6)}
    parts=[]
    for a,b,f in zip(m.cuts[:-1],m.cuts[1:],m.fields,strict=True):
        if b<=e:g=composition(shape,a/e,(b-a)/e)
        elif a>=1-e:g=composition(shape,(1-a)/e,-(b-a)/e)
        else:g=scalar(1)
        parts.append(product(f,g))
    w=Piecewise(m.cuts,parts);M=w.column[0][0]
    if M.lo<=0:raise ArithmeticError('directed integral of the normalized redistribution is unresolved')
    return Piecewise(m.cuts,[pscale(f,ONE/M) for f in parts]),m.column[0][0]-M


def chebyshev(j,x):
    a=scalar(1);b=x
    if not j:return a
    for _ in range(1,j):a,b=b,total(pscale(product(x,b),2),pscale(a,-1))
    return b


def anchored(x,order):
    a=total(x,pscale(product(x,x),-1));v=scalar(1)
    for _ in range(order):v=product(v,a)
    return v


def free(labs,v,a,b):
    x=total(scalar(a),{(1,0):real(b-a)})
    shell=anchored(x,4);z=total(pscale(x,2),scalar(-1))
    result={}
    for (k,j),d in zip(labs,v,strict=True):
        if not d:continue
        f=product(shell,chebyshev(j,z))
        coeff={(i-1,0):scale(c,d*i/(b-a)) for (i,_),c in f.items() if i}
        ang={(0,abs(k)):(real(Q(1,2)) if k>0 else (ZERO,-ONE/2)),
             (0,-abs(k)):(real(Q(1,2)) if k>0 else (ZERO,ONE/2))}
        result=total(result,product(coeff,ang))
    return result


def global_column_floor(U,delta):
    k=max(map(abs,U.column));n=max(64,12*k)
    slopes=sum((abs(j)*(max(abs(a.lo),abs(a.hi))+max(abs(b.lo),abs(b.hi)))
                for j,(a,b) in U.column.items()),Q(0))
    minimum=min(fourier(U.column,interval(Q(i,n)),'value').lo for i in range(n))
    return max(delta,minimum-PI.hi*slopes/n)


def field_state(W,frozen=None):
    cfg=W.rule;e=Q(float(cfg['edge_window']));delta=Q(float(cfg['delta']))
    U=exact_density(W.density_data(),delta)
    cuts=sorted(set(U.cuts)|{e,1-e}|(set(frozen.m.cuts) if frozen is not None else set()))
    U=U.refined(cuts);m=mean(U) if frozen is None else frozen.m.refined(cuts)
    A=U.column[0][0];old=m.column[0][0];w,lost=selector(m,e);lo=delta
    if frozen is not None:
        if A.lo<=lost.hi:raise ArithmeticError('changed global area fails the endpoint mass bound')
        du=A-old
        m=Piecewise(cuts,[total(f,pscale(v,du)) for f,v in zip(m.fields,w.fields,strict=True)])
        lo*=min(1,(A.lo-lost.hi)/(old.hi-lost.lo))
        w,lost=selector(m,e)
    labels=[(k,j) for kind,j,k in W.control if kind=='redistribution']
    d=list(map(lambda v:Q(float(v)),W.area[:len(labels)]))
    col={ (0,j):v for j,v in U.column.items() if j }
    actual=global_column_floor(U,delta)
    if actual<=lost.hi:raise ArithmeticError('entire directed column lower bound below redistribution loss')
    positive=lo*min(1,(actual-lost.hi)/(A.hi-lost.lo))-sum(
        abs(v)*(Q(1,16)+Q(j*j,128)) for (_,j),v in zip(labels,d,strict=True))
    if positive<=0:raise ArithmeticError('strict global material density unresolved for these free coefficients')
    n=Piecewise(cuts,[total(f,product(v,col),free(labels,d,a,b))
          for f,v,a,b in zip(m.fields,w.fields,cuts[:-1],cuts[1:],strict=True)])
    x={(1,0):real(1)};s5={(3,0):real(10),(4,0):real(-15),(5,0):real(6)}
    twist=pscale(s5,2*PI*cfg['winding']);shell=anchored(x,3);t=total(pscale(x,2),scalar(-1))
    for j,val in enumerate(W.area[len(labels):]):
        twist=total(twist,pscale(product(shell,chebyshev(j,t)),64*Q(float(val))))
    return U,n,m,Piecewise((Q(0),Q(1)),[twist]),positive


def bracket(fun,target,a,b):
    l=a;r=b
    for _ in range(28):
        v=(l+r)/2
        if fun(v).hi<target.lo:l=v
        else:r=v
    low=l;l=a;r=b
    for _ in range(28):
        v=(l+r)/2
        if fun(v).lo>target.hi:r=v
        else:l=v
    return I(low,r)


class ExactChart:
    def __init__(self,W,frozen=None):
        self.U,self.N,self.m,self.twist,self.positive=field_state(W,frozen)
        self.params=[Q(float(v)) for v in W.q];self.modes=W.desc['labels']
    def six(self,x,p):return Cartesian.six(self,x,p)
    def area_map(self,t,turn):
        return (turn+self.twist.at(t,ZERO)/(2*PI)+
                self.N.at(t,turn,angular='angle_primitive')/(2*PI*self.m.at(t,ZERO)))
    def inverse(self,t,turn):
        shift=self.twist.at(t,ZERO)/(2*PI)
        label=interval(turn);w=label-shift
        # alpha(theta+1)=alpha(theta)+1, with anchor determined by the full real twist.
        floor=lambda a:a.numerator//a.denominator
        a=Q(floor(w.lo));b=Q(floor(w.hi)+1)
        p=bracket(lambda v:self.area_map(t,interval(v)),label,a,b)
        N=self.N.at(t,p,'integral')
        if t.lo==t.hi and t.lo in (0,1):x=t
        else:x=bracket(lambda v:self.U.at(interval(v),p,'integral'),N,Q(0),Q(1))
        return x,p
    def basis(self,t,x,p):
        U,N=self.U,self.N
        m=self.m.at(t,ZERO);mt=self.m.at(t,ZERO,'derivative')
        n=N.at(t,p);nu=U.at(x,p)
        nu=I(max(nu.lo,Q(0)),nu.hi);n=I(max(n.lo,self.positive),n.hi)
        if min(nu.lo,m.lo)<=0:raise ArithmeticError('directed positive denominators need subdivision')
        b=N.at(t,p,angular='angle_primitive')
        bt=N.at(t,p,'derivative','angle_primitive')
        At=self.twist.at(t,ZERO,'derivative')+bt/m-b*mt/m.sq()
        Ap=n/m;pt=-At/Ap;pa=ONE/Ap
        delta=N.at(t,p,'integral','angle_derivative')-U.at(x,p,'integral','angle_derivative')
        return ((n/nu+delta*pt/nu,delta*pa/nu),(pt,pa))
    def orbit_gram(self,t,turn):
        x,p=self.inverse(t,turn)
        return pull(gram(self.six(x,p)),self.basis(t,x,p))
    def forward(self,x,p):
        target=self.U.at(x,p,'integral')
        t=bracket(lambda v:self.N.at(interval(v),p,'integral'),target,Q(0),Q(1))
        ((a,b),(c,d))=self.basis(t,x,p)
        # The two determinants have a known positive product n*(n/m)/nu.
        det=self.m.at(t,ZERO)/self.U.at(x,p)
        return t,((d/det,-b/det),(-c/det,a/det)),ONE/det

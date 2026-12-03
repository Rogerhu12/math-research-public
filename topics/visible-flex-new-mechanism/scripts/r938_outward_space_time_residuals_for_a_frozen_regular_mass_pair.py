"""Outward spatial and temporal residuals of a saved C,Y mass comparator.

Use a specified binary64 radix-two FFT, Arb-certified twiddles, exact time
Hermite weights, polynomial products before taking ranges, and a periodic
Bernstein interpolation bound. This module contains no evolution or fitting.
"""
import math
from fractions import Fraction as Q

import numpy as np
from flint import arb

import r938_directed_time_and_angular_models_for_the_combined_physical_Gauss_residual as dom


# All explicit complex butterflies below use binary64 real scalar operations.
# Guard the rounding *of the error estimate itself* by more than the number
# of elementary positive scalar operations in each displayed bound.
GUARD=1.+2.**-43
U=2.**-49
SMALL=1e-275
def up(x):return np.nextafter(x,np.inf)
def down(x):return np.nextafter(x,-np.inf)
def major(x):return float(up((float(x)+SMALL)*GUARD))
def mag(x):return float(np.max(abs(x),initial=0))
def amount(x):
    arr=np.asarray(x);n=arr.size
    if n>2**22:raise ValueError('Array sum exceeds proved length')
    return major(float(np.sum(np.abs(arr),dtype=np.float64))*(1+4*(n+2)*np.finfo(float).eps))
def scalar_up(x):return float(up(float(x.upper())))
def scalar_low(x):return float(down(float(x.lower())))


class B:
    """Midpoint array with one uniform Euclidean/absolute radius."""
    def __init__(self,v,e=0.):
        self.v=v;self.e=float(e);self.m=mag(v)
    def __add__(self,y):
        y=bb(y)
        return B(self.v+y.v,major(self.e+y.e+U*(self.m+y.m)))
    __radd__=__add__
    def __neg__(self):return B(-self.v,self.e)
    def __sub__(self,y):return self+-bb(y)
    def __mul__(self,y):
        y=bb(y)
        return B(self.v*y.v,major(self.m*y.e+y.m*self.e+self.e*y.e+U*self.m*y.m))
    __rmul__=__mul__
def bb(x):return x if isinstance(x,B) else B(x)
def aball(a):
    if not a.is_finite():raise ArithmeticError('Nonfinite exact scalar')
    m=float(a.mid());return B(m,scalar_up(abs(a-arb(m))))
def add_at(out,j,x):out[j]=out[j]+x
def add(a,b,sign=1):
    return [(a[k] if k<len(a) else B(0.))+(sign*b[k] if k<len(b) else B(0.)) for k in range(max(len(a),len(b)))]
def product(a,b):
    out=[B(0.) for _ in range(len(a)+len(b)-1)]
    for i,x in enumerate(a):
        for j,y in enumerate(b):add_at(out,i+j,x*y)
    return out
def envelope(poly):
    m=poly[0].v
    rad=np.zeros_like(m,dtype=float)+poly[0].e
    for v in poly[1:]:
        rad=up(rad+up(abs(v.v)+v.e))
    return down(m-rad),up(m+rad)
def absenvelope(poly):
    lo,hi=envelope(poly);return np.maximum(abs(lo),abs(hi))
def absbound(poly):return float(np.max(absenvelope(poly)))
def mult_scalar(rows,coeff,err):
    ans=product(rows,coeff)
    ans[0]=B(ans[0].v,major(ans[0].e+absbound(rows)*err))
    return ans


class FFT:
    """Unnormalized sum exp(+/-2 pi ikj/N), bit-reversal then DIT."""
    def __init__(self,n):
        if n<32 or n&(n-1) or n>2**18:raise ValueError('Unverified FFT dimension')
        self.n=n;self.log=n.bit_length()-1
        j=np.arange(n,dtype=int);self.rev=np.zeros_like(j)
        for i in range(self.log):self.rev=(self.rev<<1)|((j>>i)&1)
        self.cos=[];self.sin=[]
        roots=[]
        for k in range(n//2):
            a=2*arb.pi()*k/n;c=a.cos();s=a.sin()
            f=float(c.mid());g=float(s.mid())
            if not abs(c-arb(f))+abs(s-arb(g))<arb(2)**-48:
                raise ArithmeticError('Twiddle enclosure failed')
            roots.append((f,g))
        vals=np.array(roots)
        for e in range(1,self.log+1):
            h=1<<(e-1);step=n//(2*h)
            self.cos.append(vals[::step,0]);self.sin.append(vals[::step,1])

    def run(self,re,im,positive):
        r=np.asarray(re)[self.rev].copy();i=np.asarray(im)[self.rev].copy()
        for j in range(self.log):
            h=1<<j;rr=r.reshape(-1,2*h);ii=i.reshape(-1,2*h)
            l=rr[:,:h].copy();k=ii[:,:h].copy();a=rr[:,h:];b=ii[:,h:]
            c=self.cos[j];s=self.sin[j] if positive else -self.sin[j]
            z=c*a-s*b;w=s*a+c*b
            rr[:,h:]=l-z;ii[:,h:]=k-w;rr[:,:h]=l+z;ii[:,:h]=k+w
        if not np.isfinite(r).all() or not np.isfinite(i).all():raise ArithmeticError('Nonfinite FFT')
        return r,i

    def error(self,l1):
        # A butterfly with one twiddle incurs at most 2^-43 times the sum
        # of magnitudes of its inputs (twiddle error <2^-48; four real
        # multiplies and four additions). Exact twiddles have norm one.
        # Induction on the localized input l1 tree gives (1+2^-43)^log-1.
        return major(2*self.log*2**-43*l1+SMALL*self.n)

    def from_half(self,ar,ai,l1_error=0.):
        n=self.n;m=len(ar)
        if m>n//2:raise ValueError('Fourier alias in proof')
        rr=np.zeros(n);ii=np.zeros(n);rr[:m]=ar;ii[:m]=ai
        if m>1:rr[-m+1:]=ar[:0:-1];ii[-m+1:]=-ai[:0:-1]
        if ii[0]!=0:raise ValueError('Non-real field')
        r,_=self.run(rr,ii,True)
        return B(r,major(l1_error+self.error(major(amount(rr)+amount(ii)))))

    def negative_primitive(self,z,k):
        # Always take -P of the whole, EVEN trigonometric polynomial z.
        # A per-mode error after the forward transform is summed against
        # the actual reciprocal harmonics, avoiding an N-fold error bound.
        n=self.n
        re,_=self.run(z.v,np.zeros(n),False);re/=n
        prior=major(z.e+self.error(amount(z.v))/n)
        w=np.arange(1,2*k+1)*2
        a=np.zeros(2*k+1);a[1:]=re[1:2*k+1]/w
        e=major(2*amount(1./w)*prior+2*U*amount(a))
        return self.from_half(np.zeros_like(a),a,e)


H=[[Q(1),0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,Q(1,2),Q(-3,2),Q(3,2),Q(-1,2)]]
def weights(t0,t1,a,b,temporal_derivative=0,divide_t=False):
    # Exact z=(t-t0)/(t1-t0) for native storage; coefficients in tau∈[-1,1]
    # of its restriction to the exact material subcell [a,b].
    dt=t1-t0;mid=(a+b)/2;half=(b-a)/2
    origin=(mid-t0)/dt;slope=half/dt
    out=[]
    for endpoint in (0,1):
        for der,hh in enumerate(H):
            p=[Q(0)]*6
            for i,h in enumerate(hh):
                if endpoint:
                    for j in range(i+1):p[j]+=Q(h)*(-1)**(j+der)*math.comb(i,j)*dt**der
                else:p[i]+=Q(h)*dt**der
            if temporal_derivative:
                p=[(i+1)*p[i+1]/dt for i in range(len(p)-1)]
            if divide_t:
                if t0!=0:raise ValueError('Unexpected t factor')
                # The *constant* of the assembled odd field vanishes exactly.
                # Dropping these constants before summation is legal only
                # with the externally verified zero initial Y,Yt,Ytt jets.
                p=[v/dt for v in p[1:]]
            out.append([sum(p[i]*math.comb(i,j)*origin**(i-j)*slope**j for i in range(j,len(p))) for j in range(len(p))])
    return np.array(out,dtype=object).T.tolist()


def position_table(fft,grid,ws,odd,dx=0):
    # grid contains exact dyadic stored real cos or imaginary sin coefficients.
    # Keep one global L1 error for this linear combination *before* its DFT.
    rows=[];k=grid.shape[-1]-1;wv=2*np.arange(k+1)
    factors=wv if dx else np.ones(k+1)
    sums=[major(2*amount(np.abs(q)*factors)*(1+U)) for q in grid]
    for row in ws:
        a=np.zeros(k+1);err=0.
        for g,F,S in zip(grid,row,sums,strict=True):
            f=float(F)
            if not np.isfinite(f):raise ArithmeticError('Nonfinite Hermite weight')
            ferr=float(up(float(abs(Q.from_float(f)-F))))
            a=a+f*g
            err+=S*(ferr+40*U*abs(f))
        if dx:a=a*wv
        imag=odd^bool(dx)
        if odd and dx:a=-a
        rows.append(fft.from_half(np.zeros_like(a) if imag else a,a if imag else np.zeros_like(a),major(err)))
    return rows


def metric_cells(d,degree,parts):
    mer=dom.base.ExactMeridian(*d['controls']);ts=[dom.base.asq(t) for t in d['t']]
    p0=arb(1)
    for j,(t0,t1) in enumerate(zip(ts[:-1],ts[1:],strict=True)):
        cuts={t0+(t1-t0)*Q(i,parts) for i in range(parts+1)}
        cuts.update(t for t in mer.joins if t0<t<t1);cuts=sorted(cuts)
        for a,b in zip(cuts[:-1],cuts[1:],strict=True):
            mid=(a+b)/2;half=dom.ap((b-a)/2);tbox=dom.box(dom.ap(a),dom.ap(b))
            idx=next(i for i in range(4) if mer.joins[i]<=mid<=mer.joins[i+1])
            vbox,ppbox=mer.vdd(a,b)
            pbox=p0+dom.box(arb(0),2*half*vbox)
            if not pbox>0:raise ArithmeticError('Material radius lost')
            def integrate(right):
                h=dom.ap(right-a)
                front=dom.series_values(mer,idx,dom.ap(a),h,p0,degree+2)[0]
                covering=dom.series_values(mer,idx,dom.box(dom.ap(a),dom.ap(right)),h,pbox,degree+2)[0]
                remainder=dom.ab(covering[degree+1])/(degree+2)
                return p0+h*(sum(front[i]/(i+1) for i in range(degree+1))+dom.box(-remainder,remainder))
            pm=integrate(mid);nextp=integrate(b)
            def psc(t,p):
                v,inv2,_,inv,inv3,pp=dom.series_values(mer,idx,t,half,p,degree+2)
                return [v*pp,v*inv3,inv2,pp/inv],pp
            f,_=psc(dom.ap(mid),pm);cov,pp=psc(tbox,pbox)
            if not idx:
                q1=(dom.ap(3*Q(21,100)*mer.peak/(12*Q(45,1000)**2*mer.unit*mer.T**3))).sqrt()
                # pp=q1^2 t^2 on the exact quartic inlet.
                ppbox=q1*q1*dom.box(dom.ap(a)**2,dom.ap(b)**2)
                Dlo=0.
            else:q1=None
            if a>0:
                if not ppbox>0:raise ArithmeticError('Strict hyperbolicity not enclosed')
                qs=(ppbox/pbox).sqrt()
                invmix=1/(pbox*pbox*qs)
                Dlo=0. if idx==0 else scalar_low(3*vbox/(2*pbox)+pp[1]/(2*half*ppbox))
            else:
                qs=(ppbox/pbox).nonnegative_part().sqrt()
                invmix=1/(pbox*pbox*(q1/pbox.sqrt()))
                # At t=0 only use the factored odd equation, pp/t=q1² t.
                inv=dom.series_values(mer,idx,dom.ap(mid),half,pm,degree+2)[3]
                iv=dom.series_values(mer,idx,tbox,half,pbox,degree+2)[3]
                from flint import arb_series
                pol=arb_series([dom.ap(mid),half],prec=degree+2)/inv*(q1*q1)
                tmp=arb_series([tbox,half],prec=degree+2)/iv*(q1*q1)
                f[3]=pol;cov[3]=tmp
            scalar=[([aball(v[k]) for k in range(degree+1)],scalar_up(dom.ab(w[degree+1]))) for v,w in zip(f,cov,strict=True)]
            yield (j,a,b,t0,t1,scalar,pbox,vbox,ppbox,qs,invmix,Dlo)
            p0=nextp


def cell_fields(d,j,fft,a,b,t0,t1,scalar):
    data=d['field_time_jet'][j:j+2].reshape(6,2,-1)
    co=data[:,0].real;yo=data[:,1].imag
    w=weights(t0,t1,a,b);dt=weights(t0,t1,a,b,1)
    C=position_table(fft,co,w,False);Y=position_table(fft,yo,w,True)
    X=position_table(fft,co,w,False,1);K=position_table(fft,yo,w,True,1)
    Ct=position_table(fft,co,dt,False)
    k=co.shape[-1]-1
    CC=product(C,C);YY=product(Y,Y)
    HC=[fft.negative_primitive(z,k) for z in CC];HY=[fft.negative_primitive(z,k) for z in YY]
    # h=-P(B C²-H Y²). Separate material scalars before multiplication.
    def nonlinear(H,S,G,Gx):
        return add(product(H,Gx),product(S,G),-1)
    Cb=nonlinear(HC,CC,C,X);Ch=nonlinear(HY,YY,C,X)
    J=[]
    for row in w:
        v=sum(F*Q.from_float(float(g)) for F,g in zip(row,co[:,0],strict=True))
        J.append(aball(dom.ap(v)))
    EC=add(add(add(Ct,mult_scalar(Cb,*scalar[0])),mult_scalar(Ch,*scalar[1]),-1),
           mult_scalar(product(J,K),*scalar[2]))
    if a==0:
        wodd=weights(t0,t1,a,b,divide_t=True);dodd=weights(t0,t1,a,b,1,True)
        Y=position_table(fft,yo,wodd,True);K=position_table(fft,yo,wodd,True,1)
        Yt=position_table(fft,yo,dodd,True)
    else:Yt=position_table(fft,yo,dt,True)
    EY=add(add(add(Yt,mult_scalar(nonlinear(HC,CC,Y,K),*scalar[0])),
               mult_scalar(nonlinear(HY,YY,Y,K),*scalar[1]),-1),mult_scalar(product(J,X),*scalar[3]))
    return C,Y,X,K,EC,EY,J


def mul_range(a,b,lo,hi):
    vals=(a*lo,a*hi,b*lo,b*hi)
    return down(np.minimum.reduce(vals)),up(np.maximum.reduce(vals))
def l1_upper(a):
    return major(amount(a)/np.size(a))
def norming(n,k):
    # Degree k in 2x on period pi. Linear nodal interpolation integrates an
    # absolute second derivative with kernel <= (pi/n)^2 / 8; Bernstein
    # twice gives the same multiplicative factor for L1 and supremum.
    theta=arb.pi()*k/n
    den=1-theta**2/2
    if not den>0:raise ValueError('Angular oversampling is insufficient')
    return scalar_up(1/den)
def extrema(lo,hi,factor):
    a=float(np.min(lo));b=float(np.max(hi))
    return float(down(a-major((factor-1)*(b-a)/2))),float(up(b+major((factor-1)*(b-a)/2)))
def av(x):return float(np.mean(x))
def mean_range(lo,hi):
    e=major(4*(np.size(lo)+3)*np.finfo(float).eps*max(mag(lo),mag(hi)))
    return float(down(av(lo)-e)),float(up(av(hi)+e))
def absolute_range(lo,hi):return np.maximum(-lo,hi)


def estimate(d,fft,cell):
    j,a,b,t0,t1,sc,p,v,pp,qs,mix,D=cell
    C,Y,X,K,EC,EY,J=cell_fields(d,j,fft,a,b,t0,t1,sc)
    c=envelope(C);y=envelope(Y);xx=envelope(X);kk=envelope(K)
    s0,s1=scalar_low(mix),scalar_up(mix)
    ym=mul_range(*y,s0,s1);km=mul_range(*kk,s0,s1)
    n=fft.n;k=(len(d['mode'])-1)
    g1=norming(n,k);g2=norming(n,2*k);g3=norming(n,3*k)
    rp=(down(c[0]+ym[0]),up(c[1]+ym[1]));sm=(down(c[0]-ym[1]),up(c[1]-ym[0]))
    rx=(down(xx[0]+km[0]),up(xx[1]+km[1]));sx=(down(xx[0]-km[1]),up(xx[1]-km[0]))
    rs=mul_range(rp[0],rp[1],sm[0],sm[1])
    ar=absolute_range(*rp);ass=absolute_range(*sm)
    gd=absolute_range(*rx);sd=absolute_range(*sx)
    ECb=envelope(EC);EYb=envelope(EY)
    eym=mul_range(*EYb,s0,s1)
    er=absolute_range(down(ECb[0]+eym[0]),up(ECb[1]+eym[1]))
    es=absolute_range(down(ECb[0]-eym[1]),up(ECb[1]-eym[0]))
    limC=extrema(*c,g1)
    jj=tuple(float(x) for x in envelope(J))
    if jj[0]<=0:raise ArithmeticError('Nonpositive mean C')
    rslow,rshigh=extrema(*rs,g2)
    rsum=mean_range(*rs)
    # Mean EC is exactly the grid mean at each t (degree <=3K).
    # First average the signed polynomial coefficients; taking ranges at
    # individual nodes before this cancellation would artificially drive d.
    avgE=[]
    for power in EC:
        lo,hi=mean_range(power.v,power.v)
        avgE.append(B((lo+hi)/2,major(power.e+(hi-lo)/2+U*max(abs(lo),abs(hi)))))
    return dict(B=scalar_up(v*pp),D=D,q_over_mass=major(scalar_up(qs)*jj[1]),J_lower=jj[0],
       min_C=limC[0],max_C=limC[1],reference_sum_min=float(down(2*limC[0])),
       M=major(g1*max(np.max(ar),np.max(ass))),rs_max=rshigh,rs_min=rslow,rs_mean=rsum[1],
       smallest_square=0.,mean_abs_r_plus_s=major(g1*l1_upper(up(ar+ass))),
       TV_mean=major(g1*l1_upper(up(gd+sd))),grad_sup=major(g1*max(np.max(gd),np.max(sd))),
       mean_E=major(g3*l1_upper(up(er+es))),sup_E=major(g3*max(np.max(er),np.max(es))),
       drift=major(absbound(avgE)/jj[0]),EC_sup=major(g3*absbound(EC)),
       EY_sup_or_EY_over_t_sup=major(g3*absbound(EY)),factored_waist_cell=(a==0))

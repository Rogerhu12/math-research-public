"""Enclose three tagged positions of a continuous meridian from its positive angle-rate integrals."""
from fractions import Fraction as Q
from math import factorial, isqrt
from pathlib import Path
import hashlib
import json
import sys
import time
import traceback
import numpy as np


def frozen(x):
    return Q.from_float(float(x))


class Polynomial:
    """Ascending rational coefficients in the normalized coordinate of one physical span."""
    def __init__(self, coefficients):
        self.c = list(coefficients)
        while len(self.c) > 1 and self.c[-1] == 0:
            self.c.pop()

    def __add__(self, other):
        if not isinstance(other, Polynomial):
            other = Polynomial([other])
        n = max(len(self.c), len(other.c))
        return Polynomial([(self.c[i] if i < len(self.c) else 0) +
                           (other.c[i] if i < len(other.c) else 0) for i in range(n)])

    __radd__ = __add__

    def __mul__(self, other):
        if not isinstance(other, Polynomial):
            return Polynomial([x * other for x in self.c])
        v = [Q(0)] * (len(self.c) + len(other.c) - 1)
        for i, x in enumerate(self.c):
            for j, y in enumerate(other.c):
                v[i+j] += x*y
        return Polynomial(v)

    __rmul__ = __mul__

    def __neg__(self):
        return self * -1

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return other + (-self)

    def __pow__(self, n):
        p = Polynomial([1])
        for _ in range(n):
            p = p*self
        return p

    def primitive(self, start=0):
        return Polynomial([start] + [Q(q)/(i+1) for i,q in enumerate(self.c)])

    def total(self):
        return sum(self.primitive().c)


def down(x):
    return np.nextafter(x, -np.inf)


def up(x):
    return np.nextafter(x, np.inf)


class Box:
    """IEEE binary64 basic operations rounded outward after each operation."""
    def __init__(self, lo, hi=None):
        self.lo = np.asarray(lo, dtype=np.float64)
        self.hi = self.lo if hi is None else np.asarray(hi, dtype=np.float64)

    def __add__(self, y):
        y = box(y)
        return Box(down(self.lo+y.lo), up(self.hi+y.hi))

    __radd__ = __add__

    def __neg__(self):
        return Box(-self.hi, -self.lo)

    def __sub__(self, y):
        return self + (-box(y))

    def __rsub__(self, y):
        return box(y) + (-self)

    def __mul__(self, y):
        y = box(y)
        a, b, c, d = self.lo*y.lo, self.lo*y.hi, self.hi*y.lo, self.hi*y.hi
        return Box(down(np.minimum(np.minimum(a,b),np.minimum(c,d))),
                   up(np.maximum(np.maximum(a,b),np.maximum(c,d))))

    __rmul__ = __mul__

    def __truediv__(self, y):
        y = box(y)
        if np.any(y.lo <= 0):
            raise ValueError('Uncertified positive denominator')
        return self * Box(down(1/y.hi),up(1/y.lo))

    def sqroot(self):
        if np.any(self.hi < 0):
            raise ValueError('Negative radicand')
        return Box(np.maximum(0,down(np.sqrt(np.maximum(0,self.lo)))),
                   up(np.sqrt(np.maximum(0,self.hi))))

    def clip(self, l, h):
        return Box(np.clip(self.lo,l,h),np.clip(self.hi,l,h))

    def report(self):
        return [float(self.lo),float(self.hi)]


def box(x):
    if isinstance(x,Box):
        return x
    a = float(x)
    if isinstance(x,Q) and frozen(a) != x:
        return Box(down(a),up(a))
    return Box(a)


def poly(c, x):
    ans = box(c[-1])
    for a in c[-2::-1]:
        ans = ans*x + box(a)
    return ans


def monotone_poly(c,x):
    return Box(poly(c,Box(x.lo)).lo,poly(c,Box(x.hi)).hi)


def cdf(x):
    return monotone_poly([0,0,0,10,-15,6], x.clip(0,1)).clip(0,1)


def soft(d,c,h):
    y=d-c
    if np.any(h.lo<=0):
        raise ValueError('Strict smoothing width needed for these interior roots')
    z=((y+h)/(2*h)).clip(0,1)
    primitive=monotone_poly([0,0,0,0,Q(5,2),-3,1],z).clip(0,.5)
    return 2*h*primitive + (y-h).clip(0,np.inf)


def orientation(theta):
    # |sin'|,|cos'| <= 1. At the midpoint use outward Taylor polynomial arithmetic.
    mid=theta.lo*.5+theta.hi*.5
    err=up(np.maximum(up(mid-theta.lo),up(theta.hi-mid)))
    if np.max(np.abs(mid))>=3:
        raise ValueError('Angle outside Taylor certificate')
    # The remainders after degrees 23 and 24 on [-3,3] are both below 10^-12.
    pad=up(err+box(Q(1,10**12)).hi)
    m=Box(mid)
    c=poly([Q((-1)**i,factorial(2*i)) for i in range(13)],m*m)
    s=m*poly([Q((-1)**i,factorial(2*i+1)) for i in range(12)],m*m)
    return c+Box(-pad,pad),s+Box(-pad,pad)


def cumsum(a):
    # (1+u)^n-1 <= 2*n*u for n*u<1/4; n max|a_i| covers all absolute sums.
    n=len(a.lo)
    if n>=2**27 or np.any(~np.isfinite(a.lo+a.hi)):
        raise ValueError('Summation outside verified range')
    peak=max(float(np.max(abs(a.lo))),float(np.max(abs(a.hi))),1e-200)
    pad=up(up(4.*(n+1)**2*np.finfo(float).eps)*peak)
    return Box(np.r_[0.,down(np.cumsum(a.lo)-pad)],np.r_[0.,up(np.cumsum(a.hi)+pad)])


def curve_input(f):
    R,Pj,vj,K0,tail=[frozen(z) for z in (f['R'],f['Pj'],f['vj'],f['base_controls'][3],f['terminal_slope'])]
    width,edge,split=map(frozen,f['redistribution'][:3])
    if split!=0 or not 0<edge<1:
        raise ValueError('This reader specializes the three single central pulses')
    dp,dt=frozen(.105)*R,frozen(.09)*R
    floor=frozen(.16)
    def baseline(x,m):
        val=floor*x**3*(1-(x*x)*(1/R**2))**3
        if m<dp:
            val+=K0*x*(1-(x*x)*(1/dp**2))**4
        if m>R-dt:
            rem=R-x
            val+=tail*rem*(1-rem**2*(1/dt**2))**4
        return val
    base_breaks=[Q(0),dp,R-dt,R]
    mass,moment=Q(0),Q(0)
    for a,b in zip(base_breaks,base_breaks[1:]):
        x=Polynomial([a,b-a]); density=baseline(x,(a+b)/2)
        mass+=(b-a)*density.total()
        moment+=(b-a)*(x*density).total()
    amp=1+vj-mass
    if min(R,amp,K0,frozen(f['B']),frozen(f['ell'][1]),frozen(f['pole_n'][1]))<=0 or tail<0:
        raise ValueError('Missing positive input for the two rate envelopes')
    C=(Pj+vj*R-moment)/amp
    h=width*R
    ramp=h*edge
    if not 0<C-h<C-h+ramp<C<C+h-ramp<C+h<R:
        raise ValueError('The central pulse meets a physical endpoint')
    def mu(x,m):
        val=baseline(x,m)
        if C-h<m<C+h:
            z=x-(C-h) if m<C else C+h-x
            if min(m-(C-h),C+h-m)<ramp:
                a=z*(1/ramp)
                shape=a**3*(10-15*a+6*a*a)
            else:
                shape=1
            val+=amp/(2*h-ramp)*shape
        return val
    breaks=base_breaks+[C-h,C-h+ramp,C,C+h-ramp,C+h]
    return R,K0,mu,breaks,dict(center=float(C),width=float(h),mass=float(amp),
        max_recorded_pulse_coordinate_error=float(max(abs(C-frozen(f['weights_and_centroids'][0,1])),
            abs(h-frozen(f['weights_and_centroids'][0,2])))))


def rates(f,n,targets):
    R,K0,mu,breaks,source=curve_input(f)
    B=box(frozen(f['B']));npole=box(frozen(f['pole_n'][1]));ell=box(frozen(f['ell'][1]))
    width=frozen(.012)*R
    breaks=sorted(set(breaks+[width/3,width,R-width,R-width/3]+targets))
    p0,v0=Q(0),Q(1)
    lows=[];diffs=[];lengths=[];indices={Q(0):0}
    for a,b in zip(breaks,breaks[1:]):
        h=b-a
        x=Polynomial([a,h])
        m=mu(x,(a+b)/2)
        vel=(-m*h).primitive(v0)
        p=(vel*h).primitive(p0)
        v0,p0=sum(vel.c),sum(p.c)
        # Exact rational sector of [0,1], with dyadic local subdivisions.
        panels=1
        while panels < n*h/R:
            panels*=2
        seq=np.arange(panels+1)/panels
        coord=Box(seq[:-1],seq[1:])
        s=box(a)+box(h)*coord
        pc,mc=p.c,m.c
        if a==0:
            if pc[0]!=0 or mc[0]!=0:raise ValueError('Polar common factor missing')
            pc,mc=pc[1:],mc[1:]
        K=(poly(mc,coord)/poly(pc,coord)).clip(0,np.inf)
        if np.max(K.hi)>=float(f['B'])**2-.01:
            raise ValueError('Nonnegative rate difference unproved')
        aa=cdf((s-box(width/3))/box(2*width/3))
        bb=cdf((box(R)-s-box(width/3))/box(2*width/3))
        pole=npole*(K/box(K0)).sqroot()
        low=(1-aa)*pole+aa*((1-bb)*(K/ell)+bb*(K/B))
        diff=aa*bb*(B-K/B)
        lows.append(low.clip(0,np.inf));diffs.append(diff.clip(0,np.inf))
        lengths.append(box(h/panels)*Box(np.ones(panels)))
        indices[b]=indices[a]+panels
    if p0!=frozen(f['Pj']) or v0!=-frozen(f['vj']):
        raise ValueError('The two exact conserved moments changed')
    def join(z):return Box(np.concatenate([a.lo for a in z]),np.concatenate([a.hi for a in z]))
    return join(lows),join(diffs),join(lengths),indices,source


def directly_enclose(f,n,targets):
    lo,span,ds,indices,src=rates(f,n,targets)
    a,d=cumsum(lo*ds),cumsum(span*ds)
    # Nonnegative rates put the full subcell between the two endpoint enclosures.
    aa=Box(a.lo[:-1],a.hi[1:]);dd=Box(d.lo[:-1],d.hi[1:])
    angle=box(frozen(f['angles'][1]));dr=Box(d.lo[-1],d.hi[-1])
    delta=angle-Box(a.lo[-1],a.hi[-1]);spare=dr-delta
    z,t,eps=map(frozen,f['root_parameters'][1]);width=box(4*eps*z*(1-z))
    ca=delta*box(z);cb=spare*box(1-z)
    v=(1-box(t))*(dd-soft(dd,ca,width*delta)+soft(dd-spare,ca,width*delta))
    v+=box(t)*(soft(dd,cb,width*spare)-soft(dd-delta,cb,width*spare))
    c,s=orientation(aa+v)
    horizontal,drop=cumsum(ds*c),cumsum(ds*s)
    pts=[]
    for x in targets:
        j=indices[x]
        pts.append([Box(horizontal.lo[j],horizontal.hi[j]),Box(drop.lo[j],drop.hi[j])])
    return pts,src,len(ds.lo)


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());tmp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();rec=dict(cases=[],status='entered',earlier_endpoint_fits=0,
        earlier_quarter_frame_tests=0,earlier_whole_surfaces=0)
    def save():
        rec['inner_ns']=time.perf_counter_ns()-start;(out/'summary.json').write_text(json.dumps(rec,allow_nan=False)+'\n')
    try:
        save()
        for case,allow in zip(cfg['cases'],cfg['allowed_displacement_lower']):
            def take(k):
                v=cfg['input_objects'][k];p=tmp/v['name']
                with p.open('rb') as g:assert p.stat().st_size==v['bytes'] and hashlib.file_digest(g,'sha256').hexdigest()==v['sha256']
                return np.load(p)
            ridx=[102,127,248]
            with take(case[1]) as old:
                targets=[frozen(old['s'][i]) for i in ridx]
                stored=old['pos'][ridx,1].copy()
            with take(case[0]) as f:
                answer=dict(held=case[1],levels=[],admissible_error=allow)
                for n in cfg['new_enclosure_levels']:
                    pts,source,count=directly_enclose(f,n,targets)
                    errors=[]
                    for pair,expected in zip(pts,stored):
                        err=[max(abs(q.lo-v),abs(q.hi-v)) for q,v in zip(pair,expected)]
                        # Account separately for subtraction rounding and the norm.
                        e0,e1=[Box(up(x)) for x in err]
                        errors.append(float((e0*e0+e1*e1).sqroot().hi))
                    row=dict(n=n,panel_count=count,points=[[q.report() for q in pair] for pair in pts],
                        spatial_error_upper=errors,source=source,transfers=max(errors)<float(allow))
                    answer['levels'].append(row)
                    if row['transfers']:break
            answer['transfers']=answer['levels'][-1]['transfers'];rec['cases'].append(answer)
            print('TRUE_POLAR_MERIDIAN_POSITION_TRANSFER',json.dumps(answer,allow_nan=False),flush=True);save()
        rec['status']='complete';save()
    except BaseException as e:
        rec.update(status='partial',error=repr(e),traceback=traceback.format_exc());save();raise
    finally:print('TRUE_POLAR_MERIDIAN_TRANSFER_FINAL',json.dumps(dict(status=rec['status'],inner_ns=rec['inner_ns'])),flush=True)
if __name__=='__main__':main()

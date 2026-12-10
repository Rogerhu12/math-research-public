"""Project the four distributed material adjoints onto the two original zero gauges."""
import argparse
import hashlib
import json
import math
from decimal import Decimal, localcontext
from fractions import Fraction as Q
from pathlib import Path

import numpy as np

SCALE = 1 << 144
PROPOSAL = '48d0b7d64b7a849c2f483788e562149db0d4e8c112a011950aa0568b779cdaf0'
NAMES = ['H1 original trial 1','H1 original trial 3','distributed domain 0','distributed domain 1']


def ceiling(a, b):
    return -((-a)//b)


class Box:
    """Closed intervals on one absolute dyadic grid; endpoints are integers."""
    def __init__(self, lo, hi=None):
        self.lo, self.hi = lo, lo if hi is None else hi
        if self.lo > self.hi:
            raise ArithmeticError('empty enclosure')

    @staticmethod
    def number(value):
        if isinstance(value, Box):
            return value
        value = Q(value)*SCALE
        return Box(value.numerator//value.denominator, ceiling(value.numerator, value.denominator))

    def __add__(self, other):
        b = Box.number(other)
        return Box(self.lo+b.lo,self.hi+b.hi)

    __radd__ = __add__

    def __neg__(self):
        return Box(-self.hi,-self.lo)

    def __sub__(self, other):
        return self + (-Box.number(other))

    def __rsub__(self, other):
        return Box.number(other) + (-self)

    def __mul__(self, other):
        b = Box.number(other)
        v = (self.lo*b.lo,self.lo*b.hi,self.hi*b.lo,self.hi*b.hi)
        return Box(min(v)//SCALE,ceiling(max(v),SCALE))

    __rmul__ = __mul__

    def __truediv__(self, other):
        b = Box.number(other)
        if b.lo <= 0 <= b.hi:
            raise ArithmeticError('unresolved denominator')
        return self*Box(SCALE*SCALE//b.hi,ceiling(SCALE*SCALE,b.lo))

    def __rtruediv__(self, other):
        return Box.number(other)/self

    def sqrt(self):
        if self.lo < 0:
            raise ArithmeticError('negative square-root argument')
        a = math.isqrt(self.lo*SCALE)
        b = math.isqrt(self.hi*SCALE)
        return Box(a,b+int(b*b!=self.hi*SCALE))

    def upper_abs(self):
        return Box(max(abs(self.lo),abs(self.hi)))

    def export(self):
        return [str(Q(self.lo,SCALE)),str(Q(self.hi,SCALE))]


B = Box.number
ONE = B(1)
ZERO = B(0)


def exp_minus(x):
    """Decimal.exp is correctly rounded to nearest. Pad both neighboring decimals."""
    if x.lo < 0:
        raise ValueError('negative length')
    def point(v, upper):
        # e > 2, so exp(-145) < 2^-145; short-circuit the remote endpoint.
        if v >= 145*SCALE:
            return 1 if upper else 0
        with localcontext() as c:
            c.prec = 110
            # Exact construction of the dyadic decimal avoids inexact input to exp.
            arg = Decimal(-v*5**144).scaleb(-144)
            # scaleb can round to 110 digits. Round its argument out as well.
            arg = arg.next_plus() if upper else arg.next_minus()
            value = arg.exp()
            value = value.next_plus() if upper else value.next_minus()
            w = B(Q(value))
            return w.hi if upper else w.lo
    return Box(point(x.hi,False),point(x.lo,True))


def tanh(x):
    v = exp_minus(2*x)
    return (1-v)/(1+v)


def bound_gauss_jordan(a):
    """Interval Gauss-Jordan elimination with signed pivots staying away from zero."""
    n = len(a)
    t = [list(row)+[ONE if i==j else ZERO for j in range(n)] for i,row in enumerate(a)]
    for k in range(n):
        piv = max(range(k,n),key=lambda i:abs(t[i][k].lo+t[i][k].hi))
        t[k],t[piv] = t[piv],t[k]
        den = t[k][k]
        t[k] = [v/den for v in t[k]]
        for i in range(n):
            if i!=k:
                v = t[i][k]
                t[i] = [x-v*y for x,y in zip(t[i],t[k],strict=True)]
    return [row[n:] for row in t]


def checked_file(p, expected):
    with p.open('rb') as f:
        got = hashlib.file_digest(f,'sha256').hexdigest()
    if got != expected:
        raise ValueError(('unexpected material input',p.name,got))
    return p


def find(root, name):
    p, = root.rglob(name)
    return p


def matrix(a):
    return [[v.export() for v in row] for row in a]


def evaluate(trace, proposal, out):
    obs = json.loads(checked_file(find(trace,'distributed-adjoint-observations.json'),
                                  'b04048bf7fe7cbba2c022247683eb95a682ebfb2cc42e1dcc7714e4aba51948e').read_text())
    meta = json.loads(checked_file(find(trace,'summary.json'),
                                   'b57e72df1a84e7d100488212001acde571430d92b5c7b82ebbcf76e93cbc33a6').read_text())
    if (obs['observations']!=NAMES or meta['names']!=NAMES or
            obs['orientation']!=['transpose']*4 or obs['source']!=PROPOSAL or meta['meet']!=2032):
        raise ValueError('different four adjoints or original amplitude latitude')
    t = np.load(checked_file(find(trace,'nodes.npy'),meta['files']['nodes.npy']),allow_pickle=False)
    y = np.load(checked_file(find(trace,'values.npy'),meta['files']['values.npy']),mmap_mode='r')
    with np.load(checked_file(find(proposal,'global-node-proposals.npz'),PROPOSAL),allow_pickle=False) as p:
        ix, times, q, ports = p['nodes'],p['time'],p['q'],p['domain'][:,:,:2]
    if (y.shape!=(4120,355,4) or ix.shape!=(98,) or ix[0]!=0 or ix[-1]!=4119 or
            not np.array_equal(t[ix],times) or q.shape!=(98,355,2) or
            ports.shape!=q.shape or ports.dtype!=np.dtype('int64')):
        raise ValueError('different physical mesh or distributed coefficients')
    anchor, = np.nonzero(ix==2032)[0]
    times=[B(float(v)) for v in times]
    length=times[-1]-times[0]
    left, right = times[anchor]-times[0], times[-1]-times[anchor]
    # G1 is the south minus north physical mean; G2 has angular j=0 coefficient zero.
    d1=2*tanh(length/2)
    gy=[[B(float(y[0,0,i]))-B(float(y[-1,0,i])) for i in range(4)],[ZERO]*4]
    gq=[[B(float(q[0,0,i]))-B(float(q[-1,0,i])) for i in range(2)],[ZERO]*2]
    gt=[[ZERO]*2 for _ in range(2)]
    den = 1+exp_minus(length)
    # G1* is the signed difference of the two Neumann endpoint kernels.
    for k,x in enumerate(times):
        rep = (exp_minus(x-times[0])-exp_minus(times[-1]-x))/den
        for i in range(2):
            gt[0][i] += rep*Q(int(ports[k,0,i]),1<<38)
    # Include both decimal 43/100 and its binary64 literal realization.
    b0,b1=B(Q(43,100)),B(.43)
    b=Box(min(b0.lo,b1.lo),max(b0.hi,b1.hi))
    base, power = 1-b*b, ONE
    d2=ZERO
    for j in range(1,355):
        g=base*j*power
        power=power*b
        k=B(1+9*j*j).sqrt()
        peak=2/(k*(tanh(k*left)+tanh(k*right)))  # inverse angular mass m_j = 2
        d2+=g*g*peak
        for i in range(4):
            gy[1][i]+=g*B(float(y[2032,j,i]))
        for i in range(2):
            gq[1][i]+=g*B(float(q[anchor,j,i]))
        for n,x in enumerate(times):
            far=left if n<=anchor else right
            near=(x-times[0]) if n<=anchor else (times[-1]-x)
            distance=times[anchor]-x if n<=anchor else x-times[anchor]
            shape=exp_minus(k*distance)*(1+exp_minus(2*k*near))/(1+exp_minus(2*k*far))
            for i in range(2):
                gt[1][i]+=g*peak*shape*Q(int(ports[n,j,i]),1<<38)
    # R_i(G_a*) is G_a(q_i) for the first two rows, a signed nodal sum for T0,T1.
    rg=[gq[a]+gt[a] for a in range(2)]
    gnorm=(d1,d2)
    L=[]
    for i,(center,radius) in enumerate(zip(obs['observationOnReferenceAdjoints'],obs['radius'],strict=True)):
        row=[]
        for j in range(4):
            v=B(float(center[j]))
            h=B(float(radius[j])).upper_abs()
            original=Box(v.lo-h.hi,v.hi+h.hi)
            row.append(original-sum(rg[a][i]*gy[a][j]/gnorm[a] for a in range(2)))
        L.append(row)
    linv=bound_gauss_jordan(L)
    energy=[B(float(x)) for x in obs['fieldH1Squared']]
    norms=[(energy[i]-sum(gy[a][i]*gy[a][i]/gnorm[a] for a in range(2))).sqrt() for i in range(4)]
    section=[sum(norms[k]*linv[k][i].upper_abs() for k in range(4)) for i in range(4)]
    # Norms of the two subtracted deterministic gauge lifts in each signed section column.
    lift=[[sum(gy[a][k]*linv[k][i] for k in range(4))/gnorm[a]
           for i in range(4)] for a in range(2)]
    data=dict(names=NAMES,projection='flat H1 onto the two zero physical gauges, zero physical parameters',
              proposal=PROPOSAL,traceFiles=meta['files'],scale=1<<38,
              gaugeRepresenterNormSquared=[x.export() for x in gnorm],
              actualGauges=matrix(gy),observationOnGaugeRepresenters=matrix(rg),
              observationsOnProjectedAdjoints=matrix(L),inverse=matrix(linv),
              projectedColumnH1Upper=[str(Q(x.hi,SCALE)) for x in norms],
              sectionH1Upper=[str(Q(x.hi,SCALE)) for x in section],gaugeLift=matrix(lift))
    out.mkdir(parents=True,exist_ok=True)
    target=out/'zero-gauge-distributed-section.json'
    target.write_text(json.dumps(data,sort_keys=True)+'\n')
    print('ZERO_GAUGE_DISTRIBUTED_SECTION',json.dumps(dict(gaugeY=[[float(v.upper_abs().hi/SCALE) for v in row] for row in gy],
          sectionH1=[float(v.hi/SCALE) for v in section],gaugeLift=[[float(v.upper_abs().hi/SCALE) for v in row] for row in lift])),
          hashlib.sha256(target.read_bytes()).hexdigest(),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    for arg in ('traces','proposal','out'):
        parser.add_argument(arg,type=Path)
    args=parser.parse_args()
    evaluate(args.traces,args.proposal,args.out)

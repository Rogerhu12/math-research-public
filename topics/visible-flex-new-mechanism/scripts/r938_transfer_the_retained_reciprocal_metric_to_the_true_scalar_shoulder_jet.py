"""Transfer the retained reciprocal metric inequalities to the true scalar shoulder jet.
No old LP, native shoulder solve, diagonal, Fourier transform or position trial is run.
All proof inequalities use Fraction; reported decimal intervals are rounded outwards.
"""
import hashlib,json,math,sys,time
from fractions import Fraction as F
from pathlib import Path
from types import SimpleNamespace
import numpy as np

def trim(a):
    a=list(a)
    while len(a)>1 and not a[-1]:a.pop()
    return a
def add(a,b):
    c=[F(0)]*max(len(a),len(b))
    for i,x in enumerate(a):c[i]+=x
    for i,x in enumerate(b):c[i]+=x
    return trim(c)
def scale(a,t):return trim([x*t for x in a])
def mul(a,b):
    c=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    return trim(c)
def power(a,n):
    c=[F(1)]
    for _ in range(n):c=mul(c,a)
    return c
def deriv(a):return [F(i)*x for i,x in enumerate(a)][1:] or [F(0)]
def bern(a,n=None):
    n=len(a)-1 if n is None else n
    return [sum((a[i]*F(math.comb(k,i),math.comb(n,i)) for i in range(min(k,len(a)-1)+1)),F(0)) for k in range(n+1)]
def hull(a):v=bern(a);return min(v),max(v)
def absbound(a):v=hull(a);return max(abs(v[0]),abs(v[1]))
def sqrt_interval(x):
    x=F(x)
    if x<0:raise ValueError('Negative directed square root')
    lo=hi=F(math.sqrt(float(x)))
    while lo*lo>x:lo=F(math.nextafter(float(lo),-math.inf))
    while hi*hi<x:hi=F(math.nextafter(float(hi),math.inf))
    return lo,hi
def basis_polys(knots,left,right):
    t=list(map(F,knots));mid=(left+right)/2;xx=[left,right-left]
    p=[[F(int(t[i]<=mid<t[i+1]))] for i in range(len(t)-1)]
    for degree in range(1,4):
        nxt=[]
        for i in range(len(t)-degree-1):
            z=[F(0)]
            if t[i+degree]>t[i]:z=add(z,mul(scale(add(xx,[-t[i]]),1/(t[i+degree]-t[i])),p[i]))
            if t[i+degree+1]>t[i+1]:z=add(z,mul(scale(add([t[i+degree+1]],scale(xx,-1)),1/(t[i+degree+1]-t[i+1])),p[i+1]))
            nxt.append(z)
        p=nxt
    return p[3:-3]
def qpoly(g,left,right):
    xx=[left,right-left];q=add([g.a],scale(xx,g.b))
    if right<=g.cut:return q
    y=scale(add(xx,[-g.cut]),1/(1-g.cut))
    for k,c in zip((5,6,7),g.co):q=add(q,scale(power(y,k),c))
    for b,c in zip(basis_polys(g.qt,left,right),g.qc,strict=True):q=add(q,scale(b,c))
    return q
def jpoly(g,left,right):
    if right<=g.cut:return [F(1)]
    p=[F(1)]
    for b,c in zip(basis_polys(g.jt,left,right),g.jc,strict=True):p=add(p,scale(b,c))
    return p
def iv(x):return (F(x),F(x))
def ia(a,b):return a[0]+b[0],a[1]+b[1]
def neg(a):return -a[1],-a[0]
def sub(a,b):return ia(a,neg(b))
def im(a,b):
    z=[x*y for x in a for y in b];return min(z),max(z)
def idiv(a,b):
    if b[0]<=0<=b[1]:raise ZeroDivisionError('Interval includes zero')
    return im(a,(1/b[1],1/b[0]))
def ic(a,c):return im(a,iv(c))
def square(a):
    lo=F(0) if a[0]<=0<=a[1] else min(a[0]*a[0],a[1]*a[1])
    return lo,max(a[0]*a[0],a[1]*a[1])
def outfloat(x,upper):
    z=float(x)
    if (F(z)<x if upper else F(z)>x):z=math.nextafter(z,math.inf if upper else -math.inf)
    return z
def enclosure(a):return dict(exact=[str(a[0]),str(a[1])],outward=[outfloat(a[0],False),outfloat(a[1],True)])
def exact_scalar(x):return dict(exact=str(x),lower=outfloat(x,False),upper=outfloat(x,True))
def true_coefficients(g,cfg):
    p,v,acc=[tuple(map(F,cfg['true_shoulder_end'][k])) for k in ('P','v','acc')]
    Q=idiv(iv(1),p);D=ic(im(ia(iv(1),v),Q),F(1,2))
    DD=sub(sub(idiv(square(D),Q),D),ic(acc,F(1,4)))
    e0=sub(Q,iv(g.a+g.b));e1=ic(sub(D,iv(g.b)),1-g.cut);e2=ic(DD,(1-g.cut)**2)
    return [ia(sub(ic(e0,21),ic(e1,6)),ic(e2,F(1,2))),
            sub(ia(ic(e0,-35),ic(e1,11)),e2),
            ia(sub(ic(e0,15),ic(e1,5)),ic(e2,F(1,2)))],p

def record(path):
    with path.open('rb') as f:return dict(name=path.name,bytes=path.stat().st_size,sha256=hashlib.file_digest(f,'sha256').hexdigest())
def main():
    cfg=json.loads(Path(sys.argv[1]).read_bytes());statepath=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();report=dict(status='entered',old_LP=0,old_shoulder_ODE=0,old_diagonals=0,old_FFT=0,old_world_trials=0)
    cells=[]
    def save():
        report['elapsed_ns']=time.perf_counter_ns()-start
        p=out/'summary.tmp';p.write_text(json.dumps(report,allow_nan=False)+'\n');p.replace(out/'summary.json')
    try:
        expected=cfg['state']
        got=record(statepath)
        if got['bytes']!=expected['bytes'] or got['sha256']!=expected['sha256']:raise ValueError('Saved target identity changed')
        with np.load(statepath,allow_pickle=False) as data:s={k:data[k] for k in data.files}
        a,b,c=map(lambda x:F(float(x)),s['base_abc'])
        g=SimpleNamespace(a=a,b=b,cut=c,co=list(map(lambda x:F(float(x)),s['base_co'])),
            qt=list(map(lambda x:F(float(x)),s['clock_knots'])),qc=list(map(lambda x:F(float(x)),s['clock_control'])),
            jt=list(map(lambda x:F(float(x)),s['inverse_lapse_knots'])),jc=list(map(lambda x:F(float(x)),s['inverse_lapse_control'])))
        if len(g.co)!=3 or len(g.qc)!=len(g.qt)-10 or len(g.jc)!=len(g.jt)-10:raise ValueError('Retained polynomial schema differs')
        actual,outerP=true_coefficients(g,cfg)
        differences=[max(abs(v[0]-w),abs(v[1]-w)) for v,w in zip(actual,g.co,strict=True)]
        delta=[sum((F(math.factorial(k),math.factorial(k-i))*d/(1-c)**i
            for k,d in zip((5,6,7),differences,strict=True)),F(0)) for i in range(3)]
        report.update(fixed_dyadic_parameters=[str(a),str(b),str(c)],state=got,
            true_coefficient_intervals=[enclosure(v) for v in actual],
            coefficient_difference_bounds=[exact_scalar(x) for x in differences],
            uniform_q_derivative_error_bounds=[exact_scalar(x) for x in delta],
            true_shoulder_end=cfg['true_shoulder_end'],proof_parent=cfg['proof_parent'])
        B=F(cfg['B']);shoulder_tv=F(cfg['shoulder_variation_lower'])
        knots=sorted(set(g.qt+g.jt));splits=cfg['subdivisions']
        intervals=[(F(0),c)]+[(l+(r-l)*F(i,splits),l+(r-l)*F(i+1,splits))
            for l,r in zip(knots[:-1],knots[1:]) for i in range(splits)]
        worst_upper=None;worst_lower=None;smallest_q=None;smallest_j=None;largest_delta_K=F(0)
        for left,right in intervals:
            width=right-left;x=[left,width];q=qpoly(g,left,right)
            qx=scale(deriv(q),1/width);qxx=scale(deriv(qx),1/width)
            j=jpoly(g,left,right);jx=scale(deriv(j),1/width)
            Kq=scale(add(mul(q,add(qx,mul(x,qxx))),scale(mul(x,mul(qx,qx)),-1)),4)
            D=mul(q,add(q,scale(mul(x,qx),-2)))
            K=add(mul(j,Kq),scale(mul(D,jx),-1))
            kmin,kmax=hull(K);ql,qh=hull(q);jl,jh=hull(j)
            d0,d1,d2=(F(0),F(0),F(0)) if right<=c else delta
            Q0,Q1,Q2=absbound(q),absbound(qx),absbound(qxx);X=right
            dKq=4*(d0*(Q1+X*Q2)+(Q0+d0)*(d1+X*d2)+X*d1*(2*Q1+d1))
            dD=d0*(2*Q0+d0)+2*X*(d0*Q1+(Q0+d0)*d1)
            dK=absbound(j)*dKq+absbound(jx)*dD
            if ql-d0<=0 or jl<=0:raise ValueError('True q or retained j positivity unresolved')
            pl=sqrt_interval(left)[0]/(qh+d0);pu=sqrt_interval(right)[1]/(ql-d0)
            distance=max(F(0),pl-outerP[1],outerP[0]-pu)
            limit=min(B*B,B*(1+B*(shoulder_tv+distance))/pu)
            excess_upper=kmax+dK-limit;excess_lower=-B*B-(kmin-dK)
            item=dict(x=enclosure((left,right)),q=enclosure((ql-d0,qh+d0)),j=enclosure((jl,jh)),
                P=enclosure((pl,pu)),true_K=enclosure((kmin-dK,kmax+dK)),
                curvature_perturbation=exact_scalar(dK),mean_K_upper=exact_scalar(limit),
                upper_excess=exact_scalar(excess_upper),lower_excess=exact_scalar(excess_lower),
                passes=bool(excess_upper<=0 and excess_lower<=0))
            cells.append(item)
            if worst_upper is None or excess_upper>worst_upper:
                worst_upper=excess_upper;worst_cell=[float(left),float(right)]
            worst_lower=excess_lower if worst_lower is None else max(worst_lower,excess_lower)
            smallest_q=ql-d0 if smallest_q is None else min(smallest_q,ql-d0)
            smallest_j=jl if smallest_j is None else min(smallest_j,jl)
            largest_delta_K=max(largest_delta_K,dK)
        report.update(cells=len(cells),pass_cells=sum(v['passes'] for v in cells),worst_upper_cell=worst_cell,
            maximum_upper_excess=exact_scalar(worst_upper),maximum_lower_excess=exact_scalar(worst_lower),
            positive_q_lower=exact_scalar(smallest_q),positive_j_lower=exact_scalar(smallest_j),
            maximum_K_transfer_error=exact_scalar(largest_delta_K),
            passed=all(v['passes'] for v in cells),
            scope='Exact rational interval transfer from the already certified true scalar shoulder jet, over every radius including the entire unchanged core. It preserves the fixed q-spline and reciprocal-lapse coefficients and defines the three outer coefficients from the true endpoint. This is a new true metric, not a refinement certificate for the old dyadic metric or for any position. No analytic Cartesian shoulder transfer, isometry or reach is asserted.')
        path=out/'true-shoulder-reciprocal-metric-cells.json';path.write_text(json.dumps(cells,allow_nan=False)+'\n')
        report['certificate']=record(path);report['status']='true_scalar_transfer_complete'
    finally:
        save();print('TRUE_RECIPROCAL_TRANSFER_RESULT',json.dumps(report,allow_nan=False),flush=True)
if __name__=='__main__':main()

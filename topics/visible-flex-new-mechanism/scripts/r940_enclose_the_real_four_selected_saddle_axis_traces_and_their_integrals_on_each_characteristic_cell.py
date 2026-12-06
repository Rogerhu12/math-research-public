"""Enclose each prescribed incoming characteristic trace and its cumulative displacement."""
import math
import sys
from fractions import Fraction
from pathlib import Path
from flint import arb,ctx
import numpy as np

ctx.prec=112
def num(x):
    q=Fraction(x);return arb(q.numerator)/q.denominator

def shape(t):
    if t<=0:return arb(0)
    if t>=1:return arb(1)
    t=num(t)
    return 1/(1+(1/t-1/(1-t)).exp())

def outer(z):
    lo=math.nextafter(float(z.lower()),-math.inf);hi=math.nextafter(float(z.upper()),math.inf)
    if not math.isfinite(lo+hi):raise ValueError(z)
    return lo,hi

def main(controls,n,prefix,count,scale):
    rows=[line.split() for line in Path(controls).read_text().splitlines()[1:] if line.strip()]
    pars=[[num(v) for v in row] for row in rows];scale=num(scale)
    # A monotone step is shared across all four signed input traces.
    acc=[arb(0) for j in range(4)]
    allrows=[[] for j in range(4)]
    sub=12
    shape_args=[(Fraction(row[0]),Fraction(row[1])) for row in rows]
    table=[[shape((Fraction(k,n*sub)-a)/w) for k in range(count*sub+1)] for a,w in shape_args]
    for i in range(count):
        ar=[arb(0) for j in range(4)];sleft=list(acc)
        for m,row in enumerate(pars):
            lo=table[m][i*sub];hi=table[m][(i+1)*sub]
            band=lo.union(hi)
            agg=sum(table[m][i*sub+l].union(table[m][i*sub+l+1]) for l in range(sub))/(n*sub)
            for j,wt in enumerate(row[2:]):
                ar[j]+=scale*wt*band
                acc[j]+=scale*wt*agg
        for j in range(4):
            # Integral to an arbitrary point in this interval includes a partial
            # last interval, also for traces changing sign inside the interval.
            dr=(-sleft[j]-arb(0).union(arb(1)/n)*ar[j])
            allrows[j].append([*outer(dr),*outer(ar[j])])
    np.asarray(allrows,dtype='<f8').tofile(prefix)
if __name__=='__main__':main(sys.argv[1],int(sys.argv[2]),sys.argv[3],int(sys.argv[4]),sys.argv[5])

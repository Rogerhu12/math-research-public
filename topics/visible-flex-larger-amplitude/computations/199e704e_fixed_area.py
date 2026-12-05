"""Upper bound for half the target area using exact rational interval sums."""
import importlib,io,sys
from fractions import Fraction as Q
from pathlib import Path
from c9e73f4a_global_gram_packet import reference
construction=importlib.import_module('199e704e_construction_collar')
model=construction.Collar(Path(sys.argv[1]))
z=io.StringIO();reference(z,model.ch,model.f.c);z.seek(0)
def get():
    return tuple(Q(float(t)) for t in next(z).split())
def mul(x,y):
    vals=[a*b for a in x for b in y];return min(vals),max(vals)
upper=Q(0)
for _ in range(int(next(z))):
    l,r,w=[get() for _ in range(3)];c=[]
    for name in ('R','A'):
        if int(next(z))!=1:raise ValueError(name)
        k,n=map(int,next(z).split())
        if k!=0:raise ValueError('nonradial')
        c.append([get() for _ in range(n+1)])
    a=sum(mul(x,y)[1]/(i+j+1) for i,x in enumerate(c[0]) for j,y in enumerate(c[1]))
    if a<0:raise ArithmeticError('cell')
    upper+=a*w[1]
pi=Q.from_float(3.1415926535897936);rho=Q(model.ch.rho)
# The three marks have height 1e-8 and widths >=0.0006, so even their summed
# gradient norm is <= 3*5/(1e8*0.0006) = .00025.
area=2*pi*upper+pi*rho**2*(1+Q(1,4000)**2/2)
print('shoulder-upper',float(2*pi*upper),'hemisphere-upper',float(area),'ceil_12',-(-area*10**12//1))

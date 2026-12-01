"""The all-frequency tail of the free ordinary volume on the complete physical root collar."""
from hashlib import sha256
from pathlib import Path
from copy import copy
from importlib.util import spec_from_file_location,module_from_spec
import json,sys
here=Path(__file__).resolve();source=here.with_name('astra-fa7bea82-physical-free-collar-body.py')
spec=spec_from_file_location('free_body',source);F=module_from_spec(spec);spec.loader.exec_module(F)
from flint import arb,acb
from fractions import Fraction as Q
q=F.exact;K=F.K;C=F.C;O=F.O
N=K.N;n=arb(N);g=F.g;bg=F.bg
gamma=q(Q(1,2**17));xi=acb(arb(0,gamma),arb(0,gamma))
# The exact free first correction enters with one input reciprocal.
for key in ('w1a','w1b'):
    g[key]=g[key].scale(xi);g['D'][key]=g['D'][key].scale(xi)
x,y,t=g['Xp'].value,g['y'].value,g['T'].value
det=(x*x+t*y*y).reciprocal()
diagonal,upper,lower=[v.cap() for v in (x*det,y*t*det,y*det)]
H=max((diagonal+lower/128).upper(),(diagonal+128*upper).upper())
assert H<q('1.01')
ps=(F.na.cap()+F.nb.cap()/128).upper();parts={}
for eps in (1,-1):
    amps=C.amplitudes(g,1,xi*xi,eps,bg['v'],bg['v_phi'],bg['eta'],F.null,F.null)
    for key,(a,b) in amps.items():
        parts[key]=max(parts.get(key,arb(0)),(a.cap()+b.cap()/128).upper())
rec=K.slab_bound(F.w,F.ji,parts)
assert min(rec[2].high)>=2
# Direct GIC twice-differentiated physical projection, true free Airy rows.
s=q(Q(1,512));p=q(Q(4,17))
interp=(H**2+H**3/n*(2/s+8*p/s**2)+H**4/n**2*(4/s**2+54*p/s**3+256/(17*s**4)))
profile=q(Q(18,25))*q(Q(9,5))*arb(2).sqrt()/(1-1/(n*gamma))
local=profile*ps*interp**q(Q(5,6))*n**q(Q(-1,6))*(1+1/n**2)**q(Q(2,3))
# The complete independent GNF mean is the original adjoint triple.
mt=sum((w.cap()*parts[key] for w,key in zip(F.adj,('Fg','Fh','Fw'))),arb(0))
mt*=abs(2*F.w.beta*F.w.m)
assert mt>=0
# The contour IBP acts only on analytic amplitudes and the exact free phase
# symbol. The vibrating two-reference solution stays on the true real circle.
point=512*mt*n**q(Q(5,2))*(1+n**-2)**q(Q(2,3))*(H*64/s/n)**64
mean=(2*(1+q(Q(2**20+1,122)))).sqrt()*point
ng=(1+q('.032955845')**2).sqrt()*F.lf*F.r1/n**q(Q(1,3))
# These are alternative full receivers of three separate disjoint source types.
pieces=[F.d*ng*F.pre*local,F.d*ng*F.post*(rec[0]+rec[1]),F.d*ng*F.post*mean]
print(json.dumps(dict(N=N,H=F.up(H),free_local_weighted_symbol=F.up(ps),
    mean_weighted_symbol=F.up(mt),postJ_minimum_primitives=min(rec[2].high),
    whole_initial_source_infinity=F.up(local),normalized=[F.up(v) for v in pieces],
    total=F.up(sum(pieces,arb(0))),source_sha256=sha256(source.read_bytes()).hexdigest()),sort_keys=True),flush=True)


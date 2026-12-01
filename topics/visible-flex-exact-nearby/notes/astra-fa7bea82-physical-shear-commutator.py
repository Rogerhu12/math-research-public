"""Receive every sign, output, and original input of the R281 true-density commutator."""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as Q
from functools import lru_cache
import json, gzip, subprocess, sys
from flint import acb,arb

here=Path(__file__).resolve()
assert len(sys.argv)==3 and sha256(Path(sys.argv[2]).read_bytes()).hexdigest()=='9cc40a45fc36744b700b4bd0f61532e4f19dd69be367b59d89af67c9a8c3e0e7'
short_source=here.with_name('astra-fa7bea82-physical-cayley-shear.py')
raw=short_source.read_bytes()
assert sha256(raw).hexdigest()=='89742e365906e0c41d13cea19540b4f05944af85687f66b887e48ec88fbae8e6'
model={'__file__':str(short_source)}
exec(compile(raw[:raw.index(b'cuts = [97,')],str(short_source),'exec'),model)
ctx,pi,rho,nu,exact,upper,signed_shear=[model[k] for k in ('ctx','pi','rho','nu','exact','upper','signed_shear')]
original_short=here.with_name('astra-fa7bea82-physical-free-waist-input.py')
raw=original_short.read_bytes()
assert sha256(raw).hexdigest()=='0bc4c557f329d373a23252d599540259ddd434065d709991c41fb82e3c10eb63'
old={'__file__':str(original_short)}
exec(compile(raw[:raw.index(b'thresholds = [97,')],str(original_short),'exec'),old)
ctx.prec=192
K=16384
last=2**21
q=exact
E=q('.0000002211')
s=q('1.013')
gstar=q('1.275676')
ngamma=q('12.786868')
small=q(Q(1,32))
M=2048

# Construct all nodes of the admitted IL trial. The demodulated array is periodic.
topic=here.parents[1];repo=topic.parents[1]
manifest_raw=(topic/'notes/2026-11-27-inverse-density-lift-inputs.json').read_bytes()
assert sha256(manifest_raw).hexdigest()=='eca231e77b0248c5585c751c157f82fc6d86985bb4fd24722bc51c9029b71a1d'
manifest=json.loads(manifest_raw)
def native(role):
    h=next(x for x in manifest['historical_inputs'] if x['role']==role)
    data=subprocess.check_output(['git','show',h['commit']+':'+h['path']],cwd=repo)
    assert (len(data),sha256(data).hexdigest())==(h['bytes'],h['sha256'])
    return json.loads(gzip.decompress(data))
coeff=native('terminal_cover_native')['exact_terminal_phase_state'][1]
post=native('K_native')
cs=[[q(x) for x in post['exact_postcomposition_'+name+'_coefficients']] for name in ('sine','cosine')]
poly=[acb(0)]*M
for j,z in enumerate(coeff,-64):poly[j%M]=acb(*map(q,z))
delta=[]
for l,w in enumerate(acb.dft(poly,inverse=True)):
    y=arb.pi()*l/(2*M); a=w.real*M+y; z=acb(0,4*a).exp(); powz=z; d=w.real*M
    for a1,b1 in zip(*cs):d+=a1*powz.imag+b1*powz.real;powz*=z
    delta.append(d)

@lru_cache(None)
def shear(j):
    return signed_shear(max(97,j))
def upper_ratios(j,gj):
    t=nu/(4*j);sn,co=(pi*j*rho+t.atan()-pi/4).sin_cos()
    return (1/(4*j*(1+t*t).sqrt()*abs(sn+gj*co))).upper()
def finite_g(j):
    if j<=1023:return upper_ratios(j,shear(j))
    t=nu/(4*j);sn,co=(pi*j*rho+t.atan()-pi/4).sin_cos()
    den=4*j*(1+t*t).sqrt()*(abs(sn).lower()-abs(shear(j)).upper()*abs(co).upper())
    if den>32:return (1/den).upper()
    return upper_ratios(j,shear(j))
gs={j:finite_g(j) for j in range(97,K+1)}
direct=[j for j in gs if j<=1023 or gs[j]>small]
ng=max(4*j*g for j,g in gs.items())
ngg=max(4*j*g*abs(shear(j)).upper() for j,g in gs.items())
n2gg=max((4*j)**2*g*abs(shear(j)).upper() for j,g in gs.items())
actual_difference=s*E*(ngamma*ng+256*ngg+q('1.0251')*n2gg)
# Full trial far complementary series. It also covers the cuts of every rectangular regular block.
def geometric(z):
    t=z.exp();return 1/(1-t),t/(1-t)**2,t*(1+t)/(1-t)**3
def poly2(A,B,z):
    e,f,h=geometric(z)
    return A*A*e+2*A*B*f+B*B*h
sf=ngamma*gstar*(2*K*(-q('.8')*80).exp()*poly2(q('2.05')+q(81)/97,q(1)/97,-q('.8'))).sqrt()

# The positive Gram diagonal plus its off diagonal Schur row sums on disjoint direct inputs.
# Upper interval rows in prime arrays are only for operator majorization, not signed output data.
matrix={}
hs=arb(0)
for k in direct:
    radius=(k+19)//20+80
    N=M if k>2500 else 512
    D=acb.dft([acb(0,4*k*v).exp() for v in delta[::M//N]])
    alias=2*(-q('.4')*(N-radius-q('.05')*k)).exp()/(1-(-q('.4')*N).exp())
    assert alias<q('1e-18')
    col=[]
    for j in range(max(1,k-radius),k+radius+1):
        if j==k:continue
        v=(4*j*abs(shear(j)-shear(k))*gs[k]*(abs(D[(j-k)%N]/N)+alias)).upper()
        if v:
            col.append((j,v));hs+=v*v
    matrix[k]=col
# Schur applied to the nonnegative Gram, with positive bounds as trial column weights.
def gram_schur():
    weights={k:arb(1) for k in matrix}
    scores=[]
    for it in range(4):
        summed={}
        for k,col in matrix.items():
            for j,a in col:summed[j]=summed.get(j,0)+a*weights[k]
        nxt={k:sum(a*summed[j] for j,a in col) for k,col in matrix.items()}
        scores.append(max((nxt[k]/weights[k]).upper() for k in matrix).sqrt())
        normalized=max(z.upper() for z in nxt.values())
        weights={k:(z/normalized).upper()+q('1e-12') for k,z in nxt.items()}
    return min(scores)
direct_cost=min(hs.sqrt(),gram_schur())

@lru_cache(None)
def interval_gamma(a,b):
    if b<=K+1150:
        out=shear(a)
        for j in range(a+1,b+1):out=out.union(shear(j))
        return out
    # New geometric cells for the signed multiplier difference. No previous finite/tail
    # inventory is rerun. The R271 analytic signed-coefficient formula applies to every cell.
    a=max(97,a)
    out=None
    while a<=b:
        c=min(b,a+max(1,a//256)-1)
        z=old['short_coefficients'](a,c)[1][-1].real
        out=z if out is None else out.union(z)
        a=c+1
    return out
def variation(a,b,lo,hi):
    inner,outer=interval_gamma(a,b),interval_gamma(lo,hi)
    center=(inner.lower()+inner.upper())/2
    return (abs(inner-center)+abs(outer-center)).upper()
def overlap_norm(costs):
    # Sum positive half-open events exactly as rational binary64 uppers.
    ev={}
    for lo,hi,v in costs:
        u=Q(upper(v))**2
        ev[lo]=ev.get(lo,Q(0))+u
        ev[hi+1]=ev.get(hi+1,Q(0))-u
    total=best=Q(0)
    for j in sorted(ev):
        total+=ev[j];best=max(best,total)
    assert total==0
    return q(best).sqrt()
regular=[];a=1024
while a<=K:
    b=min(K,a+max(1,a//20)-1)
    lo=max(1,19*a//20-80);hi=(21*b+19)//20+80
    supp=[j for j in range(a,b+1) if j not in matrix]
    if supp:regular.append((lo,hi,s*variation(a,b,lo,hi)*max(4*j*gs[j] for j in supp)))
    a=b+1
reg=overlap_norm(regular)
finite=(direct_cost**2+reg**2).sqrt()+sf+actual_difference

# True (unapproximated) contour on the whole large input. The IL trial has
# slope deviation <.026 at 1/256; the phase difference is at most E there.
# Thus k coefficient growth is bounded by (.026+256E) k /64.
w=(q('.04')-q('.026')-256*E)/64
e0=2*(-2*w*(K+1)-q(3200)/64).exp()/(1-(-2*w).exp())
large_far=ngamma*gstar*(e0*poly2(q('2.04')+q(1601)/(K+1),q(1)/(K+1),-q(1)/32)).sqrt()
large=[];a=K+1
while a<last:
    b=min(last-1,a+max(1,a//20)-1)
    if a<=2**20:b=min(b,2**20)
    lo=max(1,24*a//25-1600);hi=(26*b+24)//25+1600
    gj=interval_gamma(a,b)
    sg=abs(gj).upper()
    if a<=2**20:
        base=1/(1/q('.573')-(1+(nu/(4*a))**2).sqrt()*q('15182.993')/(4*a))
    else:base=gstar
    # A new bound on the density-weighted kernel of this geometric block: use
    # the actual common reciprocal weight before the gamma-difference variation.
    weighted=arb(0)
    for k in range(a,b+1):
        t=nu/(4*k)
        sn,co=(pi*k*rho+t.atan()-pi/4).sin_cos()
        v=(1+t*t).sqrt()*abs(sn+gj*co)
        cap=4*k*base
        if v>0:cap=min(cap.upper(),(1/v).upper())
        weighted=max(weighted,cap)
    large.append((lo,hi,s*variation(a,b,lo,hi)*weighted))
    a=b+1
large_near=overlap_norm(large)
# dyadic input blocks [a,2a); beyond last their near outputs have j>=.95a
# and j<2.1a, so each output sees at most three blocks.
infinite=(3*arb(1)).sqrt()*s*8*last*gstar*q('47.341')/(16*last**2)*(1+1/q('.95')**2)
high=(large_near**2+infinite**2).sqrt()+large_far
allcost=(finite**2+high**2).sqrt()
stats=dict(finite_K=K,analytic_dyadic_from=last,direct_labels=len(direct),direct_high=[j for j in direct if j>1023],
         regular_blocks=len(regular),high_blocks=len(large),bounds={k:upper(v) for k,v in
         dict(finite_raw_ng=ng,finite_true_minus_trial=actual_difference,direct_hs=hs.sqrt(),direct=direct_cost,
              finite_far=sf,regular=reg,finite=finite,large_far=large_far,large_near=large_near,
              infinite=infinite,high=high,commutator=allcost,coordinate_and_trial=q('.303330096')+q('1.109601')*allcost).items()})
print(json.dumps(stats,separators=(',',':'),sort_keys=True,allow_nan=False))

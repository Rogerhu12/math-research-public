"""Admit the original inverse lift and receive the actual low read of the two-density shear commutator."""
import gzip
import hashlib
import json
import sys
from fractions import Fraction
from pathlib import Path
from flint import acb, acb_mat, arb, ctx

def sha(b):
    return hashlib.sha256(b).hexdigest()

def checked(path, sig):
    data = path.read_bytes()
    assert sha(data) == sig
    return data

def upper(x):
    return str(Fraction(int((x.upper() * (1 << 100)).ceil().unique_fmpz()), 1 << 100))

short = Path(sys.argv[2]) / 'astra-fa7bea82-physical-cayley-shear.py'
model = {'__file__': str(short)}
raw = checked(short, '89742e365906e0c41d13cea19540b4f05944af85687f66b887e48ec88fbae8e6')
exec(compile(raw[:raw.index(b'cuts = [97,')], str(short), 'exec'), model)
ctx.prec = 192
w = Path(sys.argv[3])
q, pi, rho, nu = [model[k] for k in ('exact','pi','rho','nu')]
N, r, J, K, T = 512, 96, 144, 224, 2048
special = {99,110,150,190,230,321,361,401,441,652,692,732,983,1023,1314,1645,1936}
E, s, g, gamma, whole = map(q, ['.0000002211','1.013','1.275676','.032955845','.148661998'])
gap = 1-q('.026')-256*E
term = checked(w/'four-natural/original-terminal-cover.gz','d2e9f2479dc677694c8e84945ac1787f6a5366446d4fd30eac5b3c3008ecc1ae')
post = checked(w/'source/topics/visible-flex-exact-nearby/notes/phase_small_consumers_ci/run-43586895661-1/consumers/post48.json.gz','a44d6a6b2d0bad07d60e323142fd266b8dd91a645afa9d306fe22c8794a84f60')
phase = json.loads(gzip.decompress(term))['exact_terminal_phase_state'][1]
post = json.loads(gzip.decompress(post))
cs = [[q(x) for x in post['exact_postcomposition_'+name+'_coefficients']] for name in ('sine','cosine')]
assert len(phase)==129 and len(cs[0])==len(cs[1])==48
poly = [acb(0)]*N
for j,z in enumerate(phase,-64):
    poly[j%N]=acb(*map(q,z))
delta=[]
for l,wv in enumerate(acb.dft(poly,inverse=True)):
    a=wv.real*N+pi*l/(2*N)
    d=wv.real*N
    z=acb(0,4*a).exp()
    pw=z
    for sn,cn in zip(*cs,strict=True):
        d+=sn*pw.imag+cn*pw.real
        pw*=z
    delta.append(d)
st={j:model['signed_shear'](j) for j in range(97,T+1)}
def shear(j):
    return st[max(j,97)]
def gj(j):
    if j>2240:return g
    if j not in special:return q(Fraction(1,32))
    t=nu/(4*j)
    sn,co=(pi*j*rho+t.atan()-pi/4).sin_cos()
    return (1/(4*j*(1+t*t).sqrt()*abs(sn+shear(j)*co))).upper()
weights={k:gj(k) for k in range(97,T+1)}
H=acb_mat(J,K-96)
C=acb_mat(r,J)
for k in range(1,K+1):
    coeff=acb.dft([acb(0,4*k*val).exp() for val in delta])
    alias=2*(-q('.4')*(N-max(k-1,abs(J-k))-q('.05')*k)).exp()/(1-(-q('.4')*N).exp())
    disk=acb(arb(0,alias.upper()),arb(0,alias.upper()))
    for j in range(1,J+1):
        z=coeff[(j-k)%N]/N+disk
        if k<=r:C[k-1,j-1]=z.conjugate()*(1+(37/q(4*k))**2).sqrt()
        if k>=97 and j!=k and (j>97 or k>97):
            H[j-1,k-97]=4*j*(shear(j)-shear(k))*weights[k]*z
A=C*H
finite=[0,0]
for k in range(97,K+1):
    n=sum(abs(A[i,k-97])**2 for i in range(r))
    finite[0]+=n
    if k not in special:finite[1]+=n
# True minus finite part through K, true finite rows on the remaining inputs.
# Each contribution is tracked both as an output and as its physical primitive.
dist=[[arb(0) for _ in range(2)] for _ in range(2)]
errbase=[(4*k*E*(-(gap*k)/64).exp()).upper() for k in range(T+1)]
ratio=(-q('.38')).exp()
for j in range(1,J+1):
    errfac=(q(j)/64).exp()
    modeltail=(-q('.4')*(q('.95')*(K+1)-j)).exp()
    for k in range(97,T+1):
        a=min((4*k*E).upper(),(errfac*errbase[k]).upper())
        if k>K:
            a+=modeltail
            modeltail*=ratio
        if k==j or (k==97 and j<=97):continue
        b=(abs(shear(j)-shear(k))*weights[k]*a)**2
        for h in ([0] if k in special else [0,1]):
            dist[h][0]+=(4*j)**2*b
            dist[h][1]+=b
# Original true analytic tail (the finite auxiliary input is gone on these columns).
tail=(2*gamma*g)**2*(-(gap*(T+1)-J)/32).exp()/(1-(-gap/32).exp())
tail0=sum((4*j)**2 for j in range(1,J+1))*tail
tail1=J*tail
couter=s*E*q((4*r)**2+37**2).sqrt()
chead=(r*(-q('.8')*(J+1-q('1.05')*r)).exp()/(1-(-q('.8')).exp())).sqrt()*(1+(q(37)/4)**2).sqrt()
results={}
for h,name in enumerate(('all','off17')):
    finite_cost=finite[h].sqrt()
    incoming=s*((dist[h][0]+tail0)+37**2*(dist[h][1]+tail1)).sqrt()
    # The finite trial term (including its true multiplier) and its finite-input
    # error are added by triangle; all finite-input and true-tail errors are
    # already combined in the same Hilbert-Schmidt norm above.
    total=finite_cost+incoming+(couter+chead)*whole
    results[name]={k:upper(v) for k,v in dict(signed_HS=finite_cost,inner=incoming,outer=(couter+chead)*whole,total=total).items()}
data={'source':sha(Path(__file__).read_bytes()),'shape':[r,J,K,T,N],'bounds':results}
print(json.dumps(data,sort_keys=True,separators=(',',':')))

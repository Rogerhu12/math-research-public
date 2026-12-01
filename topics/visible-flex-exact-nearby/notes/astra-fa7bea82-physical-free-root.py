"""R265 complete two-row free negative profile matched in the original physical root traces."""
from pathlib import Path
from fractions import Fraction as Q
from hashlib import sha256
from types import SimpleNamespace
from math import nextafter,inf
from flint import arb,acb,ctx
import argparse,gc,gzip,json,subprocess,sys
TOPIC=Path(__file__).resolve().parents[1];repo=TOPIC.parents[1];sys.path.insert(0,str(TOPIC/'scripts'))
from fourfold_codazzi_true_characteristic_seed_admission import admit
from fourfold_codazzi_true_characteristic_root_input import required_stages,signed_series
import fourfold_codazzi_collar_genuine_nonlocal_owner as O
import fourfold_codazzi_correlated_collar_reference as ref
from fourfold_codazzi_physical_shifted_circle_backend import Column
from fourfold_codazzi_collar_signed_laurent_enclosure import Field,WIDTH,DEGREE
from fourfold_codazzi_signed_density_transport_arithmetic import exact
ctx.prec=256;ctx.cap=12
c,arr,major,bounds,old,ids=O.original_inputs(SimpleNamespace(repo=repo));bg=O.physical_background(c,bounds,arb(0));assert bg['K']==0
b=O.Backend(97,97,1);w0=O.Words(b,**bg,m=b.real_ball(b.coeff_Pi(bg['v'])));circle=dict(slab=0,original_sha=O.ORIGINAL,root=list(O.ROOT),cut=str(O.CUT),JCR=O.JCR);j0=O.SameCircleJCR(b,w0,circle)
def field(key,r=0,th=0):
 p=arr[key][r]
 for _ in range(th):p=p.theta()
 return Field(p.lo,p.c)
da=-field('a0',1);a1=-field('w1a',1);gfree=field('w1b');dgfree=-field('w1b',1)-bg['d']*field('w1b',th=1);cc=field('Q').coeff(0).real
pot=ref.scaled_potential(c,97,None);v0=pot[0];vp=pot[1]/exact(ref.R);ga=gfree+v0;dg=dgfree+da.scale(v0)+cc*vp/3
Ai=arb(0).airy_ai();Bi=arb(0).airy_bi();Aip=arb(0).airy_ai(derivative=1);Bip=arb(0).airy_bi(derivative=1)

from math import factorial
from functools import lru_cache

def up(x):return nextafter(float(arb(x).upper()),inf)
def low(x):return nextafter(float(arb(x).lower()),-inf)
mu,U=da.separated_mean();mv,F=a1.separated_mean();m,W=gfree.separated_mean();mb,Z=dgfree.separated_mean()
# Means of the finite represented parts are used consistently; unknown analytic remainders remain in U,F,W,Z.
x=arb(0).union(arb(1)/388);x23=arb(0).union(arb(388)**(-exact(Q(2,3))));xa=x23*x23;xx=x*x
bta=arb(0,100*arb(388)**(-exact(Q(4,3))));Y=Ai+bta*Bi;Yt=Aip+bta*Bip
c0=cc;A=mu+mv*x;W0=m+v0;bfree=mb-m*A;bgen=mb+v0*mu+c0*vp/3-W0*(A-c0*xx*v0*W0)
den=c0+xx*bfree;deng=c0+xx*bgen;assert abs(den).lower()>0 and abs(deng).lower()>0
# n² times change in the dimensionless derivative. The entire two-column map acts before the free fundamental.
fy=-(c0*x23*v0*W0)/den;ft=(c0*vp/3-x*v0*mv)/den;d2=fy*Y+ft*Yt
material= W.scale(-c0*v0*Y) # below the frequency powers are explicit
x13=arb(0).union(arb(388)**(-exact(Q(1,3))))
material=material-F.scale(x13*v0*Yt)+(U.scale(m)+F.scale(m*x)-Z).scale(xa*d2)
material=material+(w0.b0*W).scale(xa*d2);EH=W.scale(-d2)
# Each f_j is a signed field on the entire natural diagonal, with a uniform strip error.
# n^(4/3) first row change and second row change, on input (Y,Y').
lift_change=((abs(m)*xx*abs(fy),abs(v0)+abs(m)*xx*abs(ft)),(x23*abs(fy),x23*abs(ft)))
D=(sum(abs(v)**2 for rr in lift_change for v in rr)).sqrt()
G=exact('10.611')*exact('1.061')*(exact('.097')**2+exact('.022')**2).sqrt()/exact('1.1')
def read(c,p):return subprocess.check_output(['git','show',c+':'+p],cwd=repo)
def exact(q):q=Q(q);return arb(q.numerator)/q.denominator
def up(z):return nextafter(float(z.upper()),inf)
raw=(TOPIC/'notes/2026-11-27-inverse-density-lift-inputs.json').read_bytes();assert sha256(raw).hexdigest()=='eca231e77b0248c5585c751c157f82fc6d86985bb4fd24722bc51c9029b71a1d';manifest=json.loads(raw)
def native(role):
 s=next(z for z in manifest['historical_inputs'] if z['role']==role);b=read(s['commit'],s['path']);assert (len(b),sha256(b).hexdigest())==(s['bytes'],s['sha256']);return json.loads(gzip.decompress(b))
terminal=native('terminal_cover_native')['exact_terminal_phase_state'][1];ks=native('K_native');sn,cn=[list(map(exact,ks[f'exact_postcomposition_{t}_coefficients'])) for t in ('sine','cosine')];M=4096;poly=[acb(0)]*M
for j,p in enumerate(terminal,-64):poly[j%M]=acb(*map(exact,p))
A=[w.real*M+arb.pi()*j/(2*M) for j,w in enumerate(acb.dft(poly,inverse=True))];grid=[]
for a in A:
 z=acb(0,4*a).exp();w=z;y=a
 for s,c in zip(sn,cn):y+=s*w.imag+c*w.real;w*=z
 grid.append(y)

NAT={};PI={};Hs=[32,64];danger={k:[arb(0) for j in range(97,1024)] for k in Hs};counts={k:0 for k in Hs}
rho=(arb(5831714953207175)+arb(5).sqrt())/21212218271020390;beta=exact('18.478324305027005').union(exact('18.478338742519616'));ej=[(arb(j)/64).exp() for j in range(97,1024)];Mgrid=len(grid)
for k in range(97,2241):
    chord=2*abs((arb.pi()*k*rho+(beta/(2*k)).atan()-arb.pi()/4).sin());assert chord>0
    g=min((1/(2*k*chord)).upper(),exact('.573').upper());selected=[d for d in Hs if g>exact(Q(1,d))]
    if not selected:continue
    FFT=acb.dft([acb(0,4*k*y).exp() for y in grid]);e=2*((-Mgrid+exact('1.026')*k)/64).exp()/(1-(-arb(Mgrid)/64).exp())
    for d in selected:counts[d]+=1
    for j in range(97,1024):
        v=(g*(abs(FFT[j]/Mgrid)+ej[j-97]*e))**2
        for d in selected:danger[d][j-97]+=v
assert counts=={32:15,64:37}

@lru_cache(None)
def L(n):return (1+arb(16*n*n)).sqrt()
@lru_cache(None)
def Wt(j,t):return arb(4*j)**(-exact(t))
@lru_cache(None)
def gain(k,s):return L(k)**(-exact(s))

def money(f,t,s,m,receiver):
    # The complete physical insertion projection removes k=0 only. Absolute lag synthesis keeps all other output signs.
    C=f.error;assert C>=0;N=4*m;factors=(1+arb(1)/N**2)**exact(Q(2,3))
    rem_series=sum(((-arb(j)/128).exp()*(1+4*arb(j))**2 for j in range(1,8193)),arb(0))
    ratio=(-arb(1)/128).exp()*((1+4*arb(8194))/(1+4*arb(8193)))**2
    rem_series+=(-arb(8193)/128).exp()*(1+4*arb(8193))**2/(1-ratio)
    rt=(arb(2).sqrt()*C*(1+2*rem_series)*factors*arb(N)**exact(Q(4,3)-t-s)).upper()
    # Uniform true-natural infinite tail beyond the maximum printed kernel range.
    def inner(a,b,how):
        total=arb(0);r=[]
        for h,z in enumerate(f.p,f.lo):
            # f is conjugated for the other sign, hence this same sum over h covers BOTH input signs.
            # If the reflected shifted rays can cross zero, bound the two colliding inputs by sqrt(2).
            cf=abs(z).upper()*(arb(2).sqrt() if abs(h)>=a else 1)
            if not cf:continue
            js=range(a,(max(a,2*abs(h)+4)+1 if b is None else b+1))
            if how=='nom':
                v=max((L(j)**exact(Q(4,3))*Wt(j,t)*max((gain(k,s) for k in (j+h,j-h) if k),default=0) for j in js),default=arb(0))
            elif how=='primitive':
                v=max((arb(4*j)*Wt(j,t)*max((gain(k,s) for k in (j+h,j-h) if k),default=0) for j in js),default=arb(0))
            else:
                v=sum(((arb(4*j)*Wt(j,t)*max((gain(k,s) for k in (j+h,j-h) if k),default=0))**2*danger[how][j-97] for j in js),arb(0)).sqrt()
            total+=cf*v
        return total.upper()
    # For j>=2|h|+4 the functions j^(4/3-t)/Lambda_{j+-h}^s and j^(1-t)/Lambda_{j+-h}^s decrease for these two rows.
    nat=inner(m,None,'nom');pi=inner(m,1023,'primitive');high=inner(1024,None,'nom');err=exact('.001478195413789')+exact('.000734476777421')
    bounds={d:(exact('10.611')*((inner(m,1023,d)**2+(pi*exact('1.013')/d)**2).sqrt()+err*pi)+G*high).upper() for d in Hs}
    return dict(natural=up(receiver*(nat+rt)),primitive=up(receiver*pi),right=up(receiver*(min(G*nat,*bounds.values())+G*rt)),strip=up(rt))

# B P(F e_n) also has the independent scalar mean before the outer multiplier. Pay the real rank for all j.
# exp-shift coefficient below degree 128, plus its separate whole strip error. For all larger inputs only that error remains.
rank=sum((((abs(W.coeff(-j))+W.error*(-arb(j)/128).exp())*abs(d2)*Wt(j,Q(13,6))*L(j)**exact(Q(4,3))).upper())**2 for j in range(97,129))
# The reflected partners can add into one fixed physical field: triangle on that input pair costs sqrt(2).
cn=(abs(d2)*W.error*(-arb(129)/128).exp()*Wt(129,Q(13,6))*L(129)**exact(Q(4,3))).upper();rank=(2*(rank+cn*cn/(1-(-arb(1)/64).exp()))).sqrt()*w0.b0.cap()
r1=exact('.571')*exact('4.394308');r2=exact('.571')*exact('7.83');print(json.dumps(dict(den=low(abs(den)),deng=low(abs(deng)),n2delta=up(abs(d2)),matrix=up(D),rank=up(r1*rank),direct=money(material,Q(5,6),Q(5,3),97,r1),even=money(EH,Q(13,6),Q(1),97,r2),counts=counts),sort_keys=True,allow_nan=False),flush=True)

"""Both physical root rows, signed retained labels and natural-head complements."""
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
ra0,da=da.separated_mean();ob0,nb0=w0.b0.separated_mean()
def up(v):return nextafter(float(v.upper()),inf)
def bnd(col,j,k):
 o,p=col.oscillatory,col.physical
 return (abs(o.coeff(k-j)+p.coeff(k)).upper()+o.error*(-exact(Q(abs(k-j),128))).exp()+p.error*(-exact(Q(abs(k),128))).exp()).upper()

def outer(z):
    z=acb(z)
    return [nextafter(float(z.real.lower()),-inf),up(z.real),nextafter(float(z.imag.lower()),-inf),up(z.imag)]

def as_ball(col,j,k):
    o,p=col.oscillatory,col.physical
    e=(o.error*(-exact(Q(abs(k-j),128))).exp()+p.error*(-exact(Q(abs(k),128))).exp()).upper()
    return o.coeff(k-j)+p.coeff(k)+acb(arb(0,e),arb(0,e))

signed_columns={}
def one(j,k):
 n=arb(4*j).union(arb(4*k));ni=1/n;bta=arb(0,100*arb(4*j)**exact(Q(-4,3)));Y=Ai+bta*Bi;Yt=Aip+bta*Bip
 w,J=O.bind_coefficients(w0,j0,j,k,1);b=w.b
 # All columns divided by n^(11/6), including both subtracted diagonal states.
 aa=n**exact(Q(-2,3))*Y;he=n**(-2)*Yt
 f=b.P(Column(ga.scale(he)))
 small=b.P(Column(da.scale(aa)+a1.scale(aa*ni)+dg.scale(he)-ga.scale(cc*v0*aa*ni**2)))
 small=b.add(small,b.scale(-1,b.T(nb0,Column(Field.scalar(aa)))),b.scale(-1,w.Bop(f)))
 diagonal=cc*Yt+(ra0-ob0)*aa
 small=b.add(small,b.scale(-1,w.L(Column(Field.scalar(diagonal*ni/acb(0,w.eta))))))
 col=J._signed_formula(small)
 out=[]
 for t in range(j,k+1):
  # Root R182 gain kappa=5 for |l|>=12; entire R230 pure odd root-state weight applied.
  rows=[(bnd(col,t,l)+bnd(col,t,-l))**2*(1+arb(16*l*l))**exact(Q(-2,3)) / (5 if l>=12 else 1) for l in range(1,97)]
  r=sum(rows).sqrt()*exact(Q(571,1000))*exact(Q(9446614,10**6));freq=arb(4*t)
  q=r*freq**exact(Q(17,6));nat=r*(1+freq**2)**exact(Q(2,3))*freq**exact(Q(11,6));out.append([up(q),up(nat)])
 if j==k and j in (97,98,99,100):
  # Unscaled natural-root columns, including signed low physical modes of both signs.
  gamma=arr['w1b'][0];idx=range(-96,97)
  odd={str(l):outer(as_ball(col,j,l)*n**exact(Q(11,6))) for l in idx if l}
  even={str(l):outer(gamma.c[l-j-gamma.lo]*n**exact(Q(-1,6))*Yt) if gamma.lo<=l-j<gamma.lo+len(gamma.c) else outer(0) for l in idx if l}
  signed_columns[j]=dict(odd=odd,even=even,independent_even_mean=0)
 return out

x=arb(4*8192);eta=abs(j0.eta).lower();I=arb(1)/4
cstar=(I*j0.c_weight.cap()/(eta*j0.D.lower())).upper();FF=w0.u.cap()*I/eta+j0.mean_source.cap()*cstar
J=I/eta+abs(j0.alpha)*(w0.v.cap()*j0.ainv.cap()*I*j0.a.cap()*FF+j0.iv.cap()*cstar)
L=w0.ell.cap()+abs(w0.c)*w0.vp.cap()*I*w0.u.cap();B=w0.b0.cap()+abs(w0.cB)*w0.vp.cap()*I*w0.v.cap()
Y=abs(Ai)+100*x**exact(Q(-4,3))*abs(Bi);Yt=abs(Aip)+100*x**exact(Q(-4,3))*abs(Bip)
aa=x**exact(Q(-2,3))*Y;hh=x**-2*Yt
lg=da.cap()*aa+a1.cap()*aa/x+dg.cap()*hh+ga.cap()*abs(cc*v0)*aa/x**2+nb0.cap()*aa+B*ga.cap()*hh+L*(abs(cc)*Yt+abs(ra0-ob0)*aa)/(x*eta)
C=J*lg*exact('.571')*exact('9.446614')*arb(2).sqrt()
# Each reflected input is a two-wave unit Hilbert vector. Splitting the final physical rows by sign can only decrease its L2 norm.
# Conjugate the one positive carrier to +i/512, recover up to |k|<=384, and handle its complex conjugate at -i/512.
rate=((1+arb(1)/8192)**exact(Q(19,3))*(-arb(1)/64).exp()).upper();assert rate<1
base=C*((1+arb(1)/x**2)**exact(Q(2,3)))*x**exact(Q(19,6))*(-exact(Q(8192-96,128))).exp()/(1-rate).sqrt()

TAIL=base.upper();assert TAIL<exact('6.74e-17')
# Reuse the already admitted original cubic-in-angle root stage while its signed data are resident.
gamma=arr['w1b'][0]
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--columns',type=Path,required=True);parser.add_argument('--admitted-odd-rows',type=Path);args=parser.parse_args()
rows={};j=97
if args.admitted_odd_rows:
    data=args.admitted_odd_rows.read_bytes();assert len(data)==434464
    assert sha256(data).hexdigest()=='a83613423f78828b55e83252ea7b66cc36c8e0d93ef5f08f369c60016742eaa7'
    rows={int(k):v for k,v in json.loads(data).items()}
    for j in (97,98,99,100):assert one(j,j)[0]==rows[j]
    j=8192
while j<=8191:
    k=j if j<=128 else min(224,7*j//6) if j<=224 else min(8191,2*j-1)
    rows.update(zip(range(j,k+1),one(j,k)));j=k+1
assert sorted(rows)==list(range(97,8192));del arr,c,major,bounds,old,ids;gc.collect()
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
def coef(k):return abs(gamma.c[k-gamma.lo]).upper() if gamma.lo<=k<gamma.lo+len(gamma.c) else arb(0)
jmax=96+max(-gamma.lo,gamma.lo+len(gamma.c)-1);assert jmax<1024
A0=arb(0).airy_ai(derivative=1);B0=arb(0).airy_bi(derivative=1);qs=[];bs=[]
for j in range(97,jmax+1):
 n=arb(4*j);a=abs(A0)+100*n**exact(Q(-4,3))*abs(B0)
 e=sum((coef(k-j)+coef(k+j))**2/(1+16*k*k) for k in range(1,97)).sqrt()
 qs.append((n**exact(Q(5,6))*a*e).upper());bs.append(((1+n*n)**exact(Q(2,3))*n**exact(Q(-1,6))*a*e).upper())

# The two channels here are separate upper bounds on the actual propagated WPL rows.
# The previous coefficient formulas included WPL in odd, and not yet in even.
fac=exact('.571')*exact('7.83');even={j:[fac*q,fac*b] for j,q,b in zip(range(97,jmax+1),qs,bs)}
G=exact('10.611')*exact('1.061')*(exact('.097')**2+exact('.022')**2).sqrt()/exact('1.1')
rho=(arb(5831714953207175)+arb(5).sqrt())/21212218271020390
beta=exact('18.478324305027005').union(exact('18.478338742519616'));D=256;M=len(grid);jmax=1023
cases={}
for m in (97,99,100,101):
    for name,values in (('odd',rows),('even',even)):
        nat=(sum(arb(b)**2 for j,(q,b) in values.items() if j>=m)+(TAIL**2 if name=='odd' else 0)).sqrt()
        hi=(sum(arb(b)**2 for j,(q,b) in values.items() if j>jmax)+(TAIL**2 if name=='odd' else 0))
        hi=arb(hi).sqrt();q=[arb(values.get(j,(0,0))[0]) if j>=m else arb(0) for j in range(97,jmax+1)]
        cases[name,m]=[nat,hi,q,sum(v*v for v in q).sqrt(),arb(0)]
ej=[(arb(j)/64).exp() for j in range(97,jmax+1)];count=0
for k in range(97,2241):
    chord=2*abs((arb.pi()*k*rho+(beta/(2*k)).atan()-arb.pi()/4).sin());assert chord>0
    g=min((1/(2*k*chord)).upper(),exact('.573').upper())
    if g<=exact(Q(1,D)):continue
    count+=1;F=acb.dft([acb(0,4*k*y).exp() for y in grid]);end=2*((-M+exact('1.026')*k)/64).exp()/(1-(-arb(M)/64).exp())
    a=[abs(F[j]/M)+end*e for j,e in zip(range(97,jmax+1),ej)]
    for case in cases.values():
        dot=sum(t*p for t,p in zip(case[2],a));case[4]+=(g*dot)**2
assert count==128
res={}
for (name,m),(nat,hi,q,qn,danger) in cases.items():
    norm=exact('10.611')*((danger+(qn*exact('1.013')/D)**2).sqrt()+(exact('.001478195413789')+exact('.000734476777421'))*qn)+G*hi
    res[name,str(m)]=dict(natural=up(nat),right=up(min(norm.upper(),(G*nat).upper())),primitive=up(qn))
records=json.dumps(dict(schema='R258 two complete original reflected root rows',columns=signed_columns),sort_keys=True,separators=(',',':')).encode();out=args.columns
with out.open('xb') as f,gzip.GzipFile(filename='',mode='wb',fileobj=f,mtime=0,compresslevel=9) as z:z.write(records)
assert gzip.decompress(out.read_bytes())==records
print(json.dumps(dict(complete=True,first_tail=up(TAIL),danger_count=count,directed={str(m):{name:res[name,str(m)] for name in ('odd','even')} for m in (97,99,100,101)},columns_sha256=sha256(records).hexdigest(),columns_bytes=len(records),gzip_sha256=sha256(out.read_bytes()).hexdigest(),gzip_bytes=out.stat().st_size),sort_keys=True,separators=(',',':')),flush=True)

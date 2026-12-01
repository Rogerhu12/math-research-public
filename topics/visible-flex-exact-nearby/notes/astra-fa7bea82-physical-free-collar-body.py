"""True root-collar free volume and separated physical source diagonal on the Cayley chart."""
from fractions import Fraction as F
from hashlib import sha256
from math import inf, nextafter
from pathlib import Path
from types import SimpleNamespace
import json,sys
from flint import acb,arb,ctx
here=Path(__file__).resolve();topic=here.parents[1]
sys.path.insert(0,str(topic/'scripts'))
import fourfold_codazzi_collar_genuine_nonlocal_owner as O
import fourfold_codazzi_collar_genuine_nonlocal_columns as C
import fourfold_codazzi_collar_laurent_receiver as W
from fourfold_codazzi_true_characteristic_root_input import radial_laurent
from fourfold_codazzi_collar_signed_laurent_enclosure import Field,angular_taylor
from fourfold_codazzi_physical_shifted_circle_backend import Column
from fourfold_codazzi_signed_density_transport_arithmetic import exact
from fourfold_codazzi_correlated_collar_reference import R
from importlib.util import spec_from_file_location,module_from_spec

def sha(x):return sha256(x).hexdigest()
def up(x):return nextafter(float(arb(x).upper()),inf)
def paid(path,ident):
    raw=Path(path).read_bytes();assert sha(raw)==ident
    return json.loads(raw)
cache=Path(sys.argv[1])
p271=paid(sys.argv[2],'6e9fb6ddad23c4f8bb86bacdad8fa15269dd4ce3b40cf3fc541886a2c6fea45a')
p281=paid(sys.argv[3],'c3e2d35315e6e2d370fb2bccaa6440f9fc76ad1377abf74457adb2b994d4b1f0')
p286=paid(sys.argv[4],'81676090107300c6d2a8e432ef0b18b894d86745b99e045e3f62462a1c5e08d7')
code=here.with_name('astra-fa7bea82-physical-infinite-cone.py')
assert sha(code.read_bytes())=='0869fc722de51c0fe85b5c39cbfae6b88f3107b15e4a0dca9ef0a8d063e9afbe'
spec=spec_from_file_location('prior_cone',code);K=module_from_spec(spec);spec.loader.exec_module(K)
def read(commit,path):return (cache/sha((commit+':'+path).encode())).read_bytes()
ctx.prec,ctx.cap=256,9
print('reading 112 original inputs',flush=True)
c,arr,major,raw,tail,outer,ids=O.receive(read)
assert len(ids)==112 and sha(O.canonical(ids))==O.ORIGINAL
print('original inputs admitted',flush=True)
bounds=O.original_majorants(read,ids)
length=F(O.ROOT[1])-O.CUT;d=exact(length)
rho=arb(0).union(d)
g=C.geometry(arr,major,rho)
def numerator(k):
    p=radial_laurent(raw[k],rho,0)
    return Field(p.lo,p.c,tail[O.WIDTH][k]*(rho.upper()/exact(outer))**len(raw[k]))
na,nb=map(numerator,('Nraw_a','Nraw_b'))
print('signed free numerator and phase admitted',flush=True)
bg=O.physical_background(c,bounds,rho)
base=O.Backend(97,97,1)
w=O.Words(base,**bg,m=base.real_ball(base.coeff_Pi(bg['v'])))
circle=dict(slab=0,original_sha=O.ORIGINAL,root=list(O.ROOT),cut=str(O.CUT),JCR=O.JCR)
ji=O.SameCircleJCR(base,w,circle)
adj=O.adjoint_mean.coefficient_rows(w,ji)
print('whole physical background and both inverse coefficients ready',flush=True)
zero=Field.scalar(0);null=(zero,zero)
r1=exact(p281['r1']);r2=exact(p281['r2']);r3=exact(p286['third'])
prims={1:r1,2:r2,3:r3}
lf=exact('10.611');pre=exact('.571')*exact('4.394308');post=exact('.571')*exact('7.83')
phase=g['chi'].separated_mean()[1];arg=g['T'].value.scale(1/exact(R))

def free_pair(t,n,lo):
    a=arb(0).airy_ai();ap=arb(0).airy_ai(derivative=1)
    scale=n**2*exact(R)**3;assert scale.upper()<1
    b=exact(p271['bounds'][str(max(int(k) for k in p271['bounds'] if int(k)<=lo))][1])
    ga=arb(0,b.upper())
    y=a+ga*arb(0).airy_bi();slope=(ap+ga*arb(0).airy_bi(derivative=1))*n**exact(F(2,3))*exact(R)
    coeff=[y,slope,arb(0)]
    for k in range(3,54):coeff.append(scale*coeff[k-3]/(k*(k-1)))
    radius=3*max(abs(y).upper(),abs(slope).upper())
    return angular_taylor(t,coeff,radius),angular_taylor(t,coeff,radius,1).scale(1/(exact(R)*n))

def finite_band(lo,hi):
    n=arb(4*lo).union(arb(4*hi));height,derivative=free_pair(arg,n,lo)
    words,inverses=zip(*(O.bind_coefficients(w,ji,lo,hi,sign) for sign in (1,-1)))
    inputs=[];local=[]
    for sign in (1,-1):
        wave=phase.scale(acb(0,sign)*n).exponential()
        aa,bb=wave*height,wave*derivative
        ss=na.scale(sign)*aa+nb*bb
        local.append(ss)
        amps=C.amplitudes(g,n,1/(n*n),sign,bg['v'],bg['v_phi'],bg['eta'],null,null)
        row={k:Column(a*aa+b*bb) for k,(a,b) in amps.items()}
        row['local']=Column(zero,mean_zero=True)
        inputs.append([row,row])
    f,m=O.paired_sources(inputs,words,inverses,adj,0)
    nf=O.receiver.band([[x] for x in f],lo,hi,F(2,3));me=O.receiver.scalar_band([[x] for x in m],lo,hi)
    fees=[]
    caps=[[abs(v.coeff(h)).upper() for h in range(-128,129)] for v in local]
    # Subtract the exact zeroth angular coefficient only. On the remaining
    # strip the unrepresented E-Pi(E) costs 2E. The full diagonals have |Pi(E)|<=E.
    err=max(v.error for v in local)
    sep=[row[:] for row in caps]
    q0=max(row[128] for row in caps)+err
    for row in sep:row[128]=arb(0)
    whole=W.band({True:(caps,err)},lo,hi,True)
    off=W.band({True:(sep,2*err)},lo,hi,True)
    diag=q0*W.max_weight(lo,hi,0,1)
    return whole,off,diag,nf,me

def scale_local(a,s):
    lag,splits=a
    return [x*s for x in lag],[[x*s,y*s*s] for x,y in splits]
def scale_row(a,s):
    return dict(head=[x*s for x in a['head']],splits=[[x*s,y*s*s] for x,y in a['splits']],
                physical_rank_squared=a['physical_rank_squared']*s*s)
def empty():return [W.zero(),W.zero(),arb(0),O.receiver.zero(),arb(0)]
def melt(z):
    return [W.full_cost(z[0]),W.full_cost(z[1]),z[2],O.receiver.full_cost(z[3]),z[4].sqrt()]
def category(j):return 0 if j<=1023 else 1 if j<=4096 else 2
if __name__=='__main__':
    print('original',O.ORIGINAL,'whole_collar',str(length),flush=True)
    bands=O.plan_bands();assert all(x[1]+1==y[0] for x,y in zip(bands,bands[1:]))
    groups={(p,k):empty() for p in prims for k in range(3)}
    for i,(lo,hi) in enumerate(bands):
        a,b,e,f,m=finite_band(lo,hi);k=category(lo);assert k==category(hi)
        for p in prims:
            # Weight on true natural input before the outgoing physical wave.
            fac=arb(4*(lo if p==1 else hi))**exact(F(p)-F(4,3))
            z=groups[p,k]
            z[0]=W.merge(z[0],scale_local(a,fac));z[1]=W.merge(z[1],scale_local(b,fac))
            z[2]=max(z[2],e*fac);z[3]=O.receiver.merge(z[3],scale_row(f,fac));z[4]+=m*fac**2
        if i%10==0:print('band',i,lo,hi,flush=True)
    sums=[arb(0)]*5;details=[]
    for k in range(3):
        by={p:[x*lr*d*lf*prims[p] for x,lr in zip(melt(groups[p,k]),[pre]*3+[post]*2)] for p in prims}
        best=[min(by[p][j].upper() for p in prims) for j in range(5)]
        sums=[x+y for x,y in zip(sums,best)];details.append([up(x) for x in best])
    print(json.dumps(dict(finite_fields=['local','local_offdiag','local_diag','postJ','mean'],
                       windows=details,finite=[up(x) for x in sums])),flush=True)


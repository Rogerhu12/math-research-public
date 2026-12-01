"""Receive the full propagated R265 root mismatch using the R281 third primitive."""
from pathlib import Path
from hashlib import sha256
import json,sys
from flint import arb,ctx
here=Path(__file__).resolve()
sha=lambda s:sha256(s).hexdigest()
modelsrc=here.with_name('astra-fa7bea82-physical-cayley-shear.py')
raw=modelsrc.read_bytes(); assert sha(raw)=='89742e365906e0c41d13cea19540b4f05944af85687f66b887e48ec88fbae8e6'
model={'__file__':str(modelsrc)}
exec(compile(raw[:raw.index(b'cuts = [97,')],str(modelsrc),'exec'),model)
q=model['exact'];gamma=model['signed_shear'];rho=model['rho'];pi=model['pi'];nu=model['nu'];up=model['upper']
def paid(path,digest):
    raw=Path(path).read_bytes();assert sha(raw)==digest
    return json.loads(raw)
gaps=paid(sys.argv[2],'2a457577aa77a29337659f693b7bd212293b07ff4a481653a45d82237c7ce4aa')
chart=paid(sys.argv[3],'c3e2d35315e6e2d370fb2bccaa6440f9fc76ad1377abf74457adb2b994d4b1f0')
# Put the reciprocal input weight in the actual twice-integrated composition.
freq=388;m0=q('.9749');dp=q('.162');ddp=q('23.073');g=q('1.275676');af=q('.839')
g3=max(1/(arb(32)*freq**2),g/(4*2241)**2)
for j in gaps['above_1_over_32_to_2240']:
    n=arb(4*j);t=nu/n
    sn,cs=(pi*j*rho+t.atan()-pi/4).sin_cos()
    g3=max(g3,1/(n**3*(1+t*t).sqrt()*abs(sn+gamma(j)*cs)))
r2=q(chart['r2']);r1=q(chart['r1'])
pv=(m0**-2+5*dp/(freq*m0**3)+(9*dp**2/m0**4+3*ddp/m0**3)/freq**2)/m0.sqrt()
r3=(pv*g3+q('1.013')*af*g/freq**3+q('.000053')*(1+af/4)*g/freq**2
    )/(1-(1+q(192)/97)**2*q('.153033')/388)
r52=(r2*r3).sqrt()
# Only the degrees needed at rho=0 are read. The original whole-file/history
# qualifier joins the original publications and process records before the
# four signed Taylor stages. Its complete-product radial remainder is zero at
# the root. The original R265 scalar receipt is separately admitted.
sys.path.insert(0,str(here.parents[1]/'scripts'))
from fourfold_codazzi_true_characteristic_seed_admission import admit,HISTORY
from fourfold_codazzi_root_Laurent_Taylor_algebra import LP
from fourfold_codazzi_collar_signed_laurent_enclosure import Field
stats=Path(sys.argv[4]).read_bytes()
assert sha(stats)=='9cc40a45fc36744b700b4bd0f61532e4f19dd69be367b59d89af67c9a8c3e0e7'
folder=Path(sys.argv[5])
def historical(commit,path):
    assert commit==HISTORY=='a3d84d905ce72e3a854874bbe98d119623f3f8de'
    return (folder/path).read_bytes()
bgname='complete-background-root-series';leading='leading-complete-a0'
correction=['first-correction-degree-000','first-correction-degree-001']
ctx.prec=256;ctx.cap=12
data,_,receipts=admit(historical,[bgname,leading,*correction])
assert len(receipts)==10
bg=data[bgname]['series']
def field(p):return Field(p.lo,p.c)
def background(key):return LP.restore(bg[key][0])
assert background('K').is_zero()
physical_u=field(background('u'));drift=field(background('d'))
beta_phys=background('beta').scalar_value()
assert beta_phys.imag.contains(0)
bop=(Field.scalar(1)-physical_u*physical_u).scale(beta_phys.real)
a0_r=LP.restore(data[leading]['coefficients'][1]);a1_r=LP.restore(data[correction[1]]['a1'])
w=LP.restore(data[correction[0]]['b1']);w_r=LP.restore(data[correction[1]]['b1'])
mu,U=(-field(a0_r)).separated_mean();mv,F=(-field(a1_r)).separated_mean()
m,W=field(w).separated_mean();mb,Z=(-field(w_r)-drift*field(w.theta())).separated_mean()
Ai,Bi,Aip,Bip,cc,V,Vp=[model[key] for key in ('Ai','Bi','Aip','Bip','c','V','Vp')]
def box0(x):return arb(0).union(arb(x).upper())
x=box0(arb(1)/388);k=box0(arb(388)**q('-2/3'));x13=box0(arb(388)**q('-1/3'))
bt=box0(q('.000919389'));Y=Ai+bt*Bi;Yt=Aip+bt*Bip
den=cc+x*x*(mb-m*(mu+x*mv))
e=(-cc*k*V*(m+V)*Y+(cc*Vp/3-x*V*mv)*Yt)/den
material=W.scale(-cc*V*Y)-F.scale(x13*V*Yt)+(U.scale(m)+F.scale(m*x)-Z+bop*W).scale(k*k*e)
even=W.scale(-e)
def root_cost(field,s,diff):
    s=q(s);diff=q(diff);upper=arb(0)
    for h,v in enumerate(field.p,field.lo):
        lag=abs(h)
        shift=(arb(97)/(97-lag)) if lag<97 else arb(lag+1)
        collision=arb(1) if lag<97 else arb(2).sqrt()
        upper+=abs(v)*collision*shift**s
    # Positive strip 1/512 in physical frequency: exp(-|h|/128).
    z=(-arb(1)/128).exp()
    weight=(1+z)/(1-z)+4*z/(1-z)**2+2*z*(1+z)/(1-z)**3
    upper+=arb(2).sqrt()*field.error*weight
    return upper*arb(388)**diff
odd=root_cost(material,'5/3','0')
ev=root_cost(even,'1','-1/6')
a_inv=q('1.008186'); root_inverse=q('10.611')
oddprice=a_inv*root_inverse*r52*odd*q('.571')*q('4.394308')
evprice=a_inv*root_inverse*r3*ev*q('.571')*q('7.83')
rank=q('2.09e-20')*a_inv*root_inverse*r1/arb(388)**q('1/3')*(1+q(1)/388**2)**q('2/3')
print(json.dumps({k:up(v) for k,v in dict(g3=g3,composition=pv,third=r3,five_halves=r52,
 odd_symbol=odd,even_symbol=ev,odd=oddprice,even=evprice,mean_rank=rank,
 root_total=oddprice+evprice+rank,with_coordinate_and_waist_and_seams=q('.468285598')+q('.000001739619')+oddprice+evprice+rank).items()},
    sort_keys=True,separators=(',',':')))

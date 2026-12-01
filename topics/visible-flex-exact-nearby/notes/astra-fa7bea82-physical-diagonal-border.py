"""Receive the finite free-collar diagonal on exact original ordinary axis complements."""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as F
from flint import arb
import json,sys
here=Path(__file__).resolve()
src=here.with_name('astra-fa7bea82-physical-cayley-shear.py');raw=src.read_bytes()
assert sha256(raw).hexdigest()=='89742e365906e0c41d13cea19540b4f05944af85687f66b887e48ec88fbae8e6'
mo={'__file__':str(src)}
exec(compile(raw[:raw.index(b'cuts = [97,')],str(src),'exec'),mo)
q=mo['exact'];up=mo['upper'];pi=mo['pi'];rho=mo['rho'];nu=mo['nu']
def read(i,sha):
    b=Path(sys.argv[i]).read_bytes();assert sha256(b).hexdigest()==sha;return json.loads(b)
old=read(2,'2a457577aa77a29337659f693b7bd212293b07ff4a481653a45d82237c7ce4aa')
chart=read(3,'c3e2d35315e6e2d370fb2bccaa6440f9fc76ad1377abf74457adb2b994d4b1f0')
rt=read(4,'81676090107300c6d2a8e432ef0b18b894d86745b99e045e3f62462a1c5e08d7')
P=388;m=q('.9749');s=q('1.013');g=q('1.275676');r1=q(chart['r1'])
pows=(F(1,2),F(5,6),F(1),F(2))
gmax={}; gs=old['above_1_over_32_to_2240']
for j in gs:
    n=arb(4*j);t=nu/n
    sn,cs=(pi*j*rho+t.atan()-pi/4).sin_cos()
    gmax[j]=1/(n*(1+t*t).sqrt()*abs(sn+mo['signed_shear'](j)*cs))
# The root piece is real on the original physical circle.
N=4*2**20;z=arb(N)**q(F(2,3))*q(F(3,5*32768))
assert z<q('.5')
A0,B0,ap,bp=[mo[k] for k in ('Ai','Bi','Aip','Bip')]
acap=A0-ap*z
dap=-ap
bcap=B0; dbp=bp+bcap*z*z/2
assert dap>acap*z*z/2 and B0>dbp*z
shear=q('.032955845');a=q('54.38')*(acap+shear*bcap)
b=q('13315817')*(dap+shear*dbp)
d=q(F(1220703413,320000000000000));scale=d*q('10.611')*q('.571')*q('4.394308')
C1=m**q(F(-3,2))+q('.162')/(P*m**q(F(5,2)))
K=lambda e:s**(1-q(e))*C1**q(e)
err=((q('.000053')*(1+q('.839')/4)+s*q('.839')/P)*g+q('.153033')*r1/P)
cost_err=scale*(a/arb(P)**q(F(1,2))+b/arb(P)**q(F(5,6)))*err
tail_g1=q(old['maxima']['2241'][1][0])
def bounds(ret,e):
    el=q(e);vals=[(q(F(1,32))/arb(P)**el).upper()]
    for j in gs:
        if j not in ret:vals.append((gmax[j]/arb(4*j)**el).upper())
    if e<=1:vals.append((g**(1-el)*tail_g1**el).upper())
    else:vals.append((tail_g1/arb(4*2241)**(el-1)).upper())
    return max(vals)
score=lambda j:K(F(1,2))*a*gmax[j]/arb(4*j)**q(F(1,2))+K(F(5,6))*b*gmax[j]/arb(4*j)**q(F(5,6))
ranks=sorted(gs,key=lambda j:up(score(j)),reverse=True)
def receive(ret):
    v1,v2,rg2,rg3=[bounds(ret,e) for e in pows]
    fee=scale*(K(F(1,2))*a*v1+K(F(5,6))*b*v2)+cost_err
    # Entire new right chart, restricted only on its original inputs.
    anew=s*q('.839')/P**2+q('.000053')/P*(1+q('.839')/4)
    pp=1+q(192)/97
    r2=(C1*rg2+g*anew)/(1-pp*q('.153033')/P)
    pv=q(rt['composition'])
    r3=(pv*rg3+g*anew/P)/(1-pp**2*q('.153033')/P)
    r52=(r2*r3).sqrt()
    odds=q('407.816749')*q('1.008186')*q('10.611')*q('.571')*q('4.394308')*r52
    evs=q('694.174901')*q('1.008186')*q('10.611')*q('.571')*q('7.83')*r3
    root=odds+evs+q('4.352e-20')
    oldrest=q('.468285598')+q('.000001739619')+q('.018475156')
    return [up(y) for y in (fee,rg2,rg3,r2,r3,root,oldrest+root+fee)]
results={str(k):receive(set(ranks[:k])) for k in range(18)}
print(json.dumps(dict(signed_original_axis_order=ranks,bounds=results,
      columns=['finite_collar_diagonal','original_g_over_n','original_g_over_n2','true_r2','true_r3','R265_root','known_subtotal'],
      root_collar_z=up(z),height_prefactor=up(a),derivative_prefactor=up(b),full_primitive_difference=up(err),diagonal_remainder=up(cost_err)),
      sort_keys=True,separators=(',',':')))


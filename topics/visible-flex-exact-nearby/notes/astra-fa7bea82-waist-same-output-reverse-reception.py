"""Complete low and high observations of the same physical coordinate-and-endpoint operator on nested ordinary complements."""
import argparse
import hashlib
import json
from fractions import Fraction as F
from pathlib import Path
from flint import arb,ctx

def q(x):
    f=F(x)
    return arb(f.numerator)/f.denominator
def sha(data):
    return hashlib.sha256(data).hexdigest()
def receive(path,digest):
    data=path.read_bytes()
    assert sha(data)==digest
    return json.loads(data)
def up(x):
    return str(F(int((x.upper()*10**12).ceil().unique_fmpz()),10**12))
def minimum(*values):
    return min(v.upper() for v in values)
def parts(high,low,t,A,D):
    # Enclose the maximum of A*x+D*y subject to the two separate row
    # bounds and the common image disk x*x+y*y <= t*t.
    high=minimum(high,t)
    low=minimum(low,t)
    cap=A*high+D*low
    joint=(A*A+D*D).sqrt()*t
    cut=A*t/(A*A+D*D).sqrt()
    if high<cut:
        joint=minimum(joint,A*high+D*(t*t-high*high).sqrt())
    cut=D*t/(A*A+D*D).sqrt()
    if low<cut:
        joint=minimum(joint,D*low+A*(t*t-low*low).sqrt())
    return minimum(cap,joint)

p=argparse.ArgumentParser()
p.add_argument('--work',required=True,type=Path)
p.add_argument('--physical',required=True,type=Path)
o=p.parse_args()
ctx.prec=192
old=receive(o.work/'changed-coordinate-reverse.json','fc1c216242c3e6d914a3071438c2248eb448819e508b2d587a8c8ebbc5a46031')
first=receive(o.work/'r326-unprojected-free.json','2ca8ba70a280f5ba87e5a043df2f02ae8c58e99b9fe76179891564cdad3266c7')
ang=receive(o.work/'signed-low-density-shear.json','df6b3de58eac902ca177864ef947c8eef4f679165098c4692fec0c11e9834c8f')
obs=receive(o.physical/'R293.log','3f3919386aac13dbb2163177046df265d32e47a48656f7356ca161005e9f6421')
assert obs['columns'][1:5]==['original_g_over_n','original_g_over_n2','true_r2','true_r3']
assert sorted(obs['signed_original_axis_order'])==[99,110,150,190,230,321,361,401,441,652,692,732,983,1023,1314,1645,1936]
r=lambda k:q(old['bounds'][k])
g,a,v,c,N,s,ci,gm,Fn,Fp,nn=map(q,['1.275676','.839','1.08','1.335',37,'1.013','1.11','.032955845','.153033','.781686','12.786868'])
h,m=q('1.180704'),q('.495698957')
e=h*c/388
Ah=1+m*e
Dl=m*h
u=r('alpha_primitive')
iDP=r('cross_primitive')
dp=q('.022765')
rv,r1=q('1.419063'),q('1.419623')
gammaH=(1+(N/388)**2).sqrt()
half=q(1)/q('.984466')-1
cp=Fp+q('.162')*(N+v)+q('1.0251')**2*q('2.374')/q('.9749').sqrt()
fullF=(1+gm**2).sqrt()/q('1.025')*((q(first['fixed'])+q(first['seam']))/q('.96521').sqrt()+q(first['omission']))
highF=(1+gm**2).sqrt()/q('1.025')*((q('47.675133')+q('166.360423'))/q('.96521').sqrt()+q('.000000004255'))
v98=q(12044)*(q(2)/(5*4**6*97**5)).sqrt()
cc=ci*q('.08')*s*q('.431')*ci
theta=q('1.0251')
rho=(q(5831714953207175)+q(5).sqrt())/21212218271020390
def coeff(m):
    return q(12044)*(2*sum(q(1)/((4*k)**2*(arb.pi()*k*rho).sin())**2 for k in range(98-m,2049))).sqrt()
ts={i:coeff(i) for i in (24,32,36,40,44,48,54,60,64)}
actions={}
for d in (0,1,2,3,4,5,6,7,17):
    g2=q(obs['bounds'][str(d)][1])
    r2=q(obs['bounds'][str(d)][3])
    gamma2=nn*r2
    dcoef=minimum(*(g2*((q(90)/(4*i))**2+(t/4)**2).sqrt() for i,t in ts.items()))+q('.023')*g/(16*q(96).sqrt())
    coord=c*q('.004491731')+v98*g+v*u+N*v*g2+N*dcoef+(dp+(N+v)*iDP)*rv
    ch=c*q('.004491731')+q('.00024')*g+(v/192+q('.008')/4)*a*g+N*v*g2+N/388*(90*g2+q('.023')*g/(4*q(96).sqrt()))+q('.017710')*rv
    ch=minimum(ch,q('.068523045'))
    cut=q('.012930175')
    # Two derivative insertions remain after measuring the same physical A_F and true rank.
    base=cut+(N+v)*s*(Fn+Fp/388)*r2+v*q('.162')*r2+half*cp*r2
    fcoef=v+Fn/q('.9749')
    shear=fcoef*s*gamma2+fcoef*q('.162')/388*gamma2+half*cp/388*gamma2
    # Original P preceding D is retained. On the A-1 branch Gamma can be
    # applied after the primitive of C^-1 T_alpha, and its other full
    # bound uses the same unweighted C^-1. Gamma commutes with I.
    ab=minimum(gm*ci*a*g,nn*ci*u)
    Afull=s*(ab+N*gm*ci*u)
    Af=s*gammaH*ab
    smooth=s*gammaH*gm*Fn*r1+(dp+N*iDP)*gamma2+Afull+2*s*(1+N/4)*gm*cc*g
    smh=gammaH*(s*gm*Fn*r1+dp*gamma2)+Af+2*s*gammaH*gm*cc*g
    comm=q('.148661998')
    cmhi=s*gammaH*comm
    cmlo=q(ang['bounds']['off17' if d==17 else 'all']['total'])
    cmfull=r('commutator_after_density')
    rows={'coordinate':(ch,coord,coord),'free':(highF*r2,fullF*r2,fullF*r2),
          'unsheared_ranks':(base,base,base),'sheared_ranks':(shear,shear,shear),
          'smooth_shear':(smh,smooth,smooth),'signed_commutator':(cmhi,cmlo,cmfull)}
    schur=m*e+sum(parts(high,low,t,Ah,Dl) for high,low,t in rows.values())
    reverse=e+sum(parts(high,low,t,e,h) for high,low,t in rows.values())
    hp=sum(minimum(high,t) for high,low,t in rows.values())
    # Same exact original finite constraint operation is present for every d.
    actions[str(d)]=dict(schur=up(schur),reverse=up(reverse),high=up(hp),
         weighted_reverse=up(m*reverse),parts={k:[up(vv) for vv in vals] for k,vals in rows.items()})
result={'source':sha(Path(__file__).read_bytes()),'actions':actions}
print(json.dumps(result,sort_keys=True,separators=(',',':')))

"""On the full natural 97 gauge, receive the uncompressed free WPL trial directly."""
from hashlib import sha256
from pathlib import Path
import json
import sys
here=Path(__file__).resolve()
src=here.with_name('astra-fa7bea82-physical-cayley-shear.py')
raw=src.read_bytes()
assert sha256(raw).hexdigest()=='89742e365906e0c41d13cea19540b4f05944af85687f66b887e48ec88fbae8e6'
exec(compile(raw[:raw.index(b'cuts = [97,')],str(src),'exec'))
prior=Path(sys.argv[2]).read_bytes()
assert sha256(prior).hexdigest()=='7616f9da81fa3c8e115760bdb4931b7f298fcbc476c52c1b85f1d5d2c147f18c'
b=json.loads(prior)
def q(x):return exact(x)
def take(k):return q(b[k])
n=388; g=q('1.275676'); gamma=q('.032955845'); Fstar=q('.153033'); s=q('1.013')
fmin=q('.9749'); pmax=q('1.0251'); a=q('.839')
r1=take('right_Hminus1')/(1-Fstar/n)
r2=(q('.000593962')*(fmin**q('-1.5')+q('.162')/n*fmin**q('-2.5'))+
    g*(s*a/n**2+q('.000053')/n*(1+a/4)))/(1-(1+q(192)/97)*Fstar/n)
first=(1/q('.96521').sqrt()*(q('47.675133')+q('166.360423'))+q('.000000004255'))*r2*(1+gamma**2).sqrt()/q('1.025')
r_gamma=take('n_gamma')*r2
hp=q('.081555')/(q('.984466')**3*n)
Fc=Fstar/fmin
shear_smooth=(s*gamma*Fstar*r1+q('.022765')*r_gamma+take('a_part')+take('wrong'))*(1+q(37)/n)
shear_coeff=((q('1.08')+Fc)*(s+q('.0251'))+hp*q('40.081294'))*r_gamma
# Only 99,110 in [97,144] can exceed 1/32 by R279.
ge=[]
for j in [99,110]:
    sin_x,cos_x=(pi*j*rho+(nu/(4*j)).atan()-pi/4).sin_cos()
    ge.append(1/((4*j)*(1+(nu/(4*j))**2).sqrt()*abs(sin_x+signed_shear(j)*cos_x)))
g_short=max(x.upper() for x in ge)
assert g_short>q(F(1,32))
# R252 wide auxiliary strip; pay the true IL interpolation and entire ASQ28 high.
trial=(-q('.4')*(q('.95')*145-105)).exp()/((1-(-q('.8')).exp())*(1-(-q('.76')).exp())).sqrt()
mid=trial*g+s*q('.0000002211')*4*2240*g
high=q('.0000064')*g
small=((s*g_short)**2+mid**2+high**2).sqrt()
small+=q('.000053')*(1+a/4)*g+s*a*g/n+Fstar*r1/n
Fcross=Fstar*small+q('32.477863')*r1/(4*10)**3
# j >= 106 and output |l| <= 96 require a shift of at least 10.
root_gauge=s*Fcross
base_first=(37+q('1.08'))*s*Fstar*r1/n
base_density_rank=q('1.08')*q('.162')/n*r1
C_nonconstant=Fstar+37*q('.0251')+pmax*q('1.08')
base_mean=hp*C_nonconstant*r1
baseline=root_gauge+base_first+base_density_rank+base_mean
complete=take('coordinate')+first+shear_smooth+shear_coeff+baseline
print(json.dumps({k:upper(v) for k,v in dict(r1=r1,r2=r2,first=first,density_shear=take('lift_multiplier'),
  gamma_primitive=r_gamma,shear_smooth=shear_smooth,shear_coefficient=shear_coeff,
  small_divisor_at_99_and_110=g_short,il_trial_mid=trial,il_true_mid=mid,small_natural_IY=small,
  genuine_F_cut=root_gauge,base_coefficient=base_first,base_density_rank=base_density_rank,
  base_mean_rank=base_mean,baseline=baseline,all_except_commutator=complete).items()},
    sort_keys=True,separators=(',',':')))

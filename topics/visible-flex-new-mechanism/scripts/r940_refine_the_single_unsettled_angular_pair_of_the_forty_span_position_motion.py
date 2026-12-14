"""Refine the last unresolved angular and radial block at 79 ppm."""
import r940_direct_tensor_bernstein_products_of_material_derivatives_with_the_full_common_center as m
from r940_every_material_and_time_parameter_with_a_new_40_interval_correction_and_wider_position_bounds import (
 sys,A,one,zero,c,q,report,panel,curves,initialize)
def peak():
 initialize(sys.argv[4])
 original=c.prepare
 def refined():
  a=c.csrc.replace('trial<19;trial++','trial<130;trial++').replace(':.9985)',':.99993)')
  a=a.replace('eps,I(0.),0,8,ct','eps,I(0.),0,11,ct')
  assert 'trial<130;' in a and ':.99993)' in a and 'eps,I(0.),0,11,ct' in a
  c.csrc=a
  original()
 c.prepare=refined
 m.prepare()
 cells=[(110,76)]
 for j,k in cells:
  data=m.raw(panel(j),panel(239-j),j,k)
  for level in (77.85,78,78.5,79,80):
   ok,s=m.verify(data,level)
   report('LEVEL',j=j,k=k,level=level,passed=ok,stats=s)
   if ok:break
  assert ok


if __name__=='__main__':peak()
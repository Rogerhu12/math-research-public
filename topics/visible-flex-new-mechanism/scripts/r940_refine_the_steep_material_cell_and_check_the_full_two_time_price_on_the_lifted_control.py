"""Two independent tasks. Tighten the target-79 peak cell.
Test the necessity of a four-time contact on the new forty-span trial.
"""
import r940_direct_tensor_bernstein_products_of_material_derivatives_with_the_full_common_center as m
from r940_every_material_and_time_parameter_with_a_new_40_interval_correction_and_wider_position_bounds import (
 sys,A,one,zero,c,q,report,panel,curves,initialize)
from r940_one_coordinate_invariant_metric_center_from_the_full_time_bernstein_inequalities import prices,split,lower

def peak():
 m.initialize(sys.argv[4])
 original=c.prepare
 def refined():
  a=c.csrc.replace('trial<19;trial++','trial<130;trial++').replace(':.9985)',':.99993)')
  a=a.replace('eps,I(0.),0,8,ct','eps,I(0.),0,11,ct')
  assert 'trial<130;' in a and ':.99993)' in a and 'eps,I(0.),0,11,ct' in a
  c.csrc=a
  original()
 c.prepare=refined
 m.prepare()
 cells=[(48,32)]
 for j,k in cells:
  data=m.raw(panel(j),panel(239-j),j,k)
  for level in (85,85.15,85.35,85.5,85.75,86):
   ok,s=m.verify(data,level)
   report('LEVEL',j=j,k=k,level=level,passed=ok,stats=s)
   if ok:break
  assert ok

def pairs():
 initialize(sys.argv[4])
 parts,Q=prices(110,76,-A(5)/9,one/4,5)
 assert len(parts)==142
 # T is the comparison tolerance for any single directional pair.
 # Count all ordered link pairs. Subdivide only an unresolved factor.
 def test(u,v,level):
  t=A(str(level))/1000000
  L=one+t;M=one-t
  def pd(x,y):
   a,b,d=[L*i-M*j for i,j in zip(x,y)]
   return a>0 and a*d>b*b
  counts=[0,0]
  def check(f,g,n):
   if all(pd(x,y) for x in f for y in g):
    counts[0]+=1
    counts[1]=max(n,counts[1])
    return True
   if n>=18 or not all(pd(x,y) for x in (f[0],f[-1]) for y in (g[0],g[-1])):
    return False
   if n%2==0:
    a,b=split(f)
    return check(a,g,n+1) and check(b,g,n+1)
   a,b=split(g)
   return check(f,a,n+1) and check(f,b,n+1)
  for i,f in enumerate(u):
   for j,g in enumerate(v):
    if not check(f,g,0):
     report('INCONCLUSIVE',level=level,i=i,j=j)
     return False
  report('PAIRS',count=len(u)*len(v),level=level,leaves=counts[0],depth=counts[1])
  return True
 selected=[[Q[k]] for k in (700,486,15,45)]
 test(selected,selected,77.26)
 half=[[v] for v in Q]
 test(half,half,77.26)
 test(parts,parts,77.3857)
 # Reselect all contacts at twentieth-link times for an independent
 # lower witness without using any optimality guarantee.
 segments,Y=prices(110,76,-A(5)/9,one/4,20)
 report('SCALE',step_den=20)
 lower(Y,4096)

if __name__=='__main__':
 if 'safeguarded' in sys.argv[4]:peak()
 else:pairs()

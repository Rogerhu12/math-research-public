"""Resolve every pair of continuous times at a four-ray contact.
Use the same exact physical label and exact controls as before.
"""
from r940_every_material_and_time_parameter_with_a_new_40_interval_correction_and_wider_position_bounds import sys,A,one,zero,c,report,initialize
from r940_one_coordinate_invariant_metric_center_from_the_full_time_bernstein_inequalities import prices,split,lower,choose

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
   if n>=28 or not all(pd(x,y) for x in (f[0],f[-1]) for y in (g[0],g[-1])):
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
 for tol in (77.60,77.63,77.6399,77.68,77.8,78.):
  if test(parts,parts,tol):break
 # Hundredth-link witness. The directions and times suggested by
 # the floating solve are independently enclosed.
 _,Y=prices(110,76,-A(5)/9,one/4,100)
 report('SCALE',step_den=100)
 lower(Y,4096)
 for ppm in (77.68,77.72,77.8,78.,79.):
  try:choose(parts,9,ppm)
  except (AssertionError,RuntimeError):
   report('CANDIDATE_FAILED',ppm=ppm)
   continue
  return
 raise AssertionError('no common tensor returned')

if __name__=='__main__':pairs()

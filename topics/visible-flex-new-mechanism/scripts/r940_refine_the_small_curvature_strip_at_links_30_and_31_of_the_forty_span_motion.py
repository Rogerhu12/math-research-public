"""Refine the radius requested in the waist curvature strip.
Only accepted full signed tests are used for a lower certificate.
"""
from r940_every_material_and_time_parameter_with_a_new_40_interval_correction_and_wider_position_bounds import (
 sys,A,one,zero,Counter,c,q,report,panel,curves,initialize,g,mp)

def check(j):
 p=panel(j)
 rows=[]
 for k in range(16,24):
  Z,aff,cub,B=curves(p,k,j)
  def test(radius):
   g.radius=c.native_data([A(radius)/1000000])
   stat=Counter();fail=[]
   g.run((Z,aff,cub,[]),k,stat,fail)
   return fail,stat
  fail,stat=test(298950)
  if not fail:continue
  lo,hi=298672,298950
  while lo+1<hi:
   mid=(lo+hi)//2
   if test(mid)[0]:hi=mid
   else:lo=mid
  bad,stat=test(lo)
  assert not bad
  rows.append((j,k,fail,lo,stat))
 return rows

def main():
 initialize(sys.argv[4])
 g.prepare()
 rows=[]
 with mp.get_context('fork').Pool(4) as pool:
  for group in pool.imap(check,range(10)):
   for j,k,failed,radius,stat in group:
    report('STRIP',j=j,k=k,radius=radius,fail=failed,stats=stat)
   rows.extend(group)
 report('RADIUS',count=len(rows),low=min(v[3] for v in rows))

if __name__=='__main__':main()
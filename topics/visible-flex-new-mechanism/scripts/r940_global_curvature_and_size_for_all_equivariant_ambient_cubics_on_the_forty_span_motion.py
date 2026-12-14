"""Bounds on the actual 40-span motion for ambient polynomial
position changes. Recheck the full two signs at a larger radius,
the actual starting radius and the entire physical position hull.
"""
from r940_every_material_and_time_parameter_with_a_new_40_interval_correction_and_wider_position_bounds import (
 sys,Path,hashlib,json,Counter,np,A,one,zero,mp,report,time,start,c,b,q,
 initialize,panel,curves,g)
from itertools import chain

def initial(Y,stats):
 # Test the actual squared radius. Refine angular and radial
 # arguments independently if the parent hull is inconclusive.
 limit=(A('1.49323')/q.scale)**2
 f=c.dots(Y,Y)
 def radial(row,depth):
  if all(t<limit for t in row):
   stats['initial']+=1
   stats['rad']=max(stats['rad'],depth)
   return True
  if depth==10 or not (row[0]<limit and row[-1]<limit):return False
  l=[];r=[]
  while row:
   l.append(row[0]);r.append(row[-1])
   row=[(a+b)*one/2 for a,b in zip(row,row[1:])]
  return radial(l,depth+1) and radial(r[::-1],depth+1)
 def angle(center,h,depth):
  x=center+h*c.unit
  old=stats['initial']
  if radial([u(x) for u in f],0):
   stats['ang']=max(stats['ang'],depth)
   return True
  stats['initial']=old
  if depth==9:return False
  w=h/2
  return angle(center-w,w,depth+1) and angle(center+w,w,depth+1)
 return angle(zero,one,0)

def worker(j):
 P=panel(j);rows=[]
 for k in range(102):
  Z,aff,cub,B=curves(P,k,j)
  fail=[];stats=Counter()
  if not initial(aff[0],stats):fail.append(('initial',))
  for i,F in enumerate(chain(aff,*cub)):
   v=sum(max(abs(p(c.unit)).upper() for p in block)**2 for block in F)
   if not v*q.scale**2<4:fail.append(('global',i))
  g.run((Z,aff,cub,[]),k,stats,fail)
  rows.append((j,k,stats,fail))
 return rows

def main():
 initialize(sys.argv[4])
 g.prepare()
 g.radius=c.native_data([A('.29895')])
 sector=int(sys.argv[5]);assert 0<=sector<2
 groups=[];total=Counter()
 with mp.get_context('fork').Pool(4) as pool:
  for values in pool.imap_unordered(worker,range(sector,240,2)):
   for j,k,stats,fail in values:
    for key in ('leaves','initial'):total[key]+=stats[key]
    for key in ('angular','radial','time','extra','rad','ang'):
     total[key]=max(total[key],stats[key])
    if fail:report('UNRESOLVED',j=j,k=k,bad=len(fail),errors=fail[:5])
   groups.extend(values)
   if j%12<2:report('PART',j=j,done=len(groups),elapsed=time.monotonic()-start)
 assert sorted((j,k) for j,k,*_ in groups)==[(j,k) for j in range(sector,240,2) for k in range(102)]
 data=json.dumps(sorted(groups),sort_keys=True,separators=(',',':')).encode()
 Path('ambient-box-%d.json'%sector).write_bytes(data)
 report('TOTAL',sector=sector,count=len(groups),bad=sum(len(t[-1]) for t in groups),
        stats=total,sha256=hashlib.sha256(data).hexdigest(),elapsed=time.monotonic()-start)
if __name__=='__main__':main()
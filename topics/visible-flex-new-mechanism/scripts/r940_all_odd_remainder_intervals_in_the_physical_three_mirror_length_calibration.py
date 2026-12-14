"""All physical quarter-meridians and waist lengths on all 142 links.
Enclose the Newton correction for an exactly matched target triple.
Use the proved 79 ppm metric bound only for the scalar square root
remainder and for comparing the denominators in the derivatives.
"""
from math import comb
from r940_every_material_and_time_parameter_with_a_new_40_interval_correction_and_wider_position_bounds import (
 sys,A,one,zero,c,q,report,panel,curves,initialize,mp,time,start)
from r940_position_jets_of_the_joint_72_real_controls_with_the_full_cubic_history import Poly

const=Poly([one])
def mean(P):
 # Coefficient intervals may represent functions of the angular
 # variable. Use cancellation only for a fixed midpoint. The
 # integral of |s|^j against ds/2 on [-1,1] is 1/(j+1).
 even=sum((P[j]/(j+1) for j in range(0,len(P),2)),zero)
 odd=sum(((P[j].upper()-P[j].lower())/(2*j+2) for j in range(1,len(P),2)),zero)
 return even+c.unit*odd

def integral(R,depth=0):
 m=R[0]
 assert m>zero
 t=R*(one/m)-const
 d=abs(t(c.unit)).upper()
 if not d<one/8:
  assert depth<10
  def sub(P,z):
   M=Poly([zero]);u=Poly([z/2,one/2])
   for i in range(len(P)-1,-1,-1):M=M*u+Poly([P[i]])
   return M
  l=integral(sub(R,-one),depth+1);r=integral(sub(R,one),depth+1)
  return lambda P:(l(sub(P,-one))+r(sub(P,one)))/2
 weight=const;power=const;h=one
 for i in range(1,20):
  h=h*(-one/2-(i-1))/i
  power=power*t
  weight=weight+power*h
  if d**(i+1)<A('1e-15'):break
 tail=c.unit*d**(i+1)/(one-d)
 k=q.scale/m.sqrt()
 return lambda P:k*(mean(P*weight)+tail*abs(P(c.unit)).upper())

def zeros():
 return [[[zero for _ in range(3 if j<43 else 7)] for j in range(71)] for _ in range(2)]

def worker(task):
 edge,begin,end=task
 result=zeros()
 def cell(j,k,raw):
  _,aff,cub,_=curves(raw,k,j)
  if edge<2:
   a=Poly([one/2,one/2]);b=Poly([one/2,-one/2])
   C=[(a**h)*(b**(4-h))*(5*comb(4,h)) for h in range(5)]
   sign=one if edge else -one
   def read(X):
    def velocity(row):
     y=[p(sign) for p in row]
     return sum((r*(z-u) for r,u,z in zip(C,y,y[1:])),Poly([zero]))
    return [velocity(X[i]) for i in (edge,2)]
  else:
   def read(X):return [X[i][0].derivative()*2 for i in (0,1)]
  old=read(aff[0]);R=old[0]*old[0]+old[1]*old[1]
  price=integral(R)
  def store(link,rows):
   n=len(rows)-1
   for a,U in enumerate(rows):
    for b,V in enumerate(rows[:a+1]):
     k=a+b
     l=A((2 if a!=b else 1)*comb(n,a)*comb(n,b))/comb(2*n,k)
     for e in (0,1):result[e][link][k]+=l*price(U[e]*V[e])
  for i,X in enumerate(aff[1:]):
   new=read(X);store(i,[old,new]);old=new
  for i,group in enumerate(cub):store(i+43,list(map(read,group)))
 if edge<2:
  j=239*edge;raw=panel(j)
  for k in range(begin,end):cell(j,k,raw)
 else:
  for j in range(begin,end):cell(j,0,panel(j))
 return edge,[[[str(x) for x in row] for row in r] for r in result]

def split(row):
 L=[];R=[]
 while row:
  L.append(row[0]);R.append(row[-1])
  row=[(u+v)/2 for u,v in zip(row,row[1:])]
 return L,R[::-1]

def children(data,depth):
 if depth==0:
  yield data;return
 L,R=zip(*[split(row) for row in data])
 yield from children(L,depth-1)
 yield from children(R,depth-1)

def hull(row):
 a=min(t.lower() for t in row);b=max(t.upper() for t in row)
 return (a+b)/2+c.unit*((b-a)/2)

def main():
 initialize(sys.argv[4])
 P=[zeros() for _ in range(3)]
 tasks=[(j,0,102) for j in range(2)]+[(2,k,k+12) for k in range(0,240,12)]
 with mp.get_context('fork').Pool(4) as pool:
  for edge,table in pool.imap(worker,tasks):
   for i,part in enumerate(table):
    for j,row in enumerate(part):
     for k,z in enumerate(row):P[edge][i][j][k]+=A(z)
   report('PART',edge=edge,elapsed=time.monotonic()-start)
 base=[y[0][0][0]+y[1][0][0] for y in P]
 report('INITIAL',lengths=[str(w) for w in base])
 ratio=((one+A('.000079'))/(one-A('.000079'))).sqrt()
 slack=(ratio-one)**2/2
 box=[]
 for i in range(71):
  terms=[row[i] for edge in P for row in edge]
  for data in children(terms,4):
   L=[];G=[]
   for j in range(3):
    left,right=data[2*j:2*j+2]
    total=hull([a+b for a,b in zip(left,right)])
    length=(base[j]+total)/2-base[j]*slack*((one+c.unit)/2)
    price=hull(left)/length
    p=price*((ratio+one/ratio)/2+c.unit*(ratio-one/ratio)/2)
    assert length>zero and p>zero and p<one
    L.append(length);G.append(p)
   box.append((L,G))
 assert len(box)==1136
 for i in range(3):
  Y=[v[i] for v,w in box];W=[w[i] for v,w in box]
  report('RANGE',edge=i,low=str(min(z.lower() for z in Y)),high=str(max(z.upper() for z in Y)),
         share_low=str(min(z.lower() for z in W)),share_high=str(max(z.upper() for z in W)))
 # First two meridian targets coincide under exchange. The third
 # target is a relative shift from the actual initial waist.
 for mt,dt in [('2.286706',0),('2.286706',2),('2.286706',-2),('2.286709',0),
               ('2.286702',0),('2.286702',4),('2.286710',-4)]:
  target=[A(mt),A(mt),base[2]*(one+A(dt)/1000000)]
  high=zero;first=zero;finish=zero;price=one
  for k,(L,G) in enumerate(box):
   a,b,d=G
   u,v,w=[(T/l).log() for T,l in zip(target,L)]
   z=(d*u/a+(one-d)*v/b-w)/(d*(one-a)/a+(one-d)*(one-b)/b)
   x=(u-(one-a)*z)/a;y=(v-(one-b)*z)/b
   cost=max(abs(r).upper() for r in (x,y,z))
   if cost>high:high=cost;at=k
   if k==0:first=cost
   if k==len(box)-1:finish=cost
   price=min(price,min(r.lower() for r in G+[one-r for r in G]))
  report('INVERSE',meridian=mt,waist=dt,first=str(first),middle=str(finish),
         minimum_share=str(price),worst=str(high),at=at,elapsed=time.monotonic()-start)

if __name__=='__main__':main()
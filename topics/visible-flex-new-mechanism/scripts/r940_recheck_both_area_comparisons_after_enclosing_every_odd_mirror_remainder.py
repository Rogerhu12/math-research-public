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

from pathlib import Path
import hashlib,json
# Rounded outputs of SCALE from job 151570855489,
# each within 1.e-56 of its binary64 log multiplier.
printed=[["-7.48356798186155237987424518331103229229483986273407936e-6","3.26749321283834306332664876304505696680280379951000214e-5","-2.13634198906259431950498128838233924398082308471202850e-5"],["-9.30624709291332628050268539060541073126842093188315630e-7","3.24769204769476325348094569722690039270673878490924835e-5","-1.43332043925327567160865269157987711423629662021994591e-5"],["5.98951128258514989619173615742475647039100294932723045e-6","2.16598778606058433584494876678050445661938283592462540e-5","1.33975793642651407482936903176051757213826931547373533e-6"],["2.34891693646970765299228367517514470819151028990745544e-5","-5.90089352333205472529113061463945655304996762424707413e-6","6.45445645307485494696813146942027117347606690600514412e-6"],["3.56097195684561818843257008371239180632983334362506866e-6","3.56097195684561818843257008371239180632983334362506866e-6","-7.63940889178894028533998994401343907156842760741710663e-6"]]
times=(0,3,9,37.5,71)
def dot(a,b):return sum((x*y for x,y in zip(a,b)),zero)
def cross(a,b):return [a[(i+1)%3]*b[(i+2)%3]-a[(i+2)%3]*b[(i+1)%3] for i in range(3)]

def selected(data):
 _,aff,cub,_=data
 for t in times:
  if t<43:
   i=int(t);z=c.exact(t-i)
   yield [[A0*(one-z)+B0*z for A0,B0 in zip(X,Y)] for X,Y in zip(aff[i],aff[i+1])]
  elif t==71:yield cub[-1][-1]
  else:
   m=int(t);z=c.exact(t-m)
   group=cub[m-43]
   W=[comb(3,i)*z**i*(1-z)**(3-i) for i in range(4)]
   yield [[sum((F[h][i]*w for w,F in zip(W,group)),Poly([zero])) for i in range(6)] for h in range(3)]


def initial(task):
 edge,begin,end=task
 result=[[[zero for _ in times] for i in (0,1)]][0]
 def cell(j,k,raw):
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
  for i,X in enumerate(selected(curves(raw,k,j))):
   u,v=read(X);price=integral(u*u+v*v)
   result[0][i]+=price(u*u);result[1][i]+=price(v*v)
 if edge<2:
  j=239*edge;raw=panel(j)
  for k in range(begin,end):cell(j,k,raw)
 else:
  for j in range(begin,end):cell(j,0,panel(j))
 return edge,[[str(x) for x in row] for row in result]

def calibration(pool):
 P=[[[zero for _ in times] for _ in range(2)] for _ in range(3)]
 tasks=[(j,0,102) for j in range(2)]+[(2,k,k+15) for k in range(0,240,15)]
 for edge,table in pool.imap(initial,tasks):
  for i,row in enumerate(table):
   for j,z in enumerate(row):P[edge][i][j]+=A(z)
 targets=[A('2.286706'),A('2.286706'),P[2][0][0]+P[2][1][0]]
 out=[]
 for k,t in enumerate(times):
  lengths=[y[0][k]+y[1][k] for y in P]
  a,b,d=[y[0][k]/L for y,L in zip(P,lengths)]
  u,v,w=[(h/L).log() for h,L in zip(targets,lengths)]
  z=(d*u/a+(one-d)*v/b-w)/(d*(one-a)/a+(one-d)*(one-b)/b)
  x=(u-(one-a)*z)/a;y=(v-(one-b)*z)/b
  row=[A(r)+A('1e-56')*c.unit for r in printed[k]]
  report('CHECK',clock=t,error=str(max(abs(q-r).upper() for q,r in zip(row,[x,y,z]))))
  assert all(abs(q-r)<A('1e-12') for q,r in zip(row,[x,y,z]))
  # The prior full interval contraction gives residual from the
  # true log scales <=10*(.0000332)^2. Use 1.11e-8 here.
  out.append([q.exp() for q in row])
  report('SCALE',time=t,l0=str(row[0]),l1=str(row[1]),l2=str(row[2]))
 return out


count=2+3*(43*3+28*7)
def calibrate(P):
 base=[e[0][0][0]+e[1][0][0] for e in P]
 target=[A('2.286706'),A('2.286706'),base[2]]
 ratio=((one+A('.000079'))/(one-A('.000079'))).sqrt()
 slack=(ratio-one)**2/2
 def scale(data):
  L=[];G=[]
  for j in range(3):
   left,right=data[2*j:2*j+2]
   total=hull([a+b for a,b in zip(left,right)])
   length=(base[j]+total)/2-base[j]*slack*((one+c.unit)/2)
   price=hull(left)/length
   p=price*((ratio+one/ratio)/2+c.unit*(ratio-one/ratio)/2)
   assert length>zero and p>zero and p<one
   L.append(length);G.append(p)
  a,b,d=G
  u,v,w=[(T/l).log() for T,l in zip(target,L)]
  z=(d*u/a+(one-d)*v/b-w)/(d*(one-a)/a+(one-d)*(one-b)/b)
  x=(u-(one-a)*z)/a;y=(v-(one-b)*z)/b
  return [(2*(r+c.unit*A('1.11e-8'))).exp() for r in (x,y,z)]
 return scale

def conclude(P,tot):
 spread,upper=tot[:2]
 d=A('.000225')
 error=d*spread+d*d*upper/(2*(one-d))
 report('REMAINDER',spread=str(spread),area_upper=str(upper),error=str(error))
 scale=calibrate(P)
 offset=2
 bounds=[];first=None
 for i in range(71):
  n=3 if i<43 else 7
  prices=[tot[offset+u:offset+3*n:3] for u in range(3)]
  offset+=3*n
  rows=[row[i] for edge in P for row in edge]
  def price(data):
   a,b,e=data[6:]
   return hull([x+y+z for x,y,z in zip(a,b,e)])+sum((hull(p)*(v-one) for p,v in zip(data[6:],scale(data))),zero)
  data=rows+prices
  if i==0:first=price([[p[0]] for p in data])
  values=[price(z) for z in children(data,6)]
  bounds.append(hull(values)-first+c.unit*(2*error))
  if i in (0,3,9,30,31,37,38,52,70):
   report('LINK',index=i,change=str(bounds[-1]))
 assert offset==count
 lo=min(range(71),key=lambda k:float(bounds[k].lower()))
 hi=max(range(71),key=lambda k:float(bounds[k].upper()))
 report('RANGE',low=str(bounds[lo].lower()),left=lo,high=str(bounds[hi].upper()),
        right=hi,center=str(first),elapsed=time.monotonic()-start)


def main():
 initialize(sys.argv[4])
 text=Path('area-control.json').read_bytes()
 assert hashlib.sha256(text).hexdigest()=='da44831f467359db3308fefdb1918a612b0cb26815ed5b59fbe0f3acb46af96f'
 # Keep only integrated tangent products and area error bounds.
 # None of the original arc lengths go into this calculation.
 _,tot=json.loads(text)
 assert len(tot)==count
 P=[zeros() for _ in range(3)]
 tasks=[(j,0,102) for j in range(2)]+[(2,k,k+12) for k in range(0,240,12)]
 with mp.get_context('fork').Pool(4) as pool:
  calibration(pool)
  for edge,table in pool.imap(worker,tasks):
   for i,part in enumerate(table):
    for j,row in enumerate(part):
     for k,z in enumerate(row):P[edge][i][j][k]+=A(z)
   report('PART',edge=edge,elapsed=time.monotonic()-start)
 conclude(P,[A(v) for v in tot])
if __name__=='__main__':main()

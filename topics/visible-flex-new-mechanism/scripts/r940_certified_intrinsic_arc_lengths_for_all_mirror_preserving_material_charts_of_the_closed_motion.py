"""Meridian quarter-arc lengths at the fixed axial crossings.
Integrate the actual radial derivative by a binomial expansion
with a certified remainder. This test allows arbitrary material
changes that preserve each mirror and each marked axis.
"""
from math import comb
from r940_every_material_and_time_parameter_with_a_new_40_interval_correction_and_wider_position_bounds import (
 sys,A,one,zero,c,q,report,panel,curves,initialize)
from r940_position_jets_of_the_joint_72_real_controls_with_the_full_cubic_history import Poly

def speed_square(X):
 # Each component is a quintic Bernstein polynomial in u.
 # Use the centered variable s=2u-1 in [-1,1].
 u=Poly([one/2,one/2])
 v=Poly([one/2,-one/2])
 R=Poly([zero])
 for row in X:
  e=[5*(b-a) for a,b in zip(row,row[1:])]
  assert len(e)==5
  p=sum((u**j)*(v**(4-j))*(comb(4,j)*w) for j,w in enumerate(e))
  R=R+p*p
 return R

def mean(R,depth=0):
 m=R[0]
 assert m>zero
 T=R*(one/m)-Poly([one])
 d=abs(T(c.unit)).upper()
 if not d<one/16:
  assert depth<10
  def child(z):
   result=Poly([zero]);u=Poly([z/2,one/2])
   for i in range(len(R)-1,-1,-1):result=result*u+Poly([R[i]])
   return result
  return (mean(child(-one),depth+1)+mean(child(one),depth+1))/2
 r=Poly([one])
 coef=one;P=r
 for j in range(1,14):
  r=r*T;coef=coef*(one/2-(j-1))/j
  P=P+r*coef
 val=sum(P[j]/(j+1) for j in range(0,len(P),2))
 return m.sqrt()*(val+c.unit*(d**14/(one-d)))

def main():
 initialize(sys.argv[4])
 ticks=[0,100,200,300,900,2300,3750,4486,4910,5900,6700,7100]
 lengths=[[zero for t in ticks] for j in (0,239)]
 for side,j in enumerate((0,239)):
  raw=panel(j);x=-one if j==0 else one
  for k in range(102):
   _,aff,cub,_=curves(raw,k,j)
   for ii,tick in enumerate(ticks):
    m,r=divmod(tick,100)
    if m==71:m,r=70,100
    group=aff[m:m+2] if m<43 else cub[m-43]
    t=A(r)/100;n=len(group)-1
    W=[comb(n,i)*t**i*(one-t)**(n-i) for i in range(n+1)]
    X=[[sum(w*F[i][l](x) for w,F in zip(W,group)) for l in range(6)] for i in range(3)]
    lengths[side][ii]+=mean(speed_square(X))*q.scale
 for i,t in enumerate(ticks):
  x=lengths[0][i];y=lengths[1][i]
  report('ARC',time=t,x=str(x),y=str(y),endpoint_price=str(1000000*abs(x*x-y*y)/(x*x+y*y)))
 # All values are realized on one fixed marked arc by exchange.
 data=lengths[0]+lengths[1]
 a=max(data,key=float);b=min(data,key=float)
 report('RANGE',largest=int(npick(data,a)),smallest=int(npick(data,b)),bound=str(1000000*(a*a-b*b)/(a*a+b*b)))

def npick(rows,value):return next(i for i,q in enumerate(rows) if q is value)

if __name__=='__main__':main()
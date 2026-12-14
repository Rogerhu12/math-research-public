"""Independent common-metric lower bound from two or four rays.
The linear program proposes supporting prices. Only the interval
evaluation and exact matching of moment matrices prove the bound.
"""
from math import comb
from scipy.optimize import linprog
from r940_position_jets_of_the_joint_72_real_controls_with_the_full_cubic_history import (
 A,c,sys,np,one,zero,report,panel,composed,reflected,initialize)

def evaluate(bern,x,u):
 n=len(bern)-1
 return sum(comb(n,i)*u**i*(1-u)**(n-i)*p(x) for i,p in enumerate(bern))

def prices(j,k,x,u,steps):
 data={}
 for side in (0,1):
  loc=j if not side else 239-j
  W,aff,cub=composed(panel(loc),k,loc)
  def read(B):
   if side:B=reflected(B)
   return [evaluate(r,x,u) for r in B]
  m=read(W)
  for offset,size,table in [(0,3,aff),(43,7,cub)]:
   values=read(table)
   for i in range(len(values)//(3*size)):
    y=values[3*i*size:3*(i+1)*size]
    for tick in range(steps+1):
     t=A(tick)/steps
     f=[comb(size-1,h)*t**h*(1-t)**(size-1-h) for h in range(size)]
     h=(offset+i)*steps+tick
     stamp=142*steps-h if side else h
     data[stamp]=[m[q]+sum(a*b for a,b in zip(f,y[q::3])) for q in range(3)]
 assert len(data)==142*steps+1
 return [data[i] for i in range(len(data))]

def lower(Y,N):
 raw=np.array([[float(v) for v in row] for row in Y])
 theta=np.arange(N)*np.pi/N
 a,b=np.cos(theta),np.sin(theta)
 z=np.array([a*a,2*a*b,b*b])
 P=raw@z
 hi=P.argmax(axis=0)
 lo=P.argmin(axis=0)
 v=np.arange(N)
 H,L=P[hi,v],P[lo,v]
 O=np.ones(N);Z=np.zeros(N)
 eq=np.array([np.r_[O,Z],np.r_[Z,O],np.r_[z[0],-z[0]],np.r_[z[1],-z[1]]])
 price=float(np.max((H-L)/(H+L)))
 q0=np.zeros(2*N)
 for trial in range(4):
  C=raw[len(Y)//2]@z
  cost=np.r_[H-C-price*H,C-L-price*L]*1e6
  # Solve the four-variable dual. A coincident pair of rays
  # is often optimal. Always test that pair without an LP.
  sol=linprog([1.,1.,0.,0.],A_ub=-eq.T,b_ub=-cost,method='highs-ds',bounds=(None,None))
  if not sol.success:break
  q0=-sol.ineqlin.marginals
  A0=q0[:N]@H;B0=q0[N:]@L
  price=(A0-B0)/(A0+B0)
 p=list(map(int,np.where(q0[:N]>1e-8)[0]))
 m=list(map(int,np.where(q0[N:]>1e-8)[0]))
 def ray(i):
  t=A.pi()*i/N
  a=t.cos();b=t.sin()
  return a*a,2*a*b,b*b
 def dot(i,t):return sum(u*v for u,v in zip(ray(i),Y[t]))
 def difference(u,v):return [x-y for x,y in zip(u,v)]
 def det(u,v):return u[0]*v[1]-u[1]*v[0]
 def witness(p,m):
  if len(p)==len(m)==1:
   assert p==m
   P=[one];M=[one]
  else:
   assert len(p)==len(m)==2
   a,b=map(ray,p);d,e=map(ray,m)
   u=difference(a,b);v=difference(e,d);w=difference(e,b)
   i=det(w,v)/det(u,v);j=det(u,w)/det(u,v)
   P=[i,one-i];M=[j,one-j]
  assert all(y>0 for y in P+M)
  X=sum(w*dot(i,hi[i]) for i,w in zip(p,P))
  Z=sum(w*dot(i,lo[i]) for i,w in zip(m,M))
  assert Z>0 and X>Z
  ratio=(X-Z)/(X+Z)*1000000
  report('WITNESS',upper=[(i,int(hi[i]),str(w)) for i,w in zip(p,P)],
         lower=[(i,int(lo[i]),str(w)) for i,w in zip(m,M)],bound=str(ratio),
         upper_price=str(X),lower_price=str(Z),angles=N)
  return ratio
 best=int(np.argmax((H-L)/(H+L)))
 q=witness([best],[best])
 if len(p)==len(m)==2 and len(set(p+m))==4:
  z0=witness(p,m)
  if z0>q:q=z0
 return q

def main():
 initialize(sys.argv[4])
 j=96;x=-one/2
 v=A('.2665')+A('.0238')*7/9
 knots=c.cfg['mesh']
 k=next(i for i in range(len(knots)-1) if knots[i]<v and v<knots[i+1])
 u=(v-knots[k])/(knots[k+1]-knots[k])
 steps=4
 report('POINT',j=j,k=k,x=str(x),v=str(v),u=str(u),step_den=steps)
 Y=prices(j,k,x,u,steps)
 q=lower(Y,2048)
 assert q>85
if __name__=='__main__':main()

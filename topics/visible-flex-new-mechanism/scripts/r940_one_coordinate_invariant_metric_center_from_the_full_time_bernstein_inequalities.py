"""Finite log determinant center of all time Bernstein controls.
Prove the directional lower bound and the pointwise feasibility
of the returned physical tensor separately by Arb arithmetic.
"""
from r940_a_positive_matching_of_true_directional_prices_on_the_72_control_motion import (
 A,c,sys,np,one,zero,report,panel,composed,reflected,initialize,
 evaluate,comb,linprog,lower)
def prices(j,k,x,u,steps):
 data={};parts=[]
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
    parts.append([[m[q]+y[3*r+q] for q in range(3)] for r in range(size)])
    for tick in range(steps+1):
     t=A(tick)/steps
     f=[comb(size-1,h)*t**h*(1-t)**(size-1-h) for h in range(size)]
     h=(offset+i)*steps+tick
     stamp=142*steps-h if side else h
     data[stamp]=[m[q]+sum(a*b for a,b in zip(f,y[q::3])) for q in range(3)]
 assert len(data)==142*steps+1
 return parts,[data[i] for i in range(len(data))]


def split(p):
 a=[];b=[]
 for _ in range(len(p)):
  a.append(p[0]);b.append(p[-1])
  p=[[(x+y)/2 for x,y in zip(u,v)] for u,v in zip(p,p[1:])]
 return a,b[::-1]

def interval(parts,g,ppm):
 e=A(str(ppm))/1000000
 def good(row):
  for sign in (1,-1):
   a,b,c=[(e+sign)*x-sign*y for x,y in zip(g,row)]
   if not a>0 or not a*c>b*b:return False
  return True
 def check(p,d):
  if all(map(good,p)):return 1,d
  assert d<12
  l,r=split(p)
  a,h=check(l,d+1);b,k=check(r,d+1)
  return a+b,max(h,k)
 pairs=[check(p,0) for p in parts]
 return sum(a for a,d in pairs),max(d for a,d in pairs)

def controls(parts,depth):
 result=[]
 for n in (3,7):
  q=np.array([[[float(v) for v in row] for row in p] for p in parts if len(p)==n])
  for _ in range(depth):
   a=[];b=[]
   for k in range(n):
    a.append(q[:,0]);b.append(q[:,-1])
    q=.5*(q[:,:-1]+q[:,1:])
   q=np.concatenate([np.stack(a,axis=1),np.stack(b[::-1],axis=1)],axis=0)
  result.append(q.reshape(-1,3))
 return np.vstack(result)

def minimum(P):
 a,b,d=P.T
 low=.5*(a+d-np.hypot(a-d,2.*b))
 i=low.argmin()
 _,U=np.linalg.eigh([[a[i],b[i]],[b[i],d[i]]])
 u,v=U[:,0]
 return float(low[i]),np.array([u*u,2*u*v,v*v])

def choose(parts,depth,ppm):
 data=controls(parts,depth)
 Z=data.mean(axis=0)
 D=(data-Z)*1.e6
 def slacks(H):
  for s in (1.,-1.):
   t=s+ppm*1.e-6
   yield t,ppm*Z+t*H-s*D
 def seed():
  rows=[];bounds=[]
  def insert(u):
   d=D@u
   for s in (1.,-1.):
    rows.append(np.r_[-(s+ppm*1.e-6)*u,1.])
    bounds.append(ppm*(Z@u)-(s*d).max())
  for angle in np.arange(24)*np.pi/24:
   c,s=np.cos(angle),np.sin(angle)
   insert(np.array([c*c,2*c*s,s*s]))
  for _ in range(30):
   f=linprog([0.,0.,0.,-1.],A_ub=np.array(rows),b_ub=bounds,bounds=(None,None),method='highs')
   assert f.success and f.x[3]>0
   H=f.x[:3]
   m=[minimum(v) for _,v in slacks(H)]
   if min(y[0] for y in m)>0.:return H
   for _,u in m:insert(u)
  raise RuntimeError('no strictly feasible seed')
 H=seed()
 R=np.array([[0.,0.,1.],[0.,-2.,0.],[1.,0.,0.]])
 def oracle(h,hess):
  f=0.;b=np.zeros(3);M=np.zeros((3,3))
  for t,p in slacks(h):
   a,m,d=p.T;det=a*d-m*m
   if a.min()<=0. or det.min()<=0.:return np.inf,b,M
   f-=np.log(det).sum()
   if hess:
    V=np.stack((d,-2.*m,a))/det
    b-=t*V.sum(axis=1)
    M+=t*t*(V@V.T-R*(1./det).sum())
  return f,b,M
 for it in range(80):
  f,b,M=oracle(H,True)
  step=-np.linalg.solve(M,b)
  if np.linalg.norm(step)<2.e-9:break
  a=1.
  while a>1.e-9 and oracle(H+a*step,False)[0]>f+.1*a*(b@step):a*=.5
  if a<=1.e-9:break
  H=H+a*step
 z=Z+1.e-6*H
 g=[c.exact(v) for v in z]
 leaves,used=interval(parts,g,ppm)
 report('CENTER',depth=depth,count=len(D),ppm=ppm,tensor=[float(x).hex() for x in z],
        iterations=it+1,step=float(np.linalg.norm(step)),leaves=leaves,used=used)

def main():
 initialize(sys.argv[4])
 j=48;x=one/3
 v=A('.057578363636363636')
 knots=c.cfg['mesh']
 k=next(i for i in range(len(knots)-1) if knots[i]<v and v<knots[i+1])
 u=(v-knots[k])/(knots[k+1]-knots[k])
 steps=5
 report('POINT',j=j,k=k,x=str(x),v=str(v),u=str(u),step_den=steps)
 parts,Y=prices(j,k,x,u,steps)
 assert lower(Y,4096)>84
 choose(parts,9,85)
if __name__=='__main__':main()

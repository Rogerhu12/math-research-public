"""Dual certificate for real, unrestricted independent affine
changes in the world coordinates. The linear program only proposes
nonnegative coefficients. Arb checks each true weighted component.
"""
from r940_every_material_and_time_parameter_with_a_new_40_interval_correction_and_wider_position_bounds import (
 sys,Path,hashlib,json,np,A,one,zero,c,q,report,panel,curves,initialize)
from r940_a_positive_matching_of_true_directional_prices_on_the_72_control_motion import evaluate,comb,linprog
from r940_position_jets_of_the_joint_72_real_controls_with_the_full_cubic_history import jets

# Times in hundredths of a physical link.
nodes=[0,200,300,900,3750,4486,9714,14000,14200]
jump=2**22

def price_data():
 result=[];labels=[]
 for j in (110,48,4,0,18,31,60,78,95,103,107,109,111,113,115,119,122,128,137,162,186,210,229,239):
  first=panel(j);second=panel(239-j)
  for k in (0,5,13,18,26,32,39,50,66,71,74,76,78,80,87,94,100):
   parts=[]
   for side,p,loc in [(False,first,j),(True,second,239-j)]:
    _,aff,cub,_=curves(p,k,loc)
    inner={}
    for node in nodes:
     if (node>7100)!=side:continue
     i,a=divmod(14200-node if side else node,100)
     group=aff[i:i+2] if i<43 else cub[i-43]
     t=A(a)/100;n=len(group)-1
     f=[comb(n,h)*t**h*(one-t)**(n-h) for h in range(n+1)]
     d=[jets(X,k)[3:] for X in group]
     inner[node]=[[sum(row[i][l]*w for row,w in zip(d,f)) for l in range(len(d[0][i]))] for i in range(6)]
    parts.append(inner)
   for ix,den,iu in [(-5,9,1),(1,3,2),(-1,1,0),(0,1,3)]:
    x=A(ix)/den;u=A(iu)/4
    R=[]
    for node in nodes:
     side=int(node>7100)
     vals=[evaluate(row,-x if side else x,u) for row in parts[side][node]]
     if side:
      vals=[vals[1],vals[0],vals[2],-vals[4],-vals[3],-vals[5]]
     R.append(vals)
    result.append(R);labels.append([j,k,ix,den,iu])
  report('CELLS',angular=j,labels=len(labels))
 return result,labels

def estimate(rows,ids):
 D=np.array([[[float(t) for t in row[i]] for i in ids] for row in rows])
 l,m=D.shape[:2];D=D.reshape(l,m,2,3)
 U={};pairs=[(i,j) for i in range(m) for j in range(m) if i!=j]
 def sample(x,q):
  # At each ordered pair add a direction close to the most
  # positive eigenvector. This step has no proof role.
  F=np.einsum('ltia,ta,ltja->ltij',D,x,D)
  best=0.
  for i,j in pairs:
   M=(1.-q)*F[:,i]-(1.+q)*F[:,j]
   a,b,d=M[:,0,0],M[:,0,1],M[:,1,1]
   h=.5*(a+d+np.hypot(a-d,2.*b))
   best=max(best,float(h.max()))
   for k in np.argpartition(-h,5)[:5]:
    ang=int(np.rint(.5*np.arctan2(2.*b[k],a[k]-d[k])*jump/np.pi))
    w=(int(k),i,j,ang)
    if w in U:continue
    v=np.array([np.cos(ang*np.pi/jump),np.sin(ang*np.pi/jump)])
    P=np.zeros((2,m,3))
    P[0,i]=(v@D[k,i])**2
    P[1,j]=(v@D[k,j])**2
    U[w]=P.reshape((2,3*m))
  return best
 def dual(q):
  P=np.array(list(U.values()))
  N=(1.+q)*P[:,1]-(1.-q)*P[:,0]
  R=np.column_stack([N.T,np.ones(3*m)])
  n=R.shape[1]-1
  sol=linprog(np.r_[np.zeros(n),-1.],A_ub=R,b_ub=np.zeros(3*m),
   A_eq=np.r_[np.ones(n),0.][None,:],b_eq=[1.],bounds=[(0.,None)]*n+[(None,None)],
   method='highs-ds',options={'primal_feasibility_tolerance':1.e-10,'dual_feasibility_tolerance':1.e-10})
  if not sol.success:return None
  weights=sol.x[:-1]
  data=[(*s,float(w)) for s,w in zip(U,weights) if w>0.]
  scale=-3.*m*sol.ineqlin.marginals.reshape(m,3)
  return float(sol.x[-1]),data,scale
 x=np.ones((m,3))
 sample(x,68.e-6)
 low=0;hi=81.
 for _ in range(11):
  goal=.5*(low+hi);q=goal*1.e-6
  for trial in range(10):
   t=dual(q)
   if t is None or t[0]>2.e-10:break
   old=len(U)
   if sample(t[2],q)<1.e-10 or len(U)==old:break
  if t is None or t[0]<=2.e-10:hi=goal
  else:low=goal
 for slack in (.02,.1,.5,1.,3.,5.):
  target=round(low-slack,2)
  if target<=0:continue
  t=dual(target*1.e-6)
  if t is not None and t[0]>5.e-10:return target,t[1]
 raise AssertionError('no candidate')

def check(rows,labels,ids):
 q,certificate=estimate(rows,ids)
 e=A(str(q))/1000000
 total=[zero]*(3*len(ids))
 payload=[]
 for k,i,j,angle,weight in certificate:
  u=A.pi()*angle/jump
  a=u.cos();b=u.sin()
  w=c.exact(weight)
  assert w>zero
  for h,f in [(i,one-e),(j,-one-e)]:
   Z=rows[k][ids[h]]
   for r in range(3):
    total[3*h+r]+=w*f*(a*Z[r]+b*Z[r+3])**2
  payload.append([labels[k],nodes[ids[i]],nodes[ids[j]],angle,weight.hex()])
 assert all(s>zero for s in total)
 data=json.dumps(payload,separators=(',',':')).encode()
 report('CERTIFIED',times=[nodes[i] for i in ids],lower=q,count=len(certificate),
        margin=str(min(total,key=float)),sha256=hashlib.sha256(data).hexdigest())

def main():
 initialize(sys.argv[4])
 rows,labels=price_data()
 for ids in [[2,6],[0,5],[2,3,6,7],list(range(len(nodes)))]:
  check(rows,labels,ids)

if __name__=='__main__':main()
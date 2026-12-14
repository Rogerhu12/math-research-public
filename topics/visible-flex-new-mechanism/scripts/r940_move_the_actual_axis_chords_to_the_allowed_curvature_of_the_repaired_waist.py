"""Reach-constrained extremal turning on the actual repaired waist.
Use simultaneous arc-length and negative-curvature integration.
"""
import numpy as np
from r940_the_initial_physical_displacement_and_both_angular_halves_after_all_74_75_ppm_updates import restore
from r940_every_material_and_time_parameter_with_a_new_40_interval_correction_and_wider_position_bounds import (
 sys,A,one,zero,Counter,c,q,report,panel,curves,initialize,mp,time,start,Path,json,hashlib)

def test(j):
 raw=panel(j)
 _,aff,cub,_=curves(raw,0,j)
 H=cub[-1][-1]
 a,b=[r[0].derivative() for r in H[:2]]
 U,V=[r[0]-2*r[1]+r[2] for r in H[:2]]
 Z=H[2][1]-H[2][0]
 M=a*a+b*b;P=a*b.derivative()-b*a.derivative();Q=a*V-b*U
 def info(x):
  m=M(x);p=P(x);z=Z(x)
  assert m>0 and p>0 and abs(z)>0
  tang=p/(q.scale*m*m.sqrt())
  cross=4*Q(x)/(5*q.scale*z*z*m.sqrt())
  return [tang,cross,tang*cross]
 sample=info(zero)
 assert abs(sample[1])>0
 z0,z1=[list(map(str,info(t))) for t in (-one,one)]
 lo=[A(10)]*3;hi=[A(-10)]*3
 ds=zero;pay=zero
 for i in range(256):
  y=(A(2*i-255)+c.unit)/256
  z=info(y)
  w=q.scale*M(y).sqrt()/128
  assert z[2]<0
  ds+=w;pay-=z[2]*w
  lo=[min(a,b.lower()) for a,b in zip(lo,z)]
  hi=[max(a,b.upper()) for a,b in zip(hi,z)]
 def horizontal(X,t):return [[str(q.scale*p[0](t)) for p in w[:2]] for w in X]
 Y=old.position(raw,0,j)
 clocks=[list(aff)+[g[-1] for g in cub],list(Y[1])+[g[-1] for g in Y[2]]]
 left=[horizontal(X,-one) for X in clocks]
 right=[horizontal(X,one) for X in clocks]
 return [j,-float(lo[2]),left,right,[str(ds.lower()),str(ds.upper())],[str(pay.lower()),str(pay.upper())]]



def restore_pair(pair):
 a,b=map(A,pair)
 return (a+b+c.unit*(b-a))/2

def certify(data):
 # For a common displacement bound d the error of each coordinate
 # is at most d, even when the comparison includes arbitrary rigid
 # alignment. Use distances to the reflected partners of each label.
 allrows=[]
 for side in (0,1):
  for reverse in (False,True):
   cells=data[::-1] if reverse else data
   points=[[A(x[int(reverse)]) for x in row[3 if reverse else 2][side]] for row in cells]
   points.append([A(x[int(reverse)]) for x in cells[-1][2 if reverse else 3][side]])
   for R in ['.298645','.299']:
    r=A(R)
    lower=alpha=zero
    area=[zero]
    for row in cells:
     length=restore_pair(row[4]);increment=r*restore_pair(row[5])
     assert 0<=alpha<A('1')
     lower+=length*alpha.sin()
     alpha+=increment
     area.append(lower)
    def squeeze(clocks):
     best=zero;info={}
     for t in clocks:
      cost=[x[t]+a for x,a in zip(points,area)]
      left=0
      for j in range(1,len(cost)):
       gap=(cost[j]-cost[left]).lower()/2
       if gap>best:
        best=gap
        info=dict(t=t,first=left,last=j,half=str(gap),before=str(points[left][t]-points[j][t]),
                  after=str(area[j]-area[left]))
       if cost[j].upper()<cost[left].upper():left=j
     return info
    out=dict(side=side,reverse=reverse,R=R,first=squeeze([0]),whole=squeeze(range(72)))
    allrows.append(out);report('INEQUALITY',**out)
 return allrows

def angles(X):
 d=np.diff(X,axis=0)
 w=np.arctan2(-d[:,0],d[:,1])
 return np.r_[0.,(w[:-1]+w[1:])/2.,np.pi/2.]

def arc(a,h):
 m=(a[:-1]+a[1:])/2.
 d=(a[1:]-a[:-1])/2.
 t=np.sinc(d/np.pi)
 td=-d/3.+d**3/30.-d**5/840.
 s,c=np.sin(m),np.cos(m)
 X=np.r_[np.cumsum((h*s*t)[::-1])[::-1],0.]
 Y=np.r_[0.,np.cumsum(h*c*t)]
 return np.stack((X,Y),axis=1),(h/2.*(c*t-s*td),h/2.*(c*t+s*td)),(-h/2.*(s*t+c*td),-h/2.*(s*t-c*td))

def fit(x):
 from scipy.optimize import linprog
 from scipy.sparse import coo_matrix,diags,hstack,vstack,csr_matrix
 target,key,minrate,h,anchors=x
 n=241
 alpha=angles(target)
 D=diags([-1.,1.],[0,1],shape=(n-1,n),format='csr')
 phi=np.arange(12)*np.pi/6.
 ang=coo_matrix((np.ones(len(phi)*n),(np.arange(n*len(phi)),np.tile(np.arange(n),len(phi)))),shape=(n*len(phi),n)).tocsr()
 C=ang.multiply(np.repeat(np.cos(phi),n)[:,None]).tocsr()
 S=ang.multiply(np.repeat(np.sin(phi),n)[:,None]).tocsr()
 box=csr_matrix((n-1,n));z=csr_matrix((n-1,1))
 obj=np.zeros(3*n+1);obj[-1]=1.
 points=hstack((csr_matrix(ang.shape),C,S,csr_matrix(-np.ones((n*len(phi),1)))))
 turns=hstack((D,box,box,z))
 lhs=vstack((points,turns,-turns)).tocsr()
 fixed=[0,n-1,2*n-1,2*n]
 if anchors:fixed.extend([n,3*n-1])
 bounded=[(None,None) for j in range(3*n)]+[(0.,None)]
 for j in fixed:bounded[j]=(0.,0.)
 for j in range(4):
  Y,dx,dy=arc(alpha,h)
  err=Y-target
  if anchors:
   bounded[n]=(-err[0,0],)*2
   bounded[3*n-1]=(-err[-1,1],)*2
  rhs=np.r_[-C@err[:,0]-S@err[:,1],h/.2994-np.diff(alpha),np.diff(alpha)-h*minrate]
  def band(pair):return diags(pair,[0,1],shape=(n-1,n))
  eq=vstack((hstack((band(dx),D,box,z)),hstack((band(dy),box,-D,z)))).tocsr()
  res=linprog(obj,lhs,rhs,eq,np.zeros(2*n-2),bounds=bounded,
       options={'primal_feasibility_tolerance':1.e-10,'dual_feasibility_tolerance':1.e-10})
  if not res.success:return [key,None,None]
  alpha+=res.x[:n]
 end=arc(alpha,h)[0]
 rate=np.diff(alpha)/h
 d=np.linalg.norm(end-target,axis=1)
 rec=dict(d=d.max(),idx=int(d.argmax()),x=end[0,0],y=end[-1,1],price=res.fun,
         shift=max(d[0],d[-1]),slack=(rate-minrate).min(),k=rate.max())
 return [key,rec,alpha]

def main():
 global old
 old=restore()
 with mp.get_context('fork').Pool(4) as pool:
  data=list(pool.imap(test,range(240)))
 assert [r[0] for r in data]==list(range(240))
 audit=certify(data)
 h=np.array([float(restore_pair(x[4])) for x in data])
 low=np.array([x[1] for x in data])*.2994+.00002
 poses=np.array([[[[float(A(c)) for c in line] for line in item] for item in
                  [row[2][side] for row in data]+[data[-1][3][side]]] for side in (0,1)])
 assert poses.shape==(2,241,72,2)
 tasks=[(poses[side,:,t],(side,mode,t),low,h,mode) for mode in (0,1) for side in (0,1) for t in range(71)]
 with mp.get_context('fork').Pool(4) as pool:
  outputs=list(pool.imap(fit,tasks))
 A0=np.zeros((2,2,71,241))
 for mode in (0,1):
  for side in (0,1):
   rows=[]
   for (i,m,t),rec,z in outputs:
    if (i,m)!=(side,mode) or rec is None:continue
    A0[side,mode,t]=z
    rows.append(dict(t=t,**rec))
   report('FIT',source=side,axes=mode,n=len(rows),initial=rows[:1],
          worst=sorted(rows,key=lambda v:-v['d'])[:2],elapsed=time.monotonic()-start)
 raw=json.dumps(dict(pressures=audit,fit=[(i,v) for i,v,z in outputs]),default=float).encode()
 Path('waist-sizes.json').write_bytes(raw)
 np.savez_compressed('closest-turns.npz',angles=A0,length=h,lower=low,poses=poses)
 report('SAVE',costs=hashlib.sha256(raw).hexdigest(),sha=hashlib.sha256(
          Path('closest-turns.npz').read_bytes()).hexdigest())
if __name__=='__main__':main()
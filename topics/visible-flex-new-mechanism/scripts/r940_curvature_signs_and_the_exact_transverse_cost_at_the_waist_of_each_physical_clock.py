"""Use every temporal Bernstein product, before enclosing angle.
Look for changes of signed turning or a forced transverse overshoot
on the true waist of the two 142-link motions.
"""
from r940_the_initial_physical_displacement_and_both_angular_halves_after_all_74_75_ppm_updates import restore
from r940_retain_every_material_level_while_reversing_one_positive_meridian_arc_of_the_physical_middle import (
 A,one,zero,mp,Path,report,json,time,start,panel,q,c,curves,Poly,hashlib)
from math import comb

def projection(X):
 u,v=[row[0].derivative() for row in X[:2]]
 return u,v,u.derivative(),v.derivative()

def prices(W):
 degree=len(W)-1
 out=[]
 for m in range(2*degree+1):
  p=Poly([zero]);r=Poly([zero])
  for i in range(max(0,m-degree),min(degree,m)+1):
   j=m-i
   a,b,h,g=W[i];u,v,H,G=W[j]
   t=A(comb(degree,i)*comb(degree,j))/comb(2*degree,m)
   p=p+(a*G-b*H)*t
   r=r+(a*u+b*v)*t
  out.append((p,r,m))
 return out

def curvature(P,M,x):
 return P(x)/(q.scale*M(x)*M(x).sqrt())

def test(panel0,j,src):
 Y=curves(panel0,0,j) if src==0 else old.position(panel0,0,j)
 _,aff,cub,_=Y
 H=cub[-1][-1]
 a,b,h,g=projection(H)
 U,V=[row[0]-2*row[1]+row[2] for row in H[:2]]
 Z=H[2][1]-H[2][0]
 M=a*a+b*b
 P=a*g-b*h
 Q=a*V-b*U
 blocks=[list(map(projection,aff[i:i+2])) for i in range(43)]
 blocks.extend([list(map(projection,d)) for d in cub])
 controls=[(p,r,k,m) for k,W in enumerate(blocks) for p,r,m in prices(W)]
 assert len(controls)==325
 lower=A(1000);minimum=A(1000);focus=A(1000);high=zero;peak=zero
 ini=A(1000);mid=A(1000);where=None;contact=None
 R=A('.299')
 def cell(x):
  nonlocal lower,minimum,focus,high,peak,ini,mid,where,contact
  v=M(x)
  assert v>0 and abs(Z(x))>0
  K=4*P(x)*Q(x)/(5*q.scale**2*v**2*Z(x)**2)
  high=max(high,abs(K).upper())
  mid=min(mid,curvature(P,M,x).lower())
  p,r,_,_=controls[0]
  ini=min(ini,curvature(p,r,x).lower())
  for p,r,k,m in controls:
   t=curvature(p,r,x)
   # For any fixed point the inequality p_i >= c r_i^(3/2)
   # for every control implies the same after convex combination.
   if t.lower()<lower:
    lower=t.lower()
    where=[k,m,float(t.lower()),float(x)]
   if t.upper()>peak:peak=t.upper()
   f=t-R*abs(K)
   if f.lower()<focus:
    focus=f.lower()
    contact=[k,m,float(f.lower()),float(x),float(K)]
   if m==0 and t.upper()<minimum:minimum=t.upper()
 for a0 in range(8):
  cell((A(2*a0-7)+c.unit)/8)
 return [j,src,*map(str,(lower,minimum,focus,high,peak,ini,mid)),where,contact]

def task(j):
 raw=panel(j)
 return [test(raw,j,t) for t in (0,1)]

def main():
 global old
 old=restore()
 data=[]
 with mp.get_context('fork').Pool(4) as pool:
  for j,pair in enumerate(pool.imap(task,range(240))):
   data.extend(pair)
   if j%20==19:report('PART',num=j+1,elapsed=time.monotonic()-start)
 for src in (0,1):
  table=[r for r in data if r[1]==src]
  for i in range(2,9):
   x=(max if i in (5,6) else min)(table,key=lambda y:float(A(y[i])))
   report('EDGE',i=i,src=src,j=x[0],value=x[i],turn=x[-2],gate=x[-1],
          nonpositive=sum(not A(y[i])>0 for y in table))
 raw=json.dumps(data).encode()
 Path('clock-envelope.json').write_bytes(raw)
 report('SAVE',sha=hashlib.sha256(raw).hexdigest(),elapsed=time.monotonic()-start)
if __name__=='__main__':main()

"""Reach-constrained extremal turning on the actual repaired waist.
Use simultaneous arc-length and negative-curvature integration.
"""
import numpy as np
from r940_the_initial_physical_displacement_and_both_angular_halves_after_all_74_75_ppm_updates import restore
from r940_every_material_and_time_parameter_with_a_new_40_interval_correction_and_wider_position_bounds import (
 sys,A,one,zero,Counter,c,q,report,panel,curves,initialize,mp,time,start,Path,json,hashlib)


def interval(a):
 return A(a[0]).union(A(a[1]))

def norm(x,y):
 r=abs(x).upper();s=abs(y).upper()
 return (r*r+s*s).sqrt().upper()

def checked(name,sha):
 data=Path(name).read_bytes()
 assert hashlib.sha256(data).hexdigest()==sha
 return data

def archive():
 global T,F,H
 P=json.loads(checked('wear.json','354a6d1f8a33085b087ca6a36312ce798fd44804496e76f134ba9b0f14702832'))
 Z=json.loads(checked('turn-envelope.json','7844f133695662740562d4b769d174dd2261d57b91011ea5c378217e88a50b64'))['rows']
 checked('closest-turns.npz','a575ead0eddf2978d8458a0142bd1ca99e5cf727ba0c31f55c96081abae4511b')
 with np.load('closest-turns.npz',allow_pickle=False) as data:
  base=data['angles'][:,0]
 assert base.shape==(2,71,241)
 assert len(P)==len(Z)==240
 H=[interval(row[0]) for row in Z]
 assert all(zero<h<A('.01') for h in H)
 report('LONGEST',value=str(max(h.upper() for h in H)))
 T=[];F=[]
 radius=A('.29915')
 for side,B in enumerate(base):
  angles=[];positions=[];a=A('100');b=zero
  for g in B:
   alpha=[zero]+[A(int(x))/10**11 for x in np.rint(g[1:-1]*1.e11)]+[A.pi()/2]
   dx=[];dy=[]
   for i,(u,v,h) in enumerate(zip(alpha[:-1],alpha[1:],H)):
    assert P[i][0]==i
    speed=(v-u)/h
    pay=-A(P[i][1][2])*radius
    assert speed>pay>zero and speed*radius<one
    a=min(a,(speed-pay).lower());b=max(b,speed.upper())
    dx.append(h*(u.cos()-v.cos())/(v-u))
    dy.append(h*(v.sin()-u.sin())/(v-u))
   X=[zero];Y=[zero]
   for r,s in zip(reversed(dx),dy):
    X.append(X[-1]+r)
    Y.append(Y[-1]+s)
   positions.append(list(zip(reversed(X),Y)))
   angles.append(alpha)
  T.append(angles);F.append(positions)
  difference=positions[0][0][0]-positions[0][-1][1]
  report('WAIST',side=side,slack=str(a),rate=str(b),difference=ends(difference),
         first=ends(positions[0][0][0]),last=ends(positions[0][-1][1]))
def vertex(X,x):
 return [q.scale*w[0](x) for w in X[:2]]
def middle_error(waist,alpha):
 X,Y=[g[0].derivative()(c.unit) for g in waist[:2]]
 Q=(X*X+Y*Y).sqrt()
 assert Q>zero
 t=alpha[0].union(alpha[1])
 chord=norm(t.sin()+X/Q,t.cos()-Y/Q)
 assert chord<A('.5')
 # 2 asin(chord/2) <= chord / sqrt(1-chord^2/4).
 return (chord**2/(one-chord**2/4)).upper()
def ends(x):
 return [str(x.lower()),str(x.upper())]
def at(U,j,side):
 _,aff,cub,_=U
 clocks=list(aff)+[g[-1] for g in cub]
 assert len(clocks)==72
 costs=[zero]*72;bulge=[zero]*71
 for corner in (0,1):
  x=one if corner else -one
  for k in range(71):
   p=vertex(clocks[k],x);r=F[side][k][j+corner]
   costs[k]=max(costs[k],norm(p[0]-r[0],p[1]-r[1]))
  for k,W in enumerate(cub,43):
   P=[vertex(X,x) for X in W]
   for i in (1,2):
    diff=[v-((3-i)*w+i*z)/3 for v,w,z in zip(P[i],P[0],P[3])]
    bulge[k]=max(bulge[k],(norm(*diff)*3/4).upper())
 angles=[]
 for k in range(70):
  d=max(abs(T[side][k][i]-T[side][k+1][i]).upper() for i in (j,j+1))
  angles.append((H[j]*d**2/8).upper())
 angles.append((H[j]*middle_error(clocks[-1],T[side][-1][j:j+2])/8).upper())
 return [list(map(str,q)) for q in (costs,bulge,angles)]
def task(j):
 raw=panel(j)
 return [j,at(curves(raw,0,j),j,0),at(old.position(raw,0,j),j,1)]

def main():
 global old
 old=restore();archive()
 with mp.get_context('fork').Pool(4) as pool:
  data=list(pool.imap(task,range(240)))
 assert [i for i,a,b in data]==list(range(240))
 for side in (0,1):
  info=[];clock=data
  dist=[max(A(a[1+side][0][k]).upper() for a in clock) for k in range(72)]
  for t in range(71):
   b=max(A(a[1+side][1][t]).upper() for a in clock)
   w=sum((A(a[1+side][2][t]).upper() for a in clock),zero)
   v=max(dist[t],dist[t+1])+b+w
   info.append((v.upper(),t,dist[t],dist[t+1],b,w))
  summary=[[t,*map(str,(v,left,right,b,w))] for v,t,left,right,b,w in info]
  Path('distance-%d.json'%side).write_bytes(json.dumps(summary).encode())
  report('POSITION',side=side,first=summary[0],last=summary[-1],
   integer=str(max(dist)),highest=sorted(summary,key=lambda a:-float(A(a[1])))[:3],
   sha=hashlib.sha256(Path('distance-%d.json'%side).read_bytes()).hexdigest(),elapsed=time.monotonic()-start)
if __name__=='__main__':main()
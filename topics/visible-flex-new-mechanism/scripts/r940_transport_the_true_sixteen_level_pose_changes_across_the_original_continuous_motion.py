"""Transport the actual five-pose increments over the 142 links.
Use the true sixteen-level middle immersion as the physical test
metric. All reported measurements are floating samples.
"""
from r940_exact_quadratic_updates_for_the_fixed_middle_of_the_actual_motion import (
 np,sys,time,start,json,hashlib,Path,report,Files,Domain,dot,sp,
 Cart,sample,describe,memory,err,whiten,create,factor,normop,quad)
from r940_common_angular_speed_on_the_hundred_and_forty_two_real_pieces import (
 Sheet,read,cross,stats)

class Five:
 def __init__(self,f):
  self.cfg=f
  item=f['sources'][0];self.parent=read('five-data/'+item['input'],item['sha'])
  item=f['sources'][1];raw=read('five-data/'+item['input'],item['sha'])
  self.history=[]
  for i,r in enumerate(f['corrections']):
   g=dict(knots=sorted(set(f['knots']+r['add'])),angular=r['angular'])
   self.history.append((g,raw['level'+str(i)]))
 def poses(self,D):
  assert self.cfg['perimeter_scale']==D.cfg['perimeter_scale'] and self.cfg['length']==D.cfg['length']
  S=Sheet(self.cfg,self.parent,self.history[-1][0],D.N.st,self.history,False)
  assert np.array_equal(S.N.v,D.N.v) and np.array_equal(S.N.phi,D.N.phi)
  return dict(zip(self.cfg['ids'],S.base))

def frame(X):
 u,v=whiten(X,create(None,X))
 return np.stack([u,v,cross(u,v)])

def gap(X):return X[0,0,0,0]-X[0,1,0,-1]

class Anchors:
 def __init__(self,D,five):
  self.D=D
  self.A=X={j:D.base[j] for j in [0,9,18]}
  X[0]=next(D.visit(1))[3]
  self.B=Y=five.poses(D)
  self.delta={k:Y[k]-X[k] for k in X}
  self.moving={k:frame(X[k]) for k in X}
  self.U=Y[18]
  self.mult=create(None,self.U)
 def markers(self):
  for j in [0,9,18]:
   X=self.A[j];Y=self.B[j];d=self.delta[j]
   a,b,c=quad(*whiten(d,self.mult))
   speed=np.sqrt(.5*(a+c+np.sqrt((a-c)**2+2*b*b)))
   report('ANCHOR',id=j,prior_gap=gap(X),new_gap=gap(Y),prior=stats(self.U,X,self.D.cfg['R'])[:2],
     new=stats(self.U,Y,.298654)[:2],shift=np.sqrt(dot(d[0],d[0])).max(),differential=speed.max())
 def transport(self,X,i):
  a,b=(0,9) if i<=110 else (9,18)
  lam=np.clip((gap(X)-gap(self.A[a]))/(gap(self.A[b])-gap(self.A[a])),0.,1.)
  R=frame(X)
  delta=(1.-lam)*self.delta[a]+lam*self.delta[b]
  def correction(k):
   z=self.delta[k][1:3]
   # Apply the rotation frame(X) frame(X_k)^T to both physical derivatives.
   c=np.einsum('jcrp,icrp->jirp',z,self.moving[k])
   return np.einsum('jirp,icrp->jcrp',c,R)-z
  return X+delta,(1.-lam)*correction(a)+lam*correction(b)

class Projection:
 def __init__(self,D,grid):
  self.G=G=Cart(D,grid,True)
  self.work=[factor(sum(P.T@P for row in G.maps[1:3] for P in row)
              +w*w*sum(P.T@P for row in G.maps[3:] for P in row)
              +1.e-11*sp.eye(G.n,format='csr')) for w in (.001,.014)]
 def solve(self,z):
  b=sum(P.T@q.ravel() for M,r in zip(self.G.maps[1:3],z) for P,q in zip(M,r))
  return [fn(b) for fn in self.work]

def traces(D):
 for name,k,a,X,_,_ in D.visit(2):
  if name=='affine' and a==1.:continue
  yield int(2*(k+43*(name=='cubic')+a)),X

def main():
 cfg,af,five=[json.loads(Path(p).read_text()) for p in sys.argv[1:4]]
 setup=Files(cfg,af);new=Five(five)
 grid=dict(knots=setup.history[2][0]['knots'],angular=64)
 D=Domain(setup,setup.sites,180,2)
 V=Domain(setup,setup.sites,480,4)
 A=Anchors(D,new);B=Anchors(V,new)
 B.markers()
 P=Projection(D,grid);Q=Cart(V,grid,False)
 digest=hashlib.sha256();rows=[]
 report('START',elapsed=time.monotonic()-start,memory=memory())
 for (i,X),(j,Y) in zip(traces(D),traces(V),strict=True):
  assert i==j
  T,z=A.transport(X,i)
  W,v=B.transport(Y,i)
  H=P.solve(z)
  fields=[Q.apply(x) for x in H]
  for coeff in H:digest.update(np.asarray(coeff,dtype='<f8').tobytes())
  F=W.copy();F[1:3]+=v
  virtual=1.e6*normop(err(*whiten(F,B.mult))).max()
  row=[i*.5,virtual]
  for d in [0.,*fields]:
   Z=W+d
   price=stats(B.U,Z,.298654)
   a,b,c=quad(*whiten(F-Z,B.mult))
   residual=np.sqrt(.5*(a+c+np.sqrt((a-c)**2+2*b*b)))
   pos=Z[0]-Y[0]
   row.extend((price[0],price[1],residual.max(),np.sqrt(dot(pos,pos)).max()))
  rows.append(row)
  if i in [0,1,40,75,85,87,100,110,111,119,133,139,141,142]:
   report('POSE',link=i*.5,virtual=row[1],world=row[2:6],short=row[6:10],
     smooth=row[10:14],elapsed=time.monotonic()-start)
 data=np.array(rows)
 for name,L in [('first',data[:111]),('second',data[110:])]:
  report('MAX',block=name,values=L[:,1:].max(axis=0).tolist(),at=L[L[:,1:].argmax(axis=0),0].tolist())
 report('DONE',elapsed=time.monotonic()-start,memory=memory(),sha256=digest.hexdigest())
if __name__=='__main__':main()

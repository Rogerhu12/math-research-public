"""Solve local physical pulse problems on the original affine links.
One spatially C2 change per cluster with a piecewise linear time
weight on original vertices. The proposed coefficients are decimal
physical displacements. The input trajectory and middle remain fixed.
"""
from r940_exact_quadratic_updates_for_the_fixed_middle_of_the_actual_motion import (
 np,sys,time,start,json,hashlib,Path,report,Files,Domain,
 memory,err,whiten,create,normop,quad,stats)
from scipy.interpolate import BSpline
from scipy.optimize import linprog

def spatial(group):
 if group==0:
  # Even horizontal and odd vertical extensions at the waist.
  radial=[('flat',[0,23],[0,1]),('flat',[7,23],[0,1]),
         ('flat',[14,23],[0,1]),('odd',[23],[2]),('odd',[16],[2])]
  centers=[9,11,13];times=[24,26,38,40]
 else:
  radial=[('bump',[73,74,75,77,79],[0,1,2]),('bump',[74,75,77,79,80],[0,1,2]),
          ('bump',[75,77,79,80,81],[0,1,2])]
  if group==1:centers=[84,86,88];times=[35,37,39,41]
  if group==2:centers=[107,109,111];times=[1,3,5,7]
 cols=[]
 for mid in centers:
  for shape,nodes,axes in radial:
   for axis in axes:cols.append((shape,nodes,list(range(mid-4,mid+5,2)),axis))
 return times,cols
def weight(t,block):
 a,b,c,d=block
 return max(0.,min(1.,(t-a)/(b-a),(d-t)/(d-c)))
def bubble(kind,knots,x,k):
 if kind=='bump':return np.nan_to_num(BSpline.basis_element(knots,extrapolate=False)(x,k))
 poly=np.polynomial.Polynomial
 if kind=='flat':
  a,b=knots
  y=poly([-a,1.])/(b-a)
  g=1.-10*y**3+15*y**4-6*y**5
  return np.where(x<=a,float(k==0),np.where(x>=b,0.,g.deriv(k)(x)))
 b=knots[0]
 y=poly([0.,1./b])
 g=y*(1.-y)**3*(1.+3*y)
 return np.where(x>=b,0.,g.deriv(k)(x))

class Data:
 def __init__(self,setup,group,az,n):
  self.times,self.cols=spatial(group)
  a,b,c,d=self.times
  self.tau=np.array([weight(t,self.times) for t in range(a,d+1)])
  r0,r1=(0,23) if not group else (73,81)
  v=[]
  for i in range(r0,r1):
   p,q=setup.sites[i:i+2]
   count=n if not group or i!=76 else n*5
   v.extend(np.linspace(p,q,count,endpoint=False))
  v.append(setup.sites[r1])
  D=Domain(setup,v,az,1)
  N=D.N
  left=min(row[2][0] for row in self.cols);right=max(row[2][-1] for row in self.cols)
  h=az//240;assert h*240==az
  cut=slice(left*h,right*h+1)
  def sub(F):return F[:,:,:,cut].copy()
  self.U=sub(D.base[18])
  self.R=setup.cfg['R'];self.mult=M=create(None,self.U)
  self.vertices=[]
  for name,i,t,F,_,_ in D.visit(1):
   if name!='affine':break
   k=i+int(t)
   if a<=k<=d:self.vertices.append(sub(F))
   if k==d:break
  assert len(self.vertices)==len(self.tau)
  self.phi=N.phi[cut];self.v=N.v
  self.A=np.asarray([np.stack(whiten(F,M)).reshape(2,3,-1) for F in self.vertices])
  self.shape=self.U[0,0].shape
  self.D=np.zeros((len(self.cols),2,3,self.shape[0]*self.shape[1]))
  self.maps=[]
  for j,(kind,nodes,col,axis) in enumerate(self.cols):
   radii=[setup.sites[i] for i in nodes]
   T=np.zeros_like(self.U)
   for k,(l,r) in enumerate(N.pairs):
    u=bubble(kind,radii,N.v,l)/N.L**l
    p=bubble('bump',np.asarray(col)*(.5*np.pi/240),self.phi,r)
    T[k,axis]=1.e-9*u[:,None]*p[None,:]/D.lam**r
   self.maps.append(T)
   self.D[j]=np.stack(whiten(T,M)).reshape(2,3,-1)
 def evaluate(self,x,m,level):
  A=self.A+self.tau[:,None,None,None]*np.einsum('i,ijkp->jkp',x,self.D)
  E=np.array([err(*B)*1.e6 for B in A])
  Q=np.array([quad(*B)*1.e6 for B in np.diff(A,axis=0)])
  worst=-1.;records=[]
  for s in np.arange(m)/m:
   d=(1.-s)*E[:-1]+s*E[1:]-(s*(1.-s))*Q
   peak=normop(d.transpose(1,0,2))
   i,j=np.unravel_index(np.argmax(peak),peak.shape)
   if peak[i,j]>worst:
    worst=float(peak[i,j]);r,k=np.unravel_index(j,self.shape)
    spot=[self.times[0]+i+s,self.v[r],self.phi[k]]
   hits=np.flatnonzero(peak.ravel()>level)
   if len(hits)>100:
    hits=hits[np.argpartition(-peak.ravel()[hits],99)[:100]]
   if not len(hits):continue
   i,j=np.unravel_index(hits,peak.shape)
   a,b,c=d[i,:,j].T
   h=.5*(a-c);r=np.sqrt(h*h+.5*b*b)
   sign=np.where(a+c>=0.,1.,-1.)
   theta=.5*np.arctan2(np.sqrt(2.)*b,2*h)+np.where(sign<0.,.5*np.pi,0.)
   u=np.cos(theta);v=np.sin(theta)
   F=(1.-s)*A[i,:,:,j]+s*A[i+1,:,:,j]
   val=u[:,None]*F[:,0]+v[:,None]*F[:,1]
   p=self.D[:,:,:,j]
   W=np.einsum('kd,kc,jdck->kj',np.stack((u,v),axis=1),val,p,optimize=True)
   scale=(1.-s)*self.tau[i]+s*self.tau[i+1]
   W*= (2.e6*scale*sign)[:,None]
   records.append((W,level-peak[i,j]+W@x))
  return worst,spot,records

 def trial(self,x):
  z=sum(v*M for v,M in zip(x,self.maps))
  out=[]
  for F,G,u,v in zip(self.vertices,self.vertices[1:],self.tau,self.tau[1:]):
   for t in (0.,.25,.5,.75):
    K=(1.-t)*F+t*G
    H=((1.-t)*u+t*v)*z
    out.append(stats(self.U,K+H,self.R)[:2])
  return np.max(out,axis=0).tolist(),float(np.max(np.linalg.norm(z[0],axis=0)))

def propose(A,b,n):
 N=len(b)
 c=np.r_[np.zeros(n),np.ones(n),10000.]
 top=np.hstack((A,np.zeros((N,n)),-np.ones((N,1))))
 I=np.eye(n);z=np.zeros((n,1))
 mat=np.vstack([top,np.hstack([I,-I,z]),np.hstack([-I,-I,z])])
 r=linprog(c,A_ub=mat,b_ub=np.r_[b,np.zeros(2*n)],bounds=[(-110.,110.)]*n+[(0.,None)]*(n+1),
          method='highs',options={'primal_feasibility_tolerance':1.e-9})
 assert r.success
 return np.round(r.x[:n],4),r.x[-1]

def solve(setup,group):
 D=Data(setup,group,1200,6)
 n=len(D.cols)
 cuts=[];x=np.zeros(n);old=1.e9;best=x.copy();target=97.45
 for it in range(9):
  peak,spot,active=D.evaluate(x,32,target)
  report('PASS',area=group,it=it,peak=peak,spot=spot,l1=abs(x).sum(),elapsed=time.monotonic()-start)
  if peak<old:best=x.copy();old=peak
  if not active or peak<target+.001:break
  cuts+=active
  A,b=map(np.concatenate,zip(*cuts))
  y,left=propose(A,b,n)
  if np.max(abs(y-x))<.001:break
  x=y
 del D
 Q=Data(setup,group,1920,9)
 p,spot,_=Q.evaluate(best,64,1.e6)
 a,orig,_=Q.evaluate(np.zeros(n),64,1.e6)
 price,change=Q.trial(best)
 terms=[[*row,float(v)] for row,v in zip(Q.cols,best) if v!=0.]
 report('FINAL',area=group,before=a,old=orig,after=p,at=spot,terms=len(terms),l1=abs(best).sum(),
        quarter=price,max_displacement=change,memory=memory(),elapsed=time.monotonic()-start)
 return dict(time=Q.times,terms=terms)
def main():
 cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
 setup=Files(cfg,af)
 plan=[solve(setup,j) for j in (0,1,2)]
 data=json.dumps(plan,sort_keys=True).encode()
 Path('compact-pulses.json').write_bytes(data)
 report('DONE',elapsed=time.monotonic()-start,sha256=hashlib.sha256(data).hexdigest())
if __name__=='__main__':main()

"""Complete physical collection of the 43 affine and 28 cubic links
on one half. The time-reversed exchange gives the other 71.
Run with pinned geometry and the archive inputs in the workflow.
Numerical measurements only.
"""
import json,sys,hashlib,time
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.fft import rfft,irfft
from r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole import Sheet,polar_rows
start=time.monotonic()
def report(tag,**kw):print(tag,json.dumps(kw,default=float),flush=True)
def dot(x,y):return np.sum(x*y,axis=0)
def cross(x,y):return np.cross(x,y,axis=0)
def primitive(d):
 # d is an angular derivative of a vector in the three-mirror sector.
 # Reflect in q=pi/2 then use the half turn.
 m=d.shape[-1]-1
 parity=np.array([1.,-1.,-1.])[:,None,None]
 half=np.concatenate((d[...,:-1],parity*d[...,m:0:-1]),axis=-1)
 whole=np.concatenate((half,np.array([-1.,-1.,1.])[:,None,None]*half),axis=-1)
 coeff=rfft(whole)
 coeff[...,0]=0.;coeff[...,-1]=0.
 coeff[...,1:]*=-1j/np.arange(1,2*m+1)
 return irfft(coeff)[...,:m+1].copy()
def center(y):
 z=y[2]
 return (z[...,1:-1].sum(axis=-1)+.5*(z[...,0]+z[...,-1]))[:,None]/(z.shape[-1]-1)
def normalize(U,Y,scale):
 F,V,W,B,C,D=Y
 A=U[2]
 a=np.sqrt(dot(A,A));b=np.sqrt(dot(W,W))
 u=A/a;e=W/b;t=a/b
 def D1(P,Q):return e*dot(u,P)+t*(Q-e*dot(e,Q))
 def D2(P,Q,R,S):
  p=dot(u,P);q=dot(e,Q);r=dot(u,R);s=dot(e,S)
  return e*((dot(P,R)-p*r)/a-t*(dot(Q,S)-q*s)/b)+((p-t*q)*(S-e*s)+(r-t*s)*(Q-e*q))/b
 out=np.empty_like(Y)
 out[2]=a*e;out[4]=D1(U[4],C);out[5]=D1(U[5],D)
 out[0]=F+scale*primitive(out[2]-W)
 out[1]=V+scale*primitive(out[4]-C)
 # Integrate by parts before evaluating the second meridian derivative.
 P=D1(U[3],B)
 P[2]+=center(B-P)
 out[3]=P+scale*primitive(D2(U[4],C,U[4],C)-D2(U[5],D,U[3],B))
 return out

def stats(U,Y,R):
 F,V,W,B,C,D=Y
 u,v=U[1:3]
 w=np.sqrt(dot(v,v))
 h=dot(u,v)/w
 k=dot(u,u)-h*h
 mixed=dot(V,W)/w;angular=dot(W,W)/(w*w)-1
 a=(dot(V,V)-dot(u,u)-2*h*(mixed-h)+h*h*angular)/k
 b=(mixed-h-h*angular)/np.sqrt(k)
 ppm=5.e5*(np.abs(a+angular)+np.hypot(a-angular,2*b))
 E=dot(V,V);G=dot(W,W);M=dot(V,W)
 den=E*G-M*M;N=cross(W,V)/np.sqrt(den)
 i,j,k=[-R*dot(N,H) for H in (B,C,D)]
 tau=(G*i+E*k-2*M*j)/den
 det=(i*k-j*j)/den
 focal=.5*(np.abs(tau)+np.sqrt(np.maximum(0,tau*tau-4*det)))
 X=F-R*N
 return [ppm.max(),focal.max(),np.sqrt(dot(F,F)).max(),np.sqrt(dot(X,X)).max(),
         np.max(R*np.abs(N)-F),np.abs(angular).max(),5.e5*np.abs(a).max(),1.e6*np.abs(b).max()]


def read(path,sha):
 p=Path(path)
 assert hashlib.sha256(p.read_bytes()).hexdigest()==sha,str(path)
 return np.load(p,allow_pickle=False)

class Files:
 def __init__(self,cfg,af):
  self.cfg=cfg;self.af=af
  item=cfg['sources'][0]
  self.parent=read(item['input'],item['sha'])
  self.scale=np.exp(self.parent['x'][0])
  self.history=[];self.affhistory=[]
  for data,path,history in [(cfg,cfg['sources'][1]['input'],self.history),(af,'joined.npz',self.affhistory)]:
   layer=read(path,data['sources'][1]['sha'])
   for j,w in enumerate(data['corrections']):
    G=dict(knots=sorted(set(data['knots']+w['add'])),angular=w['angular'])
    history.append((G,layer['level'+str(j)]))
  assert all(p[0]==v[0] for p,v in zip(self.history,self.affhistory))
  self.sites=sorted(set(v for g,_ in self.affhistory for v in g['knots']))
  self.ports=[];self.steps=[];self.quarter=[]
  for j,row in enumerate(cfg['pairs']):
   k=cfg['original'].index(row)
   x=read('port-%d.npz'%k,cfg['arcfiles'][k])
   assert list(x['pair'])==row
   self.ports.append(np.split(x['x'],2))
   z=read('quarters-%d.npz'%j,cfg['subfiles'][j])
   self.quarter.append(z['x'][1:4])
   if j:
    s=read('short-%d.npz'%j,cfg['shortfiles'][j])
    self.steps.append(s['x'][:,1:])
   else:self.steps.append(None)
  self.links=[]
  for k in range(4):
   d=read('link-%d.npz'%k,af['linkfiles'][k])
   self.links.append((d['t'],d['x']))

class Domain:
 def __init__(self,data,sites,az,noff):
  self.f=data;self.cfg=cfg=data.cfg
  st=dict(sites=sites,az=az,off=np.arange(noff)/noff)
  self.test=S=Sheet(cfg,data.parent,data.history[-1][0],st,data.history,False)
  self.base=dict(zip(cfg['ids'],S.base));self.N=S.N
  self.lam=S.N.radial*S.N.C
  self.maps=[None]+[S.basis(G,False)[1] for G,_ in data.affhistory[1:]]
  # The first affine gap uses the joined target's first three layers,
  # before adding its layer-three link corrections separately.
  self.older=dict(zip(cfg['ids'],Sheet(cfg,data.parent,data.history[-1][0],st,data.affhistory[:3],False).base))
  self.check=max(np.max(abs(self.older[i]-self.base[i])) for i in (2,18))
 def field(self,k,z):
  return self.test.jets(z,maps=[self.maps[k]])[0]
 def repair(self,Y,node):
  if node not in (32,41):return Y
  i=int(node==41)
  cfg=self.f.af;b=cfg['bumps'][0]
  knots=[self.f.sites[j] for j in b['knots']]
  radial=BSpline.basis_element(knots,extrapolate=False)
  mid=[4,12][i];h=.5*np.pi/cfg['quadrant']
  angular=BSpline.basis_element(h*(np.arange(-2,3)+mid),extrapolate=False)
  d=np.asarray(cfg['directions'][i])[:,None,None]
  for j,(l,r) in enumerate(self.N.pairs):
   s=np.nan_to_num(radial(self.N.v,l))[:,None]/self.N.L**l
   p=np.nan_to_num(angular(self.N.phi,r))[None,:]/self.lam**r
   Y[j]+=self.f.scale*b['amp'][i]*s*p*d
  return Y
 def quarters(self,j):
  a,b=self.cfg['pairs'][j];objects=self.base if j else self.older
  X=objects[a];Y=objects[b]
  U,V=[self.field(1,p) for p in self.f.ports[j]]
  yield X
  for i,t in enumerate((.25,.5,.75)):
   yield (1-t)*X+t*Y+4*t*(1-t)*(U+(2*t-1)*V)+self.field(2,self.f.quarter[j][i])
  yield Y
 def visit(self,ndiv):
  Q=list(self.quarters(0))
  start=Q[0]+self.field(3,self.f.links[0][1][0]);node=0
  for i,(clock,coef) in enumerate(self.f.links):
   for t,r in zip(clock[1:],coef[1:]):
    node+=1
    end=self.repair((1-t)*Q[i]+t*Q[i+1]+self.field(3,r),node)
    for a in np.arange(ndiv)/ndiv:yield 'affine',node-1,a,(1-a)*start+a*end,start,end
    start=end
  assert node==43 and np.max(abs(start-self.base[2]))<2.e-7
  yield 'affine',42,1.,end,end,end
  part=0
  for j in sorted(range(1,8),key=lambda k:self.cfg['pairs'][k]):
   Q=list(self.quarters(j))
   for i,(p,v) in enumerate(self.f.steps[j]):
    U=self.field(2,p);V=self.field(2,v)
    X=Q[i];Y=Q[i+1]
    for a in np.arange(ndiv)/ndiv:yield 'cubic',part,a,(1-a)*X+a*Y+4*a*(1-a)*(U+(2*a-1)*V),X,Y
    part+=1
  assert part==28
  yield 'cubic',27,1.,Y,Y,Y

def main():
 cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
 az,noff,ndiv=map(int,sys.argv[3:])
 setup=Files(cfg,af);sites=setup.sites
 outputs=[];digest=hashlib.sha256()
 for first in range(0,len(sites)-1,40):
  D=Domain(setup,sites[first:first+41],az,noff);U=D.base[18]
  stats0=[];keys=[]
  for group,k,a,Y,X,Z in D.visit(ndiv):
   keys.append((group,k,a))
   P=normalize(U,Y,D.lam)
   if 0.<a<1.:
    # A six-dimensional auxiliary velocity has speed squared equal to
    # the affine interpolation of the two actual end speed squares.
    B=np.concatenate((np.sqrt(1-a)*X,np.sqrt(a)*Z),axis=1)
    L=normalize(B,Y,D.lam)
   else:L=Y
   if first==0 and k==0 and a==0.:
    report("WAIST",group=group,mid=U[0,0,0,0]-U[0,1,0,-1],
           original=Y[0,0,0,0]-Y[0,1,0,-1],projected=P[0,0,0,0]-P[0,1,0,-1])
   measures=[stats(U,V,cfg['R']) for V in (Y,P,L)]
   stats0.append(measures)
   digest.update(np.asarray(measures,dtype='<f8').tobytes())
  outputs.append(stats0)
  report('PROGRESS',first=first,seam=D.check,elapsed=time.monotonic()-start)
 data=np.max(outputs,axis=0)
 for group in ['affine','cubic']:
  idx=[j for j,row in enumerate(keys) if row[0]==group]
  for mode,j in zip(['input','common','between'],range(3)):
   A=data[idx,j]
   report('MAX',group=group,mode=mode,values=A.max(axis=0).tolist(),
          ppm_at=keys[idx[np.argmax(A[:,0])]][1:],focal_at=keys[idx[np.argmax(A[:,1])]][1:])
 report('DONE',elapsed=time.monotonic()-start,sha256=digest.hexdigest())
if __name__=='__main__':main()

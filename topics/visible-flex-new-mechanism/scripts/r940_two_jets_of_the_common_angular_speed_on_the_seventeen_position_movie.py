"""Physical angular-speed retraction and two-jets on seventeen connected poses.
The source module and its parameters are taken from commit 7d10aa45a61f4cafab77267db5e03f5d0b8532a3.
All diagnostics are sampled. No external arrays are written.
"""
import json,sys,hashlib,time
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline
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

def load_source(cfg):
 def data(file,sha):
  p=Path(file)
  assert hashlib.sha256(p.read_bytes()).hexdigest()==sha
  return np.load(p,allow_pickle=False)
 item=cfg['sources'][0];parent=data(item['input'],item['sha'])
 base=data('annulus/local-0.npz','3e7fce7fd1abb83c3065e37bf6e2cb962da859c702f15807d951c482894f5def')
 history=[]
 for j,w in enumerate(cfg['past']+cfg['patch']):
  grid=dict(knots=sorted(set(cfg['knots']+w['add'])),angular=w['angular'])
  history.append((grid,base['level'+str(j)]))
 sites=sorted(set(v for gg,_ in history for v in gg['knots']))
 return parent,history,base['pole'],sites

def sample(cfg,source,az,off,sites):
 parent,history,ancient,all_sites=source
 st=dict(sites=sites,az=az,off=off)
 test=Sheet(cfg,parent,history[-1][0],st,history,False)
 N=test.N;off=0
 R0=polar_rows(N)
 for k,body in enumerate(test.base):
  r=2 if k==0 else 3
  body[:,2]+=R0[:,:,:,:r]@ancient[off:off+r]
  off+=r
 assert off==len(ancient)
 return np.asarray(test.base),N.C*N.radial

def main():
 cfg=json.loads(Path(sys.argv[1]).read_text())
 az=int(sys.argv[2]);noff=int(sys.argv[3]);ndiv=int(sys.argv[4])
 source=load_source(cfg)
 sites=source[-1];off=np.arange(noff)/noff
 ids=np.asarray(cfg['ids']);assert ids[0]==18 and np.all(ids[1:]<18)
 x=18.-ids;i=np.argsort(x)
 x=x[i];xall=np.r_[-x[:0:-1],x];mid=len(x)-1
 C=CubicSpline(xall,np.eye(len(xall)),axis=0)
 report("INPUT",ids=ids.tolist(),az=az,offsets=noff,divisions=ndiv,knots=len(sites))
 tt=[(k,t) for k in range(len(x)-1) for t in np.arange(ndiv)/ndiv]+[(len(x)-2,1.)]
 data=[];digest=hashlib.sha256()
 for first in range(0,len(sites)-1,64):
  base,scale=sample(cfg,source,az,off,sites[first:first+65])
  base=base[i];U=base[0]
  signs=np.array([1.,1.,-1.,1.,-1.,1.])[:,None,None,None]
  flat=base.reshape(len(base),-1)
  metrics=[]
  for k,t in tt:
   phase=x[k]*(1-t)+x[k+1]*t
   coeff=C(phase)
   def pose(coeff):
    Y=(coeff[mid:]@flat).reshape(U.shape)
    if np.max(np.abs(coeff[:mid]))>1.e-17:
     Z=(coeff[:mid][::-1]@flat[1:]).reshape(U.shape)
     Y+=signs*Z[:,[1,0,2],:,::-1]
    return Y
   Y=pose(coeff)
   new=normalize(U,Y,scale)
   if first==0:
    mark=[G[0,0,0,0]-G[0,1,0,-1] for G in (Y,new)]
    if t==0. or t==1.:report("WAIST",phase=phase,old=mark[0],new=mark[1])
   pair=[stats(U,G,cfg['R']) for G in (Y,new)]
   metrics.append(pair)
   digest.update(np.asarray(pair,dtype='<f8').tobytes())
  data.append(metrics)
  report('PROGRESS',first=first,elapsed=time.monotonic()-start)
 data=np.asarray(data).max(axis=0)
 key=['ppm','focal','radius','inward','reflection','angular','radial_half','mixed']
 for name,qual in [('knots',lambda t:t==0 or t==1),('interior',lambda t:t!=0 and t!=1)]:
  batch=data[[j for j,(k,t) in enumerate(tt) if qual(t)]]
  if len(batch)==0:continue
  for j in (0,1):
   report('MAX',group=name,normalized=j,**dict(zip(key,batch[:,j].max(axis=0))))
 for j in (0,1):
  report('INITIAL',normalized=j,**dict(zip(key,data[-1,j])))
 report('DONE',elapsed=time.monotonic()-start,sha256=digest.hexdigest())

if __name__=='__main__':main()

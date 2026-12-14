"""Inspect a true continuation of the R2118 closed sphere at its own fixed initial metric."""
from pathlib import Path
from scipy.interpolate import BPoly
import numpy as np
import json,hashlib,sys,time,resource
from math import comb
def log(tag,**kw):print(tag,json.dumps(kw),flush=True)
def dot(a,b):return np.sum(a*b,axis=0)
def cross(a,b):return np.moveaxis(np.cross(np.moveaxis(a,0,-1),np.moveaxis(b,0,-1)),-1,0)
def pencil(G,H):
 a,b,c=G;p,q,r=H
 det=a*c-b*b
 x=p/a;y=(q-p*b/a)/np.sqrt(det)
 z=(r*a-2*q*b+p*b*b/a)/det
 mean=.5*(x+z);rad=np.sqrt(.25*(x-z)**2+y*y)
 return mean-rad,mean+rad
def metric(F):return np.array([dot(F[1],F[1]),dot(F[1],F[2]),dot(F[2],F[2])])
def jet_clock(P,w):
 P0=P[-1];N=P*w.reshape((-1,)+(1,)*(P.ndim-1))
 n=len(w)-1
 w0=w[-1];w1=n*(w[-1]-w[-2]);w2=n*(n-1)*(w[-1]-2*w[-2]+w[-3])
 N1=n*(N[-1]-N[-2]);N2=n*(n-1)*(N[-1]-2*N[-2]+N[-3])
 P1=(N1-w1*P0)/w0
 P2=(N2-w2*P0-2*w1*P1)/w0
 return [P0,4*P1,16*P2]
def sample(knots,P,r,phi,pole):
 f=BPoly.from_derivatives(knots,list(P))
 m=np.arange(P.shape[-2])
 out=[]
 for a,b in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]:
  V=f(r,a)
  cols=[]
  for axis in range(3):
   W=np.cos(np.outer(m,phi)+(b-int(axis==1))*np.pi/2)*m[:,None]**b
   Q=V[:,:,axis]@W
   if pole and b:Q=Q/r[:,None]**b
   cols.append(Q)
  out.append(cols)
 return np.asarray(out)
def main():
 started=time.monotonic();cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
 item=cfg['source'];p=Path(item['input']);assert hashlib.sha256(p.read_bytes()).hexdigest()==item['sha']
 data=np.load(p,allow_pickle=False)
 log('SOURCE_FIELDS',fields={k:list(data[k].shape) for k in data.files})
 x,y,U,V,wt,seam=[data[k] for k in ['x','y','U','V','wt','seam']]
 assert U.shape[0]==3 and U.shape[1]==26 and len(x)==353 and len(y)==225
 assert np.array_equal(U[1:,0],U[:-1,-1]) and np.array_equal(V[1:,0],V[:-1,-1])
 # The disk controls determine the shared collar two-jet.
 U=U.copy()
 alpha,beta=np.ravel(seam)
 U[:,:,-1,0]=V[:,:,-1,0]
 U[:,:,-1,1]=alpha*V[:,:,-1,1]
 U[:,:,-1,2]=alpha*alpha*V[:,:,-1,2]+beta*V[:,:,-1,1]
 phi=np.linspace(0.,np.pi/2,cfg['angles']+1)
 M={}
 for name,knots,T,pole in [('shoulder',x,U,False),('disk',y,V,True)]:
  r=(knots[:-1,None]+np.diff(knots)[:,None]*np.array(cfg['offsets'])).ravel()
  if pole:r=np.maximum(r,1.e-5)
  initial=sample(knots,T[0,0],r,phi,pole)
  path=[sample(knots,P,r,phi,pole) for P in jet_clock(T[-1],wt[-1])]
  M[name]=(knots,r,initial,path,metric(initial))
  log('END_JET',chart=name,r0=float(knots[0]),r1=float(knots[-1]),sites=len(r)*len(phi),
    time_value=[float(np.max(np.abs(F[0]))) for F in path],
    time_first=[float(np.max(np.abs(F[1:3]))) for F in path])
 records=[]
 initial_chord=float(sample(x,U[0,0],np.array([x[0]]),np.array([0.]),False)[0,0,0,0])
 for order in cfg['orders']:
  for s in cfg['steps']:
   report={}
   mark=None
   for name,(knots,r,I,path,G) in M.items():
    F=path[0]+s*path[1]+(.5*s*s*path[2] if order==2 else 0.)
    a,b,c=metric(F);det=a*c-b*b
    if np.min(det)<=0:
     report[name]=dict(immersed=False,minimum_det=float(det.min()));continue
    normal=cross(F[2],F[1])/np.sqrt(det)
    II=np.array([dot(normal,A) for A in F[3:]])
    lo,hi=pencil(G,(a,b,c));strain=np.maximum(hi-1.,1.-lo)
    kl,kh=pencil((a,b,c),II);focal=cfg['reach']*np.maximum(abs(kl),abs(kh))
    worst=np.unravel_index(np.argmax(strain),strain.shape);curv=np.unravel_index(np.argmax(focal),focal.shape)
    report[name]=dict(immersed=True,error=float(strain.max()),focus=float(focal.max()),
      witness=[float(r[worst[0]]),float(phi[worst[1]])],
      focal_site=[float(r[curv[0]]),float(phi[curv[1]])],
      radius=float(np.sqrt(dot(F[0],F[0])).max()),minimum_det=float(det.min()))
    if name=='shoulder':mark=float(F[0,0,0,0])
   record=dict(order=order,step=s,charts=report,initial_waist=initial_chord,end_waist=mark,
       marked_lower=abs(initial_chord-mark) if mark is not None else None,seconds=time.monotonic()-started)
   records.append(record);log('EXT_POSE',**record)
 p=out/'continuation.json';p.write_text(json.dumps(records))
 log('EXT_COMPLETE',sha=hashlib.sha256(p.read_bytes()).hexdigest(),seconds=time.monotonic()-started,
     memory=int(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024))
if __name__=='__main__':main()

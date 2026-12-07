"""Solve the whole positive R371 disk on the signed trace of a genuine D2 shoulder.
Input NPZ must carry q, r, pout, K, ell, n, mout and rim[angle,X/U_sh/E/N,xyz].
The cap is developed from its pole and placed by one fixed orthogonal map and one axial translation.
The reported gaps do not replace the full static weld or the all-time metric test.
"""
from pathlib import Path
import argparse,json
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import minimize_scalar
from r1385_positive_multi import SpinDisk,Metric
from angle_metric import AngledMetric
def trace_data(path):
 with np.load(path) as a:d={k:a[k].copy() for k in ['q','r','pout','K','ell','n','mout','rim']}
 q=d['q'];L=d['ell'];M=d['mout'];N=d['n'];Z=np.exp(2j*q)*((L-N)/2-1j*M);C=(L+N)/2-Z.real;B=-Z.imag
 c=np.fft.rfft(C).real/len(q);c[1:]*=2;b=-2*np.fft.rfft(B).imag/len(q)
 d['C']=c[::2];d['B']=b[2::2];d['f']=c[4::2];return d
def fit_to(d,f,y=None,start=0):
 J=d.J;f=np.asarray(f[:J]);d.fit(f*start,y);old=d.val.copy();prev=None;u=start;h=.05
 for i in range(160):
  if u>=1-1e-11:break
  w=min(1,u+h);g=old if prev is None else old+(old-prev[1])*(w-u)/(u-prev[0])
  try:d.fit(f*w,g)
  except ArithmeticError as err:
   h*=.48
   if h<.00006:raise ArithmeticError(('continuation failed',u,w,err))
   continue
  prev=u,old;u=w;old=d.val.copy();h=min(.15,h*1.3)
 if u<1-1e-10:raise ArithmeticError('incomplete target')
 return d
def attach(trace,W,d):
 from scipy.signal import resample
 M=W.shape[1];src=resample(trace['rim'],M,axis=0);ell=resample(trace['ell'],M);q=np.arange(M)*2*np.pi/M;cap=W[-1];lc,mc,nc=d.fields(1,q)
 O=np.array([1.,1.,-1.]);f=cap*O;r=trace['r'];z=float(np.mean(src[:,0,2]-f[:,0,2]));anchor=float(src[0,0,2]-f[0,0,2]);dist=lambda a,b:float(np.max(np.linalg.norm(a-b,axis=-1)));pos=lambda sh:dist(src[:,0],f[:,0]+[0,0,sh])
 def derivative(A,k):
  mode=np.fft.fftfreq(M,1/M);return np.fft.ifft(np.fft.fft(A,axis=0)*(1j*mode[:,None])**k,axis=0).real
 stat=dict(poleZ=z,oppositePoleDistance=2*abs(z),singleAnchorAxisShift=anchor,singleAnchorPositionGap=pos(anchor),position=pos(z),frame=[dist(src[:,j],f[:,j]*(-1 if j==1 else 1)) for j in [1,2,3]],q=dist(derivative(src[:,0],1),derivative(f[:,0],1)),ss=dist(ell[:,None]*src[:,3],lc[:,None]*f[:,3]),sq=dist(derivative(src[:,1],1),-derivative(f[:,1],1)),qq=dist(derivative(src[:,0],2),derivative(f[:,0],2)),axisPositions=[dict(shoulder=src[i,0].tolist(),cap=(f[i,0]+[0,0,z]).tolist()) for i in [0,M//4]],capPlusMirrorSampleCloudDiameterBound=2*float(np.max(np.linalg.norm(W[:,:,0]*O+[0,0,z],axis=2))))
 return stat
def profile(args,d):
 R,p,K=map(float,[d['r'],d['pout'],d['K']])
 return Metric(R,p,K) if args.model=='poly' else AngledMetric(R,p,K,**json.loads(args.parameters))
def difference(disk,trace):
 b=disk.boundary();a=np.r_[np.asarray(b['C'][:2])-trace['C'][:2],np.asarray(b['B'])-trace['B'][:disk.J+1],disk.g.R*(b['n'][0]-trace['n'].mean())];return dict(C=a[:2].tolist(),B=a[2:-1].tolist(),meanRN=float(a[-1]),peak=float(max(abs(a))))
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('--trace',required=True);a.add_argument('--model',choices=['poly','angle'],default='angle');a.add_argument('--parameters',default='{}');a.add_argument('--j',type=int,default=10);a.add_argument('--nr',type=int,default=10);a.add_argument('--start');a.add_argument('--out',required=True);a.add_argument('--angles',type=int,default=256);args=a.parse_args()
 trace=trace_data(args.trace);g=profile(args,trace);b=getattr(g,'breaks',None);d=SpinDisk(g,args.j,args.nr,b)
 if args.start:
  st=np.load(args.start);J0=int(st['J']);N0=int(st['N']);old=SpinDisk(g,J0,N0,b).fit(trace['f'][:J0],st['x']);w=d.base.copy()
  for i,t in enumerate(d.t):
   u=old.interp(t);w[args.j-J0:args.j+J0+1,i]+=u[:2*J0+1];w[2*args.j+1:2*args.j+J0+2,i]+=u[2*J0+1:]
  d.fit(trace['f'][:args.j],w)
 else:fit_to(d,trace['f'])
 np.savez(args.out,x=d.val,J=args.j,N=args.nr,t=d.t)
 stats,W=d.check(nq=max(args.angles,8*args.j+8),ns=42);out=dict(J=d.J,localRadial=args.nr,patches=len(d.breaks)-1,case=args.model,parameters=json.loads(args.parameters),rim=[float(trace[k]) for k in ['r','pout','K']],targetF=trace['f'][:args.j].tolist(),omittedTargetL1=float(sum(abs(trace['f'][args.j:]))),collocation=d.error,raw=d.absoluteError,world=stats,response=difference(d,trace),placement=attach(trace,W,d))
 print(json.dumps(out),flush=True);Path(args.out+'.json').write_text(json.dumps(out))

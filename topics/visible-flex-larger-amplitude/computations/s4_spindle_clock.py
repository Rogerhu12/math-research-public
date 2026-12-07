"""Replay a complete C2 strong spindle reciprocal double and material quarter clock from a generated S4 body fit.
Both spherical spindle disks are evaluated in their original material polar coordinates at every phase.
"""
import json,argparse,hashlib
from pathlib import Path
import numpy as np
from scipy.special import roots_legendre
from spindle_s4_body import S4,raw,A
from generate_spindle_clock_movie import R,spindle,inner,qder,quarter
def half(rec,phase,t,qnum):
 a=A+np.sin(2*phase)**2/4096;g=S4(a,rec['W'],rec['J'],rec['M'],len(t)-1,qnum,times=t,offset=phase);return g,a,raw(g,rec['p'],rec['u'])
def capgeo(a,s,q):
 r=np.sin(s);b=np.cos(s);si=np.sin(q);co=np.cos(q);su=r*si;d=np.sqrt(1-su**2);e=np.sqrt(1-a*a*su**2);phi=np.arctan2(r*co,b)/a;v=spindle(a,s,q);nu=np.stack((e*np.cos(phi),e*np.sin(phi),a*su),axis=-1);return v,nu
def quadr(intervals,n):
 t,w=roots_legendre(n);xs=[];ws=[]
 for lo,hi in zip(intervals,intervals[1:]):xs.extend((hi+lo)/2+(hi-lo)/2*t);ws.extend((hi-lo)*w/2)
 return np.array(xs),np.array(ws)
def metric(xs):
 x,u,v,*_=xs;return np.array([inner(u,u),inner(u,v),inner(v,v)])
def relative(y,g):
 e,f,k=g;a,b,c=y-g;d=e*k-f*f;tr=(k*a-2*f*b+e*c)/d;return .5*abs(tr)+np.sqrt(np.maximum(0,tr**2/4-(a*c-b*b)/d))
def stats(g,a,xs,gm):
 x,u,v,uu,uv,vv=xs;xc=np.mean(x[-1,:,0]);c=np.array([xc,0,0]);q=g.q;e,f,gg=metric(xs);d=e*gg-f*f;nu=np.cross(u,v)/np.sqrt(d)[:,:,None];l,m,n=[inner(r,nu) for r in (uu,uv,vv)];h=(l*gg+n*e-2*f*m)/(2*d);C=abs(h)+np.sqrt(np.maximum(0,h*h-(l*n-m*m)/d));s=np.linspace(0,R,89)[:,None];cap,nc=capgeo(a,s,q);dd=2*max(np.max(np.linalg.norm(x-c,axis=2)),np.max(np.linalg.norm(cap-c,axis=2)));kcap=np.sqrt(1-a*a*np.sin(R)**2)/(a*np.cos(R));cd=max(np.max(C),kcap);sp=min(np.min(inner(x-c,nu)),np.min(inner(cap-c,nc)));rol=np.roll(x,-len(q)//4,axis=1);marks=np.hypot(abs(x[:,:,0]-xc)-abs(rol[:,:,0]-xc),np.linalg.norm(x[:,:,1:],axis=2)-np.linalg.norm(rol[:,:,1:],axis=2));s4=lambda y:np.roll(y,-len(q)//4,axis=1)[:,:,[0,2,1]]*np.array([-1,1,-1]);seam=[float(np.max(abs(yy-sign*s4(yy)))) for yy,sign in ((x[-1:]-c,1),(u[-1:],-1),(uu[-1:],1))]
 er=relative(np.array([e,f,gg]),gm);return dict(Dcenter=float(dd),Ccap=float(kcap),Cshoulder=float(np.max(C)),C=float(cd),shoulder_support=float(np.min(inner(x-c,nu))),cap_support=float(np.min(inner(cap-c,nc))),support=float(sp),mark=float(np.max(marks)),gram=float(np.max(er)),rms=float(np.sqrt(np.mean(er*er))),seam=seam,rank=float(np.min(np.sqrt(d))))
def volume(rec,phase,nq,order=12):
 M=rec['M'];t0=np.arange(1,M+1)/(M+1);nodes=np.r_[0,.7*t0+.15*(1-np.cos(np.pi*t0)),1] if M>=8 else [0,1];t,w=quadr(nodes,order);g,a,ys=half(rec,phase,t,nq);x,u,v,*_=ys;h,aa,rr=half(rec,phase,np.array([0,1]),nq);c=np.array([np.mean(rr[0][-1,:,0]),0,0]);ws=np.mean(inner(x-c,np.cross(u,v)),axis=1);s,wc=quadr([0,R],max(24,2*order));cap,nc=capgeo(a,s[:,None],g.q);cs=np.sin(s)*np.mean(inner(cap-c,nc),axis=1);ar=np.mean(np.linalg.norm(np.cross(u,v),axis=2),axis=1);return float(4*np.pi/3*(w@ws+wc@cs)),float(4*np.pi*(w@ar+1-np.cos(R)))
def mesh(rec,phase,path,N=36,M=28,nq=96):
 t=np.linspace(0,1,N+1);g,a,ys=half(rec,phase,t,nq);s=np.linspace(0,R,M+1)[1:,None];cap,nu=capgeo(a,s,g.q);X=np.concatenate((cap,ys[0][1:]));xc=np.mean(X[-1,:,0]);c=np.array([xc,0,0]);XS=np.roll(X-c,-nq//4,axis=1)[:,:,[0,2,1]]*np.array([-1,1,-1])+c;pole=np.array([a,0,0]);pole2=pole*[-1,1,1]+[2*xc,0,0];rings=np.concatenate((X,XS[-2::-1]));v=np.vstack((pole,rings.reshape(-1,3),pole2));faces=[]
 for i in range(nq):faces.append((1,2+i,2+(i+1)%nq))
 for j in range(len(rings)-1):
  for i in range(nq):
   x=2+j*nq+i;y=2+j*nq+(i+1)%nq;faces.extend(((x,x+nq,y+nq),(x,y+nq,y)))
 last=2+(len(rings)-1)*nq
 for i in range(nq):faces.append((last+i,len(v),last+(i+1)%nq))
 with Path(path).open('w') as f:
  for p in v:f.write('v %.16g %.16g %.16g\n'%tuple(p))
  for tri in faces:f.write('f %d %d %d\n'%tri)
 return [len(v),len(faces)]
def main():
 p=argparse.ArgumentParser();p.add_argument('rec');p.add_argument('--out',default='s4_clock');p.add_argument('--t',type=int,default=88);p.add_argument('--q',type=int,default=144);p.add_argument('--phases',type=int,default=17);args=p.parse_args();o=Path(args.out);o.mkdir(exist_ok=True,parents=True);rec=json.loads(Path(args.rec).read_text())[-1];t=(1-np.cos(np.linspace(0,np.pi,args.t)))/2;gm=np.zeros((3,len(t),args.q))
 for h in np.arange(16)*2*np.pi/16:gm+=metric(half(rec,h,t,args.q)[-1])/16
 rows=[]
 for h in np.linspace(0,np.pi/2,args.phases):
  g,a,x=half(rec,h,t,args.q);r=stats(g,a,x,gm);r.update(phase=float(h),a=float(a));rows.append(r)
 vol={str(n):[volume(rec,h,n) for h in (0,np.pi/4)] for n in (64,128,256)};dims=[mesh(rec,h,o/('phase%d.obj'%i)) for i,h in enumerate([0,np.pi/4,np.pi/2])];ret=dict(count=dims,D0center=rows[0]['Dcenter'],max_full_C_times_D0center=max(z['C'] for z in rows)*rows[0]['Dcenter'],min_support=min(z['support'] for z in rows),max_gram=max(z['gram'] for z in rows),mark_ratio=rows[0]['mark']/rows[0]['Dcenter'],volume_and_area=vol,phases=rows);(o/'receipt.json').write_text(json.dumps(ret));print(json.dumps({k:v for k,v in ret.items() if k!='phases'}))
if __name__=='__main__':main()

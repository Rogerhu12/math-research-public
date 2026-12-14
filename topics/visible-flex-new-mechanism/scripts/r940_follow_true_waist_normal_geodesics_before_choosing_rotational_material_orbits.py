"""Numerical Fermi coordinates of the macro sphere; compare the actual six jets."""
import json,time,hashlib,resource
from pathlib import Path
import numpy as np
from scipy.interpolate import BPoly,CubicSpline,PchipInterpolator
from scipy.integrate import solve_ivp,cumulative_simpson
EXPECTED={240:"dce670ed4c99a69c934cfb0ff78684652d744c28dca9fe638c6860b462e98d37",
384:"3a3e8b4fa3d04b09a8b0b099244d07632eb4e001b6d6e48583e5510922bebe4a"}
def bern(n,x):
 from math import comb
 return np.stack([comb(n,j)*x**j*(1-x)**(n-j) for j in range(n+1)],axis=-1)
class Surface:
 def __init__(self,az):
  d=np.load("macro-initial-"+str(az)+".npz",allow_pickle=False);Y=d['Y']
  assert hashlib.sha256(Y.astype('<f8').tobytes()).hexdigest()==EXPECTED[az]
  self.v=d['v'];self.phi=d['phi'];self.Y=Y;self.L=float(d['L']);self.C=float(d['C'])
  P=Y[0].transpose(1,2,0);V=Y[1].transpose(1,2,0)*self.L;VV=Y[3].transpose(1,2,0)*self.L**2
  bp=BPoly.from_derivatives(self.v,np.stack((P,V,VV),axis=1))
  assert bp.c.shape==(6,len(self.v)-1,len(self.phi),3)
  zz=np.zeros((6,len(self.v)-1));co=[]
  for j,(a,b) in enumerate(((1,2),(2,1),(1,1))):
   cs=CubicSpline(self.phi,bp.c[:,:,:,j].transpose(2,0,1),axis=0,bc_type=((a,zz),(b,zz)))
   co.append(cs.c)
  self.tab=np.stack(co,axis=-1).transpose(3,1,0,2,4).copy()
 def jets(self,v,angle):
  v,angle=np.broadcast_arrays(np.asarray(v,dtype=float),np.asarray(angle,dtype=float))
  shape=v.shape;v=v.ravel();angle=angle.ravel();ca,sa=np.cos(angle),np.sin(angle)
  sx=np.where(ca>=0,1.,-1.);sy=np.where(sa>=0,1.,-1.);p=np.arctan2(abs(sa),abs(ca));sgn=sx*sy
  ir=np.clip(np.searchsorted(self.v,v,side='right')-1,0,len(self.v)-2)
  ia=np.clip(np.searchsorted(self.phi,p,side='right')-1,0,len(self.phi)-2)
  width=self.v[ir+1]-self.v[ir];r=(v-self.v[ir])/width;t=p-self.phi[ia]
  c=self.tab[ir,ia];q=t[:,None,None]
  a=((c[:,0]*q+c[:,1])*q+c[:,2])*q+c[:,3]
  a1=(3*c[:,0]*q+2*c[:,1])*q+c[:,2];a2=6*c[:,0]*q+2*c[:,1]
  b5=bern(5,r)[:,:,None];b4=bern(4,r)[:,:,None];b3=bern(3,r)[:,:,None]
  out=np.stack((np.sum(b5*a,axis=1),
   np.sum(b4*np.diff(a,axis=1),axis=1)*(5/width)[:,None],np.sum(b5*a1,axis=1),
   np.sum(b3*np.diff(a,n=2,axis=1),axis=1)*(20/width**2)[:,None],
   np.sum(b4*np.diff(a1,axis=1),axis=1)*(5/width)[:,None],np.sum(b5*a2,axis=1)))
  out*=np.stack((sx,sy,np.ones_like(sx)),axis=-1)[None,:,:]
  out[2]*=sgn[:,None];out[4]*=sgn[:,None]
  return out.reshape((6,*shape,3))
 def check(self):
  iv=np.unique(np.r_[np.arange(0,len(self.v),3),len(self.v)-1])
  ia=np.unique(np.r_[np.arange(0,len(self.phi),5),len(self.phi)-1])
  i,j=np.meshgrid(iv,ia,indexing='ij');got=self.jets(self.v[i],self.phi[j])
  truth=np.moveaxis(self.Y[:,:,i,j],1,-1)
  assert truth.shape==got.shape,(truth.shape,got.shape)
  for z,(a,b) in enumerate(((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))):
   truth[z]*=(self.L**a*((1-self.v[i])*self.C)**b)[...,None]
  err=got-truth
  return dict(maximum=np.max(abs(err),axis=(1,2,3)).tolist(),rms=np.sqrt(np.mean(err**2,axis=(1,2,3))).tolist())
def geometry(j):
 P,U,V,UU,UV,VV=j
 E=np.sum(U*U,axis=-1);F=np.sum(U*V,axis=-1);G=np.sum(V*V,axis=-1);det=E*G-F*F
 if np.any(det<=0):raise ValueError("nonpositive interpolant Gram determinant")
 n=np.cross(U,V)/np.sqrt(det)[...,None]
 ee=np.sum(n*UU,axis=-1);ff=np.sum(n*UV,axis=-1);gg=np.sum(n*VV,axis=-1)
 gu=[];gv=[]
 for W in (UU,UV,VV):
  wu=np.sum(W*U,axis=-1);wv=np.sum(W*V,axis=-1)
  gu.append((G*wu-F*wv)/det);gv.append((E*wv-F*wu)/det)
 return E,F,G,(ee*gg-ff*ff)/det,np.stack(gu),np.stack(gv)
def run_case(az,count):
 start_time=time.perf_counter();S=Surface(az);check=S.check()
 print("FERMI_INTERPOLANT",json.dumps(dict(angles=az,derivative_check=check)),flush=True)
 th=np.linspace(0,np.pi/2,4097);J=S.jets(np.zeros_like(th),th)
 arc=cumulative_simpson(np.linalg.norm(J[2],axis=-1),x=th,initial=0.)
 labels=np.linspace(0,float(arc[-1]),count);angles=PchipInterpolator(arc,th)(labels)
 E,F,G,K,_,_=geometry(S.jets(np.zeros(count),angles));A=E-F*F/G
 initial=np.column_stack((np.zeros(count),angles,1/np.sqrt(A),-F/(G*np.sqrt(A)),np.ones(count),np.zeros(count)))
 def rhs(s,y):
  v,th,vs,ts,a,ap=y.reshape(count,6).T
  E,F,G,K,gu,gv=geometry(S.jets(v,th));poly=np.stack((vs*vs,2*vs*ts,ts*ts))
  return np.column_stack((vs,ts,-np.sum(gu*poly,axis=0),-np.sum(gv*poly,axis=0),ap,-K*a)).ravel()
 def pole(s,y):return .97-float(y.reshape(count,6)[:,0].max())
 def focal(s,y):return float(y.reshape(count,6)[:,4].min())-1.e-4
 pole.terminal=True;pole.direction=-1;focal.terminal=True;focal.direction=-1
 sol=solve_ivp(rhs,(0.,2.5),initial.ravel(),rtol=3.e-10,atol=2.e-12,max_step=.004,dense_output=True,events=(pole,focal))
 assert sol.success,sol.message
 stop=float(sol.t[-1]);wanted=[0.,.002,.005,.01,.02,.04,.07,.1,.15,.2,.3,.4,.5,.7,.9,1.1,1.3,1.6,2.,stop]
 clocks=np.unique(np.r_[np.linspace(0,stop,241),[s for s in wanted if s<=stop]])
 z=sol.sol(clocks).T.reshape(-1,count,6);a=z[:,:,4];lo=np.min(a*a,axis=1);hi=np.max(a*a,axis=1);price=(hi-lo)/(hi+lo)
 E,F,G,_,_,_=geometry(S.jets(z[:,:,0],z[:,:,1]));norm=E*z[:,:,2]**2+2*F*z[:,:,2]*z[:,:,3]+G*z[:,:,3]**2
 selected=[]
 for target in wanted:
  if target>stop:continue
  i=int(np.argmin(abs(clocks-target)))
  selected.append(dict(distance=float(clocks[i]),price=float(price[i]),jacobi_min=float(a[i].min()),
   jacobi_max=float(a[i].max()),latitude_range=[float(z[i,:,0].min()),float(z[i,:,0].max())]))
 thresholds={}
 for e in (1.e-6,1.e-4,.001,.01,.1,.5):
  ids=np.flatnonzero(price>e);thresholds[str(e)]=float(clocks[ids[0]]) if len(ids) else None
 pos=S.jets(z[:,:,0],z[:,:,1])[0];du=labels[1]-labels[0]
 finite=(-pos[:,4:]+8*pos[:,3:-1]-8*pos[:,1:-3]+pos[:,:-4])/(12*du)
 jacerr=np.linalg.norm(finite,axis=-1)-a[:,2:-2]
 out=dict(angles=az,waist_rays=count,waist_quarter_length=float(arc[-1]),initial_curvature=[float(K.min()),float(K.max())],
  stop_distance=stop,stop_events=[e.tolist() for e in sol.t_events],maximum_parallel_price=float(price.max()),
  first_sample_above=thresholds,unit_speed_error=float(abs(norm-1).max()),neighboring_geodesic_jacobi_check=float(abs(jacerr).max()),
  selected=selected,seconds=time.perf_counter()-start_time,peak_memory_mib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024,
  derivative_check=check)
 np.savez_compressed("fermi-rays-"+str(az)+".npz",clock=clocks,labels=labels,state=z,position=pos)
 print("FERMI_MACRO_RESULT",json.dumps(out),flush=True)
 return out
def main():
 data=[run_case(240,33),run_case(384,65)]
 p=Path("macro-waist-fermi.json");p.write_text(json.dumps(data,indent=2))
 print("FERMI_COMPLETE",json.dumps(dict(sha256=hashlib.sha256(p.read_bytes()).hexdigest())),flush=True)
if __name__=="__main__":main()

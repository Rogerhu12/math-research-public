"""Two complete S4-symmetric meridian traces with equal genuine arclength and paired waist jets."""
import argparse,json
from pathlib import Path
from scipy.optimize import minimize
from scipy.special import ellipeinc
from scipy.integrate import cumulative_simpson
import numpy as np
A=.675;R=1.15
def trace(p,n=72,control=False,world=False):
 W,beta,ke,D,C=p[:5];m=(len(p)-5)//2;t=np.linspace(0,1,2*n+1);z=np.sin(np.pi*t)**2;zt=np.pi*np.sin(2*np.pi*t);e=np.sqrt(1-A*A*np.sin(R)**2);out=[]
 for i,(x0,y0,a0,k0) in enumerate([(A*np.cos(R/A),A*np.sin(R/A),np.pi/2+R/A,1/A),(A*np.cos(R),ellipeinc(R,A*A),np.arctan2(e,-A*np.sin(R)),A*np.cos(R)/e)]):
  end=np.pi+(1-2*i)*beta;v=(1-3*t*t+2*t**3)*a0+t*(1-t)**2*W*k0+(3*t*t-2*t**3)*end+t*t*(t-1)*W*ke;dv=6*t*(t-1)*a0+(1-t)*(1-3*t)*W*k0+6*t*(1-t)*end+t*(3*t-2)*W*ke
  for j,x in enumerate(p[5+i*m:5+(i+1)*m]):v+=x*z*np.cos(j*np.pi*t);dv+=x*(zt*np.cos(j*np.pi*t)-j*np.pi*z*np.sin(j*np.pi*t))
  x=x0+W*cumulative_simpson(np.cos(v),x=t,initial=0);y=y0+W*cumulative_simpson(np.sin(v),x=t,initial=0);out.append((x,y,v,dv/W))
 if world:return t,out
 xc=(out[0][0][-1]+out[1][0][-1])/2;caps=np.linspace(0,R,45);cd=np.hypot(A*np.cos(caps)-xc,ellipeinc(caps,A*A));rads=[np.hypot(x-xc,y) for x,y,_,_ in out];sup=[(x-xc)*np.sin(ang)-y*np.cos(ang) for x,y,ang,_ in out];cm=np.sqrt(1-A*A*np.sin(R)**2)/(A*np.cos(R));x,y=out[0][:2];u,v=out[1][:2];w=np.hypot(abs(x-xc)-abs(u-xc),y-v);diam=2*max(max(cd),*map(max,rads));cur=max(cm,*(max(abs(v[3])) for v in out));dif=y[-1]-v[-1];ds=np.c_[x-u,y-v];
 if control:
  g=[D/2-cd,[C-cm],[-.09-xc],[w[0]-.201*D]]
  for (x,y,ang,cv),s,rr in zip(out,sup,rads):g.extend([D/2-rr,C-cv,C+cv,s-.102*D,y-.1*D])
  return np.array([dif]),np.concatenate(g)
 return dict(W=W,beta=beta,xc=xc,checks=dict(equal_radius=float(dif),paired_tangent=float(out[0][2][-1]+out[1][2][-1]-2*np.pi),paired_curvature=float(out[0][3][-1]-out[1][3][-1])),D=float(diam),C=float(cur),CD=float(diam*cur),mark=float(max(w)),markrel=float(max(w)/diam),support=float(min(map(min,sup))),radi=[float(q[1][-1]) for q in out],xend=[float(q[0][-1]) for q in out],p=p.tolist())
def main():
 p=argparse.ArgumentParser();p.add_argument('--runs',type=int,default=8);p.add_argument('--n',type=int,default=32);p.add_argument('--m',type=int,default=3);p.add_argument('--name',default='spindle-S4-axes');a=p.parse_args();rng=np.random.default_rng(3037);m=a.m;rows=[];lo=np.r_[.25,-1.4,-6,2.,2.,np.full(2*m,-1.2)];hi=np.r_[1.5,1.2,6,3.4,7,np.full(2*m,1.2)]
 for j in range(a.runs):
  x0=np.r_[.68,-.68,.15,2.65,3.4,np.zeros(2*m)] if j==0 else np.r_[rng.uniform(.49,1.05),rng.uniform(-1.1,.2),rng.uniform(-1.1,1.1),2.65,3.4,rng.normal(0,.16,2*m)];fit=minimize(lambda p:p[3]*p[4]+.01*p[0]+.015*np.sum(p[5:]**2),x0,bounds=list(zip(lo,hi)),constraints=[dict(type='eq',fun=lambda p:trace(p,a.n,True)[0]),dict(type='ineq',fun=lambda p:trace(p,a.n,True)[1])],method='SLSQP',options=dict(maxiter=180,ftol=2e-9));r=trace(fit.x,360);r['ok']=bool(fit.success);rows.append(r);print(j,r['ok'],r['W'],r['D'],r['C'],r['CD'],r['markrel'],r['checks'],flush=True);Path(a.name+'.json').write_text(json.dumps(rows))
if __name__=='__main__':main()

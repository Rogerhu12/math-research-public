"""Direct audit of a rational Fourier--spline closed surface with circular flat polar disks."""
import argparse,json,math
from fractions import Fraction as Q
import numpy as np
from scipy.interpolate import BSpline

class Raw:
 def __init__(self,fn):
    with open(fn) as f:self.d=d=json.load(f)
    self.j=j=d['radial_intervals'];self.k=k=d['angular_order'];self.l=float(Q(d['meridian_scale']));self.rho=float(Q(d['flat_radius']));self.p=float(Q(d['pole_x']));self.tw=Q(d['witness_t'])
    self.kn=[Q(0)]*4+[Q(i,j) for i in range(1,j)]+[Q(1)]*4
    self.rats=[[[Q(0)]*(j+3) for _ in range(k+1)] for c in range(3)]
    for row in d['rows']:self.rats[row['component']][row['frequency']]=list(map(Q,row['coefficients']))
    self.cf=np.array(self.rats,dtype=float);self.sp=BSpline(np.array(self.kn,float),self.cf.transpose(2,0,1),3)
 def at(self,t,u,ds=0,du=0):
    rc=self.sp(t,ds);ks=np.arange(self.k+1);angles=ks[:,None]*np.asarray(u)[None,:]+du*math.pi/2
    co=np.cos(angles)*ks[:,None]**du;si=np.sin(angles)*ks[:,None]**du
    return np.array([rc[:,c]@(si if c==1 else co) for c in range(3)])
 def witness2(self):
    t=self.tw;kn=self.kn;j=self.j;B=[Q(int(kn[i]<=t<kn[i+1])) for i in range(len(kn)-1)]
    for p in range(1,4):
       B=[(Q(0) if kn[i+p]==kn[i] else (t-kn[i])*B[i]/(kn[i+p]-kn[i]))+(Q(0) if kn[i+p+1]==kn[i+1] else (kn[i+p+1]-t)*B[i+1]/(kn[i+p+1]-kn[i+1])) for i in range(len(B)-1)]
    at=lambda c,u:sum(sum(x*y for x,y in zip(B,row))*( ((0,1,0,-1)[(k*u)%4]) if c==1 else (1,0,-1,0)[(k*u)%4]) for k,row in enumerate(self.rats[c]))
    x0,x1,z,y=at(0,0),at(0,1),at(2,0),-at(1,1);return (abs(x0)-abs(x1))**2+(abs(z)-abs(y))**2

def audit(raw,nn,nu,pairs):
 t=np.linspace(0,1,raw.j*nn+1);u=np.arange(nu)*2*np.pi/nu
 U=[raw.at(t,u,a,b).reshape(3,-1) for a,b in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]
 x,s,v,ss,sv,vv=U;Y=np.cross(v.T,s.T).T;y=np.linalg.norm(Y,axis=0);n=Y/y;e=(s*s).sum(0);f=(s*v).sum(0);g=(v*v).sum(0);l=(ss*n).sum(0);m=(sv*n).sum(0);r=(vv*n).sum(0)
 H=(l*g-2*m*f+r*e)/(2*y*y);K=(l*r-m*m)/(y*y);cur=float((abs(H)+np.sqrt(np.maximum(0,H*H-K))).max());radius=float(np.linalg.norm(x,axis=0).max())
 em=e.reshape(-1,nu).mean(1)[:,None];gm=g.reshape(-1,nu).mean(1)[:,None];gram=[abs(e.reshape(-1,nu)/em-1).max(),abs(f.reshape(-1,nu)/np.sqrt(em*gm)).max(),abs(g.reshape(-1,nu)/gm-1).max()]
 dw=math.sqrt(float(raw.witness2()));out=dict(nt=len(t),nu=nu,delta8=dw,D_sample=2*radius,material_ratio_over_Dsample=dw/(2*radius),max_abs_curv_sample=cur,peak_k_times_Dsample=cur*2*radius,normalized_Gram=gram)
 from bbc97128_arclength_clock import clock
 a,b,eb,wb=clock(s,v,sv,len(t),nu);Dsq=2*radius
 support=np.einsum('ij,ij->j',n,x);orient=1 if support[0]>0 else -1
 mirror=np.divide(abs(x),abs(n),out=np.full_like(x,np.inf),where=abs(n)>1e-8)
 out['arclength_Gram']=[float(abs(a).max()),float(abs(b).max()),0.];out['arc_spectral']=float((abs(a)/2+np.hypot(a/2,b)).max())
 out['support_min']=float((orient*support).min());out['mirror_pair_upper']=float(mirror.min());out['min_area']=float(y.min()/raw.l)
 out['radial_E']=[float(em.min()/raw.l**2),float(em.max()/raw.l**2)];out['Gauss']=[float(K.min()),float(K.max())];out['xhalfmin']=float(x[0].min());out['waistnorm']=float(np.max(np.linalg.norm(x[:,:nu],axis=0)))
 if not pairs:return out
 gu,gr=np.meshgrid(u,np.linspace(0,raw.rho,7)[:-1]);flat=np.stack((np.zeros(gr.size)+raw.p,(-gr*np.sin(gu)).ravel(),(gr*np.cos(gu)).ravel()));flatn=np.zeros_like(flat);flatn[0]=1
 p=np.column_stack((x,flat));ns=np.column_stack((n,flatn));mid=p.shape[1];flip=np.array([-1,1,1])[:,None];p=np.column_stack((p,flip*p));source=np.flatnonzero((p[1,:mid]>=-1e-12)&(p[2,:mid]>=-1e-12));best=(np.inf,-1,-1)
 for sl in range(0,len(source),32):
    ids=source[sl:sl+32];dx=p[:,None,:]-p[:,ids,None];dd=np.einsum('cij,cij->ij',dx,dx);dn=2*np.abs(np.einsum('cij,ci->ij',dx,ns[:,ids]));rt=np.divide(dd,dn,out=np.full_like(dd,np.inf),where=(dd>1e-10)&(dn>1e-12));ij=np.unravel_index(rt.argmin(),rt.shape);v=rt[ij]
    if v<best[0]:best=(float(v),int(ids[ij[0]]),int(ij[1]))
 out['sample_two_point_radius']=best[0];out['sample_pair']=best[1:];out['sample_reach_upper_over_Dsample']=min(1/cur,best[0])/(2*radius);return out
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('file');p.add_argument('--n',type=int,default=6);p.add_argument('--u',type=int,default=96);p.add_argument('--pairs',action='store_true');d=p.parse_args();print(json.dumps(audit(Raw(d.file),d.n,d.u,d.pairs)))

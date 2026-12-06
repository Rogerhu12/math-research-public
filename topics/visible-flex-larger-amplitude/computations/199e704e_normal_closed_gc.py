"""Collocate the two actual regular ports and Fourier Gauss--Codazzi field in one solve."""
import argparse,hashlib,importlib,json
from pathlib import Path
import numpy as np
from scipy.integrate import solve_bvp
from scipy.interpolate import BPoly,CubicHermiteSpline
from scipy.interpolate import BSpline
from types import SimpleNamespace
W_FIXED=.5578853345232102
class Family:
 def __init__(self,a):
    d=np.load(a.waist);self.a=a;self.j=j=a.modes;self.r=float(d['waist_perimeter_radius']);L=float(d['arc_end']);st=float(d['arc_start'])
    f=BSpline(d['radius_knots'],d['radius_accel'],3);f1=f.antiderivative();f2=f1.antiderivative();span=L-st
    def waist(s):
        z=np.clip((s-st)/span,0.,1.);r=self.r+span**2*(f2(z)-f2(0)-f1(0)*z);return r,-span*(f1(z)-f1(0)),-f(z)/r
    self.ref=SimpleNamespace(L=L,waist=waist)
    self.left=tuple(z.item() for z in waist(np.array([L])));self.ng=10*j+12;self.phi=2*np.pi*np.arange(self.ng)/self.ng;self.k=2*np.arange(1,j+1)
    self.Z=np.c_[np.ones(self.ng),np.cos(self.phi[:,None]*self.k)];self.S=np.sin(self.phi[:,None]*self.k);self.P=self.Z.T*2/self.ng;self.P[0]/=2.;self.M=self.S.T*2/self.ng;self.der=np.arange(self.ng//2+1)
    self.lam=(1-(-1.)**np.arange(1,j+1))/(1-self.k*self.k);self.radius=a.R;self.p=a.p;self.K=(1-a.p*a.p)/a.R**2


class Whole:
 def __init__(self,a,src):
    self.a=a;self.src=src;j=a.modes;self.j=j;a.R=float(src['R']);a.p=float(src['p']);self.B=B=Family(a);old=int(src['modes']);op=src['x'];u=min(old,j)
    self.fixed=float(op[-1]) if a.hold=='width' else a.gap
    self.par=np.zeros(2*j);self.par[:u-1]=op[:u-1];self.par[j-1:j-1+u]=op[old-1:old-1+u];self.par[-1]=float(src['gap']) if a.hold=='width' else op[-1]
    self.Z=B.Z;self.S=B.S;self.P=B.P;self.M=B.M;self.dm=B.Z[:,1:]*B.k
    self.Qder=np.fft.irfft(1j*B.der[:,None]*np.fft.rfft(np.eye(B.ng),axis=0),n=B.ng,axis=0)
    self.cap=importlib.import_module('199e704e_spherical_dirichlet').PolarDisk(-2*np.sqrt((1-a.p)/(1+a.p)),a.R,K=j,nr=a.cap_order,angular=B.ng+1)
    self.cache={}
 def basis(self,v):
    B=self.B;j=self.j;gap,W=(v[-1],self.fixed) if self.a.hold=='width' else (self.fixed,v[-1]);oth=v[:j-1];co=np.r_[(gap-B.lam[1:]@oth)/B.lam[0],oth];rho=B.r+B.Z[:,1:]@co
    return co,rho,W
 def radial(self,x,W):
    B=self.B;L=B.ref.L;ss=x*(L+W);i=ss>L;r,p,K=B.ref.waist(ss);a,b,c=B.left;P=BPoly.from_derivatives([L,L+W],[[a,-b,-a*c],[B.radius,-B.p,-B.K*B.radius]])
    r[i]=P(ss[i]);p[i]=-P(ss[i],1);K[i]=-P(ss[i],2)/r[i];return r,p,K,L+W
 def field(self,x,y,v,der=False):
    B=self.B;j=self.j;co,rho,W=self.basis(v);r,p,K,L=self.radial(x,W);iw=B.r/rho;D=self.M@(iw[:,None]*self.Qder);n=self.Z@y[:j+1];m=self.S@y[j+1:];l=(K+m*m)/n;dn=self.P@(iw[:,None]*(self.dm@y[j+1:])+p*(l-n));dm=D@l-2*p*y[j+1:];v0=-L/r
    if not der:return v0*np.vstack((dn,dm))
    def prod(U,s,V):return np.einsum('ai,ik,ib->abk',U,s,V,optimize=True)
    J=np.zeros((2*j+1,2*j+1,len(x)));J[:j+1,:j+1]=prod(self.P,-p*(l/n+1),self.Z);J[:j+1,j+1:]=(self.P@(iw[:,None]*self.dm))[:,:,None]+prod(self.P,2*p*m/n,self.S);J[j+1:,:j+1]=prod(D,-l/n,self.Z);J[j+1:,j+1:]=prod(D,2*m/n,self.S)-2*np.eye(j)[:,:,None]*p
    return J*v0
 def fun_jac(self,x,y,v):
    j=self.j;dp=np.zeros((2*j+1,2*j,len(x)))
    for i in list(range(j-1))+[2*j-1]:
        e=np.zeros_like(v);e[i]=4e-7;dp[:,i]=(self.field(x,y,v+e)-self.field(x,y,v-e))/(2*e[i])
    return self.field(x,y,v,True),dp
 def ends(self,v):
    k=v.tobytes()
    if k in self.cache:return self.cache[k]
    if len(self.cache)>384:self.cache.clear()
    B=self.B;j=self.j;co,rho,W=self.basis(v);Q=B.phi+B.S@(co/(B.k*B.r));H=v[j-1:2*j-1];s=self.cap.solve(H)
    if not np.isfinite(s['residual']) or s['residual']>1.e-8:raise ArithmeticError('true disk failed')
    b,A,E,la=self.cap.end;v=(b+A@s['u']+E@H)[:,0];sn=np.sin(2*np.arange(j+1)[:,None]*self.cap.theta)
    aa,nn,g=v[[0,2,3]]@self.cap.cos;mm,h=v[[1,4]]@sn;fac=np.sqrt(1-(g*g+h*h)/la[0]**2)*la[0]**2
    def ev(f):
        z=np.fft.rfft(f)/len(f);w=np.exp(1j*Q[:,None]*np.arange(len(z)));w[:,1:]*=2;return (w@z).real
    nd=B.P@ev(nn/fac);md=B.M@ev(mm/fac);out=np.r_[B.P@(-1/rho),np.zeros(j)],np.r_[nd[1:],md],nd[0];self.cache[k]=out;return out
 def bc(self,ya,yb,v):
    left,right,_=self.ends(v);return np.r_[ya-left,yb[1:]-right]
 def bc_jac(self,ya,yb,v):
    j=self.j;d=2*j+1;A=np.r_[np.eye(d),np.zeros((d-1,d))];B=np.r_[np.zeros((d,d)),np.eye(d)[1:]];p=np.zeros((2*d-1,d-1))
    for i in range(d-1):
        e=np.zeros_like(v);e[i]=2e-7/(1+(i-j+2)**2) if j-1<=i<2*j-1 else 2e-7;p[:,i]=(self.bc(ya,yb,v+e)-self.bc(ya,yb,v-e))/(2*e[i])
    return A,B,p
 def initial(self,x):
    a=self.a;src=self.src;old=int(src['modes']);j=self.j
    y=CubicHermiteSpline(src['bvp_nodes'],src['bvp_fields'].T,src['bvp_rate'].T)(x).T
    out=np.zeros((2*j+1,len(x)));q=min(old,j);out[:q+1]=y[:q+1];out[j+1:j+1+q]=y[old+1:old+1+q];return out

def main(a):
    src=np.load(a.state)
    s=Whole(a,src)
    L=s.B.ref.L;W=src['x'][-1];d=np.load(a.waist);st=float(d['arc_start']);x=np.unique(np.r_[np.linspace(0,1,a.stations),np.r_[0.,st+(L-st)*d['radius_knots'],L]/(L+W)]);x=x[np.r_[True,np.diff(x)>1e-11]];y=s.initial(x)
    print(json.dumps(dict(initial_bc=float(abs(s.bc(y[:,0],y[:,-1],s.par)).max()),modes=a.modes,hold=a.hold,nodes=len(x))),flush=True)
    z=solve_bvp(s.field,s.bc,x,y,p=s.par,fun_jac=s.fun_jac,bc_jac=s.bc_jac,tol=a.tol,bc_tol=a.bctol,max_nodes=a.max_nodes,verbose=2)
    j=s.j;B=s.B;co,rho,W=s.basis(z.p);gap=co@B.lam;xx=z.p.copy();xx[-1]=W;t=z.x;y=z.y;dy=z.sol(t,1);ut=np.linspace(0,1,811);Y=z.sol(ut);r,p,K,LL=s.radial(ut,W);n=B.Z@Y[:j+1];m=B.S@Y[j+1:];l=(K+m*m)/n;C=(abs((l+n)/2)+np.hypot((l-n)/2,m)).max();wall=s.ends(z.p);res=s.bc(y[:,0],y[:,-1],z.p)
    print(json.dumps(dict(status=z.status,success=z.success,nodes=len(t),max_residual=z.rms_residuals.max(),endpoint=float(abs(res).max()),cap_mean=float(y[0,-1]-wall[2]),n_range=[n.min(),n.max()],C=C,gap=gap,width=W)),flush=True)
    if not z.success:raise ArithmeticError(z.message)
    if z.success:
        tmp=a.out.with_suffix('.tmp.npz');np.savez_compressed(tmp,x=xx,gap=gap,modes=j,R=B.radius,p=B.p,radial=a.radial,cap_order=a.cap_order,waist=hashlib.sha256(a.waist.read_bytes()).hexdigest(),parent=hashlib.sha256(a.state.read_bytes()).hexdigest(),bvp_nodes=t,bvp_fields=y,bvp_rate=dy);tmp.replace(a.out)

def cold(a,folder):
    from scipy.integrate import solve_ivp
    j=3;a.modes=j;a.hold='gap';a.gap=.04;v=np.zeros(2*j);v[-1]=.55633
    skeleton=dict(R=.92,p=.72,modes=j,x=v.copy(),gap=a.gap);s=Whole(a,skeleton);B=s.B;W=v[-1];x=np.linspace(0,1,201)
    def rhs(t,y):
        r,p,K,L=s.radial(np.array([t]),W);n2=(1-p[0]**2)/r[0]**2;u,b=y
        return L/r[0]*np.array([p[0]*(1+K[0]/n2)*u-2*b,-2*K[0]*u/n2+2*p[0]*b])
    f=solve_ivp(rhs,(0,1),[a.gap/B.lam[0]/B.r**2,0.],t_eval=x,method='DOP853',rtol=2e-10,atol=1e-12,max_step=.01)
    r,p,K,L=s.radial(x,W);y=np.zeros((2*j+1,len(x)));y[0]=-np.sqrt(1-p*p)/r;y[1]=f.y[0];y[j+1]=f.y[1]
    v[j-1]=f.y[0,-1]*(-B.radius**2*(1+2*B.p)/6)
    file=folder/'predictor.npz';np.savez_compressed(file,**dict(skeleton,x=v,radial=105,bvp_nodes=x,bvp_fields=y,bvp_rate=s.field(x,y,v)))
    return file
def branch(a):
    a.folder.mkdir(parents=True,exist_ok=True);a.R=.92;a.p=.72;a.cap_order=8;a.radial=105;a.stations=161;a.max_nodes=2200;a.tol=3.e-6;a.bctol=2e-10;prev=cold(a,a.folder)
    for i,(j,g) in enumerate(((3,.04),(3,.12),(3,.21),(3,.29),(5,.29))):
        a.modes=j;a.hold='gap';a.gap=g;a.state=prev;a.out=a.folder/('start-%d.npz'%i);main(a);prev=a.out
    z=dict(np.load(prev));z['x']=z['x'].copy();z['x'][-1]=W_FIXED;prev=a.folder/'fixed-input.npz';np.savez_compressed(prev,**z)
    for j in a.orders:
        a.hold='width';a.modes=j;a.cap_order=9 if j<16 else 10;a.tol=5e-7 if j<16 else 5e-9;a.stations=131 if j<16 else 350;a.state=prev;a.out=a.folder/('degree-%d.npz'%j);main(a);prev=a.out
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('waist',type=Path);p.add_argument('folder',type=Path);p.add_argument('--orders',nargs='+',type=int,default=[6,8,10,12]);branch(p.parse_args())

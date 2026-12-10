"""Fit full spatial disks to the marked ray data with a regular Cartesian pole and four exact semi-geodesic jets on the flux-closed physical rim."""
import hashlib,json,math,sys
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import null_space
from scipy.special import betainc,beta
TAU=2*np.pi
def add(a,b):return a[:min(len(a),len(b))]+b[:min(len(a),len(b))]
def sub(a,b):return a[:min(len(a),len(b))]-b[:min(len(a),len(b))]
def mul(a,b):return np.stack([sum(a[k]*b[j-k] for k in range(j+1)) for j in range(min(len(a),len(b)))])
def inv(a):
    z=[1/a[0]]
    for j in range(1,len(a)):z.append(-z[0]*sum(a[k]*z[j-k] for k in range(1,j+1)))
    return np.array(z)
def rt(a):
    if np.any(a[0]<=0):raise ArithmeticError('nonpositive jet root')
    z=[np.sqrt(a[0])]
    for j in range(1,len(a)):z.append((a[j]-sum(z[k]*z[j-k] for k in range(1,j)))/(2*z[0]))
    return np.array(z)
def derivative(a):return np.arange(1,len(a))[:,None]*a[1:]
def dot(a,b):return add(add(mul(a[0],b[0]),mul(a[1],b[1])),mul(a[2],b[2]))
def cross(a,b):return [sub(mul(a[(i+1)%3],b[(i+2)%3]),mul(a[(i+2)%3],b[(i+1)%3])) for i in range(3)]
def scaled(a,z):return [mul(a,t) for t in z]
def plus(a,b):return [add(s,t) for s,t in zip(a,b)]
def ang(mode,t,d):
    columns=[np.ones_like(t) if d==0 else np.zeros_like(t)]
    for k in range(1,mode+1):columns.extend([k**d*np.cos(k*t+d*np.pi/2),k**d*np.sin(k*t+d*np.pi/2)])
    return np.array(columns).T
def smooth(x):
    v=np.clip(x,0,1);return v**3*(10+v*(-15+6*v)),30*v*v*(1-v)**2
class Port:
    def __init__(self,file):
        z=np.load(file);self.c=float(z['c']);a=z['position_controls'].copy()
        self.lam=float(np.mean(z['root_interval']));a[:,2]+=self.lam*z['height_direction_controls'][:,0]
        self.x=BSpline(z['knots'],a,9,extrapolate='periodic')
        g,w=np.polynomial.legendre.leggauss(8);self.g=(1+g)/2;self.w=w/2
        t=(np.arange(1024)[:,None]+self.g)/1024
        self.prefix=np.r_[0,np.cumsum(np.linalg.norm(self.x(t,1),axis=2)@self.w/1024)]
        self.J=self.prefix[-1]/TAU
    def clock(self,theta):
        u=np.asarray(theta)/TAU;k=np.floor(np.mod(u,1)*1024).astype(int);d=np.mod(u,1)-k/1024
        local=np.linalg.norm(self.x(k[:,None]/1024+d[:,None]*self.g,1),axis=2)@self.w
        return (self.prefix[k]+d*local)/self.J+TAU*np.floor(u)
    def physical(self,theta):
        t=theta/TAU;allj=np.stack([self.x(t,j)/(TAU**j*math.factorial(j)) for j in range(10)]);X=list(allj.transpose(2,0,1))
        p=list(map(derivative,X));a=list(map(derivative,p));U=cross(p,a);sp=rt(dot(p,p));iv=inv(sp);T=scaled(iv,p);u=rt(dot(U,U));binorm=scaled(inv(u),U);F=cross(binorm,T)
        b=self.c*mul(mul(sp,mul(sp,sp)),inv(u));one=np.zeros_like(b);one[0]=1
        N=plus(scaled(-rt(sub(one,mul(b,b))),F),scaled(b,binorm));V=cross(N,T);Np=list(map(derivative,N))
        k=mul(dot(Np,T),iv);m=mul(dot(Np,V),iv);n=mul(mul(m,m),inv(k))
        ds=lambda z:mul(derivative(z),iv)
        sig=-self.c;kl=add(ds(m),sig*sub(n,k));ml=sub(ds(n),2*sig*m)
        gamma=np.zeros_like(kl);gamma[0]=.49;nl=mul(add(sub(gamma,mul(n,kl)),2*mul(m,ml)),inv(k))
        kll=add(sub(ds(ml),sig*ds(m)),sub(sig*sub(nl,kl),sig**2*sub(n,k)))
        mll=add(sub(ds(nl),sig*ds(n)),sub(2*sig**2*m,2*sig*ml))
        nll=mul(sub(add(2*mul(ml,ml),2*mul(m,mll)),add(mul(n,kll),2*mul(kl,nl))),inv(k))
        E2=scaled(-n,N);E3=plus(scaled(-nl,N),plus(scaled(-mul(n,m),T),scaled(-mul(n,n),V)))
        E4=plus(scaled(sub(mul(n,add(mul(m,m),mul(n,n))),nll),N),plus(scaled(-add(2*mul(nl,m),mul(n,ml)),T),scaled(-3*mul(n,nl),V)))
        edge=np.stack([np.stack([z[:3] for z in row],axis=-1) for row in (X,V,E2,E3,E4)])
        edge[:,2]*=2
        return edge,sp[0],dict(k=k[0],m=m[0],n=n[0])
def basis(knots,d,r):
    count=len(knots)-6;return BSpline(knots,np.eye(count),5,extrapolate=False)(r,d)
def fit(points,nrad,mode):
    n,na=points[0];theta,rho,X=points[1:];knots=np.r_[[0]*5,np.linspace(0,1,nrad-4),[1]*5]
    A=basis(knots,0,rho);b0=basis(knots,0,[0])[0];b1=basis(knots,1,[0])[0];b2=basis(knots,2,[0])[0]
    Y=np.einsum('iu,ruc->ric',np.linalg.pinv(ang(mode,theta,0)),X[:-1].reshape(n,na,3))
    A=np.vstack((A,np.diff(np.eye(nrad),n=3,axis=0)*.03));C=[]
    for idx in range(2*mode+1):
        k=(idx+1)//2;constraints=([b0,b1] if k==0 else [b0,b2] if k==1 else [b0,b1] if k==2 else [b0,b1,b2])
        fixed=np.tile(X[-1] if idx==0 else np.zeros(3),(nrad,1));Z=null_space(np.array(constraints))
        rhs=np.vstack((Y[:,idx,:],np.zeros((nrad-3,3))))-A@fixed
        C.append(fixed+Z@np.linalg.lstsq(A@Z,rhs,rcond=1e-12)[0])
    return knots,np.stack(C,axis=1)
def weights(x,w,j):
    t=np.clip(x/w,0,1);H=1-betainc(6,6,t);j1=-(t*(1-t))**5/(w*beta(6,6));j2=-5*(t*(1-t))**4*(1-2*t)/(w*w*beta(6,6))
    pw=lambda k:x**k/math.factorial(k) if k>=0 else np.zeros_like(x)
    return (H*pw(j),-(j1*pw(j)+H*pw(j-1)),j2*pw(j)+2*j1*pw(j-1)+H*pw(j-2))
class Field:
    def __init__(self,port,knots,coef):
        self.port=port;self.knots=knots;self.coef=coef;self.mode=(coef.shape[1]-1)//2
    def precalc(self,r,theta):
        self.r=np.asarray(r);self.t=np.asarray(theta);self.arc=self.port.clock(self.t)
        self.edge,self.speed,self.edgeform=self.port.physical(self.t);self.BR=[];self.bound=[]
        for d in range(3):
            dirs=ang(self.mode,self.t,d);Z=np.einsum('ijc,uj->iuc',self.coef,dirs)
            self.BR.append([np.einsum('ri,iuc->ruc',basis(self.knots,i,self.r),Z) for i in range(3)])
            self.bound.append([(-1)**i*np.einsum('i,iuc->uc',basis(self.knots,i,[1])[0],Z) for i in range(5)])
    def jets(self,L,widths):
        ww=np.array([weights(1-self.r,w,j) for j,w in enumerate(widths)]);out=[]
        for i,d in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
            z=np.stack([L**j*self.edge[j,d]-self.bound[d][j] for j in range(5)])
            out.append(self.BR[d][i]+np.einsum('jr,juc->ruc',ww[:,i],z))
        return out
    def price(self,L,widths):
        X,R,U,RR,RU,UU=self.jets(L,widths);crossv=np.cross(R,U);area=np.linalg.norm(crossv,axis=2)
        N=crossv/np.maximum(1e-30,area)[:,:,None]
        def dp(a,b):return np.einsum('...i,...i->...',a,b)
        a,b,c=dp(R,R),dp(R,U),dp(U,U);ii=-dp(RR,N);ij=-dp(RU,N);jj=-dp(UU,N);det=area**2
        tr=(c*ii-2*b*ij+a*jj)/det;kg=(ii*jj-ij**2)/det;root=np.sqrt(np.maximum(0,tr*tr-4*kg))
        k1=(tr-root)/2;k2=(tr+root)/2;foil=.286*np.maximum(abs(k1),abs(k2))
        shift,dshift=smooth(self.r/.25);jac=1+shift[:,None]*(self.speed[None,:]/self.port.J-1)
        twist=dshift[:,None]*(self.arc-self.t)[None,:]/.25
        R=R-(twist/jac)[:,:,None]*U;U=U/(jac*self.r[:,None])[:,:,None]
        g11,g12,g22=dp(R,R),dp(R,U),dp(U,U)
        mean=lambda y:np.sum(y*jac,axis=1)/np.sum(jac,axis=1)
        h11,h12,h22=map(lambda x:mean(x)[:,None],(g11,g12,g22));detH=h11*h22-h12*h12
        gt=(h22*g11-2*h12*g12+h11*g22)/detH;gd=(g11*g22-g12*g12)/detH;dr=np.sqrt(np.maximum(0,gt*gt-4*gd));lo=2*gd/(gt+dr);hi=(gt+dr)/2
        return dict(gram=[float(lo.min()),float(hi.max())],focal=float(foil.max()),min_K=float(kg.min()),shape=[float(k1.min()),float(k2.max())],point_radius=float(np.linalg.norm(X,axis=2).max()),min_area_scaled=float((area/self.r[:,None]).min()),focal_foot=[float(self.r[np.unravel_index(np.argmax(foil),foil.shape)[0]]),float(self.t[np.unravel_index(np.argmax(foil),foil.shape)[1]])],Pmin=float((dp(X*np.array([1,1,.01]),N)-.286*dp(N*np.array([1,1,.01]),N)).min()))
    def pole(self):
        ts=np.array([0,np.pi/4,np.pi/2]);b=basis(self.knots,2,[0])[0];z=np.einsum('i,ijc,uj->uc',b,self.coef,ang(self.mode,ts,0));xx,m,yy=z;xy=m-(xx+yy)/2
        return dict(xx=xx.tolist(),xy=xy.tolist(),yy=yy.tolist(),mean_polar_coefficient=float(xx@yy-xy@xy))
def run():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    rim=next(root.rglob('constant-curvature-chiral-rim-with-exact-vanishing-codazzi-period.npz'));assert hashlib.sha256(rim.read_bytes()).hexdigest()==cfg['rim'];port=Port(rim)
    p=next(root.rglob('full-second-jet-physical-chiral-disk-1.npz'));z=np.load(p);n,na=41,128;X=z['position'];a=TAU*(np.arange(na)/na+19/8192);rho=z['rho'][:-1:na]
    bank=((n,na),a,rho,X);best=None;rows=[];fields={}
    for nr,k in cfg['fits']:
        kn,C=fit(bank,nr,k);Y=Field(port,kn,C);fields[nr,k]=Y
        rr=np.unique(np.r_[np.linspace(.004,1,101),1-np.geomspace(.000002,.035,31)]);t=TAU*(np.arange(384)+.217)/384
        Y.precalc(rr,t)
        for L in cfg['L']:
            for w in cfg['widths']:
                vals=Y.price(L,w);score=(max(0,vals['focal']-1)+2*max(0,-vals['Pmin'])+.06*max(-np.log(max(1e-16,vals['gram'][0])),np.log(vals['gram'][1])))
                row=dict(nr=nr,k=k,L=L,widths=w,score=float(score),**vals);rows.append(row)
                if best is None or score<best['score']:best=row
    Y=fields[best['nr'],best['k']];w=best['widths'];L=best['L'];tt=TAU*(np.arange(1024)+.481)/1024
    rr=np.unique(np.r_[np.linspace(.001,1,197),1-np.geomspace(.0000002,.07,57)]);Y.precalc(rr,tt);check=Y.price(L,w)
    output=out/'actual-pole-regular-spatial-cap-with-four-complete-semi-geodesic-rim-jets.npz';np.savez_compressed(output,bulk_knots=Y.knots,bulk_xyz=Y.coef,L=L,widths=w,port=cfg['rim'],mesh_sha=hashlib.sha256(p.read_bytes()).hexdigest())
    report=dict(chosen=best,independent=check,pole=Y.pole(),position_sha=hashlib.sha256(output.read_bytes()).hexdigest(),trials=len(rows),source_rim=cfg['rim'],J=port.J)
    print(json.dumps(report),flush=True);(out/'all-true-spatial-candidates.json').write_text(json.dumps(rows));(out/'chosen-spatial-candidate.json').write_text(json.dumps(report))
if __name__=='__main__':run()

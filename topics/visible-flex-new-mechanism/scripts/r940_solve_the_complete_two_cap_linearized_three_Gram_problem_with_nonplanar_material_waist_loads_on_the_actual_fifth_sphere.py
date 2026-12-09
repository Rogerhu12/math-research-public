"""A nonplanar rectifying material waist and a clamped spatial response on both full caps of the fifth controlled sphere."""
from pathlib import Path
import json,hashlib,sys,time
import numpy as np
from scipy import sparse
from scipy.interpolate import BSpline
from scipy.sparse.linalg import splu
from numpy.polynomial import chebyshev as ch
from numpy.polynomial.polynomial import polyval,polyder

Q0=np.array([[1,0,0,-10,15,-6],[0,0,0,10,-15,6],[0,1,0,-6,8,-3],[0,0,0,-4,7,-3],[0,0,.5,-1.5,1.5,-.5],[0,0,0,.5,-1,.5]])
HALF=.025
def herm(f,y,order=0):
    n=len(f)-1;j=np.minimum((y*n).astype(int),n-1);v=y*n-j
    rows=np.stack([f[j,0],f[j+1,0],f[j,1],f[j+1,1],f[j,2],f[j+1,2]],axis=1)
    co=np.stack([polyval(v,polyder(row,m=order))*n**(order-p) for row,p in zip(Q0,(0,0,1,1,2,2))],axis=1)
    return np.einsum('yj,yjk->yk',co,rows)

def xy(z):
    return np.stack((z.real,z.imag),axis=-1)

class World:
    def __init__(self,path):
        if hashlib.sha256(path.read_bytes()).hexdigest()!='6294025bcd79e5f60379490a225512f5602a152249345c412e8a860c510470ae':
            raise ValueError('wrong literal world')
        with np.load(path) as a:self.H=a['H'];self.Z=a['Z'];self.mcoef=a['mass'];self.k=a['horizontal_modes']
        self.b=self.H[0,0].copy();self.b[self.k==1]+=1
        self.vertical_k=2*np.arange(1,self.Z.shape[-1]);self.m0=self.mass(np.array([0.]))[0]
    def mass(self,y):
        j=np.minimum((y*len(self.mcoef)).astype(int),len(self.mcoef)-1)
        return ch.chebval(2*(y*len(self.mcoef)-j)-1,self.mcoef[j].T,tensor=False)
    def curve(self,t,n):
        return ((1j*self.k)**n*self.b)@np.exp(1j*np.outer(self.k,t))
    def tangent(self,y,theta):
        s=1-y**4;r=np.sqrt(s);m=self.mass(y);d=y**6+s*m*m
        ex=np.exp(1j*np.outer(self.k,theta));at=np.exp(1j*theta)
        av=herm(self.H,y)@ex+at;ay=herm(self.H,y,1)@ex
        ath=(herm(self.H,y)*(1j*self.k))@ex+1j*at
        co=np.cos(np.outer(self.vertical_k,theta));sn=np.sin(np.outer(self.vertical_k,theta))
        z=herm(self.Z,y);zy=herm(self.Z,y,1)
        b=z[:,1:]@co;bu=-(z[:,1:]*self.vertical_k)@sn
        val=z[:,:1]+s[:,None]*b
        u=7*val+y[:,None]*(zy[:,:1]-4*y[:,None]**3*b+s[:,None]*(zy[:,1:]@co))
        l=-y[:,None]**3*av+.5*s[:,None]*ay;w=m[:,None]+.5*y[:,None]**6*u
        f=np.concatenate((xy(l),(r[:,None]*w)[...,None]),axis=2)/np.sqrt(d)[:,None,None]
        q=np.concatenate((xy(ath),(r[:,None]*y[:,None]**7*bu)[...,None]),axis=2)
        return f,q,r,d
    def rim(self,th):
        g=self.curve(th,0);v=self.curve(th,1);acc=self.curve(th,2);jerk=self.curve(th,3)
        speed=abs(v);tp=v/speed;nn=1j*tp;dsp=(v.conj()*acc).real/speed
        ddsp=(abs(acc)**2+(v.conj()*jerk).real-dsp*dsp)/speed
        k=(v.conj()*acc).imag/speed**3;kp=(v.conj()*jerk).imag/speed**3-3*k*dsp/speed
        if np.min(k)<=.2:raise ValueError('waist normal is unusable')
        return g,speed,dsp,ddsp,tp,nn,k,kp
    def loads(self,th,modes):
        g,l,lp,lpp,t,n,k,kp=self.rim(th)
        h=[];hu=[];b=[];bu=[]
        for j,kind in modes:
            base=np.exp(1j*j*th)*(1 if kind==0 else -1j)
            f,f1,f2,f3=[((1j*j)**a*base).real for a in range(4)]
            fs=f1/l;fss=f2/l**2-f1*lp/l**3
            fsu=f2/l-f1*lp/l**2;fssu=f3/l**2-3*f2*lp/l**3-f1*lpp/l**3+3*f1*lp**2/l**4
            b.append(-fs*t-fss/k*n)
            bu.append(-fsu*t-fs*(k*l)*n-(fssu/k-fss*kp/k**2)*n+(fss/k)*(k*l)*t)
            h.append(f);hu.append(f1)
        return [np.stack(a,axis=-1) for a in (h,hu,b,bu)]
    def lift(self,y,l,d,r):
        h,hu,b,bu=l;chi=(1-y**3)**3;chi_y=-9*y*y*(1-y**3)**2
        v=HALF+2*self.m0*y
        wy=np.stack((b.real*(chi_y*v+2*self.m0*chi),b.imag*(chi_y*v+2*self.m0*chi),chi_y*h),axis=1)*r/(2*np.sqrt(d))
        if r==0:wt=np.zeros_like(wy)
        else:wt=np.stack((bu.real*chi*v,bu.imag*chi*v,hu*chi),axis=1)/r
        return wy,wt
def matrix_fields(a,b,p,q):
    return np.stack((2*np.einsum('ij,ijk->ik',p,a),np.sqrt(2)*(np.einsum('ij,ijk->ik',q,a)+np.einsum('ij,ijk->ik',p,b)),2*np.einsum('ij,ijk->ik',q,b)),axis=1)

class Bank:
    def __init__(self,w,ns,mm):
        self.w=w;self.ns=ns;self.mm=mm;self.loads=[(m,j) for m in (2,4,6) for j in (0,1)]
        breaks=np.linspace(0,1,ns+1);kn=np.r_[[0.]*5,breaks,[1.]*5]
        self.rad=BSpline(kn,np.eye(len(kn)-6),5);self.nrad=len(kn)-9
        ang=[(a,m,j) for a in range(3) for m in range(mm+1) if ((m%2==1)==(a<2)) for j in range(1 if m==0 else 2)]
        self.ax,self.mode,self.cs=np.array(ang).T
        self.q=np.minimum(3,self.mode);self.nc=self.nrad*len(ang)
    def slices(self,ys,th):
        w=self.w;p,q,r,d=w.tangent(ys,th);loads=w.loads(th,self.loads)
        mat=self.rad(ys)[:,3:];dy=self.rad(ys,1)[:,3:]
        wave=np.exp(1j*np.outer(th,self.mode))*np.where(self.cs,-1j,1)[None,:];at=(1j*self.mode*wave).real;au=wave.real
        for i,y in enumerate(ys):
            ia=np.flatnonzero((mat[i]!=0)|(dy[i]!=0));rad=mat[i,ia];dv=dy[i,ia];nq=self.q
            rp=r[i]**np.maximum(0,nq-1)
            ry=(-2*y**3*nq*rp*rad[:,None]+r[i]**(nq+1)*dv[:,None])/(2*np.sqrt(d[i]))
            rt=rad[:,None]*rp*np.where(self.mode==0,0,1)
            Y=au[:,None,:]*ry;T=at[:,None,:]*rt
            a=p[i][:,self.ax][:,None,:];b=q[i][:,self.ax][:,None,:]
            z=np.stack((2*a*Y,np.sqrt(2)*(b*Y+a*T),2*b*T),axis=1).reshape(len(th)*3,-1)
            cols=(ia[:,None]*len(nq)+np.arange(len(nq))).ravel()
            lift=matrix_fields(*w.lift(y,loads,d[i],r[i]),p[i],q[i]).reshape(len(th)*3,-1)
            yield z,cols,lift
    def normal(self,ys,th):
        H=sparse.lil_matrix((self.nc,self.nc));m=np.zeros((self.nc,len(self.loads)))
        for A,cols,L in self.slices(ys,th):
            if len(cols):
                H[np.ix_(cols,cols)]+=A.T@A;m[cols]-=A.T@L
        return H.tocsc(),m
    def gram(self,ys,th,coef):
        grams=[];peak=np.zeros(len(self.loads));worst=np.zeros(3)
        for a,c,l in self.slices(ys,th):
            j=a@coef[c]+l;grams.append(j.T@j);peak=np.maximum(peak,abs(j).max(axis=0))
        S=sum(grams)/(len(ys)*len(th))
        ev,V=np.linalg.eigh(S);return ev,V,peak
    def price(self,ys,th,coef,load):
        mx=0.;acc=0.;where=[];comp=np.zeros(3)
        for i,(a,c,l) in enumerate(self.slices(ys,th)):
            v=((a@coef[c]+l)@load).reshape(-1,3);d=.5*(v[:,0]-v[:,2]);h=.5*(v[:,0]+v[:,2])
            eig=abs(h)+np.sqrt(d*d+v[:,1]**2/2)
            k=np.argmax(eig)
            if eig[k]>mx:mx=float(eig[k]);where=[float(ys[i]),float(th[k])]
            comp=np.maximum(comp,np.max(abs(v)*np.array([1,1/np.sqrt(2),1]),axis=0));acc+=np.sum(v*v)
        return dict(peak_operator=mx,components=comp.tolist(),peak_at=where,rms=float(np.sqrt(acc/(len(ys)*len(th)))))
def run(root,out):
    out.mkdir(exist_ok=True);p,=root.rglob('frozen-closed-polynomial-cap-and-mass.npz');w=World(p)
    history=[]
    for ns,mm in ((15,9),(29,15),(41,19)):
        bank=Bank(w,ns,mm);th=2*np.pi*(np.arange(6*mm+28)+.171)/(6*mm+28)
        ys=np.r_[0.,1.,(np.arange(ns*3+12)+.5)/(ns*3+12)]
        H,rhs=bank.normal(ys,th);diag=H.diagonal();scale=1/np.sqrt(np.maximum(diag,1e-24))
        D=sparse.diags(scale);M=(D@H@D).tocsc();T,vec,pk=None,None,None
        yh=np.r_[0.,(np.arange(5*ns+34)+.677)/(5*ns+34),1.,1-1e-9]
        uh=2*np.pi*(np.arange(8*mm+47)+.318)/(8*mm+47);res=[]
        for damping in (1e-8,1e-11,1e-14):
            coef=scale[:,None]*splu(M+sparse.eye(bank.nc,format='csc')*damping).solve(scale[:,None]*rhs)
            ev,V,pk=bank.gram(ys,th,coef);v=V[:,0];held=bank.price(yh,uh,coef,v)
            res.append(dict(damping=damping,training_singular=np.sqrt(np.maximum(ev,0)).tolist(),load=v.tolist(),held=held))
            if T is None or held['rms']<T:T=held['rms'];best=coef;vec=v
        tag='waist-response-'+str(ns)+'-'+str(mm)
        np.savez_compressed(out/(tag+'.npz'),coefficients=best,load=vec,ns=ns,mm=mm,waist_modes=bank.loads)
        row=dict(ns=ns,mm=mm,columns=bank.nc,runs=res,best_held=bank.price(yh,uh,best,vec),file=tag+'.npz')
        history.append(row);print('COMPLETE TWO CAP WAIST RESPONSE',json.dumps(row,separators=(',',':')),flush=True)
    (out/'whole-linear-response.json').write_text(json.dumps(history,separators=(',',':'),allow_nan=False))
if __name__=='__main__':run(*map(Path,sys.argv[1:3]))
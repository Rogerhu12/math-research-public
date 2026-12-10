"""One spherical development per actual hard cylinder, with a free radial metric.
The Gauss residual, the actual integrated surface, and its two join frames are
evaluated separately. A chart-floor violation is always retained as a failure.
"""
import json, math
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation
from directed_cylindrical_hard_geometry import WORDS

def dmat(n, order):
    u=np.linspace(0,1,n)
    D=np.zeros((n,n))
    for i,z in enumerate(u):
        ind=np.arange(min(max(i-3,0),n-7),min(max(i-3,0),n-7)+7)
        v=(u[ind]-z)*(n-1)
        D[i,ind]=np.linalg.solve(np.array([v**j for j in range(7)]),
                                 np.eye(7)[order]*math.factorial(order))*(n-1)**order
    return D

def dq(f,order=1):
    n=f.shape[1]
    k=1j*np.fft.fftfreq(n,1/n)
    if not order%2==0:k[n//2]=0
    return np.fft.ifft(np.fft.fft(f,axis=1)*(k**order).reshape((1,n)+(1,)*(f.ndim-2)),axis=1).real

def norm(X):return np.linalg.norm(X,axis=-1)
def dot(X,Y):return np.sum(X*Y,axis=-1)
def unit(X):return X/np.maximum(norm(X),1e-12)[...,None]
def sat(x):return np.clip(x,-5e4,5e4)

class Shoulder:
    def __init__(self, o, n, m, deg, jmax):
        A,R,b,_,_,_,H,dx,tilt,_=o
        self.q=q=2*np.pi*np.arange(m)/m
        self.u=np.linspace(0.,1.,n)[:,None]
        self.D=dmat(n,1);self.D2=dmat(n,2)
        self.R=R;self.zr=b*(1+.05*np.pi/2)
        self.o=np.array([0,0,.2])
        ct,st=np.cos(tilt),np.sin(tilt)
        rot=np.array([[ct,0,st],[0,1,0],[-st,0,ct]])
        x,y=np.cos(q),np.sin(q)
        z=np.zeros_like(q);one=np.ones_like(q)
        theta=A*x
        xt=np.stack((np.cos(theta),z,-np.sin(theta)),axis=1)@rot.T
        yt=np.stack((z,one,z),axis=1)@rot.T
        bend=np.stack((-A*np.sin(theta),z,-A*np.cos(theta)),axis=1)@rot.T
        self.P=np.stack((np.sin(theta)/A,y,(np.cos(theta)-1)/A),axis=1)@rot.T+[dx,0,H]
        self.U=x[:,None]*xt+y[:,None]*yt
        self.acc=x[:,None]**2*bend
        self.T=-y[:,None]*xt+x[:,None]*yt
        self.Pout=np.stack((R*x,R*y,z+self.zr),axis=1)
        self.Uout=np.stack((x,y,z),axis=1)
        self.Tout=np.stack((-y,x,z),axis=1)
        p=self.P-self.o
        self.w0=dot(p,p)/2;self.ws0=dot(p,self.U);self.wss0=1+dot(p,self.acc)
        self.w1=(R**2+(self.zr-.2)**2)/2
        u=self.u
        t=np.clip((1-u)/.2,0,1)
        self.tail_gate=t**14*(1+14*(1-t)+105*(1-t)**2)
        self.osc=np.zeros_like(t)
        active=(t>0)&(t<1)
        self.osc[active]=t[active]**8*(1-t[active])**4*np.sin(2*np.pi/t[active])
        bubble=64*u**3*(1-u)**3*self.tail_gate
        self.rad=bubble*np.polynomial.legendre.legvander((2*u-1)[:,0],deg-1)
        # cos(jq) follows the true y-mirror; both odd and even angular modes enter.
        self.ang=np.cos(np.arange(jmax+1)[:,None]*q)
        self.deg=deg;self.j=jmax
        self.u0=np.array([0.,0.,0.])
    def fields(self,p):
        nrad=self.deg;L=p[0];u=self.u;r1=self.R+L*(u-1)
        inner=1+L*u
        blend=u**3*(10-15*u+6*u*u)
        r=r1+(inner-r1)*(1-blend)*self.tail_gate+self.rad@p[1:1+nrad,None]+.025*self.osc
        r=np.broadcast_to(r,(len(u),len(self.q)))
        wout=.5*((self.R+L*(u-1))**2+(self.zr-.2)**2)
        # Quintic interpolation of w and its two proper radial derivatives.
        wlin=.5*((self.R-L)**2+(self.zr-.2)**2)
        b0=(1-u)**3*(1+3*u+6*u*u)
        b1=u*(1-u)**3*(1+3*u)
        b2=u*u*(1-u)**3/2
        w=wout+self.tail_gate*(b0*(self.w0-wlin)+b1*L*(self.ws0-(self.R-L))+b2*L*L*(self.wss0-1))
        w+=self.rad@p[1+nrad:].reshape(nrad,self.j+1)@self.ang
        return r,w,L

    def calc(self,p,detail=False):
        r,w,L=self.fields(p);D=self.D;rr=np.maximum(.12,r)
        ws=(D@w)/L; wss=self.D2@w/L**2
        wp=dq(w); rp=(D@r)/L
        h2=2*w-ws*ws-(wp/rr)**2
        K=-(self.D2@r)/(L*L*rr)
        gauss=(wss-1)*(dq(w,2)/rr**2+rp*ws/rr-1)-((D@wp)/L/rr-rp*wp/rr**2)**2-K*h2
        rho=np.sqrt(np.maximum(.015,2*w))
        rho_u=L*ws/rho;rho_q=wp/rho
        a2=(L**2-rho_u**2)/rho**2
        a=np.sqrt(np.maximum(.02,a2))
        b=-rho_u*rho_q/(rho**2*a)
        c2=(r**2-rho_q**2)/rho**2-b*b
        c=np.sqrt(np.maximum(.02,c2))
        spin=(D@b-dq(a))/c
        v=unit(self.P-self.o); first=unit(self.U-dot(self.U,v)[:,None]*v)
        F=np.stack((v,first,np.cross(v,first)),axis=2)
        dirs=[v]
        step=1/(len(r)-1)
        for j in range(len(r)-1):
            k=(spin[j]+spin[j+1])/2
            speed=(a[j]+a[j+1])/2
            rot=Rotation.from_rotvec(step*np.stack((k,np.zeros_like(k),speed),axis=1))
            F=F@rot.as_matrix(); dirs.append(F[:,:,0].copy())
        X=self.o+rho[...,None]*np.array(dirs)
        Xu=np.einsum('ij,jqa->iqa',D,X)/L
        Xuu=np.einsum('ij,jqa->iqa',self.D2,X)/L**2
        Xq=dq(X);Xuq=dq(Xu);Xqq=dq(X,2)
        E=dot(Xu,Xu);M=dot(Xu,Xq)/rr;G=dot(Xq,Xq)/rr**2
        N=unit(np.cross(Xu,Xq));ell=dot(N,Xuu);mix=dot(N,Xuq)/rr;nu=dot(N,Xqq)/rr**2
        det=E*G-M*M
        tr=(G*ell-2*M*mix+E*nu)/np.maximum(1e-5,det)
        prod=(ell*nu-mix**2)/np.maximum(1e-5,det)
        cur=abs(tr/2)+np.sqrt(np.maximum(0,(tr/2)**2-prod))
        seam=[X[-1]-self.Pout,Xu[-1]-self.Uout,Xq[-1]-self.R*self.Tout,
              Xuu[-1],Xuq[-1]-self.Tout,Xqq[-1]+self.R*self.Uout]
        cap=[X[0]-self.P,Xu[0]-self.U,Xq[0]-self.T,
             Xuu[0]-self.acc,Xuq[0]-dq(self.U[None])[0],Xqq[0]-dq(self.T[None])[0]]
        form=np.maximum.reduce((abs(E-1),abs(M),abs(G-1)))
        if detail:
            return dict(G=float(form.max()),E=float(abs(E-1).max()),F=float(abs(M).max()),angularG=float(abs(G-1).max()),
                Gauss=float(abs(gauss).max()),h2min=float(h2.min()),a2min=float(a2.min()),c2min=float(c2.min()),
                realC=float(cur.max()),area2min=float(det.min()),rmin=float(r.min()),L=float(L),
                outer6=[float(norm(z).max()) for z in seam],inner6=[float(norm(z).max()) for z in cap],
                upperRadius=float(norm(X-[0,0,.5]).max()),Zrange=[float(X[:,:,2].min()),float(X[:,:,2].max())])
        block=[.15*np.arcsinh(gauss),E-1,M,G-1,8*np.minimum(0,h2-.03),5*np.minimum(0,r-.39),
               3*np.minimum(0,2*w-.15),.04*np.log1p(np.maximum(0,cur-2.6))]
        for i,z in enumerate(seam):
            block.append((3 if i<2 else .8 if i==2 else .08)*np.sqrt(len(r))*z)
        block.extend([.2*np.sqrt(len(r))*z for z in cap[1:]])
        return np.concatenate([sat(z).ravel() for z in block]+[.02*p[1:]])

def main():
    out=[]
    for i,raw in enumerate(WORDS):
        for n,m,deg,j,steps in [(15,20,3,3,14),(19,24,4,4,18)]:
            model=Shoulder(raw,n,m,deg,j);check=Shoulder(raw,65,96,deg,j)
            p=np.zeros(1+deg*(j+2));p[0]=(2.0,2.15)[deg==4]
            lb=-.9*np.ones_like(p);ub=-lb;lb[0]=1.25;ub[0]=3.4
            ini=check.calc(p,True)
            ans=least_squares(model.calc,p,bounds=(lb,ub),max_nfev=steps,ftol=1e-10,xtol=1e-10,gtol=1e-10)
            row=dict(word=i,train=[n,m],mesh=[65,96],steps=steps,nfev=ans.nfev,reason=ans.status,
                     previous=ini,coarse=model.calc(ans.x,True),fine=check.calc(ans.x,True))
            print('SPHERE_RETURN '+json.dumps(row),flush=True);out.append(dict(row,controls=ans.x.tolist()))
            Path('actual_squared_radius.json').write_text(json.dumps(out))
if __name__=='__main__':main()

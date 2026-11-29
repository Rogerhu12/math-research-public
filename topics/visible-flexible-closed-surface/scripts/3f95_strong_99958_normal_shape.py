"""Shape operator and its two signed pointwise covectors for true position splines."""
import importlib.util
from pathlib import Path
import numpy as np
S=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location('N0',S/'native_project2.py');N=importlib.util.module_from_spec(sp);sp.loader.exec_module(N)
def dot(a,b):return np.sum(a*b,axis=-1)
class Geom:
    def __init__(self,D,n):
        self.D=D;self.n=n;cap=D.wide[0][1];half=np.pi/3
        self.t=np.unique(np.r_[np.linspace(0,cap,481),np.linspace(0,cap,n+1),.26663341645885286, .267,.4479800498753117])
        self.u=np.unique(np.r_[0,half,(np.arange(94)+.37)*half/94])
        self.keys=N.P.K[1:]
        J=D.old(self.t,self.u,self.keys);self.X=[J[k] for k in self.keys]
        self.r=[D.br.radial(self.t/cap,n,i)/(D.L*cap)**i for i in range(3)]
        self.a=[D.br.angular(N.dsc(D.wide[1]),self.u,i) for i in range(3)]
    def delta(self,C):
        rr=[R@C for R in self.r]
        return [np.einsum('tk,uck->tuc',rr[i],self.a[j],optimize=True) for i,j in self.keys]
    def shape(self,J):
        V,U,A,B,C=J;E=dot(V,V);F=dot(V,U);G=dot(U,U);cross=np.cross(V,U);ar=np.linalg.norm(cross,axis=-1);n=cross/ar[:,:,None]
        l,m,q=[dot(n,w) for w in (A,B,C)];rho=F/E;H=G-F*rho
        x=l/E;y=(m-rho*l)/np.sqrt(E*H);z=(q-2*rho*m+rho*rho*l)/H
        mean=(x+z)/2;span=np.hypot((x-z)/2,y);theta=.5*np.arctan2(2*y,x-z)
        return (mean+span,span-mean),theta,(E,F,G,ar,n)
    def peak(self,J):
        (p,q),_,_=self.shape(J);v=np.maximum(p,q);i,j=np.unravel_index(v.argmax(),v.shape)
        return float(v[i,j]),float(self.t[i]),float(self.u[j])
    def sites(self,J,threshold=7.2,ma=135):
        (up,dn),_,_=self.shape(J);out=[]
        for side,v in ((1,up),(-1,dn)):
            for h in range(0,len(self.t),6):
                for j in range(0,len(self.u),9):
                    w=v[h:h+6,j:j+9];y,x=np.unravel_index(w.argmax(),w.shape)
                    if w[y,x]>threshold:out.append((side,h+y,j+x,float(w[y,x])))
        return [(sg,i,j) for sg,i,j,_ in sorted(out,key=lambda v:-v[-1])[:ma]]
    def cuts(self,J,sites,dirs):
        if not sites:return np.empty((0,len(dirs))),np.empty(0)
        wall,theta,(E,F,G,ar,n)=self.shape(J)
        sg,i,j=map(np.array,zip(*sites));V,U,A,B,D=[x[i,j] for x in J];n=n[i,j];ar=ar[i,j];E=E[i,j];F=F[i,j];G=G[i,j]
        th=theta[i,j]+(sg<0)*np.pi/2;H=G-F**2/E;b=np.sin(th)/np.sqrt(H);a=np.cos(th)/np.sqrt(E)-F/E*b
        def times(x,y):return x[:,None]*y
        travel=times(a,V)+times(b,U);w=times(a*a,A)+times(2*a*b,B)+times(b*b,D);lam=dot(n,w)
        du1=dot(w,times(G/ar**2,V)-times(F/ar**2,U));du2=dot(w,times(E/ar**2,U)-times(F/ar**2,V))
        co=[times(-du1,n)-times(2*lam*a,travel),times(-du2,n)-times(2*lam*b,travel),times(a*a,n),times(2*a*b,n),times(b*b,n)]
        phi=[np.einsum('jc,jck->jk',times(sg,c),self.a[bb][j]) for c,(aa,bb) in zip(co,self.keys)]
        result=np.empty((len(sg),len(dirs)))
        for k,T in enumerate(dirs):
            W=[R@T for R in self.r]
            result[:,k]=sum(np.einsum('ij,ij->i',W[aa][i],p) for (aa,bb),p in zip(self.keys,phi))
        return result,sg*lam
def axpy(J,K,alpha):return [x+alpha*y for x,y in zip(J,K)]

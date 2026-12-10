"""Shoot from the true open flat circle by actual unit-speed geodesics.
Every acceleration is normal to the actual world immersion; no guessed
circumferential frame or division by n is used at the flat outlet.
"""
import json
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares
from scipy.interpolate import BSpline
from coaxial_real_shoulder import cap,e,D,H,BS,Zseat
from spindle_true_mixed_cauchy import stepjet

def d(q,order=1):
    a=np.fft.rfft(q,axis=0);k=1j*np.arange(len(a))
    return np.fft.irfft(a*(k**order).reshape((-1,)+(1,)*(q.ndim-1)),n=len(q),axis=0)
def norm(x):return np.sqrt(np.sum(x*x,axis=-1))
def dot(x,y):return np.sum(x*y,axis=-1)
class Geo:
    def __init__(self,R,tau,Q,N,J,K):
        self.R=R;self.tau=tau;self.Q=Q;self.N=N;self.J=J;self.K=K
        self.q=q=2*np.pi*np.arange(Q)/Q;self.grid=np.arange(2*N+1)/(2*N)
        self.rad=np.stack([np.cos(q),np.sin(q),0*q],axis=-1);self.tan=d(self.rad)
        self.Xi,self.Ui,self.Ai,self.Ni=cap(e,q);self.li=dot(self.Ai,self.Ni)
        self.delta=np.arctan2(-self.Ui[:,2],dot(self.Ui,self.rad))
        self.cos=np.cos(2*np.arange(J+1)[:,None]*q)
        # u increases inward. At u=1 the cap normal acceleration is fixed.
        u=self.grid
        self.on=np.array([stepjet((v-.016)/.095)[0] for v in u])
        self.bnd=np.array([stepjet((v-.82)/.13)[0] for v in u])
        self.far=np.array([stepjet((1-v-.014)/.095)[0] for v in u])
        knots=np.r_[[0.]*4,np.linspace(0,1,K-2)[1:-1],[1.]*4]
        assert len(knots)-4==K
        self.func=BSpline(knots,np.eye(K),3)(u)*self.on[:,None]*self.far[:,None]
        # Angle response of the symmetric baseline; a separate lambda is free.
        self.raw0=np.sin(np.pi*u)**2*self.on*self.far
        self.nvar=1+K*(J+1);self.previous=None
    def path(self,z,guard=False):
        N=self.N;q=self.q;Q=len(q);r=self.R;L=z[0]
        coeff=z[1:].reshape(self.K,self.J+1)
        # This base integrates approximately to the true axis tangent turning.
        a=self.grid
        ar=self.bnd[:,None]*self.li+2*self.raw0[:,None]*self.delta/L+(self.func@coeff)@self.cos
        X=r*self.rad+[0,0,Zseat];U=self.rad.copy();h=1/N
        Xs=[];Us=[];Ns=[];ls=[];bad=0.
        def dyn(x,u,idx):
            v=d(x);w=np.cross(u,v);s=norm(w);n=w/np.maximum(s[:,None],1e-7)
            return -L*u,-L*ar[idx,:,None]*n
        for i in range(N+1):
            if i%(max(1,N//12))==0 or i==N:
                V=d(X);nm=np.cross(U,V);nm/=np.maximum(norm(nm)[:,None],1e-10)
                Xs.append(X.copy());Us.append(U.copy());Ns.append(nm);ls.append(ar[2*i])
            if i==N:break
            k1,j1=dyn(X,U,2*i);k2,j2=dyn(X+h*k1/2,U+h*j1/2,2*i+1)
            k3,j3=dyn(X+h*k2/2,U+h*j2/2,2*i+1);k4,j4=dyn(X+h*k3,U+h*j3,2*i+2)
            X=X+h*(k1+2*k2+2*k3+k4)/6;U=U+h*(j1+2*j2+2*j3+j4)/6
        XX=np.array(Xs);UU=np.array(Us);NN=np.array(Ns);ll=np.array(ls)
        V=np.stack([d(x) for x in XX]);Vq=np.stack([d(x) for x in V]);Uq=np.stack([d(x) for x in UU])
        E=dot(UU,UU);F=dot(UU,V);G=dot(V,V);G0=np.mean(G,axis=1)[:,None];bar=np.maximum(G0,1e-12)
        mu=dot(Uq,NN);nu=dot(Vq,NN);det=np.maximum(1e-13,E*G-F**2)
        hh=(ll*G+nu*E-2*mu*F)/(2*det)
        C=abs(hh)+np.sqrt(np.maximum(0.,hh*hh-(ll*nu-mu*mu)/det))
        parts=[XX[-1]-self.Xi,UU[-1]-self.Ui,V[-1]-d(self.Xi),
               ll[-1,:,None]*NN[-1]-self.Ai,Uq[-1]-d(self.Ui),Vq[-1]-d(self.Xi,2)]
        if guard:
            return dict(nvar=len(z),L=float(L),E=float(np.max(abs(E-1))),F=float(np.max(abs(F)/np.sqrt(bar))),
                        G=float(np.max(abs(G/bar-1))),Rmin=float(np.min(np.sqrt(G0))),CapR=float(np.sqrt(G0[-1,0])),
                        realC=float(np.max(C)),minArea=float(np.min(np.sqrt(det))),
                        rim6=[float(np.max(norm(v))) for v in parts],maxXYZ=float(np.max(norm(XX))))
        n=len(XX);out=[2*(G/bar-1),.4*(E-1),.4*F/np.sqrt(bar),.19*np.arcsinh(np.maximum(0,C-.98/self.tau)),
                      .32*np.maximum(0,.34-np.sqrt(det)),np.sqrt(n)*.8*(np.sqrt(G0[-1])-1)]
        out.extend(np.sqrt(n)*(1.6 if i<3 else .33)*v for i,v in enumerate(parts))
        return np.concatenate([v.ravel() for v in out]+[.023*z[1:]])
def main():
    rows=[]
    for R,B in [(1.,3.78),(1.20,3.89),(1.35,4.02),(1.48,4.14)]:
        last=None
        for Q,N,J,K,bud in [(24,36,2,5,26),(40,60,4,6,34)]:
            m=Geo(R,B/10,Q,N,J,K);fine=Geo(R,B/10,96,204,J,K)
            z0=np.zeros(m.nvar);z0[0]=2.1
            if last:
                j0,k0,old=last;z0[0]=old[0]
                for a in range(j0+1):z0[1:].reshape(K,J+1)[:,a]=np.interp(np.linspace(0,1,K),np.linspace(0,1,k0),old[1:].reshape(k0,j0+1)[:,a])
            lo=np.r_[1.2,np.full(m.nvar-1,-4.2)];hi=np.r_[4.2,np.full(m.nvar-1,4.2)]
            sol=least_squares(m.path,z0,bounds=(lo,hi),max_nfev=bud,ftol=1e-9,xtol=1e-9,gtol=1e-9)
            y=dict(R=R,Dstar=B,train=[Q,N],fineGrid=[96,204],J=J,K=K,budget=bud,nfev=int(sol.nfev),
                   zero=fine.path(z0,True),coarse=m.path(sol.x,True),fine=fine.path(sol.x,True))
            rows.append(dict(y,controls=sol.x.tolist()));print('COAXIAL_WORLD_GEODESICS '+json.dumps(y),flush=True)
            last=J,K,sol.x
    Path('full_coaxial_world_geodesics.json').write_text(json.dumps(rows))
if __name__=='__main__':main()
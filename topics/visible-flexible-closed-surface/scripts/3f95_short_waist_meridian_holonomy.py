"""Price positions and frames at an entire meridian end by differentiating the discrete Euclidean frame product."""
from pathlib import Path
import numpy as np


def product(A,dl,dm):
    identity=np.broadcast_to(np.eye(4),A.shape)
    v=identity.copy();x=np.zeros_like(A);y=x.copy();e=v.copy();l=x.copy();m=x.copy()
    for j in range(1,15):
        x=(x@A+v@dl)/j;y=(y@A+v@dm)/j;v=(v@A)/j
        e+=v;l+=x;m+=y
    return e,l,m


class Contact:
    def __init__(self,model,front,count):
        self.model=model;self.count=count
        self.u=np.linspace(0,np.pi/3,count)
        self.orders=model.ks
        self.co=np.column_stack((np.ones(count),np.cos(np.outer(self.u,self.orders))))
        self.si=np.sin(np.outer(self.u,self.orders))
        t,w=np.polynomial.legendre.leggauss(40)
        self.quad=(t+1)/2;self.w=w/2
        with np.load(front,allow_pickle=False) as f:c=f['coef'][0].copy();cut=float(f['v'][0])
        ks=np.arange(c.shape[1]);q=np.exp(1j*np.outer(ks,self.u));q[1:]*=2
        def pos(a,b):
            return np.einsum('kc,ku->uc',c[a],q*((1j*ks)**b)[:,None]).real
        p,e1,e2=pos(0,0),pos(1,0),pos(0,1)
        a=np.linalg.norm(e1,axis=1);f=np.linalg.norm(e2,axis=1)
        normal=np.cross(e1,e2);normal/=np.linalg.norm(normal,axis=1)[:,None]
        dot=lambda q:np.sum(pos(*q)*normal,axis=1)
        self.shape_values=np.r_[dot((0,2))/f**2,dot((1,1))/(a*f),dot((2,0))/a**2]
        self.shape_matrix=np.vstack((self.co@model.N,self.si@model.M,self.co@model.L))
        e1/=np.linalg.norm(e1,axis=1)[:,None];n=np.cross(e1,e2);n/=np.linalg.norm(n,axis=1)[:,None]
        e2=np.cross(n,e1)
        self.target=np.zeros((count,4,4));self.target[:,:3]=np.stack((e1,e2,n,p),axis=-1);self.target[:,3,3]=1
        self.L=self.co@model.L;self.M=self.si@model.M
        a=model.arc[:,None,None,None]
        self.dl=np.zeros((len(model.arc),1,4,4));self.dm=self.dl.copy()
        self.dl[:,:,2,0]=model.arc[:,None];self.dl[:,:,0,2]=-model.arc[:,None]
        self.dm[:,:,2,1]=model.arc[:,None];self.dm[:,:,1,2]=-model.arc[:,None]
        self.dx=np.zeros((len(model.arc),1,4,4));self.dx[:,:,0,3]=model.arc[:,None]

    def initial(self,X):
        f=self.model.fi;ns=X[0,1:self.model.d+1];K=self.orders
        def direction(u):
            D=-f*np.sin(u[...,None]*K)/K
            a=u+D@ns;T=np.stack((-np.sin(a),np.cos(a),0*a),axis=-1)
            dT=np.stack((-np.cos(a),-np.sin(a),0*a),axis=-1)[...,None]*D[...,None,:]
            return T,dT
        def segment(u):
            t=u[...,None]*self.quad
            T,dT=direction(t)
            return (f*u[...,None]*np.einsum('...jc,j->...c',T,self.w),
                    f*u[...,None,None]*np.einsum('...jcd,j->...cd',dT,self.w))
        xy,dxy=segment(self.u);base,db=segment(np.array(2*np.pi/3))
        xy[:,0]-=(2/3)*base[0];dxy[:,0]-=(2/3)*db[0]
        T,dT=direction(self.u);e1=np.zeros_like(T);e1[:,2]=-1
        n=np.cross(e1,T)
        dn=np.stack((dT[:,1],-dT[:,0],0*dT[:,0]),axis=1)
        F=np.zeros((self.count,4,4));F[:,:3]=np.stack((e1,T,n,xy),axis=-1);F[:,3,3]=1
        DF=np.zeros((self.count,self.model.d,4,4));DF[:,:,:3,1]=dT.transpose(0,2,1)
        DF[:,:,:3,2]=dn.transpose(0,2,1);DF[:,:,:3,3]=dxy.transpose(0,2,1)
        return F,DF

    def equations(self,X):
        n,w=X.shape;d=self.model.d;mid=(X[:-1]+X[1:])/2
        l=mid@self.L.T;m=mid@self.M.T
        E,Jl,Jm=product(self.dx+l[:,:,None,None]*self.dl+m[:,:,None,None]*self.dm,self.dl,self.dm)
        F,DF=self.initial(X);prefix=[]
        for P in E:
            prefix.append(F);F=F@P
        back=np.broadcast_to(np.eye(4),(self.count,4,4)).copy()
        lf=np.zeros_like(E);mf=lf.copy()
        for i in reversed(range(n-1)):
            lf[i]=prefix[i]@Jl[i]@back;mf[i]=prefix[i]@Jm[i]@back;back=E[i]@back
        select=lambda z:z[...,:3,[0,1,3]].reshape(*z.shape[:-2],9)
        W=np.array([.5,.5,1.]*3)/np.sqrt(self.count)
        # Price the six physical tangent components and the three position components.
        disp=select(F-self.target)*W
        D=((select(lf)*W)[...,None]*self.L[None,:,None,:]+(select(mf)*W)[...,None]*self.M[None,:,None,:])/2
        j=np.zeros((self.count,9,n,w));D=D.transpose(1,2,0,3);j[:,:,:-1]+=D;j[:,:,1:]+=D
        j[:,:,0,1:d+1]+=(select(DF@back[:,None])*W).transpose(0,2,1)
        inner=np.r_[X[0,0]+1/self.model.fi,self.model.M@X[0]]
        jc=np.zeros((d+1,n,w));jc[0,0]=self.model.N[0];jc[1:,0]=self.model.M
        sf=.025/np.sqrt(self.count)
        edge=sf*(self.shape_matrix@X[-1]-self.shape_values)
        Jedge=np.zeros((len(edge),n,w));Jedge[:,-1]=sf*self.shape_matrix
        return np.r_[inner,disp.ravel(),edge],np.vstack((jc.reshape(d+1,-1),j.reshape(self.count*9,-1),Jedge.reshape(len(edge),-1)))

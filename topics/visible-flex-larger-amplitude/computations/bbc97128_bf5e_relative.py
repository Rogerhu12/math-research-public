"""At finite amplitude, fit and measure the actual world obtained by developing the correction around the paid 6955 connection."""
import numpy as np
from bbc97128_hopf_moments import Half
from bbc97128_hopf_development import angular,hat

def rotations(w,h):
    W=hat(w);W2=W@W;v=np.linalg.norm(w,axis=1);z=v*h
    c1=h*np.sinc(z/np.pi);c2=.5*h*h*np.sinc(z/(2*np.pi))**2
    c3=h**3*(1/6-z*z/120+z**4/5040)
    ok=abs(z)>.03;c3[ok]=(z[ok]-np.sin(z[ok]))/v[ok]**3
    I=np.eye(3);return (I+c1[:,None,None]*W+c2[:,None,None]*W2,
                          h*I-c2[:,None,None]*W+c3[:,None,None]*W2)
def vector(Q,x):return np.einsum('nij,nj->ni',Q,x)
def vectors(Q,x):return np.einsum('nij,nkj->nki',Q,x)
class Relative(Half):
    def __init__(self,data,delta,base,order,splines):
        super().__init__(delta,order,splines)
        self.data=data;self.old=base;self.correction=self.base.copy();self.base+=base
        self.stations=set(np.unique(np.linspace(1,len(data['s'])-1,16,dtype=int)))
        nr,N=data['H'].shape
        self.directions=np.zeros((nr,N,self.n,3))
        for idx,cs,sn,A,B,C in self.terms:
            self.directions[:,:,idx,0]=sn[None,:,None]*C[:,None,:]
            self.directions[:,:,idx,1]=-cs[None,:,None]*(A+B)[:,None,:]
    def world(self,x,jac=False):
        H,d,b=self.fields(x)-self.old;w=np.stack((b,-H-d,b*0),axis=2)
        X0,F0=self.data['X0'],self.data['F0'];Xb,Fb=self.data['baseX'],self.data['baseF']
        Q=F0@Fb[0].transpose(0,2,1);P=X0-Xb[0];I=np.eye(3)
        vcount=self.n if jac else 0;Z=np.zeros((len(Q),vcount,3));T=Z.copy();rows=[]
        nt=len(self.data['s']);ws=np.sqrt(nt/len(self.stations))
        for j,h in enumerate(np.diff(self.data['s'])):
            Fm=self.data['midF'][j];e=Fm[:,:,0];vel=vector(Fm,(w[j]+w[j+1])/2)
            mid,Jm=rotations(vel,h/2);end,Je=rotations(vel,h)
            Qm=Q@mid;P+=h*vector(Qm-I,e)
            if jac:
                V=vectors(Fm,(self.directions[j]+self.directions[j+1])/2)
                Zm=vectors(mid.transpose(0,2,1),Z)+vectors(Jm,V)
                T+=h*vectors(Qm,np.cross(Zm,e[:,None,:]))
                Z=vectors(end.transpose(0,2,1),Z)+vectors(Je,V)
            Q=Q@end
            if j+1 not in self.stations:continue
            r=self.data['r'][j+1];e=Fb[j+1,:,:,0];es=vector(Q,e);p=angular(Xb[j+1]+P)
            # The quadrature evaluates only the correction. Source development is retained at every stage.
            if jac:
                des=vectors(Q,np.cross(Z,e[:,None,:]));pdir=angular(T)
                row1=((des*p[:,None,:]).sum(2)+(es[:,None,:]*pdir).sum(2))/r
                row2=2*(p[:,None,:]*pdir).sum(2)/r**2
            else:row1=(es*p).sum(1)/r;row2=(p*p).sum(1)/r**2-1.
            rows.extend([.75*ws*row1,.75*ws*row2])
        target=Xb[-1]*self.data.get('capscale',1.)
        pos=Xb[-1]+P-vector(Q,target)
        if jac:
            dQ=np.stack([vectors(Q,np.cross(Z,I[j])) for j in range(3)],axis=2)
            dp=T-vectors(Q,np.cross(Z,target[:,None,:]))
            closure=(dQ-dQ.mean(0)).transpose(0,3,2,1).reshape(-1,self.n)
            offset=(dp-dp.mean(0)).transpose(0,2,1).reshape(-1,self.n)
        else:
            closure=(Q-Q.mean(0)).ravel();offset=(pos-pos.mean(0)).ravel()
        rows.extend((2*ws*closure,2*ws*offset))
        return np.concatenate(rows,axis=0)
    def residual(self,x,jac=False):
        c=super().residual(x,jac);v=self.world(x,jac)
        return np.vstack((c,v)) if jac else np.r_[c,v]

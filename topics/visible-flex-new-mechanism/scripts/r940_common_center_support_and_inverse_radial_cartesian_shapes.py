"""Common-center support and finite inverse-radial Cartesian fields for a moving closed shell."""
import numpy as np
from scipy.optimize import linprog
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured

SIGN={'tube':1.,'upper':-1.,'lower':1.,'upper-flat':1.,'lower-flat':-1.}


def normals(Y,patch):
    T=Y[:,1:3]
    n=SIGN[patch]*np.cross(T[:,0],T[:,1])
    a=np.linalg.norm(n,axis=1,keepdims=True)
    if np.any(a<=0) or not np.all(np.isfinite(a)):raise ValueError('singular surface label')
    return n/a


@measured('actual_finite_full_phase_maximum_common_support_center')
def choose_center(X,N,H,K,diameter):
    X,N,H,K=map(np.asarray,(X,N,H,K))
    allx=np.vstack((X,H));low=allx.min(axis=0)-diameter;high=allx.max(axis=0)+diameter
    # The auxiliary variable t bounds the Euclidean horizontal radius of c.
    nm=len(X);nh=len(H);rxy=np.linalg.norm(K[:,:2],axis=1)
    Am=np.column_stack((N,np.ones(nm),np.zeros(nm)))
    Ah=np.column_stack((np.zeros((nh,2)),K[:,2],np.ones(nh),rxy))
    mat=np.vstack((Am,Ah));rhs=np.r_[np.sum(X*N,axis=1),np.sum(H*K,axis=1)]
    dirs=[np.array([1.,0.]),np.array([-1.,0.]),np.array([0.,1.]),np.array([0.,-1.])]
    err=None
    for iteration in range(35):
        v=np.array(dirs)
        cone=np.column_stack((v,np.zeros((len(v),2)),-np.ones(len(v))))
        z=linprog([0.,0.,0.,-1.,0.],A_ub=np.vstack((mat,cone)),b_ub=np.r_[rhs,np.zeros(len(v))],
                  bounds=list(zip(low,high,strict=True))+[(None,None),(0,None)],method='highs')
        if not z.success:raise ValueError('common support LP: '+z.message)
        c=z.x[:3];rho=z.x[3];nxy=np.linalg.norm(c[:2])
        mov=np.sum((X-c)*N,axis=1);held=np.sum(H*K,axis=1)-c[2]*K[:,2]-nxy*rxy
        lo=min(np.min(mov),np.min(held));err=float(max(0.,rho-lo))
        if err<=2e-9 or not nxy:break
        dirs.append(c[:2]/nxy)
    return dict(c=c,sampled_support=float(lo),relaxed_upper=float(rho),cut_gap=err,iterations=iteration+1,
        moving_min=float(mov.min()),stationary_all_phase_min=float(held.min()),margin=float(lo-.1*diameter),
        moving_active=np.argsort(mov)[:20],stationary_active=np.argsort(held)[:6],
        continuous_support_verified=False)


class Basis:
    """Each compact field is C3 in the chart, including at the ends of its support."""
    def __init__(self,records):
        self.records=[(str(k),float(a),float(width),float(p0),int(h)) for k,a,width,p0,h in records]
    def at(self,k,t,p):
        vals=np.zeros((len(t),6,len(self.records)))
        for i,(patch,a,w,phase,n) in enumerate(self.records):
            if k!=patch:continue
            x=(t-a)/w;ok=abs(x)<1.;g=np.maximum(0.,1-x*x)
            b=g**4;bt=np.where(ok,-8*x*g**3/w,0.);btt=np.where(ok,(48*x*x*g*g-8*g**3)/w**2,0.)
            z=(1+np.cos(p-phase))/2;zp=-np.sin(p-phase)/2;zpp=-np.cos(p-phase)/2
            ap=np.zeros_like(p);app=np.zeros_like(p)
            if n:
                ap=n*z**(n-1)*zp;app=n*z**(n-1)*zpp
                if n>1:app+=n*(n-1)*z**(n-2)*zp*zp
            f=z**n
            vals[:,:,i]=np.column_stack((b*f,bt*f,b*ap,btt*f,bt*ap,b*app))
        return vals


def replay(Y,A,co,c):
    u=A@co;u[:,0]+=1.
    if np.any(u[:,0]<=0.):raise ValueError('radial reciprocal is not positive')
    X=Y[:,0]-c;d=u[:,0];g=1/d;o=Y.copy();o[:,0]=c+g[:,None]*X
    gp=-u[:,1:3]/d[:,None]**2
    for i in (0,1):o[:,1+i]=g[:,None]*Y[:,1+i]+gp[:,i,None]*X
    for col,(i,j) in enumerate(((0,0),(0,1),(1,1)),3):
        gpp=2*u[:,1+i]*u[:,1+j]/d**3-u[:,col]/d**2
        o[:,col]=g[:,None]*Y[:,col]+gp[:,i,None]*Y[:,1+j]+gp[:,j,None]*Y[:,1+i]+gpp[:,None]*X
    return o


class Radial:
    def __init__(self,world,basis,co,c):
        self.world=world;self.basis=basis;self.co=np.asarray(co);self.c=np.asarray(c)
        if np.sum(abs(self.co))>=.88:raise ValueError('global positive inverse-radius bound failed')
    def six(self,k,t,p):
        Y=self.world.six(k,t,p)
        return replay(Y,self.basis.at(k,t,p),self.co,self.c)


def coefficients(Y,basis,c,sign):
    T=Y[:,1:3];X=Y[:,0]-c
    n=sign*np.cross(T[:,0],T[:,1]);n/=np.linalg.norm(n,axis=1)[:,None]
    h=np.einsum('ni,ni->n',n,X);G=T@T.swapaxes(1,2);inv=np.linalg.inv(G)
    zx=np.einsum('nij,njk,nka->nia',T.transpose(0,2,1),inv,basis[:,1:3])
    # grad_x u = zx @ co. One coefficient for u-1 at every real material point.
    A=basis[:,0]-np.einsum('ni,nia->na',X,zx)
    xp=Y[:,[3,4,5]];ii=np.einsum('nki,ni->nk',xp,n)
    hes=basis[:,3:6]-np.einsum('nki,nia->nka',xp,zx)
    C=ii[:,:,None]*A[:,None,:]-h[:,None,None]*hes
    B=T[:,:,:,None]*basis[:,0,None,None,:]-X[:,None,:,None]*basis[:,1:3,None,:]
    return dict(tangents=T,n=n,h=h,z=zx,normal_coefficient=A,II=ii,curvature_numerator=C,
                first_numerator=B,position=X,scale=basis[:,0])


def reduced_rows(record,direction):
    v=np.asarray(direction);T=record['tangents'];a=np.einsum('ni,nij->nj',v,T)
    b=np.einsum('ni,nijk->njk',v,record['first_numerator'])
    G=np.einsum('ni,ni->n',a,a);dG=2*np.einsum('ni,nia->na',a,b)
    ww=np.stack((v[:,0]**2,2*v[:,0]*v[:,1],v[:,1]**2),axis=1)
    I=np.sum(ww*record['II'],axis=1);dI=np.einsum('ni,nia->na',ww,record['curvature_numerator'])
    return G,dG,I,dI

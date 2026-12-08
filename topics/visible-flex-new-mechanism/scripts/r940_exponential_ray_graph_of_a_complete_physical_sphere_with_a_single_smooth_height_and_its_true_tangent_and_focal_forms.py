"""Physical scalar graphs on the entire SPD flow, with the original six physical constraints."""
import numpy as np
from numpy.polynomial.chebyshev import chebvander,chebval3d,chebder
from tilted_height_world import ROT,pack

A=np.array([.25,.029,1.])
RAY_SUPPORT=np.array([1.,.116,4.])

def source_frame(P):
    x=P[:,:3]@ROT;N=P[:,3:6]@ROT
    nx,nu,nv=P[:,3:6].T
    e1u,e2u,e1v,e2v=P[:,6:10].T
    a=np.column_stack((e2u*nv-e2v*nu,e1u,e1v))@ROT
    b=np.column_stack((nu*e1v-nv*e1u,e2u,e2v))@ROT
    E=np.stack((a,b),axis=1)
    return x,N,E,P[:,10:13]

def geodesic(P):
    x,N,E,ii=source_frame(P)
    return np.concatenate((x[:,None],E,ii[:,:,None]*N[:,None]),axis=1)

def mat_frame(P,lv):
    x,N,_,_=source_frame(P)
    area=lv['area'];G=area[:,None,None]*np.linalg.inv(lv['A'])
    du,dv=lv['du'],lv['dv'];nx,nu,nv=P[:,3:6].T
    eta=nv[:,None]*du-nu[:,None]*dv
    dx=np.stack(((G[:,0,0]*eta[:,1]-G[:,0,1]*eta[:,0])/area,
                 (G[:,0,1]*eta[:,1]-G[:,1,1]*eta[:,0])/area),axis=1)
    D=np.stack((dx,du,dv),axis=-1)@ROT
    ga=D@D.transpose(0,2,1)
    form=np.cross(D[:,0],D[:,1])/area[:,None]
    err=max(float(np.max(np.abs(ga-G)/(1+np.abs(G)))),
            float(np.max(np.linalg.norm(form+N,axis=1))))
    if err>2.e-8:raise ArithmeticError(('stored complete material tangent registration',err))
    return x,D,err

def mask(y):
    width=.62
    t=np.clip((np.abs(y)-1.081)/width,0.,1.)
    m=t**3*(10+t*(-15+6*t))
    d=30*t**2*(1-t)**2*np.sign(y)/width
    dd=60*t*(1-t)*(1-2*t)/width**2
    return m,d,dd

def protected_mask(x):
    # Preserve the actual central polar neighbourhood as well as the entire registered waist.
    m,dm,d2m=mask(x[:,1])
    den=.24**2-.05**2
    t=np.clip((x[:,0]**2+x[:,2]**2-.05**2)/den,0,1)
    b=t**3*(10+t*(-15+6*t));bp=30*t*t*(1-t)**2;bb=60*t*(1-t)*(1-2*t)
    qr=2*x/den;qr[:,1]=0
    gb=bp[:,None]*qr
    hb=bb[:,None,None]*qr[:,:,None]*qr[:,None,:]
    hb[:,0,0]+=2*bp/den;hb[:,2,2]+=2*bp/den
    g=m[:,None]*gb;g[:,1]+=dm*b
    h=m[:,None,None]*hb;h[:,1,:]+=dm[:,None]*gb;h[:,:,1]+=dm[:,None]*gb
    h[:,1,1]+=d2m*b
    return m*b,g,h

class Functions:
    def __init__(self,span,degree=4,mask_jet=protected_mask):
        self.mask_jet=mask_jet
        self.span=np.asarray(span,float);self.degree=degree
        self.multi=[(i,j,k) for i in range(degree+1) for j in range(degree+1-i) for k in range(degree+1-i-j)]
        self.n=len(self.multi)
    def design(self,x):
        q=2*(x/self.span)**2-1
        v=[chebvander(q[:,i],self.degree) for i in range(3)]
        out=np.stack([v[0][:,i]*v[1][:,j]*v[2][:,k] for i,j,k in self.multi],axis=1)
        return self.mask_jet(x)[0][:,None]*out
    def jets(self,x,c,order=2):
        C=np.zeros((self.degree+1,)*3)
        for ix,v in zip(self.multi,c):C[ix]=v
        q=(2*(x/self.span)**2-1).T;dq=4*x/self.span**2
        value=lambda a:chebval3d(*q,a)
        P=value(C);Cp=[chebder(C,axis=i) for i in range(3)]
        pq=np.stack([value(h) for h in Cp],axis=1)
        dp=pq*dq;m,dm,d2m=self.mask_jet(x)
        df=m[:,None]*dp+dm*P[:,None]
        if order==1:return m*P,df
        H=np.empty((len(x),3,3))
        for i in range(3):
            for j in range(i,3):
                t=m*(value(chebder(Cp[i],axis=j))*dq[:,i]*dq[:,j]+(pq[:,i]*(4/self.span[i]**2) if i==j else 0.))
                t+=dm[:,i]*dp[:,j]+dm[:,j]*dp[:,i]+d2m[:,i,j]*P
                H[:,i,j]=t;H[:,j,i]=t
        return m*P,df,H

def ray_six(W,functions,c):
    x=W[:,0];D=W[:,1:3];S=W[:,3:6];f,df,hess=functions.jets(x,c)
    ef=np.exp(f[:,None]*A);w=x*A
    fi=np.einsum('ni,nji->nj',df,D)
    d2=D@hess@D.transpose(0,2,1)
    fj=np.column_stack((d2[:,0,0],d2[:,0,1],d2[:,1,1]))+np.einsum('ni,nji->nj',df,S)
    out=np.empty_like(W);out[:,0]=ef*x;out[:,1:3]=ef[:,None]*(D+fi[:,:,None]*w[:,None])
    for i,j,k in ((0,0,0),(0,1,1),(1,1,2)):
        out[:,3+k]=ef*(S[:,k]+A*D[:,i]*fi[:,j,None]+A*D[:,j]*fi[:,i,None]+A*w*(fi[:,i]*fi[:,j])[:,None]+w*fj[:,k,None])
    return out

def spectrum(P,d):
    x,N,_,B=source_frame(P)
    tr=B[:,0]+B[:,2];k=B[:,0]*B[:,2]-B[:,1]**2;r=.1*d
    return np.column_stack((2+r*tr,2-r*tr,1+r*tr+r*r*k,1-r*tr+r*r*k,
                         np.sum(N*RAY_SUPPORT*(x-r*N),axis=1)-.005,d-2*np.linalg.norm(x,axis=1)))

def physical(P,fun,c,d):
    return spectrum(pack(ray_six(geodesic(P),fun,c)),d)

def ray_tangents(x,D,func,c):
    f,df=func.jets(x,c,1);fi=np.einsum('ni,nji->nj',df,D)
    return np.exp(f[:,None]*A)[:,None]*(D+fi[:,:,None]*(x*A)[:,None])

def graph_metric(x,D,func,c):
    D=ray_tangents(x,D,func,c);g=D@D.transpose(0,2,1);ar=np.linalg.norm(np.cross(D[:,0],D[:,1]),axis=1)
    if min(ar)<=0:raise ArithmeticError('physical material rank failure')
    return ar,ar[:,None,None]*np.linalg.inv(g)

def top_stretch(P,h):
    x,N,E,_=source_frame(P)
    ef=np.exp(h[:,None]*A);V=ef*(x*A);U=ef[:,None]*E
    b=(U@V[:,:,None])[:,:,0]/np.sum(V*V,axis=1)[:,None]
    w=U-b[:,:,None]*V[:,None];B=w@w.transpose(0,2,1)
    return .5*(B[:,0,0]+B[:,1,1]+np.hypot(B[:,0,0]-B[:,1,1],2*B[:,0,1]))

def forced_height(P,ratio):
    # The reference is the actual physical metric. Its unit tangent frame makes l_p(0)=1.
    if np.min(ratio)<=0 or not np.all(np.isfinite(ratio)):raise ArithmeticError('invalid registered density ratio')
    z=.5*np.log(ratio);lo=np.minimum(z/A.min(),z/A.max());hi=np.maximum(z/A.min(),z/A.max())
    for i in range(41):
        m=(lo+hi)/2;lam=top_stretch(P,m)
        sel=lam<ratio;lo=np.where(sel,m,lo);hi=np.where(sel,hi,m)
    u=(lo+hi)/2
    return u,float(np.max(np.abs(np.log(top_stretch(P,u)/ratio))))

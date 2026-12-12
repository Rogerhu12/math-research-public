"""Physical shape derivatives for the Hu measurement of initial positive Gauss area and forced terminal support."""
import numpy as np


def normal_data(y,flag):
    T=y[1:3].transpose(1,0,2);G=T@T.swapaxes(1,2);invT=np.linalg.solve(G,T)
    V=flag*np.cross(T[:,0],T[:,1]);jac=np.linalg.norm(V,axis=1)
    return T,invT,V/jac[:,None],jac


def positive_area(y,P,rr,nu,flag):
    T,invT,N,jac=normal_data(y,flag);b=np.einsum('kmi,mi->mk',y[3:],N)
    D=b[:,0]*b[:,2]-b[:,1]**2;I=np.flatnonzero((b[:,0]>0)&(D>0))
    weights=np.diff(rr,prepend=rr[0],append=rr[-1]);w=np.repeat((weights[:-1]+weights[1:])*np.pi/nu,nu)
    co=np.c_[b[I,2],-2*b[I,1],b[I,0]]
    # Variation of b includes the derivative of the true normalized world normal.
    H=np.einsum('mk,kmi->mi',co,y[3:,I]);alpha=np.einsum('mki,mi->mk',invT[I],H)
    reg=np.einsum('mk,kmc->mc',co,P[3:,I])-np.einsum('mk,kmc->mc',alpha,P[1:3,I])
    grad=np.einsum('m,mc,mi->ci',w[I]/jac[I],reg,N[I])
    grad-=np.einsum('m,kmc,mki->ci',w[I]*D[I]/jac[I],P[1:3,I],invT[I])
    return float(np.sum(w[I]*D[I]/jac[I])),grad


def support_mass(y,P,rad,flag,port,height,count=48):
    T,invT,N,jac=normal_data(y,flag);X=y[0]
    angle=(np.arange(count)+.5)*2*np.pi/count;normal=np.c_[np.cos(angle),np.sin(angle)]
    peak=np.zeros(count);owners=np.full(count,-1);offset=np.zeros(count);directions=np.zeros((count,3))
    for a in (0.,rad):
        C=X+a*N;length=np.linalg.norm(C[:,:2],axis=1);ok=(C[:,2]-a<height)
        if a:ok&=length+a<port-1e-5
        ii=np.flatnonzero(ok)
        if not len(ii):continue
        for group in np.array_split(ii,max(1,(len(ii)+255)//256)):
            Cg=C[group];l=length[group];d=port-Cg[:,:2]@normal.T+l[:,None]*np.pi/count;b=Cg[:,2:3]-height
            den=d*d+b*b
            if a:
                root=np.sqrt(np.maximum(0.,den-a*a));num=a*b+d*root;v=1.-num/den
            else:v=np.where(d>0.,1.-d/np.sqrt(den),1.)
            j=np.argmax(v,axis=0);k=np.flatnonzero(v[j,np.arange(count)]>peak)
            if not len(k):continue
            p=j[k];dd=d[p,k];bb=b[p,0];rr=den[p,k]
            if a:
                ss=root[p,k]
                if np.any(ss<1e-11):raise ArithmeticError('nonsmooth rolling-root support owner')
                n=num[p,k];va=-(a+dd*bb/ss)/rr+2*bb*n/rr**2;vd=-(ss+dd**2/ss)/rr+2*dd*n/rr**2
            else:
                va=np.where(dd>0.,dd*bb/rr**1.5,0.)
                vd=np.where(dd>0.,-bb**2/rr**1.5,0.)
            vec=-normal[k]+np.pi/count*Cg[p,:2]/np.maximum(l[p,None],1e-15)
            peak[k]=v[p,k];owners[k]=group[p];offset[k]=a;directions[k]=np.c_[vd[:,None]*vec,va]
    grad=np.zeros((P.shape[2],3))
    for i,a,e in zip(owners,offset,directions):
        if i<0:continue
        normal_coef=(invT[i]@e)@P[1:3,i]
        grad+=P[0,i,:,None]*e-a*normal_coef[:,None]*N[i]
    return float(2*np.pi*peak.mean()),grad*(2*np.pi/count),(owners,offset)


def owned_value(y,owner,radii,flag,port,height):
    _,_,N,_=normal_data(y,flag);n=len(owner);angle=(np.arange(n)+.5)*2*np.pi/n
    valid=np.flatnonzero(owner>=0);i=owner[valid];a=radii[valid];norm=np.c_[np.cos(angle[valid]),np.sin(angle[valid])]
    C=y[0,i]+a[:,None]*N[i];b=C[:,2]-height
    d=port-np.sum(C[:,:2]*norm,axis=1)+np.linalg.norm(C[:,:2],axis=1)*np.pi/n;den=d*d+b*b
    v=np.where(a>0,1.-(a*b+d*np.sqrt(np.maximum(0.,den-a*a)))/den,np.where(d>0.,1.-d/np.sqrt(den),1.))
    return float(2*np.pi*np.sum(v)/n)


def verify(y,P,rr,nu,flag,r,port,H):
    V=np.cos(np.arange(P.shape[2]*3).reshape(P.shape[2],3)*.39)*.013
    Y=P@V
    A,G=positive_area(y,P,rr,nu,flag);B,F,i=support_mass(y,P,r,flag,port,H)
    check=[]
    for h in (3e-6,6e-7):
        a=positive_area(y+h*Y,P,rr,nu,flag)[0];b=positive_area(y-h*Y,P,rr,nu,flag)[0]
        v=owned_value(y+h*Y,*i,flag,port,H);w=owned_value(y-h*Y,*i,flag,port,H)
        g=(a-b)/(2*h);z=(v-w)/(2*h);check.append([abs(g-np.sum(G*V))/(1+abs(g)),abs(z-np.sum(F*V))/(1+abs(z))])
    return check

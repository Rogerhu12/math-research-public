"""Full jets and physical loads of a periodic spatial displacement which fixes every directed landmark."""
import numpy as np
from complete_unmarked_flat_density_thresholds import Distribution,loads,peak
from balanced_area_transport_on_the_torus import Transport
from half_density_harmonic_torus_waves import Spectrum
from spatial_flat_area_transport import Registration

SH=(6,7)
IJ=((0,0),(0,1),(1,1))
EYE=np.eye(3)


def product(a,b):
    r=a*b[:,0:1]+b*a[:,0:1]
    r[:,0]=a[:,0]*b[:,0]
    for k,(i,j) in enumerate(IJ):
        r[:,3+k]+=a[:,i+1]*b[:,j+1]+a[:,j+1]*b[:,i+1]
    return r


def collar(q,mark,width):
    # Circular coordinates are smooth at the coordinate seam.
    ang=2*np.pi*(q-mark);value=np.sum((1-np.cos(ang))/2,axis=1)/width
    first=np.pi*np.sin(ang)/width;second=2*np.pi**2*np.cos(ang)/width
    w=np.maximum(1-value,0)
    out=np.zeros((len(q),6));out[:,0]=1-w**4;out[:,1:3]=4*w[:,None]**3*first
    for k,(i,j) in enumerate(IJ):
        out[:,3+k]=-12*w*w*first[:,i]*first[:,j]
        if i==j:out[:,3+k]+=4*w**3*second[:,i]
    return out


def splines(x,n):
    u=(x[:,None]*n-np.arange(n)+n/2)%n-n/2
    v=abs(u);two=np.maximum(2-v,0);one=np.maximum(1-v,0)
    return [(two**3-4*one**3)/6,n*np.sign(u)*(-3*two*two+12*one*one)/6,n*n*(two-4*one)]


def basis(q,marks,width=.19):
    q=np.asarray(q).reshape(-1,2);X,Y=[splines(q[:,i],n) for i,n in enumerate(SH)]
    mask=np.zeros((len(q),6));mask[:,0]=1
    for z in marks:mask=product(mask,collar(q,z,width))
    B=np.stack([(X[i][:,:,None]*Y[j][:,None,:]).reshape(len(q),-1)
                for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))],axis=1)
    out=B*mask[:,0,None,None]+B[:,0,None]*mask[:,:,None]
    out[:,0]=B[:,0]*mask[:,0,None]
    for k,(i,j) in enumerate(IJ):
        out[:,3+k]+=B[:,1+i]*mask[:,1+j,None]+B[:,1+j]*mask[:,1+i,None]
    return out


def tensor_rows(F,B,L,count):
    U=L@F[:,1:3];D=L@B[:,1:3];v,V=np.linalg.eigh(U@U.swapaxes(-1,-2))
    cuts=[]
    for j,sg in ((0,-1.),(1,1.)):
        err=sg*(v[:,j]-1);ix=np.argsort(err)[-count:];p=V[ix,:,j]
        e=np.einsum('ni,nij->nj',p,U[ix]);d=np.einsum('ni,nij->nj',p,D[ix])
        cuts.append(((2*sg*d[:,:,None]*e[:,None,:]).reshape(len(ix),-1),err[ix],0))
    return cuts,np.array([1-v[:,0].min(),v[:,1].max()-1])


def geometry_rows(F,B,r,contacts,count):
    X=F[:,0];T=F[:,1:3];G=T@T.swapaxes(1,2);L=np.linalg.inv(np.linalg.cholesky(G))
    n=np.cross(T[:,0],T[:,1]);n/=np.linalg.norm(n,axis=1,keepdims=True)
    II=np.einsum('nid,nd->ni',F[:,[3,4,4,5]],n).reshape(-1,2,2)
    eig,V=np.linalg.eigh(L@II@L.swapaxes(1,2));dirs=V.swapaxes(1,2)@L
    hit=np.empty((len(X),2));ix=np.empty(hit.shape,np.int32)
    contacts(len(X),np.ascontiguousarray(X),np.ascontiguousarray(n),hit,ix)
    D=X[ix]-X[:,None];ds=(D*D).sum(-1)
    if np.min(ds)<=0:raise ArithmeticError('coincident true world feet')
    k=np.c_[eig,2*np.einsum('nkd,nd->nk',D,n)/ds]
    charge=r*np.array([abs(eig).max(),-k[:,2:].min(),k[:,2:].max()])
    if count==0:return [],charge
    cuts=[]
    for sgn in (-1,1):
        ids,jj=np.unravel_index(np.argsort((sgn*k).ravel())[-count:],k.shape);rows=[]
        for i,j in zip(ids,jj):
            if j<2:
                v=dirs[i,j];h=np.array([v[0]**2,2*v[0]*v[1],v[1]**2]);w=h@F[i,3:]
                a=np.linalg.solve(G[i],T[i]@w);t=v@T[i]
                row=np.outer(h@B[i,3:]-a@B[i,1:3],n[i])-2*k[i,j]*np.outer(v@B[i,1:3],t)
            else:
                y=ix[i,j-2];w=X[y]-X[i];s=w@w;a=np.linalg.solve(G[i],T[i]@w);b=B[y,0]-B[i,0]
                row=2/s*(np.outer(b-a@B[i,1:3],n[i])-k[i,j]*np.outer(b,w))
            rows.append((r*sgn*row).ravel())
        cuts.append((np.asarray(rows),sgn*r*k[ids,jj]-.999985,None))
    return cuts,charge


def gather(grad,B):
    return (np.einsum('nak,nad->kd',B[:,1:3],grad.reshape(-1,2,3),optimize=True)/len(B)).ravel()


def laws(T,B,other,method,rows=True):
    d=Distribution(T);p=d.p;H=p.H;det=np.linalg.det(H)
    h=np.array([np.log(H[0,0]/np.sqrt(det)),H[0,1]/np.sqrt(det)])
    Ho=other.p.H;det0=np.linalg.det(Ho)
    h-=np.array([np.log(Ho[0,0]/np.sqrt(det0)),Ho[0,1]/np.sqrt(det0)])
    if method=='spatial':
        registration=Registration(d,other.feature_moments,other.flat_features);val=registration.upper
    elif method=='wave':
        spec=Spectrum(d,other.short_axes);val,j,sgn=spec.discrepancy(other.harmonic_waves)
    elif method=='transport':test=Transport(d,other);val=test.value
    else:val,t,sgn=peak(d,other)
    if not rows:return [],h,val
    Ginv=p.inverse;E=p.D
    K0=np.diag([1/H[0,0],0])-.5*np.linalg.inv(H)
    K1=np.array([[0,.5],[.5,0]])/np.sqrt(det)-.5*H[0,1]/np.sqrt(det)*np.linalg.inv(H)
    out=[]
    for k,m in enumerate((K0,K1)):
        A=E@m@E.swapaxes(-1,-2);a=np.einsum('...ij,...ij->...',p.C,A)
        S=.5*a[...,None,None]*Ginv-p.density[...,None,None]*(Ginv@A@Ginv)
        line=gather(2*(S@T),B)
        for sign in (1.,-1.):out.append((sign*line[None],np.array([sign*h[k]]),1))
    if method=='spatial':gradient=registration.test(d,load=True);value=val
    elif method=='wave':gradient=spec.gradient(j,sgn);value=val
    elif method=='transport':gradient=test.gradient(d);value=test.dual
    else:gradient=loads(d,t,sgn);value=val
    out.append((gather(gradient,B)[None],np.array([value]),2))
    return out,h,val

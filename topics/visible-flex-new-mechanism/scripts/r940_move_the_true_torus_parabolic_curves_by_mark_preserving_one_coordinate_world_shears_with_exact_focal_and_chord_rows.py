"""Compact scalar profiles of one world coordinate; the remaining two horizontal coordinates are fixed."""
import numpy as np


def wells(z,edges):
    x=np.asarray(z)[:,None];ab=np.asarray(edges);a=ab[:,0];w=ab[:,1]-a
    s=np.clip((x-a)/w,0.,1.);y=4*s*(1-s);yp=4-8*s
    b=w*w*y**3/24
    d=w*(3*y*y*yp)/24
    h=(6*y*yp**2-24*y*y)/24
    t=2*s-1
    return [np.concatenate((b,b*t),axis=-1),np.concatenate((d,d*t+2*b/w),axis=-1),
            np.concatenate((h,h*t+4*d/w),axis=-1)]


def gaps(ranges,left,right,minimum=.037,maximum=.68):
    lo=left;out=[]
    clipped=[(max(left,a),min(right,b)) for a,b in ranges if b>=left and a<=right]
    for a,b in sorted([*clipped,[right,right]]):
        if a>lo+minimum:
            edges=np.linspace(lo,a,1+int(np.ceil((a-lo)/maximum)))
            out.extend(zip(edges[:-1],edges[1:]))
        lo=max(lo,b)
    if not out:raise ArithmeticError('projection cuts contain no available material-independent world interval')
    return np.asarray(out)


def physical(Y,e,v,basis,coeff):
    a,b,c=[M@coeff for M in basis];out=Y.copy();out[:,0,e]+=a
    p=Y[:,1:3,v]
    out[:,1:3,e]+=b[:,None]*p
    out[:,3:,e]+=b[:,None]*Y[:,3:,v]+c[:,None]*p[:,[0,0,1]]*p[:,[0,1,1]]
    return out


def on_source(Y,r,e,v):
    T=Y[:,1:3];cross=np.cross(T[:,0],T[:,1]);J=np.linalg.norm(cross,axis=1);n=cross/J[:,None]
    a,b,c=np.einsum('pia,pa->pi',Y[:,3:],n).T
    p,q=T[:,:,v].T
    det=a*c-b*b
    cofactor=c*p*p-2*b*p*q+a*q*q
    return T,n,J,np.stack((a,b,b,c),axis=1).reshape(-1,2,2),r*r*det/(J*J),r*r*n[:,e]*cofactor/(J*J)


def focal_rows(Y,e,v,basis,coeff,r,limit,return_ray=False):
    T,n,J,B,_,_=on_source(Y,r,e,v);_,d,h=basis
    slope=d@coeff;second=h@coeff;p=T[:,:,v];Z=T.copy();Z[:,:,e]+=slope[:,None]*p
    normal=n.copy();normal[:,v]-=n[:,e]*slope
    eta=np.linalg.norm(normal,axis=1);u=normal/eta[:,None]
    G=Z@Z.swapaxes(-1,-2);W=(B+n[:,e,None,None]*second[:,None,None]*p[:,:,None]*p[:,None,:])/eta[:,None,None]
    L=np.linalg.inv(np.linalg.cholesky(G));k,V=np.linalg.eigh(L@W@L.swapaxes(-1,-2))
    a0,j=np.unravel_index(np.argsort(abs(k).ravel())[-limit:],k.shape)
    direction=np.einsum('pi,pij->pj',V[a0,:,j],L[a0]);pp=np.einsum('pi,pi->p',direction,p[a0])
    zz=np.einsum('pi,pi->p',direction,Z[a0,:,e]);ev=k[a0,j];ne=n[a0,e]
    row=(ne*pp*pp/eta[a0])[:,None]*h[a0]+(ev*(ne*u[a0,v]/eta[a0]-2*pp*zz))[:,None]*d[a0]
    result=r*abs(ev),r*np.sign(ev)[:,None]*row
    return (*result,a0,direction,np.sign(ev)) if return_ray else result


def ordinary_numerator(Y,X1,e,v,b0,b1,coeff):
    T,n,J,B,K,load=on_source(Y,1.,e,v);p=Y[:,0];d=X1-p
    h0,dh0,_=b0;h1=b1[0]
    rem=(h1-h0)-d[:,v,None]*dh0
    m=n.copy();m[:,v]-=n[:,e]*(dh0@coeff)
    return ((n*d).sum(axis=1)+n[:,e]*(rem@coeff))/np.linalg.norm(m,axis=1)


def audit(Y,Q,e,v,edges,r):
    b=wells(Y[:,0,v],edges);d=wells(Q[:,0,v],edges);m=b[0].shape[-1]
    alpha=.03*np.cos(.389+np.arange(m));direction=np.cos(.735*np.arange(m))*.041
    Z=physical(Y,e,v,b,alpha);X1=physical(Q,e,v,d,alpha)
    T,n,J,B,K,L=on_source(Y,r,e,v);U,N,j,A,k,l=on_source(Z,r,e,v)
    nnew=n.copy();nnew[:,v]-=n[:,e]*(b[1]@alpha);eta=np.linalg.norm(nnew,axis=1)
    dest=(K+L*(b[2]@alpha))/eta**4
    f=ordinary_numerator(Y,Q[:,0],e,v,b,d,alpha);truefoot=(N*(X1[:,0]-Z[:,0])).sum(axis=1)
    test=wells(Z[:,0,v],edges);back=physical(Z,e,v,test,-alpha)
    errors=[float(abs(dest-k).max()),float(abs(f-truefoot).max()),float(abs(Y-back).max()/(1+abs(Y).max()))]
    peak,row,idx,ray,sign=focal_rows(Y,e,v,b,alpha,r,1,True);eps=2**-16;vals=[]
    for h in (eps,-eps):
        test=physical(Y,e,v,b,alpha+h*direction)
        Tt,_,_,II,_,_=on_source(test[idx],r,e,v)
        tangent=np.einsum('pi,pia->pa',ray,Tt)
        vals.append(float((r*sign*np.einsum('pi,pij,pj->p',ray,II,ray)/(tangent*tangent).sum(axis=1))[0]))
    fd=abs((vals[0]-vals[1])/(2*eps)-(row@direction)[0]);errors.append(float(fd))
    if max(errors[:3])>5e-9 or fd>2e-5:raise ArithmeticError(('physical shear identity or active curvature differential',errors))
    return errors


def support_bounds(edges,c):
    n=len(edges);w=np.diff(edges,axis=1)[:,0]
    controls=np.zeros((n,8));controls[:,3]=c[:n]-c[n:];controls[:,4]=c[:n]+c[n:]
    return (8/105)*np.max(w*w*np.max(abs(controls),axis=1)),(16/5)*np.max(abs(np.diff(controls,n=2,axis=1)))


def interval_support(edges,row,den):
    from flint import arb
    n=len(edges);values=[]
    for j,(a,b) in enumerate(edges):
        width=arb(float(b))-arb(float(a))
        values.append(arb(8)/105*width**2*arb(abs(int(row[j]))+abs(int(row[n+j])))/den)
    return max(v.upper() for v in values)


def slope_adjust(T,e,v,slope):
    Z=T.copy();Z[:,:,e]+=slope[:,None]*T[:,:,v]
    return Z

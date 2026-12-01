"""Globally invertible rotations supported on balls, and normal shears on tangent cylinders."""
import numpy as np
from r940b_fixed_initial_sphere_and_full_two_jets_from_polynomial_material_weights import clock


def mul(a,b):
    p=np.broadcast_shapes(a.shape[2:],b.shape[2:])
    z=np.empty((len(a),6,*p))
    z[:,0]=a[:,0]*b[:,0]
    for i in (1,2):z[:,i]=a[:,i]*b[:,0]+a[:,0]*b[:,i]
    for k,(i,j) in enumerate(((1,1),(1,2),(2,2)),3):
        z[:,k]=a[:,k]*b[:,0]+a[:,i]*b[:,j]+a[:,j]*b[:,i]+a[:,0]*b[:,k]
    return z


def unary(u,f,d,h):
    a=u*d[:,None];a[:,0]=f
    for k,(i,j) in enumerate(((1,1),(1,2),(2,2)),3):a[:,k]+=h*u[:,i]*u[:,j]
    return a


def cutoff(v,inner,outer,jac):
    scale=1./(outer-inner)
    u=v*scale;u[:,0]-=inner*scale
    x=np.clip(u[:,0],0.,1.);y=1.-x
    f=1.-x**4*(35.-84.*x+70.*x*x-20.*x**3)
    fp=-140.*x**3*y**3
    fpp=-420.*x*x*y*y*(1.-2.*x)
    w=unary(u,f,fp,fpp)
    if not jac:return w,None
    fppp=-840.*x*y*(1.-5.*x+5.*x*x)
    return w,scale*unary(u,fp,fpp,fppp)


def spin(axis,v,jac=False):
    if jac:return np.cross(axis,v,axisa=0,axisb=2,axisc=2)
    return np.cross(axis,v)


def step(Y,J,item,amplitude,dA):
    check=J is not None
    center=np.asarray(item['center']);raw=np.asarray(item['axis'])
    # Frozen binary generators represent exact reals. The physical map uses
    # their exact-length normalization and, below, the orthogonal projection.
    # The evaluated positions and jets approximate this same map in floating arithmetic.
    a=raw/np.linalg.norm(raw)
    v=Y.copy();v[:,0]-=center
    if item['kind']=='ball_rotation':
        rr=mul(v,v).sum(axis=2)
        g,gp=cutoff(rr,item['inner']**2,item['outer']**2,check)
        ang=amplitude*g;theta=ang[:,0];s=np.sin(theta);c=np.cos(theta)
        S=unary(ang,s,c,-s);C=unary(ang,c,-s,-c)
        B=-C.copy();B[:,0]+=1.
        w=spin(a,v);z=spin(a,w)
        out=Y+mul(S[:,:,None],w)+mul(B[:,:,None],z)
        if not check:return out,None
        dr=2.*mul(v[:,:,:,None],J).sum(axis=2)
        dphi=amplitude*mul(gp[:,:,None],dr)+g[:,:,None]*dA
        wj=spin(a,J,True);zj=spin(a,wj,True)
        gain=mul(C[:,:,None],w)+mul(S[:,:,None],z)
        D=J+mul(S[:,:,None,None],wj)+mul(B[:,:,None,None],zj)+mul(gain[:,:,:,None],dphi[:,:,None,:])
        return out,D
    raw_basis=np.asarray(item['basis']);e=raw_basis-(raw_basis@a)[:,None]*a
    H=np.asarray(item['second'])
    p=v@e.T;hp=p@H
    rr=mul(p,p).sum(axis=2);q=.5*mul(p,hp).sum(axis=2)
    g,gp=cutoff(rr,item['inner']**2,item['outer']**2,check)
    f=mul(g,q);out=Y+amplitude*f[:,:,None]*a
    if not check:return out,None
    dp=np.einsum('nbic,ki->nbkc',J,e)
    dr=2.*mul(p[:,:,:,None],dp).sum(axis=2)
    dq=mul(hp[:,:,:,None],dp).sum(axis=2)
    df=amplitude*(mul(mul(q,gp)[:,:,None],dr)+mul(g[:,:,None],dq))+f[:,:,None]*dA
    return out,J+a[None,None,:,None]*df[:,:,None,:]


def pose(Y,items,t,c,derivative=False):
    z=clock(float(t));times=np.array((z,4*z*(1-z)))
    coeff=np.asarray(c).reshape(2,len(items));weights=times@coeff
    J=np.zeros((*Y.shape,coeff.size)) if derivative else None
    for i,p in enumerate(items):
        scale=p.get('angle',1.)
        a=scale*weights[i]
        dA=None
        if derivative:
            dA=np.zeros((2,len(items)));dA[:,i]=scale*times;dA=dA.ravel()
        Y,J=step(Y,J,p,a,dA)
    return Y,J


def all_six(Y,F,model,items,t,c,columns=False):
    cut=2*len(items)
    y,J=pose(Y,items,t,c[:cut],columns)
    ctrl=c[cut:].reshape(model.count,3)
    if columns:
        pos,D=model.apply(y,F,t,ctrl,True)
        return pos,np.concatenate((J,D),axis=-1)
    return model.apply(y,F,t,ctrl)


def tangent_frame(T):
    n=np.cross(T[0],T[1]);length=np.linalg.norm(n)
    if length<=1.e-11 or np.linalg.norm(T[0])<1.e-11:return None
    n=n/length;a=T[0]/np.linalg.norm(T[0])
    return np.stack([a,np.cross(n,a)]),n


def shear(Y,i,D,radius):
    T=Y[i,1:3];frame=tangent_frame(T)
    if frame is None:return None
    E,n=frame
    II=(Y[i,3:]@n)[[0,1,1,2]].reshape(2,2)
    inv=np.linalg.inv(T@E.T)
    S=inv@II@inv.T;v,U=np.linalg.eigh(S)
    target=np.clip(v,-.86/(.1*D),.86/(.1*D))
    if max(abs(target-v))<1.e-8:return None
    H=(U*(target-v))@U.T
    return dict(kind='normal_shear',center=Y[i,0],axis=n,basis=E,second=H,
                inner=radius*.46,outer=radius,requested_curvatures=target,original_curvatures=v)


def rotations(X,target,eligible,D,count):
    # A compact rigid motion of a real ball sends its central material
    # landmark to the chosen spatial target. Other landmarks are evaluated
    # through the already applied stages before the following centre is chosen.
    Y=X.copy();items=[];seen=[];eligible=np.asarray(eligible,int)
    F0=X[:,0]-X[:,0].mean(axis=0);F1=target[:,0]-target[:,0].mean(axis=0)
    U,_,V=np.linalg.svd(F1.T@F0);U[:,-1]*=np.linalg.det(U@V)
    goal=F1@(U@V)+X[:,0].mean(axis=0)
    for _ in range(count):
        dist=np.linalg.norm(goal-Y[:,0],axis=1)
        available=[i for i in eligible if all(np.linalg.norm(X[i,0]-X[j,0])>.07*D for j in seen)]
        if not available:break
        i=max(available,key=lambda j:dist[j]);chord=goal[i]-Y[i,0];size=np.linalg.norm(chord)
        if size<.004*D:break
        unit=chord/size;T=tangent_frame(Y[i,1:3])
        refs=np.vstack((np.eye(3),T[0])) if T is not None else np.eye(3)
        options=[]
        for d in refs:
            axis=d-unit*(d@unit);mag=np.linalg.norm(axis)
            if mag<.15:continue
            for sign in (1.,-1.):
                a=sign*axis/mag;offset=.44*size
                center=.5*(goal[i]+Y[i,0])+offset*np.cross(a,unit)
                rho=np.hypot(offset,.5*size);inner=rho+.024*D;outer=inner+.19*D
                item=dict(kind='ball_rotation',center=center,axis=a,inner=inner,outer=outer,
                          angle=2*np.arctan2(.5*size,offset),anchor_index=int(i))
                trial,_=step(Y,None,item,item['angle'],None)
                score=np.mean(np.sum((trial[:,0]-goal)**2,axis=1))
                if seen:score+=np.mean(np.sum((trial[seen,0]-goal[seen])**2,axis=1))
                options.append((score,item,trial))
        if not options:break
        score,item,Y=min(options,key=lambda x:x[0]);item['actual_anchor_error']=float(np.linalg.norm(Y[i,0]-goal[i]))
        seen.append(int(i));items.append(item)
    return items

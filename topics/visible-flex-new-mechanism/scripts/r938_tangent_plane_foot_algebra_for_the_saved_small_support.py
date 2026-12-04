"""Physical tangent-plane foot derivatives, extracted unchanged from 47f4eb72748cc59f5a3c8fe4c4a7cab850ed3909."""
import numpy as np

def cross_series(a,b):
    cross=np.cross
    return [cross(a[0],b[0]),cross(a[1],b[0])+cross(a[0],b[1]),
        cross(a[2],b[0])+2*cross(a[1],b[1])+cross(a[0],b[2])]

def normalise(v):
    dot=lambda a,b:np.sum(a*b,axis=1,keepdims=True)
    length=np.sqrt(dot(v[0],v[0]));d=dot(v[0],v[1])/length
    dd=(dot(v[1],v[1])+dot(v[0],v[2])-d*d)/length
    n=v[0]/length;dn=(v[1]-d*n)/length
    return [n,dn,(v[2]-dd*n-2*d*dn)/length]

def mix(a,b,c,dc,ddc):
    delta=b-a
    f=a+delta*c[None,:,None]
    f[1]+=dc[:,None]*delta[0]
    f[3]+=2*dc[:,None]*delta[1]+ddc[:,None]*delta[0]
    f[4]+=dc[:,None]*delta[2]
    return f

def apply(p,v):
    return np.einsum('nki,ni->nk',p,v)

def plane_foot(fun,frame,target,x,u,lo,hi,report):
    p,du,ddu=frame
    a=x.copy();v=u.copy()
    for j in range(12):
        f=fun(a,v);d=f[0]-target[0];res=apply(p,d)
        err=np.linalg.norm(res,axis=1)
        if float(max(err))<2.5e-13:break
        jac=np.stack((apply(p,f[1]),apply(p,f[2])),axis=-1)
        step=np.linalg.solve(jac,res[:,:,None])[:,:,0]
        # A fraction-to-boundary step keeps the root iterate inside this signed collar.
        da=step[:,0];room=np.where(da>0,a-lo,hi-a)
        frac=np.minimum(1.,.9*np.maximum(room,0.)/np.maximum(abs(da),1e-30))
        frac=np.minimum(frac,.04/np.maximum(abs(step[:,1]),1e-30))
        a-=frac*da;v-=frac*step[:,1]
    else:
        f=fun(a,v);d=f[0]-target[0];err=np.linalg.norm(apply(p,d),axis=1)
    mx=float(max(err));report['max_plane_residual']=max(report['max_plane_residual'],mx)
    if mx>4e-10:raise ValueError('Plane foot residual '+str(mx))
    jac=np.stack((apply(p,f[1]),apply(p,f[2])),axis=-1)
    det=np.linalg.det(jac);report['minimum_plane_orientation']=min(report['minimum_plane_orientation'],float(min(-det)))
    # Rows are e, conormal and columns are radial, angular, so the determinant is negative.
    if np.any(det>=-1e-12):raise ValueError('The chosen local graph reversed its tangent-plane orientation')
    dx=np.stack((apply(p,target[1]),apply(p,target[2])-apply(du,d)),axis=-1)
    g=np.linalg.solve(jac,dx)
    grad=np.einsum('nai,ank->ink',g,f[1:3])
    ans=[f[0],*grad]
    for i,j,l in ((0,0,3),(0,1,4),(1,1,5)):
        s0,s1=g[:,:,i].T;t0,t1=g[:,:,j].T
        h=s0[:,None]*t0[:,None]*f[3]+(s0*t1+s1*t0)[:,None]*f[4]+s1[:,None]*t1[:,None]*f[5]
        rhs=apply(p,target[l]-h)
        if i:rhs-=apply(du,grad[j]-target[1+j])
        if j:rhs-=apply(du,grad[i]-target[1+i])
        if i and j:rhs-=apply(ddu,d)
        q=np.linalg.solve(jac,rhs[:,:,None])[:,:,0]
        ans.append(h+q[:,0,None]*f[1]+q[:,1,None]*f[2])
    report['maximum_foot_motion']=max(report['maximum_foot_motion'],float(max(abs(a-x))),float(max(abs(v-u))))
    return np.stack(ans)


"""The registered plane-foot equations with their actual inverse parameter two-jets retained."""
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

def plane_foot(fun,frame,target,x,u,lo,hi,report,return_maps=False):
    p,du,ddu=frame
    a=x.copy();v=u.copy();f=fun(a,v);backtracks=0
    for iteration in range(40):
        d=f[0]-target[0];res=apply(p,d);err=np.linalg.norm(res,axis=1)
        if float(max(err))<2.5e-13:break
        jac=np.stack((apply(p,f[1]),apply(p,f[2])),axis=-1)
        step=np.linalg.solve(jac,res[:,:,None])[:,:,0]
        da=step[:,0];room=np.where(da>0,a-lo,hi-a)
        fraction=np.minimum(1.,.9*np.maximum(room,0.)/np.maximum(abs(da),1e-30))
        fraction=np.minimum(fraction,.04/np.maximum(abs(step[:,1]),1e-30))
        pending=err>2.5e-13;an=a.copy();vn=v.copy();fn=f.copy()
        for search in range(16):
            ids=np.flatnonzero(pending)
            if not len(ids):break
            aa=a[ids]-fraction[ids]*step[ids,0];uu=v[ids]-fraction[ids]*step[ids,1]
            trial=fun(aa,uu);rr=apply(p[ids],trial[0]-target[0,ids]);newerr=np.linalg.norm(rr,axis=1)
            accepted=(newerr<=err[ids]*(1-1e-4*fraction[ids]))|(newerr<4e-12)
            take=ids[accepted];an[take]=aa[accepted];vn[take]=uu[accepted];fn[:,take]=trial[:,accepted]
            pending[take]=False;fraction[ids[~accepted]]*=.5
            backtracks+=int((~accepted).sum())
        if pending.any():
            ids=np.flatnonzero(pending);j=int(ids[np.argmax(err[ids])])
            raise ValueError('Damped physical plane foot could not decrease residual '+str(float(err[j]))+' at '+repr((float(a[j]),float(v[j]))))
        a,v,f=an,vn,fn
    d=f[0]-target[0];err=np.linalg.norm(apply(p,d),axis=1)
    mx=float(max(err));report['max_plane_residual']=max(report['max_plane_residual'],mx)
    report['maximum_foot_iterations']=max(report.get('maximum_foot_iterations',0),iteration+1)
    report['rejected_backtracking_trials']=report.get('rejected_backtracking_trials',0)+backtracks
    if mx>4e-10:raise ValueError('Damped physical plane foot residual '+str(mx))
    jac=np.stack((apply(p,f[1]),apply(p,f[2])),axis=-1)
    det=np.linalg.det(jac);report['minimum_plane_orientation']=min(report['minimum_plane_orientation'],float(min(-det)))
    # Rows are e, conormal and columns are radial, angular, so the determinant is negative.
    if np.any(det>=-1e-12):raise ValueError('The chosen local graph reversed its tangent-plane orientation')
    dx=np.stack((apply(p,target[1]),apply(p,target[2])-apply(du,d)),axis=-1)
    g=np.linalg.solve(jac,dx)
    grad=np.einsum('nai,ank->ink',g,f[1:3])
    ans=[f[0],*grad]
    maps=[[a,g[:,0,0],g[:,0,1]],[v,g[:,1,0],g[:,1,1]]]
    for i,j,l in ((0,0,3),(0,1,4),(1,1,5)):
        s0,s1=g[:,:,i].T;t0,t1=g[:,:,j].T
        h=s0[:,None]*t0[:,None]*f[3]+(s0*t1+s1*t0)[:,None]*f[4]+s1[:,None]*t1[:,None]*f[5]
        rhs=apply(p,target[l]-h)
        if i:rhs-=apply(du,grad[j]-target[1+j])
        if j:rhs-=apply(du,grad[i]-target[1+i])
        if i and j:rhs-=apply(ddu,d)
        q=np.linalg.solve(jac,rhs[:,:,None])[:,:,0]
        ans.append(h+q[:,0,None]*f[1]+q[:,1,None]*f[2])
        maps[0].append(q[:,0]);maps[1].append(q[:,1])
    report['maximum_foot_motion']=max(report['maximum_foot_motion'],float(max(abs(a-x))),float(max(abs(v-u))))
    if return_maps:return np.stack(ans),tuple(np.stack(q) for q in maps)
    return np.stack(ans)


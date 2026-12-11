"""Shared intrinsic quadratic loads from the vertical chord between the two real initial caps."""
import numpy as np


def multiply(a,b):
    z=np.empty_like(a*b);z[:,0]=a[:,0]*b[:,0]
    z[:,1:3]=a[:,:1]*b[:,1:3]+b[:,:1]*a[:,1:3]
    for k,(i,j) in enumerate(((1,1),(1,2),(2,2)),3):
        z[:,k]=a[:,0]*b[:,k]+b[:,0]*a[:,k]+a[:,i]*b[:,j]+a[:,j]*b[:,i]
    return z


def compose(x,y,der,second):
    q=x*der[:,None];q[:,0]=y
    for k,(i,j) in enumerate(((1,1),(1,2),(2,2)),3):q[:,k]+=second*x[:,i]*x[:,j]
    return q


def scalar(f,hh,azimuth):
    x=f[:,:,2].copy();x[:,0]-=hh+.002
    a=f@np.array([np.cos(azimuth),np.sin(azimuth),0.])*2.7
    b=compose(a,.67+.24*np.sin(a[:,0]),.24*np.cos(a[:,0]),-.24*np.sin(a[:,0]))
    return multiply(x,b)


def fiber_windows(world,grid,times,hot,hh,azimuth):
    """Immutable directional errors of a one-scalar change on the actual cap."""
    q=grid(17,39,.411,hot)
    first=world(0.,q);T0=first[:,1:3];g=T0@T0.swapaxes(1,2)
    B=np.linalg.inv(np.linalg.cholesky(g));matrices=[]
    for t in times:
        W=B@world(t,q)[:,1:3]
        matrices.append(W@W.swapaxes(1,2))
    mats=np.asarray(matrices);dif=mats-np.eye(2)
    width=np.linalg.eigvalsh(dif);lip=np.max(width[:,:,-1]-width[:,:,0],axis=0)
    # For any unfixed scalar, the level direction at each point may be chosen freely.
    # Nearest angular sample in RP^1 is within pi/(2*n) of every candidate.
    uncon=np.full(len(q),np.inf);n=256
    for theta in np.pi*np.arange(n)/n:
        u=np.array([np.cos(theta),np.sin(theta)])
        uncon=np.minimum(uncon,np.max(abs(np.einsum('i,tqij,j->tq',u,dif,u)),axis=0))
    lower=np.maximum(0.,uncon-np.pi*lip/(2*n))
    options=[]
    for angle in azimuth+np.pi*np.arange(36)/18:
        x=scalar(first,hh,angle);d=x[:,1:3]@np.array([[0.,-1.],[1.,0.]])
        norm=np.einsum('qi,qij,qj->q',d,g,d)
        active=(x[:,0]>0)&(norm>1e-20)
        # In whitened coordinates d(w)=T0^T d, and the row direction is d^T B^{-1}.
        row=np.einsum('qi,qij->qj',d,np.linalg.inv(B))
        row/=np.sqrt(np.maximum(norm,1e-30))[:,None]
        same=np.max(abs(np.einsum('qi,tqij,qj->tq',row,dif,row)),axis=0)
        # A computed near-zero positive gradient only gives the universal direction bound.
        same=np.where(active,same,np.where(x[:,0]<=0,np.max(abs(width),axis=(0,2)),lower))
        same=np.maximum(same,lower)
        k=min(30,len(same));mix=np.partition(same,-k)[-k:].mean()
        options.append((float(same.max()+.04*mix),float(angle),float(same.max()),int(np.argmax(same))))
    _,angle,peak,j=min(options)
    ans=dict(angle=angle,chosen_level_sample_lower=peak,level_site=q[j].tolist(),
             arbitrary_scalar_sample_lower=float(lower.max()),arbitrary_scalar_site=q[int(np.argmax(lower))].tolist(),
             kernel_samples=n,times=np.asarray(times).tolist())
    print('UNCHANGED MATERIAL LEVEL TANGENTS AND AN ARBITRARY SCALAR LOWER BOUND',ans,flush=True)
    return angle,ans


def choose_edges(world,hh,azimuth,q):
    value=scalar(world(0.,q),hh,azimuth)[:,0]
    use=value[value>.003]
    if len(use)<12:raise ArithmeticError('no positive protected height range')
    return np.unique(np.r_[0.,np.quantile(use,[.09,.22,.39,.59,.77,.90]),1.08*np.max(use)])


def reference_basis(f,hh,azimuth,edges):
    x=scalar(f,hh,azimuth);num=len(edges)-1
    out=np.zeros((len(f),6,3,3*num))
    for k,(low,high) in enumerate(zip(edges,edges[1:])):
        width=high-low;u=np.clip((x[:,0]-low)/width,0.,1.);inside=(x[:,0]>low)&(x[:,0]<high)
        for j in range(3):
            p=2+j
            v=16*width*(u**(p+1)/(p+1)-2*u**(p+2)/(p+2)+u**(p+3)/(p+3))
            d=16*u**p*(1-u)**2*inside
            dd=16*(p*u**(p-1)*(1-u)**2-2*u**p*(1-u))/width*inside
            out[:,:,2,3*k+j]=-compose(x,v,d,dd)
    return out


def unit_directions():
    i=np.arange(70);h=1.-2*(i+.5)/len(i);a=i*np.pi*(3.-np.sqrt(5.))
    w=np.sqrt(1-h*h)
    return np.vstack(([0.,0.,-1.],[0.,0.,1.],np.eye(3)[:2],-np.eye(3)[:2],np.c_[w*np.cos(a),w*np.sin(a),h]))


def train(world,grid,times,hot,hh,azimuth,edges):
    q=grid(17,39,.412,hot)
    first=world(0.,q);basis=reference_basis(first,hh,azimuth,edges)
    T0=first[:,1:3];B=np.linalg.inv(np.linalg.cholesky(T0@T0.swapaxes(1,2)));white0=B@T0
    g0=T0@T0.swapaxes(1,2);dirs=unit_directions()
    nb=len(edges)-1;cost=np.zeros((len(times),nb,len(dirs)))
    for ti,t in enumerate(times):
        T=world(t,q)[:,1:3];white=B@T
        error=B@(T@T.swapaxes(1,2)-g0)@B.swapaxes(1,2)
        for k in range(nb):
            dh=np.einsum('nij,nj->ni',B,-basis[:,1:3,2,3*k])
            mask=np.linalg.norm(dh,axis=1)>1e-9
            if not np.any(mask):continue
            d=dh[mask];g=error[mask];t0=white0[mask];wt=white[mask]
            for ix,u in enumerate(dirs):
                a=wt@u+t0[:,:,2]
                # The quadratic differential cancels exactly in this comparison.
                update=.045*(a[:,:,None]*d[:,None,:]+d[:,:,None]*a[:,None,:])
                eigen=np.linalg.eigvalsh(g+update);size=np.max(abs(eigen),axis=1)
                n=min(12,len(size));cost[ti,k,ix]=.75*float(np.partition(size,-n)[-n:].mean())+.25*float(size.mean())
    path=np.empty((len(times),nb,3));distance=np.arccos(np.clip(dirs@dirs.T,-1.,1.))
    for k in range(nb):
        scale=max(1e-8,float(np.ptp(cost[:,k],axis=1).max()))
        prior=np.full(len(dirs),np.inf);prior[0]=0.;rows=[]
        for i in range(1,len(times)):
            metric=prior[:,None]+.024*scale*distance**2
            idx=np.argmin(metric,axis=0);rows.append(idx)
            prior=cost[i,k]+metric[idx,np.arange(len(dirs))]
        j=int(np.argmin(prior))
        for i in range(len(times)-1,0,-1):
            path[i,k]=dirs[j];j=rows[i-1][j]
        path[0,k]=dirs[0]
    return path


def fields(t,basis,times,path):
    j=int(np.clip(np.searchsorted(times,t,side='right')-1,0,len(times)-2))
    h=np.clip((t-times[j])/(times[j+1]-times[j]),0.,1.)
    start=path[j];end=path[j+1];dot=np.clip(np.sum(start*end,axis=1),-1.,1.)
    angle=np.arccos(dot);v=end-dot[:,None]*start;norm=np.linalg.norm(v,axis=1)
    for ix in np.flatnonzero(norm<1e-12):
        u=start[ix];v[ix]=np.cross(u,np.eye(3)[np.argmin(abs(u))]);norm[ix]=np.linalg.norm(v[ix])
    directions=np.cos(h*angle)[:,None]*start+np.sin(h*angle)[:,None]*v/norm[:,None]
    if np.max(abs(np.linalg.norm(directions,axis=1)-1.))>1e-10:raise ArithmeticError('unit material loading was lost')
    return -basis[:,:,2:3,:]*np.repeat(directions.T,3,axis=1)[None,None,:,:]

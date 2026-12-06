"""Invert the physical graph and positive height stages on a retained Cartesian surface two-jet."""
import numpy as np
import r940_apply_a_true_two_dimensional_spindle_graph_with_a_fixed_horizontal_normal_and_a_flat_normal_depth_window as graphs


def frame(field, X):
    if hasattr(field, 'g'):
        local=(X-field.center)@field.rotation.T
        return field.g, local[:,2], local[:,1], local[:,0], field.rotation[[2,1,0]]
    displacement=X-field.center
    return field, X[:,2], displacement@field.tangent, displacement@field.e, field.frame


def plane_values(B,z,v,c,derivatives):
    controls=np.asarray(c).reshape(B.shape)
    zr=[np.nan_to_num(B.bases[0](z,nu=i)) for i in range(derivatives+1)]
    vr=[np.nan_to_num(B.bases[1](v,nu=i)) for i in range(derivatives+1)]
    return {(i,j):np.einsum('ni,ni->n',zr[i]@controls,vr[j]) for i in range(derivatives+1)
            for j in range(derivatives+1-i)}


def depth_values(s,depth,odd):
    q,d,h=graphs.smooth(2*(1-abs(s)/depth))
    ds=-2*np.sign(s)/depth
    d=d*ds;h=h*ds**2
    if odd:return s*q,q+s*d,2*d+s*h
    return q,d,h


def inverse_height(W,co,profile):
    if co==0:return W
    out=W.copy();Z=W[0,:,2];z=Z.copy()
    for _ in range(12):
        w,h,I=profile(z,.25,.67)
        derivative=1+co*w
        if np.min(derivative)<=0:raise ArithmeticError('The true axial coordinate lost orientation')
        shift=(z+co*I-Z)/derivative
        z-=shift
        if np.max(abs(shift),initial=0.)<3.e-14:break
    w,h,I=profile(z,.25,.67)
    error=np.max(abs(z+co*I-Z),initial=0.)
    if error>1.5e-13:raise ArithmeticError(f'The axial inverse residual is {error}')
    out[0,:,2]=z
    for i in (1,2):out[i,:,2]=W[i,:,2]/(1+co*w)
    for i,j,k in ((1,1,3),(1,2,4),(2,2,5)):
        out[k,:,2]=(W[k,:,2]-co*h*out[i,:,2]*out[j,:,2])/(1+co*w)
    return out


def graph(W,field,c,invert):
    """The two transverse coordinates stay fixed on each graph line in R³."""
    if not np.any(c):return W
    B,z,v,s,axes=frame(field,W[0])
    (z0,z1),(v0,v1)=B.domains
    depth=float(field.depth)
    ids=np.flatnonzero((z>z0)&(z<z1)&(v>v0)&(v<v1)&(abs(s)<depth))
    if not len(ids):return W
    out=W.copy();odd=bool(getattr(field,'odd',False))
    for offset in range(0,len(ids),3072):
        take=ids[offset:offset+3072]
        beta=plane_values(B,z[take],v[take],c,2);b=beta[0,0]
        e=axes[2];s_out=s[take]
        x=s_out.copy()
        if invert:
            lo=np.full_like(x,-depth);hi=np.full_like(x,depth)
            for _ in range(36):
                qp,dp,_=depth_values(x,depth,odd)
                res=x+b*qp-s_out;der=1+b*dp
                if np.min(der)<=0:raise ArithmeticError('The graph is not increasing along its physical axis')
                if np.max(abs(res))<3.e-14:break
                lo=np.where(res<=0,x,lo);hi=np.where(res>=0,x,hi)
                pred=x-res/der
                x=np.where((pred>=lo)&(pred<=hi),pred,(lo+hi)/2)
        q,d,h=depth_values(x,depth,odd)
        if invert and np.max(abs(x+b*q-s_out))>1.5e-13:raise ArithmeticError('The physical graph inverse did not converge')
        G=np.stack([beta[1,0]*q,beta[0,1]*q,b*d],axis=1)@axes
        T=np.empty((len(take),3,3))
        T[:,0,0]=beta[2,0]*q;T[:,1,1]=beta[0,2]*q;T[:,2,2]=b*h
        T[:,0,1]=T[:,1,0]=beta[1,1]*q
        T[:,0,2]=T[:,2,0]=beta[1,0]*d
        T[:,1,2]=T[:,2,1]=beta[0,1]*d
        H=axes.T@T@axes
        speed=1+G@e
        if np.min(speed)<=0:raise ArithmeticError('Nonpositive signed line derivative in the graph differential')
        if invert:
            out[0,take]+=(x-s_out)[:,None]*e
            for i in (1,2):
                out[i,take]-=(np.einsum('ni,ni->n',G,W[i,take])/speed)[:,None]*e
            for i,j,k in ((1,1,3),(1,2,4),(2,2,5)):
                a=np.einsum('ni,nij,nj->n',out[i,take],H,out[j,take])
                u=W[k,take]-a[:,None]*e
                out[k,take]=u-(np.einsum('ni,ni->n',G,u)/speed)[:,None]*e
        else:
            out[0,take]+=(b*q)[:,None]*e
            for i in (1,2):out[i,take]+=np.einsum('ni,ni->n',G,W[i,take])[:,None]*e
            for i,j,k in ((1,1,3),(1,2,4),(2,2,5)):
                a=np.einsum('ni,nij,nj->n',W[i,take],H,W[j,take])+np.einsum('ni,ni->n',G,W[k,take])
                out[k,take]+=a[:,None]*e
    return out


def upstream(W,stages,profile):
    for stage in reversed(stages):
        for field,co,b in reversed(stage):
            W=inverse_height(W,b,profile)
            W=graph(W,field,co,True)
    return W


def forward(W,stages,height,controls=None):
    for k,stage in enumerate(stages):
        for i,(field,co,b) in enumerate(stage):
            adjusted=co if controls is None else controls(k,i,field,co)
            W=graph(W,field,adjusted,False)
            W=height(W,b)
    return W


def angular_smoothing(field,co,axis):
    """An interior compact quintic coefficient filter with zero extension at both ends."""
    coeff=np.asarray(co).reshape(field.shape)
    pads=[(0,0)]*2;pads[axis]=(1,1)
    endpoints=np.pad(coeff,pads)
    return (.25*np.take(endpoints,np.arange(coeff.shape[axis]),axis=axis)
            +.50*coeff
            +.25*np.take(endpoints,np.arange(2,coeff.shape[axis]+2),axis=axis)).ravel()


def curvature_components(W,field,co,N,hint):
    """Resolve finite output principal curvatures into old curvature and six ordered Hessian terms."""
    new=graph(W,field,co,False)
    def geometric(W,orient):
        T=W[1:3].transpose(1,0,2)
        n=np.cross(T[:,0],T[:,1]);n/=np.linalg.norm(n,axis=1)[:,None]
        n*=np.where(np.sum(n*orient,axis=1)<0,-1.,1.)[:,None]
        B=-np.einsum('ani,ni->na',W[3:],n)
        B=np.stack((B[:,0],B[:,1],B[:,1],B[:,2]),axis=1).reshape(-1,2,2)
        return T,n,B
    T,N,II=geometric(W,N)
    nt,nn,newII=geometric(new,hint);metric=nt@nt.transpose(0,2,1)
    L=np.linalg.cholesky(metric)
    H=np.linalg.solve(L,newII);H=np.linalg.solve(L,H.transpose(0,2,1))
    k,U=np.linalg.eigh(H)
    v=np.linalg.solve(L.transpose(0,2,1),U)
    u=np.einsum('nia,nik->nka',T,v)
    B,z,y,s,axes=frame(field,W[0])
    g=plane_values(B,z,y,co,2);q,d,h=depth_values(s,field.depth,bool(getattr(field,'odd',False)))
    e=axes[2]
    coef=np.stack([g[1,0]*q,g[0,1]*q,g[0,0]*d],axis=1)@axes
    rate=1+coef@e;nu=N@e
    m=N-(nu/rate)[:,None]*coef
    scale=np.linalg.norm(m,axis=1)
    orientation=np.sign(np.sum(m*nn,axis=1))
    raw=u@axes.T
    factors=np.stack([g[2,0]*q,2*g[1,1]*q,g[0,2]*q,2*g[1,0]*d,2*g[0,1]*d,g[0,0]*h],axis=1)
    pairs=[(0,0),(0,1),(1,1),(0,2),(1,2),(2,2)]
    val=np.stack([raw[:,:,i]*raw[:,:,j] for i,j in pairs],axis=2)*factors[:,None,:]
    val*=(-nu/(rate*scale)*orientation)[:,None,None]
    oldpart=np.einsum('nik,nij,njk->nk',v,II,v)*(orientation/scale)[:,None]
    pieces=np.concatenate((oldpart[:,:,None],val),axis=2)
    err=np.max(abs(pieces.sum(axis=2)-k))
    if err>3e-8:raise ArithmeticError(('Finite shape decomposition does not reproduce the direct curvatures',err))
    return new,nn,k,pieces,float(err)

"""Physical conormal transformation with one real position coordinate and a movable normal."""
import numpy as np


def cutoff(z,center,width):
    t=(z-center)/width
    v=np.maximum(0.,1-t*t)
    return v**4,-8*t*v**3/width,(-8*v**3+48*t*t*v*v)/(width*width)


def angular(P,d,e):
    length=np.linalg.norm(P,axis=-1)
    if np.any(length<1e-10):
        raise ArithmeticError("vanishing final conormal")
    u=P/length[:,None];z=u@e;t=e-z[:,None]*u
    f=z**d/(d*(d-1))
    V=f[:,None]*u+(z**(d-1)/(d-1))[:,None]*t
    def hessian(B):
        tangent=B-(B*u[:,None,:]).sum(axis=2)[:,:,None]*u[:,None,:]
        return ((z**(d-2))[:,None,None]*t[:,None,:]*(B*t[:,None,:]).sum(axis=2)[:,:,None]
                -(d-1)*f[:,None,None]*tangent)/length[:,None,None]
    return length*f,V,hessian


def unit(e):
    e=np.asarray(e,dtype=float)
    return e/np.linalg.norm(e)


def response(X,T,n,N,axis,term):
    a=unit(axis);center,width,d,e=term;e=unit(e)
    z=X@a;l=T@a;c,cp,cpp=cutoff(z,center,width)
    f,V,H=angular(n,d,e)
    aT=a-n*(n@a)[:,None];na=n@a;Na=N@a;Vn=(N*V[:,None,:]).sum(axis=2)
    pos=c[:,None]*V
    tangent=cp[:,None,None]*l[:,:,None]*V[:,None,:]+c[:,None,None]*H(N)
    normal=-(cp*f)[:,None]*aT
    DN=-(cpp[:,None]*l*f[:,None]+cp[:,None]*Vn)[:,:,None]*aT[:,None,:]
    DN+=(cp*f)[:,None,None]*(Na[:,:,None]*n[:,None,:]+na[:,None,None]*N)
    return pos,tangent,normal,DN


def evaluate(X,T,n,N,axis,terms,coeff):
    a=unit(axis);z=X@a;l=T@a
    series=[(float(b),int(deg),unit(e),*cutoff(z,center,w)) for (center,w,deg,e),b in zip(terms,coeff,strict=True) if b]
    if not series:return X,T,n,N
    bound=sum(2*abs(b)/(w*(d-1)) for (center,w,d,e),b in zip(terms,coeff,strict=True))
    if bound>=.8:raise ArithmeticError("conormal transversality bound exceeded")
    gamma=np.zeros_like(z);radius=bound/(1-bound)+1e-12
    low=np.full_like(z,-radius);high=np.full_like(z,radius)
    for _ in range(64):
        P=n-gamma[:,None]*a;length=np.linalg.norm(P,axis=1)
        u=P/np.maximum(length[:,None],1e-100)
        val=gamma.copy();der=np.ones_like(gamma)
        for b,d,e,c,cp,cpp in series:
            proj=u@e;f=proj**d/(d*(d-1))
            V=f[:,None]*u+(proj**(d-1)/(d-1))[:,None]*(e-proj[:,None]*u)
            val-=b*cp*length*f;der+=b*cp*(V@a)
        if np.max(abs(val))<1e-14*(1-bound):break
        low=np.where(val<0,gamma,low);high=np.where(val>0,gamma,high)
        nxt=gamma-val/der
        gamma=np.where((nxt>=low)&(nxt<=high),nxt,.5*(low+high))
    else:raise ArithmeticError("scalar conormal root did not converge")
    P=n-gamma[:,None]*a
    length=np.linalg.norm(P,axis=1);nu=P/length[:,None]
    Y=X.copy();g=np.zeros_like(X);h=np.zeros_like(z);D=[]
    for b,d,e,c,cp,cpp in series:
        f,V,H=angular(P,d,e)
        Y+=b*c[:,None]*V;g+=b*cp[:,None]*V;h+=b*cpp*f;D.append((b*c,H))
    gi=((N*g[:,None,:]).sum(axis=2)+h[:,None]*l)/(1+g@a)[:,None]
    Pi=N-gi[:,:,None]*a
    U=T+l[:,:,None]*g[:,None,:]
    for b,H in D:U+=b[:,None,None]*H(Pi)
    M=(Pi-(Pi*nu[:,None,:]).sum(axis=2)[:,:,None]*nu[:,None,:])/length[:,None,None]
    return Y,U,nu,M


def check_finite_differences():
    # Elliptic paraboloid in Cartesian material coordinates, away from its umbilics.
    def jets(q):
        x,y=q[:,0],q[:,1];p=np.stack((x,y,.3*x*x-.16*y*y+.18*x*y),axis=1)
        T=np.zeros((len(q),2,3));T[:,0,0]=1;T[:,1,1]=1
        T[:,0,2]=.6*x+.18*y;T[:,1,2]=-.32*y+.18*x
        v=np.cross(T[:,0],T[:,1]);vlen=np.linalg.norm(v,axis=1);n=v/vlen[:,None]
        dv=np.broadcast_to(np.array([[-.6,-.18,0],[-.18,.32,0]]),T.shape)
        N=(dv-(dv*n[:,None,:]).sum(axis=2)[:,:,None]*n[:,None,:])/vlen[:,None,None]
        return p,T,n,N
    q=np.array([[.18,-.31],[-.22,.07],[.31,.16],[-.07,.13]])
    a=(1,-2,1);terms=[(-.03,.74,3,(2,-1,3)),(.16,.72,5,(-1,1,2))];b=np.array([.026,-.041])
    args=jets(q);Y,T,n,N=evaluate(*args,a,terms,b);err=[]
    h=1e-5
    for j in range(2):
        dq=np.eye(2)[j]*h
        lo=evaluate(*jets(q-dq),a,terms,b);hi=evaluate(*jets(q+dq),a,terms,b)
        err.extend([np.max(abs((hi[0]-lo[0])/(2*h)-T[:,j])),np.max(abs((hi[2]-lo[2])/(2*h)-N[:,j]))])
    for j,t in enumerate(terms):
        v=np.eye(len(b))[j]*h
        lo=evaluate(*args,a,terms,-v);hi=evaluate(*args,a,terms,v)
        deriv=response(*args,a,t)
        err.extend([np.max(abs((y-x)/(2*h)-k)) for x,y,k in zip(lo,hi,deriv)])
    err.append(np.max(abs((T*n[:,None,:]).sum(axis=2))))
    if max(err)>2e-8:raise ArithmeticError(("world/material/normal derivative check",err))
    return list(map(float,err))

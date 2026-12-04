"""Physical Cartesian corrections on original material labels after freezing the new annular metric."""
import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import lstsq
from scipy.spatial import cKDTree

ORD=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))


class Basis:
    def __init__(self,length,knots,modes):
        nodes=np.asarray(knots,float)
        if nodes[0]!=0 or nodes[-1]!=1 or min(np.diff(nodes))<=0:raise ValueError('Incomplete radial support')
        width=length*np.r_[np.zeros(5),nodes,np.ones(5)]
        self.spline=BSpline(width,np.eye(len(width)-6)[:,3:-3],5,extrapolate=False)
        self.nr=self.spline.c.shape[1];self.nm=modes;self.n=self.nr*modes
    def factors(self,t,u):
        return ([self.spline(t,nu=i) for i in range(3)],
                [[self.angle(u,i,j) for i in range(3)] for j in range(3)])
    def angle(self,u,der,xyz):
        m=2*np.arange(self.nm)+(xyz<2)
        theta=u[:,None]*m+der*np.pi/2
        return m[None,:]**der*(np.sin(theta) if xyz==1 else np.cos(theta))
    def matrix(self,f,i,j,xyz,ix):
        R=f[0][i][ix];A=f[1][xyz][j][ix]
        return (R[:,:,None]*A[:,None,:]).reshape(len(R),self.n)
    def field(self,f,x):
        n=len(f[0][0]);x=x.reshape(3,self.nr,self.nm);Y=np.empty((6,n,3))
        for xyz in range(3):
            for d,(i,j) in enumerate(ORD):
                Y[d,:,xyz]=np.sum((f[0][i]@x[xyz])*f[1][xyz][j],axis=1)
        return Y


def unit_columns(W,lam,p):
    t=W[1]/lam[:,None];u=W[2]/p[:,None]
    n=np.cross(u,t);area=np.linalg.norm(n,axis=-1)
    if np.min(area)<1e-8:raise ValueError('Rank loss in a proposed physical chart')
    return t,u,n/area[:,None],area


def dot(a,b):return np.sum(a*b,axis=-1)


def geometry(W,lam,p):
    t,u,n,area=unit_columns(W,lam,p);E,F,G=dot(t,t),dot(t,u),dot(u,u)
    d=np.hypot(E-G,2*F)
    g=np.maximum((E+G+d)/2-1,1-(E+G-d)/2)
    L,M,C=dot(W[3],n)/lam**2,dot(W[4],n)/(p*lam),dot(W[5],n)/p**2
    h=(G*L+E*C-2*F*M)/(2*area**2);K=(L*C-M*M)/area**2
    radial=np.sqrt(np.maximum(0,h*h-K));k=np.maximum(abs(h+radial),abs(h-radial))
    return g,k,n,area,np.linalg.norm(W[0],axis=1)


def target(W,p,v,acc,lam,prime,B,opts):
    t,u,n,area=unit_columns(W,lam,p)
    Z=np.stack((t,u),axis=2)
    a,sv,b=np.linalg.svd(Z,full_matrices=False);R=a@b
    T,U=R[:,:,0],R[:,:,1]
    N=np.cross(U,T)
    # A symmetric physical curvature target whose determinant is K and eigenvalues obey B.
    # The nearest ordered pair in these eigen-directions is sampled, including both sign branches.
    S=np.zeros((len(p),2,2));S[:,0,0]=dot(W[3],N)/lam**2;S[:,1,1]=dot(W[5],N)/p**2
    S[:,1,0]=S[:,0,1]=dot(W[4],N)/(p*lam)
    eig,V=np.linalg.eigh(S);k=(v*prime-acc*lam)/(lam**3*p)
    if np.max(abs(k))>=B*B:raise ValueError('Chosen B cannot cover intrinsic K')
    best=np.full(len(k),np.inf);real=np.zeros_like(eig)
    for sg in (-1,1):
        for frac in np.linspace(0.,1.,opts['shape_levels']):
            e0=sg*((1-frac)*np.sqrt(abs(k))+frac*B)
            e1=np.divide(k,e0,out=np.zeros_like(k),where=abs(e0)>1e-16)
            pair=np.sort(np.stack((e0,e1),axis=1),axis=1);loss=np.sum((eig-pair)**2,axis=1)
            take=loss<best;best[take]=loss[take];real[take]=pair[take]
    S=(V*real[:,None,:])@V.transpose(0,2,1)
    # Physical first and covariant second jets in an orthonormal chart.
    return np.stack((T,U,N*S[:,0,0,None],N*S[:,0,1,None],N*S[:,1,1,None]))


def cov(W,p,v,lam,prime):
    return np.stack((W[1]/lam[:,None],W[2]/p[:,None],
        (W[3]-(prime/lam)[:,None]*W[1])/lam[:,None]**2,
        (W[4]-(v/p)[:,None]*W[2])/(p*lam)[:,None],
        (W[5]+(p*v/lam**2)[:,None]*W[1])/p[:,None]**2))


def basis_rows(Bas,fac,ix,xyz,p,v,lam,prime):
    M=[Bas.matrix(fac,i,j,xyz,ix) for i,j in ORD]
    return cov(np.stack(M),p,v,lam,prime)


def reduced_ls(Bas,fac,W,ix,params,B,H,opts,anchor,extra):
    p,v,acc,lam,prime=(w[ix] for w in params)
    Y=W[:,ix];g,k,n,area,rad=geometry(Y,lam,p)
    tar=target(Y,p,v,acc,lam,prime,B,opts);delta=tar-cov(Y,p,v,lam,prime)
    # The extra weight uses the actual current metric/curvature across all directions.
    wg=(1+np.minimum(5,g/opts['metric_focus'])**2)**.5
    wk=(1+np.maximum(0,k/B-.75)**2*opts['curvature_focus'])**.5
    weight=np.stack((wg,wg,wk*anchor,wk*(2**.5)*anchor,wk*anchor))
    ans=[];reports=[];inverse_blocks=[]
    for xyz in range(3):
        C=basis_rows(Bas,fac,ix,xyz,p,v,lam,prime)
        J=(weight[:,:,None]*C).reshape(-1,Bas.n);b=(weight*delta[:,:,xyz]).ravel()
        norm=np.linalg.norm(J,axis=0).clip(1e-9)
        A=J/norm
        y,_,rank,sv=lstsq(np.vstack((A,opts['damping']*np.eye(Bas.n))),np.r_[b,np.zeros(Bas.n)],lapack_driver='gelsd')
        dx=y/norm;ans.append(dx)
        augmented=A.T@A+opts['damping']**2*np.eye(Bas.n)
        inverse_blocks.append(np.linalg.solve(augmented,np.eye(Bas.n))/norm[:,None]/norm[None,:])
        reports.append(dict(rank=int(rank),residual=float(np.linalg.norm(J@dx-b)),minimum_scale=float(norm.min())))
    answer=np.concatenate(ans);J,b=extra
    if len(b):
        # Woodbury performs the coupled ball/position-row least squares in the original displacement metric.
        invJT=np.vstack([block@J[:,i*Bas.n:(i+1)*Bas.n].T for i,block in enumerate(inverse_blocks)])
        factor=opts['constraint_weight']*np.sqrt(len(ix)/len(b))
        rhs=b-J@answer
        answer+=invJT@np.linalg.solve(J@invJT+np.eye(len(b))/factor**2,rhs)
    return answer,reports


def hard_samples(shoulder,wide,selected,P,H,hs,hu):
    with np.load(shoulder,allow_pickle=False) as z:
        W=z['six_at_labels'].transpose(1,0,2,3)[:,::hs,::hu]
    with np.load(wide,allow_pickle=False) as z:
        Z=z['physical_covered_cap_six'];p0=float(z['P_terminal']);z0=float(z['height'])
        pp=np.linspace(p0,.75,19)
        Z=np.concatenate((Z[:,:28],Z[:,28:][:,pp<P]),axis=1)[:,:,::hu].copy()
        Z[0,:,:,2]+=H-z0
    with np.load(selected,allow_pickle=False) as z:
        E=z['nine']
        right=np.stack((E[0,0],E[1,0],E[0,1],E[2,0],E[1,1],E[0,2]))[:,None,::hu]
    x=[];n=[]
    for Q in (W,Z,right):
        xx=Q[0].reshape(-1,3);nn=np.cross(Q[2],Q[1]).reshape(-1,3);mag=np.linalg.norm(nn,axis=1)
        use=mag>1e-10;x.append(xx[use]);n.append(nn[use]/mag[use,None])
    x.append(np.array([[0.,0.,H]]));n.append(np.array([[0.,0.,1.]]))
    return np.concatenate(x),np.concatenate(n)


def half_cloud(X,N,fixed):
    x=np.concatenate((X,fixed[0]));n=np.concatenate((N,fixed[1]))
    reflect=np.array([1.,1.,-1.])
    return np.concatenate((x,x*reflect)),np.concatenate((n,n*reflect))


def balls(X,N,fixed,r):
    x,n=half_cloud(X,N,fixed);tree=cKDTree(x)
    best=[];wits=[]
    for sg in (-1,1):
        # Every point of the finite cloud is a target. Discard exactly/near coincident registered copies.
        d,j=tree.query(x+sg*r*n,k=6)
        chord=x[j]-x[:,None,:];good=np.sum(chord*chord,axis=-1)>1e-19
        test=np.where(good,d-r,np.inf);i0,i1=np.unravel_index(np.argmin(test),test.shape)
        best.append(float(max(0,-test[i0,i1])));wits.append((int(i0),int(j[i0,i1]),int(sg)))
    return best,wits


def select_sites(shape,g,k,rad,H,B,op,seed):
    ids=np.arange(g.size).reshape(shape);initial=ids[::op['sample_r'],::op['sample_u']].ravel()
    rng=np.random.default_rng(seed)
    # Rank on physical angle and radius cells so narrow bad regions are not crowded out.
    buckets=np.arange(g.size).reshape(shape);more=[]
    for gr in np.array_split(buckets,op['boxes_r'],axis=0):
        for gu in np.array_split(gr,op['boxes_u'],axis=1):
            j=gu.ravel()
            if len(j):more.extend([j[np.argmax(g[j])],j[np.argmax(k[j])],j[np.argmax(rad[j])]])
    return np.unique(np.r_[initial,more,rng.choice(g.size,size=min(g.size,op['random_sites']),replace=False)]).astype(int)


def active_constraints(Bas,fac,W,ix,params,fixed,H,B,opts):
    # Jacobians in the actual three ambient coordinates. Mirrored hard samples carry
    # no design columns. Both moving endpoints and the moving normal contribute.
    p,v,acc,lam,prime=(w[ix] for w in params)
    X,T,U=W[0,ix],W[1,ix],W[2,ix];N=np.cross(U,T);area=np.linalg.norm(N,axis=1);N/=area[:,None]
    space,normals=half_cloud(X,N,fixed);half=len(space)//2;tree=cKDTree(space);n=len(ix);r=1/B
    value=[];source=[];target=[];sign=[];limit=opts['ball_rows']
    for sg in (-1,1):
        dist,jj=tree.query(space+sg*r*normals,k=6)
        good=np.sum((space[jj]-space[:,None])**2,axis=2)>1e-19
        ids=np.arange(len(space))
        movable=((ids%half)<n)[:,None]|(jj%half<n)
        gap=np.where(movable&good,dist-r,np.inf)
        col=np.argmin(gap,axis=1);scores=gap[ids,col]
        taken=set()
        for i in np.argsort(scores):
            if scores[i]>=-opts['ball_pad'] or len(taken)>=limit:break
            j=jj[i,col[i]];key=(int(i%half),int(j%half))
            if key in taken:continue
            value.append(float(-scores[i]));source.append(i);target.append(j);sign.append(sg);taken.add(key)
    rows=[];rhs=[];refl=np.array([1.,1.,-1.])
    def add(result,i,d0,d1,d2):
        f=refl if i>=half else np.ones(3);j=i%half
        if j>=n:return
        ii=np.array([ix[j]])
        for xyz in range(3):
            result[xyz]+=f[xyz]*(d0[xyz]*Bas.matrix(fac,0,0,xyz,ii)[0]+d1[xyz]*Bas.matrix(fac,1,0,xyz,ii)[0]
                +d2[xyz]*Bas.matrix(fac,0,1,xyz,ii)[0])
    zero=np.zeros(3)
    for pen,i,j,sg in zip(value,source,target,sign,strict=True):
        q=space[j]-space[i]-sg*r*normals[i];d=np.linalg.norm(q)
        if d<=1e-10:continue
        a=q/d;D=np.zeros((3,Bas.n));add(D,i,a,zero,zero);add(D,j,-a,zero,zero)
        if i%half<n:
            b=i%half
            # Move the reflected normal contribution back to the original surface,
            # then differentiate its cross product using the two original tangents.
            covector=(refl*a if i>=half else a)
            g=sg*r*(covector-N[b]*np.dot(N[b],covector))/area[b]
            dr=np.cross(g,U[b]);du=np.cross(T[b],g)
            add(D,b,zero,dr,du)
        rows.append(D.ravel());rhs.append(-opts['correct_ball_fraction']*pen)
    for j in np.argsort(-np.linalg.norm(X,axis=1))[:opts['sphere_rows']]:
        mag=np.linalg.norm(X[j])
        if mag<=H-opts['sphere_pad']:continue
        D=np.zeros((3,Bas.n));add(D,int(j),X[j]/mag,zero,zero)
        rows.append(D.ravel());rhs.append(H-opts['sphere_pad']-mag)
    return np.asarray(rows).reshape(-1,3*Bas.n),np.asarray(rhs)

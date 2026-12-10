"""Price physical bent-cylinder loads on the whole registered source torus with one time-independent comparison tensor."""
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import linprog
from scipy.sparse import csc_matrix
from affine_conformal_rows import Periods
from integrable_rotating_cylinder_world import covariance,displacement_bound

def apply(W,design,c):
    Y=W.copy()
    for j,(index,B) in enumerate(design):
        if len(index):Y[index]+=B@c[j]
    return Y

def shape(Y,fun,r):
    T=Y[:,1:3];G=covariance(T);L=np.linalg.inv(np.linalg.cholesky(G));n=np.cross(T[:,0],T[:,1]);n/=np.linalg.norm(n,axis=1)[:,None]
    B=(Y[:,3:]@n[:,:,None])[:,:,0][:,[0,1,1,2]].reshape(-1,2,2)
    k,v=np.linalg.eigh(L@B@L.swapaxes(-1,-2));v=L.swapaxes(-1,-2)@v
    ed=np.empty((len(n),2));ids=np.empty((len(n),2),dtype=np.int32)
    x=np.ascontiguousarray(Y[:,0]);fun(len(n),x,np.ascontiguousarray(n),ed,ids)
    d=x[ids]-x[:,None];length=np.sum(d*d,axis=2)
    e=2*np.sum(d*n[:,None],axis=2)/np.maximum(1e-24,length)
    vals=r*np.column_stack((-k[:,0],k[:,1],-e[:,0],e[:,1]))
    return vals,(G,n,k,v,ids,d,length,e)

def shape_derivative(Y,obj,local,B,r):
    G,n,k,v,ids,d,l2,e=obj;nt=len(Y);T=Y[:,1:3];D=B.shape[-1]
    out=np.zeros((nt,4,D));X=np.zeros((nt,3,D));N=np.zeros_like(X)
    if len(local)==0:return out
    E=B[:,1:3];X[local]=B[:,0]
    dn=-T[local].swapaxes(-1,-2)@np.linalg.solve(G[local],np.einsum('pian,pa->pin',E,n[local]))
    N[local]=dn
    dG=np.einsum('pian,pja->pijn',E,T[local]);dG+=dG.swapaxes(1,2).copy()
    dII=np.einsum('pian,pa->pin',B[:,3:],n[local])+np.einsum('pia,pan->pin',Y[local,3:],dn)
    dII=dII[:,[0,1,1,2]].reshape(-1,2,2,D)
    for a,sg in ((0,-1),(1,1)):
        w=v[local,:,a];out[local,a]=sg*r*np.einsum('pi,pijn,pj->pn',w,dII-k[local,a,None,None,None]*dG,w)
        dx=X[ids[:,a]]-X
        v1=np.einsum('pan,pa->pn',dx,n)+np.einsum('pa,pan->pn',d[:,a],N)
        v2=np.einsum('pa,pan->pn',d[:,a],dx)
        out[:,a+2]=sg*r*2*(v1-e[:,a,None]*v2)/np.maximum(1e-24,l2[:,a,None])
    return out

def spectrum(T,H):
    L=np.linalg.inv(np.linalg.cholesky(H));U=L@T
    a,V=np.linalg.eigh(covariance(U));s=np.column_stack((1-a[:,0],a[:,1]-1))
    return s,L,U,V

def period_data(T,grid,classes,derivatives=None):
    obj=Periods(T.reshape(*grid,2,3));A=obj.H
    en=np.einsum('ki,ij,kj->k',classes,A,classes)
    if derivatives is None:return A,np.log(en)
    n=len(T);alpha=np.einsum('pij,kj->pki',obj.D.reshape(n,2,2),classes)
    inv=obj.inverse.reshape(n,2,2)
    vec=np.einsum('pij,pkj->pki',inv,alpha);sq=np.sum(vec*alpha,axis=2)
    stress=.5*sq[:,:,None,None]*inv[:,None]-vec[:,:,:,None]*vec[:,:,None,:]
    loads=2*(stress@T[:,None])*obj.density.reshape(n,1,1,1)/(n*en[None,:,None,None])
    ds=np.hstack([np.einsum('pkia,pian->kn',loads[idx],B[:,1:3]) for idx,B in derivatives])
    return A,np.log(en),ds

def fit(records,patches,refH,classes,diameter):
    # For g_new=g_ref+dV^T dV, the exact G_new-g_new has no quadratic term.
    # A smaller constraint window against g_ref is sufficient for the same
    # relative error against the one static positive tensor g_new.
    n=9*len(patches);peak=n;per=n+1;spread=n+2;rad=n+3;nv=n+4
    spectral_blocks=[];A=[];rhs=[];obj=np.zeros(nv);obj[[peak,per,spread]]=[1.,.24,.25]
    residual_grad=np.zeros(n);Pmax=0.;hmax=0.;ends=[];mmax=0.;geometry=0.;nt=len(records)
    rr=np.log(np.einsum('ki,ij,kj->k',classes,refH,classes))
    def add(j,tail,b):
        nonlocal A,rhs
        u=np.zeros((len(j),nv));u[:,:n]=j
        for i,v in tail:u[:,i]=v
        A.append(u);rhs.append(np.asarray(b))
    for W,g,design,Y,GD,fun,T,hdesign,grid in records:
        r=diameter/10;s,L,U,EV=spectrum(W[:,1:3],g);Pmax=max(Pmax,s.max())
        F=covariance(U)-np.eye(2);rows=np.zeros((len(W),2,n));local_gram=[]
        for j,(idx,B) in enumerate(design):
            if not len(idx):
                local_gram.append((idx,np.empty((0,2,2,9))));continue
            dE=np.einsum('pij,pjan->pian',L[idx],B[:,1:3])
            dG=np.einsum('pian,pja->pijn',dE,U[idx]);dG+=dG.swapaxes(1,2).copy();local_gram.append((idx,dG))
            residual_grad[j*9:j*9+9]+=2*np.einsum('pij,pijn->n',F[idx],dG)/(nt*len(W))
            for a,sg in ((0,-1),(1,1)):
                w=EV[idx,:,a];rows[idx,a,j*9:j*9+9]=sg*np.einsum('pi,pijn,pj->pn',w,dG,w)
        spectral_blocks.append((F,local_gram))
        active=np.argsort(s.ravel())[-70:];vals=s.ravel()[active]
        add(rows.reshape(-1,n)[active],[(peak,-1)],-vals)
        k,shape_obj=shape(Y,fun,r);geometry=max(geometry,k.max());ii=np.argsort(k.ravel())[-65:];sv=k.ravel()[ii]
        geometric=np.hstack([shape_derivative(Y,shape_obj,x,B,r).reshape(-1,9)[ii] for x,B in GD])
        add(geometric,[(rad,sv*2/diameter)],np.maximum(.99925,sv+2e-6)-sv)
        _,h,dh=period_data(T,grid,classes,hdesign);hmax=max(hmax,abs(h-rr).max());ends.append((h,dh))
        add(dh,[(per,-1)],rr-h);add(-dh,[(per,-1)],h-rr)
    # Actual value for the pair exhibiting the largest disagreement in any registered harmonic direction.
    ha=np.stack([x[0] for x in ends])
    for j in range(len(classes)):
        lo=int(np.argmin(ha[:,j]));hi=int(np.argmax(ha[:,j]));gap=ha[hi,j]-ha[lo,j];mmax=max(mmax,gap)
        add((ends[hi][1][j]-ends[lo][1][j])[None],[(spread,-1)],[-gap])
    # The fixed sign box uses a uniform material displacement bound.  Its
    # support is disjoint, so the largest patch bound suffices for both endpoints.
    # Use signed split coordinates to make all displacement bounds linear.
    block=np.vstack(A);b=np.concatenate(rhs);row=np.c_[block[:,:n],-block[:,:n],block[:,n:]]
    obj[:n]=.60*residual_grad
    c=np.r_[obj[:n]+.00004,-obj[:n]+.00004,obj[n:]]
    limits=np.array([np.maximum(.035,np.minimum(.68,np.max(abs(p.numerator))*.60)) for p in patches]);bounds=[(0,float(z)) for z in np.repeat(limits,9)]*2+[(0,Pmax+1e-8),(0,hmax+1e-8),(0,mmax+1e-8),(0,.009)]
    budget=[]
    for j,p in enumerate(patches):
        a=np.zeros(2*n+4);sl=slice(9*j,9*j+9);w=p.ell*np.array([.21,.21,.5*.21**2,.5*.21**2,.21,.21,.105,.0525,.105])
        a[sl]=w;a[n+9*j:n+9*j+9]=w;a[-1]=-1;budget.append(a)
    row=np.vstack((row,*budget));b=np.r_[b,np.zeros(len(patches))]
    rounds=[]
    for step in range(10):
        sol=linprog(c,A_ub=csc_matrix(row),b_ub=b,bounds=bounds,method='highs')
        if not sol.success:raise ArithmeticError(('finite bent-world contact program',sol.message))
        x=sol.x;cc=(x[:n]-x[n:2*n]).reshape(-1,9);maximum=0.;violations=[]
        for F,local_gram in spectral_blocks:
            M=F.copy()
            for j,(ix,G) in enumerate(local_gram):M[ix]+=G@cc[j]
            ev,vec=np.linalg.eigh(M);worst=np.column_stack((-ev[:,0],ev[:,1]))
            maximum=max(maximum,worst.max())
            for l in np.argsort(worst.ravel())[-4:]:
                i,a=divmod(int(l),2);value=worst[i,a]
                if value<=x[-4]+1.5e-7:continue
                grad=np.zeros(n);sg=2*a-1;u=vec[i,:,a]
                for j,(ix,G) in enumerate(local_gram):
                    k=np.searchsorted(ix,i)
                    if k<len(ix) and ix[k]==i:grad[j*9:j*9+9]=sg*np.einsum('i,ijn,j->n',u,G[k],u);break
                h=np.zeros(2*n+4);h[:n]=grad;h[n:2*n]=-grad;h[-4]=-1
                violations.append((value,h,-sg*u@F[i]@u))
        rounds.append([step,float(x[-4]),float(maximum),len(violations)])
        if not violations or step==9:break
        chosen=sorted(violations,key=lambda z:-z[0])[:48]
        row=np.vstack((row,np.stack([v[1] for v in chosen])));b=np.r_[b,[v[2] for v in chosen]]
    if np.max(row@x-b)>1e-6:raise ArithmeticError('finite bent-world linear inequalities')
    return cc,dict(rows=len(b),variables=len(c),peak=float(Pmax),modulus=float(hmax),period_span=float(mmax),
                   full_two_by_two_exchange=rounds,actual_affine_spectral_window=float(maximum),modeled=x[-4:].tolist(),original_curvature_and_secant=float(geometry),max_residual=float(np.max(row@x-b)))

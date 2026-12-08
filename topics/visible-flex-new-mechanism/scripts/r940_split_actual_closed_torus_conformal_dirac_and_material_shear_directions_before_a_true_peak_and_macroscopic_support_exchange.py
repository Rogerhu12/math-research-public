"""Represent actual periodic conformal shape directions and independent material shears."""
import numpy as np
from scipy.linalg import eigh,cho_factor,cho_solve
from scipy.optimize import minimize_scalar
import r940_solve_the_material_quaternionic_dirac_equation_and_its_density_and_world_period_sensitivities_on_a_closed_torus as qspin
import r940_eliminate_all_constrained_periodic_world_fields_into_one_free_spatial_cholesky_factor_on_the_actual_torus as metric


def position_coeff(A,shape):
    # Handles one coframe or any number of tangent columns as trailing axes.
    n,m=shape;H=np.fft.fftn(A.reshape(n,m,*A.shape[1:]),axes=(0,1),norm='forward')
    u,v=np.meshgrid(2*np.pi*np.fft.fftfreq(n)*n,2*np.pi*np.fft.fftfreq(m)*m,indexing='ij')
    den=u*u+v*v;den[0,0]=1
    sh=(n,m)+(1,)*(H.ndim-3)
    return (-1j/den).reshape(sh)*(u.reshape(sh)*H[:,:,0]+v.reshape(sh)*H[:,:,1])


def pose_price(A,B,w,report=False):
    w=np.asarray(w)/sum(w);ca=w@A;cb=w@B
    x=A-ca;y=B-cb
    u,d,vt=np.linalg.svd(x.T@(w[:,None]*y))
    R=u@vt;v=y-x@R
    val=np.einsum('p,pd,pd->',w,v,v)
    if report:return np.sqrt(max(0,val)),np.einsum('pd,pd->p',v,v),R,d
    return val


def witness(A,B,pair,steps=120):
    n=len(A);w=np.full(n,.02/n);w[pair]+=.49
    for it in range(steps):
        val,res,_,_=pose_price(A,B,w,True);i=int(np.argmax(res))
        if res[i]-val*val<1e-7:break
        def eval(a):
            ww=(1-a)*w;ww[i]+=a
            return -pose_price(A,B,ww)
        fit=minimize_scalar(eval,bounds=(0,.5),method='bounded',options={'xatol':2e-10})
        if fit.x<1e-9:break
        w*=1-fit.x;w[i]+=fit.x
    keep=np.where(w>max(1e-5,w.max()*.00002))[0]
    if len(keep)<3:keep=np.unique(np.r_[keep,pair,[int(np.argmax(np.linalg.norm(A-A[pair[0]],axis=1)))]])
    wm=w[keep];wm=wm/wm.sum()
    return keep,wm,pose_price(A[keep],B[keep],wm,True)[0]


def table(x,W,shape,bw):
    waves=qspin.Waves(4,3);pot=qspin.Waves(3,2);b,bx,by=waves.evaluate(x)
    f=W[:,0]-W[:,0].mean(0);T=W[:,1:3];area=np.linalg.norm(np.cross(T[:,0],T[:,1]),axis=1)
    mass=area/area.sum();V=pot.evaluate(x)[0][:,1:]
    B=b[:,1:]-mass@b[:,1:];Bx=bx[:,1:];By=by[:,1:]
    M=np.kron(B.T@(mass[:,None]*B),np.eye(4))
    K=np.zeros_like(M)
    for s in range(3):
        z=Bx.T@(f[:,s,None]*By)
        a=qspin.mul(np.eye(4)[s+1],np.eye(4)).T
        K+=np.kron(z-z.T,a)/(area.mean()*len(x))
    e,O=eigh(K,M,driver='gvd')
    keep=np.abs(e)>max(3e-6,abs(e).max()*1e-8)
    rhs=np.zeros((B.shape[1],4,V.shape[1]));rhs[:,0]=B.T@(mass[:,None]*V)
    rr=rhs.reshape(len(e),-1);E=O[:,keep];sol=E@((E.T@rr)/e[keep,None])
    dq=np.einsum('pb,bdk->pkd',B,sol.reshape(B.shape[1],4,-1),optimize=True)
    q0=np.zeros((len(x),4));q0[:,0]=1.
    dA=qspin.coframe_delta(T,q0,dq)
    # Project the six harmonic means before any exact-form Fourier primitive.
    # This is an orthogonal projection of the forcing coefficients themselves.
    periods=dA.mean(axis=0).transpose(0,2,1).reshape(6,-1)
    _,sig,Vh=np.linalg.svd(periods,full_matrices=False)
    rank=int(np.sum(sig>max(1e-10,1e-8*sig[0])))
    P=np.eye(V.shape[1])-Vh[:rank].T@Vh[:rank]
    dA=np.einsum('pikd,kl->pidl',dA,P,optimize=True)
    c=position_coeff(dA,shape)
    pred=np.fft.ifftn(c,axes=(0,1),norm='forward').real.reshape(len(x),3,-1)
    bwval=bw.six(x)[:,0]
    r=np.linalg.lstsq(bwval,pred.reshape(len(x),-1),rcond=1e-10)[0].reshape(bw.size,3,-1)
    size=(bw.size+3)*3
    extra=np.zeros((size,9));extra[-9:]=np.eye(9)
    out=np.zeros((size,r.shape[2]));out[:-9]=r.reshape(size-9,-1)
    dr=np.einsum('pib,bdk->pidk',bw.six(x)[:,1:3],r,optimize=True)
    gain=np.sqrt(np.mean(dr*dr,axis=(0,1,2)));out/=np.maximum(gain,.08)[None]
    # Original Fourier-world components are included by a small subspace
    # spanned by the largest true generalized spectral loads in the driver.
    return np.column_stack([out,extra]),dict(spatial_order=[4,3],physical_forces=V.shape[1],
        periodic_ranks=rank,period_max=float(np.max(abs(periods@P))),
        minimum_nonconstant_dirac=float(np.min(abs(e[keep]))),
        weak_response_defect=float(np.linalg.norm(K@sol-rr)/(1+np.linalg.norm(rr))),
        integrated_projection_gain=[float(gain.min()),float(gain.max())])


def jac(W,L,fx,mx,phi,power):
    N=len(W);T=W[:,1:3];Z=np.linalg.inv(L);S=Z@T
    vals,V=np.linalg.eigh(S@S.swapaxes(1,2));ell=np.log(vals)
    DD=W[:,[3,4,4,5]].reshape(N,2,2,3)
    mat=mx[:,0,None,None,:,None]*DD.transpose(0,1,3,2)[:,:,:,None,:]+mx[:,1:3,None,:,None]*T.transpose(0,2,1)[:,None,:,None,:]
    mat=np.einsum('pij,pjdka->pidka',Z,mat,optimize=True).reshape(N,2,3,-1)
    wv=np.einsum('pij,pjdk->pidk',Z,fx[:,1:3],optimize=True)
    dT=np.concatenate([wv,mat],axis=-1)
    dc=np.einsum('pidk,pjd->pijk',dT,S,optimize=True);dc+=dc.swapaxes(1,2).copy()
    de=np.einsum('pia,pijk,pjb->pabk',V,dc,V,optimize=True)
    gap=vals[:,1]-vals[:,0];div=np.ones(N)/vals.mean(1)
    g=gap>1e-8*vals.mean(1)
    div[g]=np.log1p(gap[g]/vals[g,0])/gap[g]
    hh=np.stack([1/vals[:,0],div,div,1/vals[:,1]],axis=1).reshape(N,2,2)
    Glog=np.einsum('pia,pabk,pjb->pijk',V,de*hh[...,None],V,optimize=True)
    shape=np.broadcast_to(np.eye(2,3),(N,2,3))
    dH=metric.lower_columns(phi,shape,np.broadcast_to(np.eye(2),(N,2,2)))[:,:,:2]
    dH=dH+dH.swapaxes(1,2)
    dH=np.einsum('pia,pijk,pjb->pabk',V,dH,V,optimize=True)
    scale=.5*(vals[:,:,None]+vals[:,None,:])
    hlog=np.einsum('pia,pabk,pjb->pijk',V,dH*scale[...,None]*hh[...,None],V,optimize=True)
    r=metric.svec((V*ell[:,None,:])@V.swapaxes(1,2))
    wt=abs(ell).max(axis=1);w=1+32*(wt/max(wt.max(),1e-12))**power;w=np.sqrt(w/w.mean()/N)
    A=(w[:,None,None]*metric.svec(Glog)).reshape(3*N,-1)
    Q=(w[:,None,None]*metric.svec(hlog)).reshape(3*N,-1)
    return A,Q,(-w[:,None]*r).ravel()


def block(W,L,mat,phi,world,world_six,rows,power,material_reg):
    n=len(W);k=world.shape[-1]
    Vfull=np.einsum('pib,bdk->pidk',world_six,world.reshape(world_six.shape[-1],3,k),optimize=True)
    A,P,y=jac(W,L,Vfull,mat,phi,power)
    coeff=np.r_[np.full(k,.00035),np.repeat(material_reg,2)]
    cf=cho_factor(A.T@A+np.diag(coeff),check_finite=False)
    rhs=np.column_stack([y,P]);free=cho_solve(cf,A.T@rhs,check_finite=False)
    # Geometry equalities act on current physical increments at selected
    # nearly tight sources. Both terminal material witnesses remain free.
    im=np.zeros((len(rows),len(coeff)))
    if len(rows):
        im[:,:k]=np.asarray(rows).reshape(len(rows),-1)@world
        z=np.linalg.norm(im,axis=1);im=im[z>1e-9]/z[z>1e-9,None]
        if len(im):
            J=cho_solve(cf,im.T,check_finite=False)
            free-=J@np.linalg.lstsq(im@J,im@free,rcond=2e-9)[0]
    r=rhs-A@free
    return free,P.T@r[:,1:],-P.T@r[:,0]


def add_spatial_stress(W,L,B,basis,D):
    Z=np.linalg.inv(L);T=Z@W[:,1:3];e,V=np.linalg.eigh(T@T.swapaxes(1,2))
    score=np.log(e);d=np.r_[1/(1+(np.linalg.norm(basis.freq,axis=1)/(2*np.pi))**2)**2,[.3]*3]
    good=[]
    for k,sgn in [(0,-1),(1,1)]:
        for i in np.argsort(-sgn*score[:,k])[:70]:
            x,y=divmod(int(i),29)
            if any(a==k and min(abs(x-x0),51-abs(x-x0))**2+min(abs(y-y0),29-abs(y-y0))**2<8 for a,x0,y0,g in good):continue
            v=V[i,:,k];a=v@Z[i];b=a@W[i,1:3]
            r=(d*(a@B[i,1:3]))[:,None]*b
            g=r.ravel()/max(np.linalg.norm(r),1e-12)
            good.append((k,x,y,g))
            if sum(z[0]==k for z in good)==8:break
    return np.column_stack([D,*[g[-1] for g in good]])


def literal_support(W,H,max_sites=560):
    Z=np.linalg.inv(np.linalg.cholesky(H));T=Z[None]@W[:,:,1:3]
    e,V=np.linalg.eigh(T@T.swapaxes(-1,-2));g=np.log(e);nt,n=g.shape[:2]
    m=min(max_sites,g.size)
    ids=set(np.argpartition(abs(g).ravel(),-m)[-m:].tolist())
    for t in range(nt):
        for k,sg in ((0,-1),(1,1)):
            nlocal=min(n,6);a=np.argpartition(sg*g[t,:,k],-nlocal)[-nlocal:];ids.update(((t*n+a)*2+k).tolist())
    h,p,c=np.unravel_index(sorted(ids),g.shape)
    v=V[h,p,:,c];a=np.einsum('pi,pij->pj',v,Z[p])
    y=np.einsum('pi,pid->pd',a,W[h,p,1:3])
    return h,p,c,a,y,v,g[h,p,c],e[h,p,c]


def scalar_load(i,j,a,y,v,val,W,V,Q,phi,beta):
    # Generalized-eigenvalue differential, retaining the full current metric term.
    S=W[i,j];T=S[:,1:3];dd=S[:,[3,4,4,5]].reshape(-1,2,2,3)
    q=Q[i,j];wt=V[i,j,1:3]
    wt+=np.einsum('pijd,pj->pid',dd,q[:,0])+q[:,1:3]@T
    change=2*np.einsum('pi,pid,pd->p',a,wt,y)/val
    b=phi[j]@beta.reshape(-1,3)
    change-=2*(v[:,0]**2*b[:,0]+v[:,0]*v[:,1]*b[:,1]+v[:,1]**2*b[:,2])
    return change

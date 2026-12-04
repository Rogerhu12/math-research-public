"""Evaluate both variational forms of the annular Dirichlet energy for the original marks on both rims."""
import numpy as np
from scipy.sparse import coo_matrix, bmat, csc_matrix
from scipy.sparse.linalg import splu
import r938_construct_the_full_wide_annulus_from_its_vertical_or_horizontal_spatial_support_and_check_the_actual_offset_tube as world

TAU=2*np.pi
def elem(x,M,y):return np.einsum('ti,tij,tj->t',x,M,y)
def response(surface,nr,nu,modes,turn=0.):
    ds=1/nr;du=TAU/nu
    i,j=np.meshgrid(np.arange(nr),np.arange(nu),indexing='ij')
    i=i.ravel();j=j.ravel()
    n=(nr+1)*nu
    a=i*nu+j;b=a+nu;c=i*nu+(j+1)%nu;d=c+nu
    ids=np.concatenate([np.column_stack([a,b,c]),np.column_stack([d,c,b])])
    grad0=np.array([[-1/ds,-1/du],[1/ds,0.],[0.,1/du]])
    grad=np.broadcast_to(grad0,(len(ids),3,2)).copy()
    grad[len(a):]*=-1.
    s=ds*np.r_[i+1/3,i+2/3];u=du*(np.r_[j+1/3,j+2/3]+turn)
    _,_,six,_,_=world.pull(surface,s,u,None)
    X,T,U,ss,su,uu=six
    E=world.norm(T)**2;G=world.norm(U)**2;F=(T*U).sum(1)
    cross=np.cross(U,T);area=world.norm(cross)
    if np.min(area)<=1e-12:raise ValueError('Singular triangle sample')
    N=cross/area[:,None]
    I=np.stack([G,-F,-F,E],axis=-1).reshape(-1,2,2)/area[:,None,None]**2
    measure=ds*du*area/2
    A=measure[:,None,None]*I
    zz=np.einsum('tia,tab,tjb->tij',grad,A,grad)
    rows=np.broadcast_to(ids[:,:,None],zz.shape).ravel()
    cols=np.broadcast_to(ids[:,None,:],zz.shape).ravel()
    K=coo_matrix((zz.ravel(),(rows,cols)),shape=(n,n)).tocsc()
    # A continuous harmonic extension with the exact trigonometric boundary values.
    traces=[(1,0,0)]+[(side,k,p) for side in (0,1) for k in modes for p in (0,1)]
    m=len(traces);lift=np.zeros((len(s),2,m));edge=np.zeros((2,nu,m))
    ang=du*(np.arange(nu)+turn)
    for col,(side,k,p) in enumerate(traces):
        phase=p*np.pi/2
        val=np.cos(k*u-phase);uv=-k*np.sin(k*u-phase)
        lift[:,0,col]=(1 if side else -1)*val
        lift[:,1,col]=(s if side else 1-s)*uv
        edge[side,:,col]=np.cos(k*(ang+du/2)-phase)*np.sinc(k*du/(2*np.pi))
    rhs=np.zeros((n,m))
    rr=np.einsum('tja,tab,tbk->tjk',grad,A,lift)
    for loc in range(3):np.add.at(rhs,ids[:,loc],-rr[:,loc])
    coeff=np.zeros((n,m));inter=np.arange(nu,n-nu)
    coeff[inter]=splu(K[inter][:,inter]).solve(rhs[inter])
    g=lift+np.einsum('tia,tik->tak',grad,coeff[ids])
    upper=np.einsum('tak,tab,tbl->kl',g,A,g)
    # Dual trial stream contains the full free period. The first vertex fixes the additive constant.
    w=np.zeros(n)
    local=np.einsum('tja,ta->tj',grad,A[:,:,1])
    for loc in range(3):np.add.at(w,ids[:,loc],local[:,loc])
    v=csc_matrix(w[1:,None]);aug=bmat([[K[1:,1:],v],[v.T,csc_matrix([[A[:,1,1].sum()]])]],format='csc')
    flux=np.zeros((n,m))
    for side in (0,1):
        y=(1 if side else -1)*edge[side]
        flux[side*(n-nu):side*(n-nu)+nu]+=np.roll(y,1,axis=0)-y
    loads=np.vstack([flux[1:],du*(edge[1]-edge[0]).sum(0)])
    dual_field=splu(aug).solve(loads)
    lower=loads.T@dual_field
    M=(upper+upper.T)/2;lo=(lower+lower.T)/2
    values=[];best=None
    for col in range(1,m,2):
        sl=slice(col,col+2);ev,R=np.linalg.eigh(M[sl,sl]);lv=np.linalg.eigvalsh(lo[sl,sl])
        ratio=ev[1]/ev[0];bracket=lv[1]/ev[0]
        side,k,_=traces[col];values.append(dict(rim=side,mode=k,energy_values=ev.tolist(),
            dual_values=lv.tolist(),single_clock_epsilon=(ratio-1)/(ratio+1),
            dual_to_primal_ratio=bracket,dual_to_primal_epsilon=(bracket-1)/(bracket+1)))
        if best is None or ratio>best[0]:best=(ratio,col,R,ev,side,k)
    _,col,R,ev,side,k=best
    bform=-np.stack([(N*ss).sum(1),(N*su).sum(1),(N*su).sum(1),(N*uu).sum(1)],axis=1).reshape(-1,2,2)
    h=np.einsum('tij,tji->t',I,bform)/2
    slope=np.zeros(len(s))
    for idx,sign in ((0,-1),(1,1)):
        gv=np.einsum('tak,k->ta',g[:,:,col:col+2],R[:,idx]);vg=np.einsum('tab,tb->ta',I,gv)
        slope+=sign*2*measure*(h*np.sum(vg*gv,axis=1)-elem(vg,bform,vg))/ev[idx]
    report=dict(triangles=len(s),nodes=n,minimum_sampled_area=float(min(area)),capacity_upper=float(M[0,0]),
        capacity_lower=float(lo[0,0]),modulus_from_capacity=float(TAU/M[0,0]),pairs=values,
        largest_ratio_mode=[side,k],maximum_finite_epsilon=max(v['single_clock_epsilon'] for v in values),
        maximum_finite_dual_primal_epsilon=max(v['dual_to_primal_epsilon'] for v in values),
        smallest_primal_minus_dual_eigenvalue=float(np.linalg.eigvalsh(M-lo)[0]),
        largest_primal_minus_dual_eigenvalue=float(np.linalg.eigvalsh(M-lo)[-1]))
    return report,dict(s=s,u=u,X=X,N=N,slope=slope,primal=M,dual=lo,traces=np.array(traces),normal=N,weight=measure)

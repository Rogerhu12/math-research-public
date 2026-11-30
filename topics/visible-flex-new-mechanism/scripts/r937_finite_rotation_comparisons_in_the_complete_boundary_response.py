"""Choose material-boundary tests using the whole measured response matrix on the same physical annulus."""
import numpy as np
from scipy.linalg import eigh
from r937_massless_boundary_modes_and_actual_cartesian_shape_gradients import coefficients,rule,boundary


def rotation(labels,beta):
    n=len(labels);M=np.eye(n);ids={tuple(v):i for i,v in enumerate(labels)}
    for i,(trig,edge,k) in enumerate(labels):
        if trig!='cos':continue
        j=ids['sin',edge,k]
        c=np.cos(k*beta);s=np.sin(k*beta)
        M[i,i]=M[j,j]=c;M[j,i]=-s;M[i,j]=s
    return M


def select_response(E,gap,labels,count=64):
    """E contains primal energies; gap is the positive primal-dual error form."""
    E=(E+E.T)/2;gap=(gap+gap.T)/2;lo=E-gap
    if not np.isfinite(E).all() or np.linalg.eigvalsh(E).min()<=0:raise ValueError('finite response must be positive definite')
    tests=[]
    # Both rotation signs are tested even when the energy matrix has sine/cosine cross terms.
    for k in range(1,count):
        a=2*np.pi*k/count;T=rotation(labels,a)
        denom=T.T@E@T
        for mode,base in (('primal',E),('residual_debited',lo)):
            lam,v=eigh(base,denom,subset_by_index=(len(E)-1,len(E)-1))
            f=v[:,-1];f/=np.linalg.norm(f);g=T@f
            up=float(f@E@f);lower=up-f@gap@f;other=float(g@E@g)
            measured=(up-other)/(up+other)
            lower_ratio=max(0.,(lower-other)/(lower+other)) if lower>other else 0.
            tests.append(dict(rule=mode,angle_turn=[k,count],source=f,rotated=g,
                              measured=measured,residual_debit=float(f@gap@f),estimated_lower=float(lower_ratio),
                              primal_energies=[up,other],continuous_quadrature_certified=False))
    best=[]
    for mode,key in (('residual_debited','estimated_lower'),('primal','measured')):
        band=[r for r in tests if r['rule']==mode]
        best.extend(sorted(band,key=lambda z:-z[key])[:2])
    return best


def frozen_trace_jacobians(S,nr,na,offset,source,data):
    r,a,ids,vertices,grad,area=rule(nr,na,offset)
    if not np.array_equal(r,data['r']) or not np.array_equal(a,data['theta']):
        raise ValueError('harmonic minimizers and physical quadrature do not match')
    bary=np.array([[2/3,1/6,1/6],[1/6,2/3,1/6],[1/6,1/6,2/3]])
    points=np.einsum('bj,njd->nbd',bary,vertices).reshape(-1,2)
    w=np.repeat(area/3,3);idx=np.repeat(ids,3,axis=0);phi=np.repeat(grad,3,axis=0)
    lift,labels=boundary(*points.T,2)
    F=lift+np.einsum('nki,nkq->niq',phi,data['primal'][idx],optimize=True)
    pair=np.column_stack((source['source'],source['rotated']));W=F@pair
    energies=np.zeros(2);deriv=np.zeros((2,S.q.size))
    for lo in range(0,len(w),72):
        sl=slice(lo,lo+72);A,dA=coefficients(S,points[sl],w[sl],True)
        energies+=np.einsum('nib,nij,njb,n->b',W[sl],A,W[sl],w[sl],optimize=True)
        deriv+=np.einsum('nib,nijk,njb,n->bk',W[sl],dA,W[sl],w[sl],optimize=True)
    if not np.allclose(energies,source['primal_energies'],rtol=1.e-8,atol=1.e-9):raise ArithmeticError('stale physical surface or trace coefficients')
    d0,d1=energies
    return (d0-d1)/(d0+d1),2*(d1*deriv[0]-d0*deriv[1])/(d0+d1)**2

def speed_direction(S,nr,na,offset,data,M):
    """Use the actual FE potential, reassemble its existing operator, and differentiate its full-area objective."""
    from scipy.sparse import coo_matrix
    from scipy.sparse.linalg import splu
    from r937_harmonic_speed_and_intrinsic_spatial_adjoint import adjoint_metric_gradient
    from r937_two_positive_material_maps_and_their_full_frozen_metric_variations import LEFT,SPAN

    r,p,ids,verts,grad,area=rule(nr,na,offset)
    if not np.array_equal(r,data['r']) or not np.array_equal(p,data['theta']):raise ValueError('harmonic nodes changed')
    bary=np.array([[2/3,1/6,1/6],[1/6,2/3,1/6],[1/6,1/6,2/3]])
    points=np.einsum('bj,njd->nbd',bary,verts).reshape(-1,2)
    idx=np.repeat(ids,3,axis=0);phi=np.repeat(grad,3,axis=0)
    values=np.tile(bary,(len(ids),1));weight=np.repeat(area/3,3)
    n=len(r)*len(p);free=np.arange(na,n-na);lift=(points[:,0]-LEFT)/SPAN
    glift=np.broadcast_to(np.array([1./SPAN,0.]),(len(lift),2))
    T=np.concatenate([S.field(*points[j:j+128].T)[:,1:3] for j in range(0,len(points),128)])
    def assemble(T,current=None):
        h=T@T.swapaxes(1,2)
        A=np.sqrt(np.linalg.det(h))[:,None,None]*np.linalg.inv(h)
        local=np.einsum('nki,nij,nlj,n->nkl',phi,A,phi,weight,optimize=True)
        K=coo_matrix((local.ravel(),(np.broadcast_to(idx[:,:,None],local.shape).ravel(),
                                     np.broadcast_to(idx[:,None,:],local.shape).ravel())),shape=(n,n)).tocsc()
        solve=splu(K[free][:,free]).solve
        load=-np.einsum('nki,nij,nj,n->nk',phi,A,glift,weight,optimize=True)
        rhs=np.zeros(n);np.add.at(rhs,idx.ravel(),load.ravel())
        if current is None:
            current=np.zeros(n);current[free]=solve(rhs[free])
        else:
            residual=K[free]@current-rhs[free]
            if np.linalg.norm(residual)>2.e-8*max(1.,np.linalg.norm(rhs[free])):
                raise ArithmeticError('saved potential is not the current spatial Dirichlet solution')
        return dict(h=h,weights=weight,ids=idx,gradients=phi,values=values,free=free,node_count=n,
                    solve_free=solve,u=lift+np.einsum('nk,nk->n',values,current[idx]),
                    du=glift+np.einsum('nki,nk->ni',phi,current[idx]))
    w=assemble(T,data['primal'][:,0])
    xg,wg=np.polynomial.legendre.leggauss(8)
    left,right=M.nodes[:-1,None],M.nodes[1:,None];probe=((left+right)+(right-left)*xg)/2
    u0,d0=M.curves[:2]
    B=np.sum((right-left).ravel()/2*(np.exp(u0(probe)-d0(probe))@wg))
    def target_profile(u):
        t=M.from_harmonic(u);d=M.curves[1]
        return -2*(np.log(B)+d(t)),-2*d(t,1)*M.from_harmonic(u,1)
    rows=[('radial-fit',None)]
    if np.min(w['u'])>=0 and np.max(w['u'])<=1:rows.append(('frozen-profile-surrogate',target_profile))
    reports=[];directions=[]
    for name,profile in rows:
        result=adjoint_metric_gradient(w,profile)
        R=result['metric_gradient'];g=np.zeros((S.q.size//3,3));Tprobe=np.empty_like(T)
        rng=np.random.default_rng(9374191);v=rng.normal(size=S.q.shape);v/=np.linalg.norm(v)
        for j in range(0,len(points),144):
            sl=slice(j,j+144);t,z=points[sl].T
            basis=np.stack((S.columns(t,z,1),S.columns(t,z,2)),axis=1)
            g+=2*np.einsum('nij,nia,njb->ab',R[sl],basis,T[sl],optimize=True)
            Tprobe[sl]=basis@v
        check=[]
        for step in (1.e-6,2.5e-7):
            sampled=[]
            for sign in (-1,1):
                trial=assemble(T+sign*step*Tprobe);h=trial['h'];m=weight*np.sqrt(np.linalg.det(h))
                vel=np.einsum('ni,nij,nj->n',trial['du'],np.linalg.inv(h),trial['du']);ls=np.log(vel)
                if profile is None:
                    from r937_harmonic_speed_and_intrinsic_spatial_adjoint import radial_profile
                    f=radial_profile(trial['u'],ls,m)[0]
                elif np.min(trial['u'])<0 or np.max(trial['u'])>1:break
                else:f=profile(trial['u'])[0]
                sampled.append(float(.5*m@((ls-f)**2)))
            if len(sampled)==2:
                fd=(sampled[1]-sampled[0])/(2*step);analytic=float((g*v).sum())
                check.append(dict(step=step,finite=fd,analytic=analytic,scaled_error=abs(fd-analytic)/max(1.,abs(analytic))))
        report={k:v for k,v in result.items() if k not in ('metric_gradient','residual','harmonic_speed','adjoint')}
        report.update(rule=name,tests=check,potential_from_actual_spatial_step=41,
                      profile_uses_exact_material_in_trial_acceptance=True)
        ok=bool(check and min(z['scaled_error'] for z in check)<3.e-4)
        report['direction_enabled']=ok
        if ok:directions.append((name,result['objective'],g.ravel()))
        reports.append(report)
    return directions,reports

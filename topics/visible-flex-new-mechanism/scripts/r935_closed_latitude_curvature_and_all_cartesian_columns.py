"""Full-annulus closed-latitude equations for the unchanged broad shoulder, with actual Cartesian columns."""
import numpy as np
from scipy import sparse as sp
from scipy.sparse.linalg import lsmr
from r935_actual_broad_shoulder_and_shared_closed_material import A,B,WAIST,Z0,step1
from r935_whole_core_sparse_cartesian_spline_differential import component_columns
from r935_full_log_metric_and_ordered_contact_spline_derivatives import log_model,sample_row
from r935_bounded_signed_contact_rows_and_close_material_pairs import contact_model
from r935_actual_whole_image_witness_and_signed_restoration_columns import hold_model
from r935_ordered_ball_and_reference_diameter_convex_cuts import Phase,diameter_pair
from r935_whole_core_sparse_cartesian_spline_differential import Surface

dot=lambda a,b:np.einsum('ij,ij->i',a,b)


def material_rate(material,y):
    y=np.asarray(y,float);u=np.empty_like(y)
    lo=y<=A;mid=(y>A)&(y<B);hi=y>=B
    z=material.height(y[lo])
    u[lo]=(material.r1-WAIST)*step1((z-Z0)/material.dz)*material.height(y[lo],1)/material.dz
    u[mid]=-material.turn((B-y[mid])/(B-A),1)[:,0]/(B-A)
    u[hi]=material.flat(y[hi])[1]
    return u


def body(six,grid,F):
    t=six[:,1];p=six[:,2];tp=six[:,4];pp=six[:,5]
    length=np.linalg.norm(p,axis=1)
    if min(length)<=0:raise ArithmeticError('zero latitude speed')
    T=p/length[:,None]
    at=dot(T,pp);normal_acc=pp-at[:,None]*T
    curvature=normal_acc/(length[:,None]**2);k=np.linalg.norm(curvature,axis=1)
    m=grid.L[:,0,0];D=grid.L[:,1,1];u=material_rate(F,grid.y)/m
    projection=dot(t,T);trans=t-projection[:,None]*T
    gap=u+D/m*dot(t,curvature)
    shear_derivative=dot(T,tp)+length*dot(t,curvature)
    uy=dot(T,tp)/D-length*m*u/(D*D)
    # Identity of the actual finite coordinate derivatives, including a nonzero shear.
    identity=uy-(shear_derivative/D-(length/D)*(m/D)*gap)
    valid=(k>1.e-10)&(abs(u)<=D*k)
    def val(i):return [float(grid.y[i]),float(grid.p[i])]
    worst=int(np.argmax(abs(gap)))
    stats=dict(peak=float(max(abs(gap))),location=val(worst),true_speed_ratio=float(length[worst]/D[worst]),
        rate=float(u[worst]),raw_curve_curvature=float(k[worst]),arclength_at_peak=float(length[worst]),
        true_transverse_speed=float(np.linalg.norm(trans[worst])/m[worst]),
        identity_roundoff=float(np.max(abs(identity))),minimum_curve_curvature=float(k.min()),
        unresolved_zero_curvature=int(np.sum(k<=1e-10)),over_slope=int(np.sum(abs(u)>D*k)),
        max_over_slope=float(np.maximum(abs(u)-D*k,0.).max()),valid=int(valid.sum()),
        size=len(k),maximum_angle_derivative_of_tangential_speed_over_D=float(np.max(abs(shear_derivative/D))))
    return dict(T=T,t=t,pp=pp,length=length,at=at,trans=trans,projection=projection,curvature=curvature,
                k=k,D=D,m=m,u=u,r=gap,valid=valid,stats=stats)


def curvature_scalar(t,T,pp,l):
    # Derivatives with respect to x_phi and x_phiphi of t dot curvature;
    # t may be x_y or a direction frozen at the linearization point.
    at=dot(T,pp);vt=dot(t,T)
    a=pp-at[:,None]*T;tperp=t-vt[:,None]*T
    k=a/l[:,None]**2
    grad_p=-(at[:,None]*tperp+vt[:,None]*a)/l[:,None]**3-2*(dot(t,k)/l)[:,None]*T
    return grad_p,tperp/l[:,None]**2


def rows(d,F):
    x=body(d.six,d.grid,F)
    t,T,pp,l=x['t'],x['T'],x['pp'],x['length']
    k,m,D,u=x['k'],x['m'],x['D'],x['u']
    p1,p2=curvature_scalar(t,T,pp,l)
    hy,hp,hpp=d.h[1],d.h[2],d.h[5]
    C=component_columns((hy,hp,hpp),(x['curvature'],p1,p2)).multiply((D/m)[:,None]).tocsr()
    n=np.divide(x['curvature'],k[:,None],where=k[:,None]>1e-10,out=np.zeros_like(t))
    g1,g2=curvature_scalar(n,T,pp,l)
    H=component_columns((hp,hpp),(g1,g2)).multiply(-D[:,None]).tocsr()
    bad=(abs(u)>D*k)&(k>1e-10)
    weights=np.sqrt((d.grid.radial_weights[:,None]*d.grid.angular_weights[None,:]).ravel())
    cw=C.multiply(weights[:,None]).tocsr();cr=x['r']*weights
    hw=H[bad].multiply(weights[bad,None]).tocsr();hr=(abs(u[bad])-D[bad]*k[bad])*weights[bad]
    valid=x['valid'];ix=np.flatnonzero(valid)
    binormal=np.cross(T,n)
    coefficient=-u[ix]/(D[ix]*k[ix])
    transverse=np.sqrt(np.maximum(0.,(1-coefficient)*(1+coefficient)))
    side=dot(t[ix],binormal[ix]);sg=np.where(side>=0.,1.,-1.)
    want=m[ix,None]*(coefficient[:,None]*n[ix]+(transverse*sg)[:,None]*binormal[ix])
    desired=want-t[ix]
    weight=weights[ix]/m[ix]
    W=hy[ix].multiply(weight[:,None]).tocsr()
    return (cw,cr,hw,hr,sp.block_diag([W]*3,format='csr'),(desired*weight[:,None]).T.ravel(),x['stats'])


def check(surface,grids,diffs,basis,seed,eps):
    rng=np.random.default_rng(seed);v=rng.normal(size=(basis.size,3));v/=np.linalg.norm(v)
    stats=[]
    for g,d in zip(grids,diffs,strict=True):
        C,r,H,h,_,_,_meta=rows(d,surface.base)
        w=np.sqrt((g.radial_weights[:,None]*g.angular_weights[None,:]).ravel())
        orig=body(d.six,g,surface.base)
        bad=(abs(orig['u'])>orig['D']*orig['k'])&(orig['k']>1e-10)
        zs=[]
        for sign in (1.,-1.):
            trial=Surface(surface,basis,sign*eps*v)
            x=body(trial.orbit(g.y,g.p,0.)['six'],g,surface.base)
            zs.append(np.r_[x['r']*w,(abs(x['u'][bad])-x['D'][bad]*x['k'][bad])*w[bad]])
        observed=(zs[0]-zs[1])/(2*eps)
        predicted=sp.vstack((C,H),format='csr')@v.T.ravel()
        stats.append(float(np.linalg.norm(observed-predicted)/max(1.,np.linalg.norm(observed))))
    return stats


def candidates(surface,grids,diffs,basis,geometry,level):
    ncol=3*basis.size;J0=[];j0=[];C0=[];c0=[];E0=[];e0=[];W0=[];w0=[];K0=[];k0=[];stats=[]
    def add(dst,res,mat,r):
        dst.append(mat);res.append(r)
    for g,d in zip(grids,diffs,strict=True):
        J,j=log_model(d);add(J0,j0,J,j)
        C,c,E,e,W,w,info=rows(d,surface.base);stats.append(info)
        add(C0,c0,C,c);add(E0,e0,E,e);add(W0,w0,W,w)
        zero=Phase(surface,g,0.);di,idx=diameter_pair(zero.base[:,0]);tau=.03*di
        axis=(zero.base[idx[0],0]-zero.base[idx[1],0])/di
        dD=sample_row(zero,basis,[idx[0]],0,axis[None])-sample_row(zero,basis,[idx[1]],0,axis[None])
        for i in range(2):
            kval=d.curv[:,i];m=abs(tau*kval)>.84
            if not m.any():continue
            add(K0,k0,tau*d.curv_row(i)[m]+sp.csr_matrix((.03*kval[m])[:,None])@dD,
                np.sign(kval[m])*np.maximum(abs(tau*kval[m])-.94,0.))
    block=lambda ls:sp.vstack(ls,format='csr') if ls else sp.csr_matrix((0,ncol))
    vec=lambda ls:np.concatenate(ls) if ls else np.empty(0)
    J=block(J0);j=vec(j0);C=block(C0);c=vec(c0);E=block(E0);e=vec(e0)
    W=block(W0);w=vec(w0);K=block(K0);k=vec(k0)
    H,h,_=hold_model(surface,grids,basis,geometry)
    P,p,_=contact_model(surface,grids,basis,level['pairs_per_sign'],level['contact_band'])
    B=sp.vstack([d.physical_bending() for d in diffs],format='csr');B=sp.block_diag([B]*3,format='csr')
    blocks=[J,C,E,W,K,H,P,B]
    # C,E,W already carry their physical angular and radial quadrature. Other real physical cut rows
    # and the old nodal log rows receive their original per-block cardinality normalization.
    norms=[np.sqrt(max(1,m.shape[0])) if i in (0,4,5,6,7) else np.sqrt(len(grids)) for i,m in enumerate(blocks)]
    rhs=[-j,-c,-e,w,-k,-h,-p,np.zeros(B.shape[0])];out=[]
    for weights in level['circle_weights']:
        scales=np.asarray(weights)/norms
        A=sp.vstack([s*m for s,m in zip(scales,blocks,strict=True)],format='csr')
        b=np.concatenate([s*v for s,v in zip(scales,rhs,strict=True)])
        inv=1/np.maximum(np.sqrt(np.asarray(A.multiply(A).sum(axis=0)).ravel()),level['column_floor'])
        z=lsmr(A.multiply(inv).tocsr(),b,atol=level['linear_tol'],btol=level['linear_tol'],
               damp=level['ridge'],maxiter=level['lsmr_steps'])
        q=(inv*z[0]).reshape(3,basis.size).T
        if not np.isfinite(q).all():raise ArithmeticError('nonfinite periodic Frenet correction')
        q*=min(1.,level['displacement']/max(1e-14,np.max(np.linalg.norm(q,axis=1))))
        out.append((q,dict(weights=weights,size=list(A.shape),fixed_velocity_sites=W.shape[0]//3,
                           closure_rows=C.shape[0],adjustable_slope_rows=E.shape[0],
                           iterations=z[2],residual=float(z[3]),grids=stats)))
    return out

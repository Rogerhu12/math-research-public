"""One physical-metric elliptic factor for radial, angular and relative winding potentials."""
import numpy as np
from scipy.linalg import cholesky,cho_solve
from r851_native_paid_book import aid
from r859_true_material_flow_measurement import raw_circle
from r864_clamped_physical_harmonic_pair import quadrature


def actual_metric(book,world,q,r,s,cols):
    parts=[]
    for v in r:
        tag=[aid(q),float(v),aid(s)]
        if cols:
            val=book.unit('R864_cartesian_metric_source_and_true_spatial_directions',tag+[list(cols)],
                          lambda v=v:raw_circle(world,q,v,s,cols)[1][1:3])
            parts.append(np.transpose(val,(1,0,2,3)))
        else:
            val=book.unit('R859_raw_closed_world_at_one_complete_ring',tag,
                          lambda v=v:raw_circle(world,q,v,s,())[0])
            parts.append(np.transpose(val[1:3],(1,0,2)))
    return np.concatenate(parts)


def conductivity(Y):
    h=Y@np.swapaxes(Y,1,2)
    area=np.linalg.norm(np.cross(Y[:,0],Y[:,1]),axis=1)
    if np.min(area)<=0 or not np.isfinite(area).all():raise ValueError('actual physical immersion fails')
    inv=np.linalg.inv(h)
    return area[:,None,None]*inv,inv,area


def variation(Y,dY,A,inv,area):
    k=np.einsum('naip,nbi->nabp',dY,Y,optimize=True)
    dh=k+np.swapaxes(k,1,2)
    trace=np.einsum('nab,nbap->np',inv,dh,optimize=True)
    mid=np.einsum('nai,nijp,njb->nabp',inv,dh,inv,optimize=True)
    return .5*A[...,None]*trace[:,None,None,:]-area[:,None,None,None]*mid


def factor(book,world,space,q,breaks,level):
    nodes=book.unit('R864_common_positive_quadrature_and_basis',
                    [aid(space.knots),space.band,aid(breaks),int(level['radial_quadrature']),int(level['angular_quadrature']),space.B],
                    lambda:grid_rows(space,breaks,level))
    r,s,w,P,L=nodes
    key=[aid(q),aid(r),aid(s),aid(w),aid(space.knots),space.band,space.B]
    def assemble():
        Y=actual_metric(book,world,q,r,s,[])
        A,inv,area=conductivity(Y)
        K=np.einsum('nai,nab,nbj,n->ij',P,A,P,w,optimize=True)
        rhs=-np.einsum('nai,nab,nbf,n->if',P,A,L,w,optimize=True)
        # Solve the symmetric form using the same triangle retained in the factor.
        skew=float(np.max(abs(K-K.T)));K=(K+K.T)/2
        chol=cholesky(K,lower=True,check_finite=True)
        c=cho_solve((chol,True),rhs);G=L+np.einsum('nai,if->naf',P,c)
        eigen=np.linalg.eigvalsh(K)
        star=np.stack([-np.einsum('nb,nb->n',A[:,1],G[:,:,0]),np.einsum('nb,nb->n',A[:,0],G[:,:,0])],axis=1)
        difference=G[:,:,1]-star;twist=G[:,:,2]
        aa=np.einsum('na,nab,nb,n->',twist,A,twist,w)
        bb=np.einsum('na,nab,nb,n->',twist,A,difference,w)
        if aa<=0:raise ValueError('relative integer lift is unresolved')
        best=-bb/(2*np.pi*aa);candidates=sorted(set([int(np.floor(best)),int(np.ceil(best))]))
        energies=[]
        for j in candidates:
            deficit=difference+2*np.pi*j*twist
            val=.5*np.einsum('na,nab,nb,n->',deficit,A,deficit,w)
            energies.append([j,float(val)])
        eig0=float(eigen[0])
        if eig0<=0:raise ValueError('positive stiffness lost on actual measured gradients')
        return dict(Y=Y,A=A,inverse=inv,area=area,K=K,rhs=rhs,c=c,chol=chol,G=G,weights=w,
                    eigen=eigen,condition=float(eigen[-1]/eigen[0]),skew=skew,
                    radial_energy_over_2piB=float(np.einsum('na,nab,nb,n->',G[:,:,0],A,G[:,:,0],w)/(2*np.pi*space.B)),
                    original_equation_residual=float(np.max(abs(K@c-rhs))),unrestricted_real_winding=float(best),
                    nearest_integer_energies=energies,phi_count=len(s),radial_count=len(r),
                    degree_one_cut_energy=.5*np.einsum('na,nab,nb,n->',difference,A,difference,w))
    return key,nodes,book.unit('R864_one_complete_physical_stiffness_and_three_actual_solutions',key,assemble)


def grid_rows(space,breaks,level):
    r,s,w=quadrature(breaks,level['radial_quadrature'],level['angular_quadrature'])
    v=np.repeat(r,len(s));phi=np.tile(s,len(r))
    P,L=space.gradients(v,phi)
    return r,s,w,P,L


def column_block(book,world,q,cols,token,nodes,solution):
    if not cols:return np.empty((len(solution['c']),3,0))
    r,s,w,P,_=nodes
    def measure():
        dY=actual_metric(book,world,q,r,s,cols)
        dA=variation(solution['Y'],dY,solution['A'],solution['inverse'],solution['area'])
        dAG=np.einsum('nabp,nbf->nafp',dA,solution['G'],optimize=True)
        rhs=-np.einsum('nai,nafp,n->ifp',P,dAG,w,optimize=True)
        n,f,p=rhs.shape
        dc=cho_solve((solution['chol'],True),rhs.reshape(n,f*p)).reshape(n,f,p)
        err=np.einsum('ij,jfp->ifp',solution['K'],dc)-rhs
        return dict(dc=dc,linear_rhs=rhs,linear_residual_max=np.max(abs(err),axis=(0,1)))
    return book.unit('R864_all_actual_elliptic_shape_direction_solutions',token+[list(cols)],measure)['dc']

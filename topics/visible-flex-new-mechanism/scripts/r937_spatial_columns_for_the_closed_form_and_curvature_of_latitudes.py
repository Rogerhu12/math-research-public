"""Full true spatial columns for the radial Schur complement, meridional curvature and angular one-form."""
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import lsmr
from r937_global_compatible_projection_of_material_tangent_frames import component_row,row
from r937_positive_angular_registration_on_the_actual_annulus import dot


def full_rows(y,s,S,U,geometry,w,radius,include_shape):
    X,V,W=y[:,1],y[:,2],y[:,5];G,v,q=s['G'],s['v'],s['q']
    mu,m,D,e,u,mk=s['mu'],s['m'],s['D'],s['e'],s['u'],s['mk']
    dt,dp=U
    nz=3*S[0].shape[1] if include_shape else 0
    def zero():return sparse.csr_matrix((len(w),nz))
    def spatial(index,vec):
        if not include_shape:return zero()
        return component_row(S[index],vec)
    def cat(z,p):return sparse.hstack((z,p),format='csr') if include_shape else p
    dmu=spatial(1,e)-spatial(2,q[:,None]*e)
    dG=spatial(2,2*V);dF=spatial(1,V)+spatial(2,X)
    domegat=row(1/(D*v),dF)-row(s['F']/(2*D*v**3),dG)
    domegap=row(1/(2*D*v),dG)
    src=[];res=[]
    def add(mat,b,weight):
        src.append(row(w*weight,mat));res.append(w*weight*b)
    add(cat(-domegat,dt),s['At'],.55*D/m)
    add(cat(-domegap,dp),s['Ap']-1.,.85*D/v)
    # Exact differential of the three independent relative Gram entries at identity registration.
    Z=(X-s['c'][:,None]*V)/m[:,None];B=V/D[:,None]
    h=s['c']
    def dfirst(a):
        return cat(row(1/m,spatial(1,a)-spatial(2,h[:,None]*a)),
                   row(-dot(a,V)/m,dt-row(h,dp)))
    def dsecond(a):
        return cat(row(1/D,spatial(2,a)),row(-dot(a,V)/D,dp))
    lambda0=np.linalg.eigvalsh(np.stack((Z,B),axis=1)@np.stack((Z,B),axis=1).swapaxes(1,2))-1
    peak=np.max(abs(lambda0),axis=1);pmax=peak.max()
    scale=1+3*(peak/max(pmax,1.e-9))**4
    add(2*dfirst(Z),1-dot(Z,Z),scale)
    add(np.sqrt(2)*(dfirst(B)+dsecond(Z)),-np.sqrt(2)*dot(Z,B),scale)
    add(2*dsecond(B),1-dot(B,B),scale)
    if include_shape:
        blank=sparse.csr_matrix(dt.shape)
        add(cat(dmu,blank),m-mu,.85/m)
        wtheta=dot(V,W)/G
        dmk=spatial(1,(W-wtheta[:,None]*V)/G[:,None])
        dmk+=spatial(2,(-q[:,None]*W-wtheta[:,None]*(X-2*q[:,None]*V)-2*mk[:,None]*V)/G[:,None])
        dmk+=spatial(5,u/G[:,None])
        add(cat(dmk,blank),-(mk+s['Dt']/D),.085*D/m)
        ix=s['ix'];ct=np.bincount(ix);sel=sparse.csr_matrix((1./ct[ix],(ix,np.arange(len(ix)))),
                                                            shape=(len(ct),len(ix)))
        wr=np.sqrt(np.bincount(ix,weights=w*w))
        src.append(row(.75*wr,sel@cat(domegap,blank)));res.append(.75*wr*(1.-s['periods']))
        # Soft signed curvature correction and covariant bending control for actual spatial displacements.
        from r937_whole_cartesian_minimax_steps_from_five_global_updates import curvature_rows
        for k,J in curvature_rows(geometry,S,radius):
            a=.08+.6*np.maximum(0.,k-.72)
            add(cat(J,blank),-np.maximum(0.,k-.78),a)
    return sparse.vstack(src,format='csr'),np.concatenate(res)


def fit(models,ngeom,nangle):
    A=sparse.vstack([x for x,_ in models],format='csr');b=np.concatenate([v for _,v in models])
    # Scale physical and angular columns according to their actual complete sampled norms.
    n=np.sqrt(np.asarray(A.multiply(A).sum(axis=0)).ravel())
    scale=1/np.maximum(n,.012);scaled=A@sparse.diags(scale)
    solution=lsmr(scaled,b,damp=.012,atol=2.e-7,btol=2.e-7,maxiter=300)
    u=scale*solution[0];ds=u[:ngeom].reshape(-1,3);ang=u[ngeom:].reshape(nangle[0],nangle[1])
    # The angular bound acts on the actual positive density, not on a guess at Jacobian positivity.
    min_delta=min(0.,float((ang[:,1:]-ang[:,1:].mean(axis=1,keepdims=True)).min()))
    a=min(1.,.90/max(1.e-12,-min_delta),.8/max(1.e-12,np.max(abs(ang[:,0]))))
    if ds.size:a=min(a,.035/max(1.e-12,np.linalg.norm(ds,axis=1).max()))
    return a*ds,a*ang,dict(iterations=int(solution[2]),norm_residual=float(solution[3]),
        norm_normal_residual=float(solution[4]),scale=float(a),rows=A.shape[0],columns=A.shape[1])

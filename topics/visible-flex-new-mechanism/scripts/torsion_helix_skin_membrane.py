"""Coupled linear membrane equation on a projected CGAL skin with marked collar."""
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import lsmr
from scipy.spatial import ConvexHull,cKDTree
from scipy.spatial.distance import pdist
from torsion_helix_skin_mesh_hodge import dot


def normalize(x):
    return x/np.maximum(np.linalg.norm(x,axis=-1,keepdims=True),1.e-30)


def closest_anchors(mesh,p,k=18):
    tri=mesh.p[mesh.f]
    possible=cKDTree(tri.mean(axis=1)).query(p,k=min(k,len(tri)))[1]
    possible=np.atleast_2d(possible)
    g=tri[possible]
    v=g[:,:,1]-g[:,:,0];w=g[:,:,2]-g[:,:,0];q=p[:,None]-g[:,:,0]
    vv,ww,vw=dot(v,v),dot(w,w),dot(v,w)
    den=np.maximum(vv*ww-vw*vw,1.e-30)
    x=(ww*dot(v,q)-vw*dot(w,q))/den
    y=(vv*dot(w,q)-vw*dot(v,q))/den
    bf=np.stack((1.-x-y,x,y),axis=-1)
    valid=bf.min(axis=-1)>=0
    opts=[bf]
    for a,b in ((0,1),(1,2),(2,0)):
        d=g[:,:,b]-g[:,:,a]
        z=np.clip(dot(p[:,None]-g[:,:,a],d)/np.maximum(dot(d,d),1.e-30),0.,1.)
        ws=np.zeros_like(bf);ws[:,:,a]=1.-z;ws[:,:,b]=z
        opts.append(ws)
    B=np.stack(opts,axis=2)
    pts=np.einsum('nkvi,nkjv->nkji',g,B)
    dist=np.linalg.norm(pts-p[:,None,None],axis=-1)
    dist[:,:,0]=np.where(valid,dist[:,:,0],np.inf)
    ii=np.arange(len(p));j,k=np.unravel_index(np.argmin(dist.reshape(len(p),-1),axis=1),dist.shape[1:])
    return mesh.f[possible[ii,j]],B[ii,j,k],dist[ii,j,k]


def motion_matrix(mesh,support,c,q2,t,base_count):
    p,n=mesh.p,mesh.n;nv=len(p);extra=len(c)-base_count
    axis=np.eye(3)[np.argmin(abs(n),axis=1)]
    a=normalize(np.cross(n,axis));b=np.cross(n,a)
    vs=np.arange(nv)
    cols=[];rows=[];vals=[]
    for j in range(3):
        for k,v in enumerate((a,b)):
            rows.append(3*vs+j);cols.append(2*vs+k);vals.append(v[:,j])
    weighted=q2/t
    minlambda=1.;deviation=0.;agreement=1.;participation=0
    for size in (1,2,3,4):
        use=np.flatnonzero(np.sum(support>=0,axis=1)==size)
        if len(use)==0:
            continue
        ids=support[use,:size];z=c[ids]
        if size==1:
            lam=np.ones((len(use),1))
        else:
            v=z[:,1:]-z[:,:1];G=v@v.transpose(0,2,1)
            diag=np.diagonal(G,axis1=1,axis2=2)
            oo=(diag+weighted[ids[:,:1]]-weighted[ids[:,1:]])/2
            rhs=(np.einsum('nki,ni->nk',v,p[use]-z[:,0])-t*oo)/(1.-t)
            try:
                aa=np.linalg.solve(G,rhs[:,:,None])[:,:,0]
            except np.linalg.LinAlgError:
                aa=np.einsum('nij,nj->ni',np.linalg.pinv(G,rcond=2.e-14),rhs)
            lam=np.column_stack((1.-np.sum(aa,axis=1),aa))
        y=np.einsum('nk,nki->ni',lam,z)
        dual=(p[use]-(1.-t)*y)/t
        gap=np.linalg.norm(p[use]-y,axis=1)
        pred=normalize(p[use]-y)
        agreement=min(agreement,float(min(dot(pred,n[use]))))
        minlambda=min(minlambda,float(np.min(lam)))
        value=gap**2+t*np.sum(lam*np.sum((z-y[:,None])**2,axis=-1),axis=1)-np.sum(lam*q2[ids],axis=1)
        deviation=max(deviation,float(np.max(abs(value))))
        for j in range(size):
            ix=ids[:,j]-base_count
            taking=ix>=0
            if not np.any(taking):
                continue
            jj=use[taking]
            participation+=int(np.sum(taking&(np.abs(lam[:,j])>1.e-7)))
            f=-t*(lam[taking,j]/np.maximum(gap[taking],1.e-25))[:,None]*(z[taking,j]-dual[taking])
            for k in range(3):
                for h in range(3):
                    rows.append(3*jj+k);cols.append(2*nv+3*ix[taking]+h);vals.append(n[jj,k]*f[:,h])
    K=sparse.coo_matrix((np.concatenate(vals),(np.concatenate(rows),np.concatenate(cols))),
                 shape=(3*nv,2*nv+3*extra)).tocsr()
    return K,dict(min_barycentric=minlambda,max_active_quadratic_residual=deviation,
                  minimum_native_analytic_normal_dot=agreement,nontrivial_aux_vertex_terms=participation)


def strain_matrix(mesh):
    p=mesh.p[mesh.f]
    u=normalize(p[:,1]-p[:,0]);v=np.cross(mesh.normal,u)
    gu=dot(mesh.grad,u[:,None,:]);gv=dot(mesh.grad,v[:,None,:])
    kernels=np.stack((gu[:,:,None]*u[:,None,:],gv[:,:,None]*v[:,None,:],
              (gu[:,:,None]*v[:,None,:]+gv[:,:,None]*u[:,None,:])/np.sqrt(2)),axis=1)
    nf=len(p)
    rr=np.broadcast_to((3*np.arange(nf)[:,None]+np.arange(3))[...,None,None],kernels.shape)
    cc=np.broadcast_to((3*mesh.f[:,:,None]+np.arange(3))[:,None,:,:],kernels.shape)
    A=sparse.coo_matrix((kernels.ravel(),(rr.ravel(),cc.ravel())),shape=(3*nf,3*len(mesh.p))).tocsr()
    return A,gu,gv


def membrane(mesh,support,core,c,q2,t,base_count,anchor,labels,diam,anchor_weight,maxiter):
    K,diag=motion_matrix(mesh,support,c,q2,t,base_count)
    nv=len(mesh.p);extra=len(c)-base_count
    strain,gu,gv=strain_matrix(mesh)
    ai,ww,dist=closest_anchors(mesh,anchor)
    angles,h=labels.T
    _,tan,nn,_,_=core.frame(angles)
    desired=tan-h[:,None]*nn
    rr=[];cc=[];vv=[]
    for j in range(3):
        rr.append(np.broadcast_to((3*np.arange(len(anchor))+j)[:,None],ww.shape).ravel())
        cc.append((3*ai+j).ravel());vv.append(ww.ravel())
    anch=sparse.coo_matrix((np.concatenate(vv),(np.concatenate(rr),np.concatenate(cc))),
                            shape=(3*len(anchor),3*nv)).tocsr()
    physical_area=mesh.area.sum()
    sw=np.repeat(np.sqrt(mesh.area/physical_area),3)
    cw=anchor_weight/(diam*np.sqrt(len(anchor)))
    M=sparse.vstack((strain.multiply(sw[:,None]),anch*cw),format='csr')@K
    target=np.r_[np.zeros(strain.shape[0]),cw*desired.ravel()]
    summary={}
    states={}
    for mode,count in [('tangent_only',2*nv),('coupled',2*nv+3*extra)]:
        U=M[:,:count]
        rhs=target
        if count>2*nv:
            zero=sparse.csr_matrix((3*extra,2*nv))
            ridge=sparse.hstack((zero,sparse.eye(3*extra)*.002/diam),format='csr')
            U=sparse.vstack((U,ridge),format='csr');rhs=np.r_[rhs,np.zeros(3*extra)]
        scale=1./np.maximum(np.sqrt(np.asarray(U.power(2).sum(axis=0)).ravel()),1.e-9)
        mat=U@sparse.diags(scale)
        ans=lsmr(mat,rhs,atol=2.e-8,btol=2.e-8,maxiter=maxiter,damp=1.e-8)
        coeff=scale*ans[0]
        vel=(K[:,:count]@coeff).reshape(-1,3)
        terms=(strain@vel.ravel()).reshape(-1,3)
        e,f=terms[:,0],terms[:,1];g=terms[:,2]/np.sqrt(2)
        op=.5*(abs(e+f)+np.hypot(e-f,2*g))
        av=(anch@vel.ravel()).reshape(-1,3)
        error=np.linalg.norm(av-desired,axis=1)
        aux=coeff[2*nv:].reshape(-1,3) if count>2*nv else np.zeros((extra,3))
        summary[mode]=dict(iterations=ans[2],stop_code=ans[1],objective_norm=ans[3],
              scaled_stationarity=ans[4],condition_estimate=ans[6],full_metric_rate_Linf=2*op.max(),
              full_metric_rate_area_RMS=2*np.sqrt(mesh.area@(op**2)/physical_area),
              full_metric_rate_quantiles=2*np.quantile(op,[.5,.9,.99,.999,1.]),
              anchor_velocity_error_quantiles=np.quantile(error,[0,.5,.95,1.]),
              anchor_geometry_offset_quantiles=np.quantile(dist,[0,.5,.95,1.]),
              auxiliary_center_velocities=aux,max_material_speed=np.max(np.linalg.norm(vel,axis=1)))
        states[mode]=(vel,aux)
    return summary,states,(gu,gv),diag


def finite_metric(mesh,p1,gradtuple):
    gu,gv=gradtuple
    tri=p1[mesh.f]-p1[mesh.f[:,0],None]
    a=np.einsum('nk,nki->ni',gu,tri);b=np.einsum('nk,nki->ni',gv,tri)
    e=dot(a,a)-1;f=dot(a,b);g=dot(b,b)-1
    op=.5*(abs(e+g)+np.hypot(e-g,2*f))
    physical=np.cross(a,b)
    orientation=dot(physical,mesh.normal)
    subset=np.linspace(0,len(p1)-1,min(384,len(p1)),dtype=int)
    x=mesh.p[subset];y=p1[subset]
    chord=.5*np.max(abs(pdist(x)-pdist(y)))
    xc=x-x.mean(axis=0);yc=y-y.mean(axis=0)
    u,_,vt=np.linalg.svd(xc.T@yc)
    err=np.linalg.norm(xc@(u@vt)-yc,axis=1)
    return dict(complete_material_Gram_Linf=op.max(),
           material_Gram_area_RMS=np.sqrt(mesh.area@(op**2)/sum(mesh.area)),
           material_Gram_quantiles=np.quantile(op,[0,.5,.9,.99,.999,1.]),
           minimum_oriented_jacobian=orientation.min(),orientation_reversals=int(np.sum(orientation<=0.)),
           true_sample_material_chord_lower=chord,true_sample_material_Procrustes_RMS_lower=np.sqrt(np.mean(err**2)),
           sampled_alignment_sup=err.max(),material_subset=len(subset))


def feasibility(base,n,c,q2,t,r,velocity,h):
    if not len(c):
        return dict(legal=True,hull_max=-1.,jet_min=1.)
    hull=ConvexHull(base)
    pos=c+h*velocity
    hull_error=np.max(pos@hull.equations[:,:3].T+hull.equations[:,3])
    d=c[:,None]-base[None,:]
    constant=t*np.sum(d*d,axis=-1)-2*r*np.einsum('mni,ni->mn',d,n)+r*r-q2[:,None]
    lin=2*t*np.einsum('mni,mi->mn',d,velocity)-2*r*velocity@n.T
    quad=t*dot(velocity,velocity)
    arg=np.clip(-lin/(2*np.maximum(quad[:,None],1.e-30)),0,h)
    val=constant+lin*arg+quad[:,None]*arg**2
    return dict(legal=bool(hull_error<8.e-9 and val.min()>-8.e-10),hull_max=hull_error,jet_min=val.min())

"""Rigid-quotient velocity spectra, whole-sphere force rows, and finite metric corrections."""
import numpy as np
from scipy.linalg import cholesky,null_space,solve_triangular
from r935_load_the_initial_stadium_by_unprescribed_spatial_velocities import round_force


def gram_block(W,grid,ids,q,der):
    u,p=grid.u[ids],grid.p[ids];Z=grid.X[ids]
    if der:Y,J=W.spatial(u,p,q,True)
    else:Y=W.spatial(u,p,q);J=None
    L=grid.inv[ids];T=L@Y[:,1:3];R=T@T.swapaxes(1,2)-np.eye(2)
    r=R[:,[0,0,1],[0,1,1]];r[:,1]*=np.sqrt(2.)
    ans={'gram':r,'relative_eta':np.max(abs(np.linalg.eigvalsh(R)),axis=1)}
    if der:
        D=np.einsum('nij,njdk->nidk',L,J[:,1:3])
        A=np.einsum('nid,njdk->nijk',T,D);A=A+A.swapaxes(1,2)
        M=A[:,[0,0,1],[0,1,1]];M[:,1]*=np.sqrt(2.);ans['Jgram']=M
    good=np.sin(np.pi*u/5)>.04
    if np.any(good):
        b=round_force(u[good],Z[good])
        if der:v,A=round_force(u[good],Y[good],J[good])
        else:v=round_force(u[good],Y[good])
        # These conditioning factors stay fixed with the actual initial embedding.
        metric=np.maximum(1.,1+b[:,0])
        norm=np.stack((metric,metric+abs(b[:,1]),metric+abs(b[:,2])),axis=1)
        ans['force']=(v-b)/norm
        if der:ans['Jforce']=A/norm[:,:,None]
    else:
        ans['force']=np.zeros((0,3))
        if der:ans['Jforce']=np.zeros((0,3,W.dim))
    return ans


def systems(W,grid,q,indices,der,cfg):
    n=W.dim;H=np.zeros((n,n));rhs=np.zeros(n);gr=fr=0.;pmax=fmax=0.
    for ids in np.array_split(indices,max(1,(len(indices)+63)//64)):
        d=gram_block(W,grid,ids,q,der)
        gr+=np.sum(d['gram']**2);fr+=np.sum(d['force']**2)
        pmax=max(pmax,np.max(d['relative_eta'],initial=0.));fmax=max(fmax,np.max(abs(d['force']),initial=0.))
        if der:
            for a,b,f in (('Jgram','gram',1.),('Jforce','force',cfg['force_weight'])):
                z=d[a].reshape(-1,n)*W.scales;rr=d[b].reshape(-1);H+=f*f*(z.T@z);rhs-=f*f*(z.T@rr)
    L=max(1,len(indices));H/=L;rhs/=L
    return H,rhs,dict(rows=L,gram_rms=float(np.sqrt(gr/(3*L))),true_gram_peak=float(pmax),
                      weighted_force_rms=float(np.sqrt(fr/(3*L))),conditioned_force_peak=float(fmax))


def pick(grid,number,offset):
    m=len(grid.interior);ix=np.linspace(0,m-1,min(number,m),dtype=int)
    return grid.interior[np.unique((ix+offset)%m)]


def frame(W,q):
    u,p=W.Wlabels;X,J=W.spatial(u,p,q,True);x=X[:,0];j=J[:,0]
    axes=np.eye(3);rot=np.stack([np.cross(a,x) for a in axes],axis=2)
    D=np.concatenate((np.broadcast_to(axes,(len(x),3,3)),rot),axis=2).reshape(-1,6)
    A=j.reshape(-1,W.dim)*W.scales
    R=np.linalg.qr(D,mode='reduced')[0]
    quotient=(A-R@(R.T@A))/np.sqrt(len(x))
    N=np.array([[1,-1,1,-1,0,0,0,0],[0,0,0,0,1,-1,1,-1],
                [1,0,-1,0,-1,0,1,0],[0,1,0,-1,0,-1,0,1.]])
    aff=np.einsum('in,ndk->idk',N,j).reshape(-1,W.dim)*W.scales/np.sqrt(32.)
    return quotient,aff,R.T@A


def mode_table(W,grid,hold,q,cfg):
    H,_,obs=systems(W,grid,q,pick(grid,cfg['spectrum_train'],0),True,cfg)
    Hv,_,vobs=systems(W,hold,q,pick(hold,cfg['spectrum_hold'],19),True,cfg)
    B,Ba,G=frame(W,q);modes=[];reports=[]
    coarse=np.r_[np.arange(3*W.src.rank),np.arange(W.s0,W.s1+W.nv),np.arange(W.s1+W.np,W.s1+W.np+W.nv)]
    fine=np.arange(W.dim)
    for level,idx in [('old Cartesian and both first saddle functions',coarse),('refined coupled spatial and quadratic saddle fields',fine)]:
        C=null_space(G[:,idx],rcond=2.e-12)
        hr=C.T@H[np.ix_(idx,idx)]@C;hr=(hr+hr.T)/2
        hvr=C.T@Hv[np.ix_(idx,idx)]@C;hvr=(hvr+hvr.T)/2
        eig=np.linalg.eigvalsh(hr);eig2=np.linalg.eigvalsh(hvr)
        rigid=np.sqrt(np.maximum(np.diag(H)[W.s0:W.s1],0))
        # H is a measured positive semidefinite Gram matrix. Preserve the regularizer explicitly.
        for reg in cfg['spectrum_ridges']:
            l=cholesky(hr+reg**2*np.eye(len(hr)),lower=True)
            lv=cholesky(hvr+reg**2*np.eye(len(hvr)),lower=True)
            for title,feat in [('proper local rigid quotient',B),('exact finite affine-annihilator quotient',Ba)]:
                bc=feat[:,idx]@C
                mult=solve_triangular(l,bc.T,lower=True).T
                U,s,V=np.linalg.svd(mult,full_matrices=False)
                u2,s2,_=np.linalg.svd(solve_triangular(lv,bc.T,lower=True).T,full_matrices=False)
                cnt=min(cfg['mode_count'],len(s));alignment=np.linalg.svd(U[:,:cnt].T@u2[:,:cnt],compute_uv=False)
                rr=[]
                for k in range(min(cfg['mode_count'],len(s))):
                    reduced=solve_triangular(l.T,V[k],lower=False)
                    d=np.zeros(W.dim);d[idx]=C@reduced
                    norm=np.linalg.norm(B@d)
                    if norm<1e-8:continue
                    d/=norm
                    r=dict(mode=k,ratio=float(s[k]),train_strain_and_force=float(np.sqrt(max(0.,d@H@d))),
                           hold_strain_and_force=float(np.sqrt(max(0.,d@Hv@d))),affine=float(np.linalg.norm(Ba@d)),
                           proper=float(np.linalg.norm(B@d)),coefficient_peak=float(np.max(abs(W.scales*d))))
                    rr.append(r)
                    if level.startswith('refined') and reg==cfg['spectrum_ridges'][-1]:modes.append((title,k,W.scales*d,r))
                reports.append(dict(dictionary=level,parameters=len(idx),gauge_dimension=C.shape[1],
                    numeric_zero_count=int(np.sum(eig<cfg['singular_report_floor'])),smallest_raw_eigenvalues=eig[:20].tolist(),
                    exact_rigid_train_residual=rigid.tolist(),exact_rigid_hold_residual=np.sqrt(np.maximum(np.diag(Hv)[W.s0:W.s1],0)).tolist(),
                    regularizer=reg,amplitude_functional=title,spectrum=s.tolist(),independently_recomputed_spectrum=s2.tolist(),
                    hold_raw_eigenvalues=eig2[:20].tolist(),principal_cosines_of_output_subspaces=alignment.tolist(),cross_mesh_modes=rr))
    return modes,reports,obs,vobs


def correction(W,q,grids,oldrows,goal,cfg):
    n=len(q);H=np.zeros((n,n));rhs=np.zeros(n);out=[]
    for i,g in enumerate(grids):
        h,b,m=systems(W,g,q,pick(g,cfg['fit_labels'],17*i),True,cfg);H+=h;rhs+=b;out.append(m)
    H/=len(grids);rhs/=len(grids)
    for row in oldrows:
        name,deb,grad=row
        if name not in ('curvature','ball','chord') or deb<=0:continue
        scale=cfg['active_weights'][name]/max(1.,abs(deb))
        c=grad*W.scales;H+=scale*np.outer(c,c)/max(1,len(oldrows));rhs-=scale*deb*c/max(1,len(oldrows))
    H+=cfg['fit_ridge']**2*np.eye(n)
    b=W.quotient(q,True);m=(b[1]*W.scales)/max(2*b[0]['exact_equal_weight_O3_rms'],1e-7)
    sol=np.linalg.solve(H,np.stack((rhs,m),axis=1));a,normal=sol.T
    gap=goal-b[0]['exact_equal_weight_O3_rms'];den=m@normal
    if den>1e-14:a+=normal*(gap-m@a)/den
    d=W.scales*a;return d,out

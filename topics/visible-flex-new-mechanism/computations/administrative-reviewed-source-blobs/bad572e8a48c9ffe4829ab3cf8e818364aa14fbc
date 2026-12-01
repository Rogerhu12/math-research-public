"""Fit one collection of global physical weights to pairs of properly placed reference patches of the actual C sphere."""
from itertools import combinations
import numpy as np
from r940c_fit_two_integrable_material_hessians_to_the_gauss_equation_of_moving_spatial_planes import (
    PAIRS,normalized,scalar_basis)


def placement(ref,guide,idx,diameter):
    """Fit one pose to all source and partner sites in a group. Tangents carry the original material metric."""
    x=ref[idx];y=guide[idx]
    reference_center=x[:,0].mean(axis=0);destination_center=y[:,0].mean(axis=0)
    L=np.linalg.inv(np.linalg.cholesky(x[:,1:3]@x[:,1:3].swapaxes(1,2)))
    xx=L@x[:,1:3];yy=L@y[:,1:3]
    scales=np.linalg.norm(yy,axis=2,keepdims=True)
    yy=yy/np.maximum(1.e-9,scales)
    U,_,Vt=np.linalg.svd((x[:,0]-reference_center).T@(y[:,0]-destination_center)
                          +(.18*diameter)**2*xx.reshape(-1,3).T@yy.reshape(-1,3))
    U[:,-1]*=np.sign(np.linalg.det(U@Vt))
    right=U@Vt
    z=x@right;z[:,0]+=destination_center-reference_center@right
    return z


def groups(y,ref,ij,D):
    """Include both true ordered contact points and nearby positions on each side."""
    g=ref[:,1:3]@ref[:,1:3].swapaxes(1,2)
    L=np.linalg.inv(np.linalg.cholesky(g));U=L@y[:,1:3]
    eta=np.max(abs(np.linalg.eigvalsh(U@U.swapaxes(1,2))-1.),axis=1)
    T=y[:,1:3];N=np.cross(T[:,0],T[:,1]);N/=np.maximum(1.e-11,np.linalg.norm(N,axis=1,keepdims=True))
    h=(y[:,3:]@N[:,:,None])[:,:,0]
    h=h[:,[0,1,1,2]].reshape(-1,2,2)
    I=T@T.swapaxes(1,2)
    ev,U=np.linalg.eigh(I)
    regular=ev[:,0]>1.e-13*np.maximum(1.,ev[:,-1])
    curvature=np.full(len(y),np.inf)
    if np.any(regular):
        # A guide can lose immersion between the two measured endpoints. Keep it
        # among the first locations repaired from the reference instead of inverting its singular metric.
        Lg=(U[regular]/np.sqrt(ev[regular])[:,None,:]).swapaxes(1,2)
        shape=Lg@h[regular]@Lg.swapaxes(1,2)
        curvature[regular]=.1*D*np.max(abs(np.linalg.eigvalsh(shape)),axis=1)
    roots=[[int(eta.argmax())],[int(curvature.argmax())]]
    if len(ij):
        a,b=ij.T;delta=y[b,0]-y[a,0]
        normal=np.maximum(abs(np.einsum('ij,ij->i',delta,N[a])),abs(np.einsum('ij,ij->i',delta,N[b])))
        values=.2*D*normal-np.sum(delta**2,axis=1)
        roots.extend(ij[j].tolist() for j in values.argsort()[-3:])
    for root in roots:
        picks=[]
        for j in root:
            dist=np.linalg.norm(ref[:,0]-ref[j,0],axis=1)
            picks.extend(dist.argsort()[:min(4,len(y))].tolist())
        yield np.unique(picks),list(root)


def fit(family,c,data,diameter,first,wide):
    """A triple can change between sites. All local requests are fitted to the same global scalar functions."""
    other=1-first
    basis=[family.inherited(other)-family.inherited(first)]
    fields=[(other,first)]
    for j in range(len(family.variants)):
        col=len(family.sources)+j
        z=np.zeros_like(c);z[:family.cut].reshape(family.count,30)[col,:10]=1.
        basis.append(z);fields.append((col,None))
    if len(basis)<3:return [],dict(formed=0,reason='fewer than three genuine physical differences')
    Vco=np.stack(basis,axis=1);nb=len(basis)
    records=np.unique(np.linspace(0,len(data)-1,min(len(data),21),dtype=int))
    offers=[];reports=[]
    for pull in (.2,.82):
        # Start from a real larger-motion body or an actual ancestor and repair in its vicinity.
        base=pull*(wide-c)
        H=np.eye(30)*.003;rhs=np.zeros((30,nb));stats=[]
        for rec in records:
            y,J,ref,g,ij=data[rec];guide=y+J@base;V=J@Vco
            L=np.linalg.inv(np.linalg.cholesky(g))
            gamma=np.linalg.solve(g,ref[:,1:3]@ref[:,3:].swapaxes(1,2)).swapaxes(1,2)
            for idx,root in groups(guide,ref,ij,diameter):
                local=placement(ref,guide,idx,diameter)
                for k,i in enumerate(idx):
                    best=None
                    for triplet in combinations(range(nb),3):
                        v=V[i][...,list(triplet)]
                        sv=np.linalg.svd(v[0],compute_uv=False)
                        if sv[-1]<max(.0003*diameter,.0015*sv[0]):continue
                        # The minimum singular value in physical units controls inverse displacement error.
                        if best is None or sv[-1]>best[0]:best=sv[-1],sv[0],triplet,v
                    if best is None:continue
                    lo,hi,triplet,v=best
                    # Normalize in material coordinates only after the square physical inverse.
                    dif=local[k]-guide[i]
                    w=np.empty((6,3));w[0]=np.linalg.solve(v[0],dif[0])
                    w[1:3]=np.linalg.solve(v[0],(dif[1:3]-v[1:3]@w[0]).T).T
                    for l,(a,b) in enumerate(PAIRS,3):
                        w[l]=np.linalg.solve(v[0],dif[l]-v[l]@w[0]-v[1+a]@w[1+b]-v[1+b]@w[1+a])
                    # Permuted triples address the corresponding columns of the same global weights.
                    j=triplet[0];col,sub=fields[j]
                    six=J[i,:,:,30*col:30*(col+1)]
                    if sub is not None:six=six-J[i,:,:,30*sub:30*(sub+1)]
                    M=normalized(scalar_basis(v[:,:,0],six),L[i],gamma[i])
                    target=normalized(w,L[i],gamma[i])
                    weights=np.array([1.,.13*diameter,.13*diameter,.016*diameter**2,
                                      .016*diameter**2,.016*diameter**2])
                    q=1./(1.+np.max(weights[:,None]*abs(target))/5.)
                    if i in root:q*=1.6
                    # Other difference weights are requested to vanish here. This assigns
                    # overlapping local placements to one coefficient vector rather than gluing poses.
                    desired=np.zeros((6,nb));desired[:,list(triplet)]=target
                    M=(q*weights)[:,None]*M;B=(q*weights)[:,None]*desired
                    H+=M.T@M;rhs+=M.T@B
                    stats.append((int(rec),len(root),float(lo/hi),float(np.linalg.norm(w[0]))))
        if not stats:continue
        q=np.linalg.solve(H,rhs).T
        q/=max(1.,np.max(abs(q))/1.8)
        dx=base.copy();weights=dx[:family.cut].reshape(family.count,30)
        for (col,sub),v in zip(fields,q,strict=True):
            weights[col]+=v
            if sub is not None:weights[sub]-=v
        offers.append(('common_rigid_reference_on_both_contacts_three_global_weights_'+str(pull),dx))
        reports.append(dict(macro_source_blend=pull,full_rank_observations=len(stats),source_records=records,
            active_difference_fields=fields,condition_ratio_and_weight_norm_quantiles=np.quantile(np.asarray(stats)[:,2:],[0.,.5,1.],axis=0),
            scalar_coefficients=q,continuity_from_one_global_position=True,certified_rank_on_open_patch=False))
    return offers,reports

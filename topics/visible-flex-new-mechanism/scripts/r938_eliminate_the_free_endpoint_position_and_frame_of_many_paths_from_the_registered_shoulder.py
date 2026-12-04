"""Optimize certified-in-form support tests for one free endpoint of several transported hard-rim paths."""
import numpy as np
from scipy.optimize import minimize
from scipy.spatial import cKDTree
import r938_measure_joint_displacement_and_parallel_tangent_moments_on_the_whole_material_grid_of_a_polar_surface as net


def eliminate(weights, lengths, rotations, full, average, deviation, X, G, radius):
    # All residuals are normalized by the target derivative bound 1/r.
    h=radius**2/lengths**2
    upper=h*weights
    omega=upper/deviation**2
    P=X+(G@(full-average)[:,:,None])[:,:,0]
    b=(rotations@average[:,:,None])[:,:,0]
    pbar=omega@P/omega.sum()
    bbar=omega@b/omega.sum()
    p0=P-pbar;b0=b-bbar
    M=np.einsum('n,nij,nkj->ik',upper,G,rotations)-np.einsum('n,ni,nj->ij',omega,p0,b0)
    left,_,right=np.linalg.svd(M,full_matrices=False)
    F=left@right;x=pbar+F@bbar
    delta=F@rotations-G
    resid=x-P-(F@b.T).T
    costs=h*(np.sum(delta**2,axis=(1,2))+np.sum(resid**2,axis=1)/deviation**2)
    return weights@costs,costs,x,F


def run(collar,metric,st,quadrature,r):
    seam=float(collar.history[-1])
    q,a=st[1][0],st[2][0]%(2*np.pi)
    ang=np.unique(np.r_[np.arange(18)*np.pi/34,.033,.65,.71,.76,np.pi/2])
    rad=seam+np.array([.0025,.006,.012,.023,.038,.062,.085,.13])
    rule=np.stack(np.broadcast_arrays(rad[:,None],ang),axis=-1).reshape(-1,2)
    tree=cKDTree(np.stack((6*q,a),axis=1))
    ids=np.unique(tree.query(rule*[6,1])[1]);ids=ids[q[ids]>seam+.0009]
    targetq=q[ids];targeta=a[ids]
    offsets=np.array([-2.,-1.25,-.64,-.27,0.,.27,.64,1.25,2.])
    origin=np.r_[np.full(len(offsets),seam),np.full(len(offsets),max(0.,seam-.004))]
    p,l,_,_=metric.first(origin);ratio=l/p
    nr=len(origin);N=len(ids)
    oq=np.broadcast_to(origin,(N,nr)).copy()
    ou=targeta[:,None]+np.tile(offsets,2)[None,:]*(targetq[:,None]-origin)*ratio
    qs=np.r_[oq.ravel(),targetq];aa=np.r_[ou.ravel(),targeta]
    edges=np.column_stack((np.arange(N*nr),N*nr+np.repeat(np.arange(N),nr)))
    length,O,w,m,sd,_=net.path_data(metric,qs,aa,edges,quadrature)
    W=collar.evaluate(oq.ravel(),ou.ravel())
    X=W[0].reshape(N,nr,3)
    G=np.stack((W[1].reshape(N,nr,3)/l[None,:,None],W[2].reshape(N,nr,3)/p[None,:,None]),axis=-1)
    Q=[arr.reshape(N,nr,*arr.shape[1:]) for arr in (length,O,w,m,sd)]
    seeds=[];frames=[];low=[];hi=[];weights=[];response=[]
    for k in range(N):
        data=(*[v[k] for v in Q],X[k],G[k],r)
        start=np.full(nr,1/nr)
        def objective(p):
            v,der,_,_=eliminate(p,*data)
            return -v,-der
        opt=minimize(objective,start,jac=True,method='SLSQP',bounds=[(0.,1.)]*nr,
                     constraints=[dict(type='eq',fun=lambda p:p.sum()-1,jac=lambda p:np.ones(nr))],
                     options=dict(ftol=5e-9,maxiter=40))
        pbest=np.maximum(opt.x,0.);pbest/=pbest.sum()
        val,cost,x,F=eliminate(pbest,*data)
        if val<eliminate(start,*data)[0]:
            pbest=start;val,cost,x,F=eliminate(pbest,*data)
        seeds.append(x);frames.append(F);low.append(np.sqrt(max(0,val))-1)
        hi.append(np.sqrt(cost.max())-1);weights.append(pbest);response.append(opt.success)
    return dict(station=ids,material_q=targetq,material_u=targeta,hard_q=oq,hard_u=ou,
                path_length=Q[0],end_rotation=Q[1],developed_path=Q[2],mean_tail=Q[3],tail_deviation=Q[4],
                hard_X=X,hard_frame=G,optimal_X=np.array(seeds),optimal_frame=np.array(frames),
                independent_lower=np.array(low),seed_maximum=np.array(hi),mixture=np.array(weights),
                optimizer_success=np.array(response),hard_seam_q=seam,
                hard_frame_singular_error=float(np.max(abs(np.linalg.svd(G,compute_uv=False)-1))))


def summary(ob):
    i=int(ob['independent_lower'].argmax())
    return dict(points=len(ob['station']),largest_independent_lower=float(ob['independent_lower'][i]),
                q=float(ob['material_q'][i]),u=float(ob['material_u'][i]),hard_seam=float(ob['hard_seam_q']),
                worst_seed_excess=float(max(ob['seed_maximum'])),successful_weight_fits=int(sum(ob['optimizer_success'])),
                hard_frame_error=ob['hard_frame_singular_error'],
                number_positive=int(np.count_nonzero(ob['independent_lower']>0)))

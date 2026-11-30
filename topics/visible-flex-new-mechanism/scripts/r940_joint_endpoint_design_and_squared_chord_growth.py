"""Joint-endpoint finite designs and exact physical squared-chord directions for two changing poses."""
from scipy.linalg import qr
import numpy as np
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


@measured('R940_joint_endpoint_material_design_information_and_true_squared_chord_differences')
def design(x,y,budget=28):
    x=np.asarray(x);y=np.asarray(y)
    if x.ndim!=2 or y.shape!=x.shape or x.shape[1]!=3 or len(x)==0:
        raise ValueError('the complete paired Cartesian label array is needed')
    if not np.isfinite(x).all() or not np.isfinite(y).all():raise ValueError('nonfinite material array')
    z=np.column_stack((x,y));z-=z.mean(axis=0);Q,s,V=np.linalg.svd(z,full_matrices=False)
    rank=int(np.count_nonzero(s>max(s[0]*1.e-11,1.e-13))) if len(s) else 0
    if not rank:return None
    # Numerical active span is used to pick the labels. The final squared chord differences always use all six coordinates.
    aug=np.column_stack((np.ones(len(z)),Q[:,:rank]*np.sqrt(len(z))))
    _,_,pivot=qr(aug.T,mode='economic',pivoting=True);ids=list(map(int,pivot[:rank+1]));limit=min(budget,len(x))
    while len(ids)<limit:
        A=aug[ids];lev=np.einsum('ij,ji->i',aug,np.linalg.solve(A.T@A,aug.T))
        lev[ids]=-np.inf;ids.append(int(np.argmax(lev)))
    ids=np.array(ids);A=aug[ids];w=np.full(len(ids),1./len(ids))
    for k in range(180):
        M=(A*w[:,None]).T@A;v=np.einsum('ij,ji->i',A,np.linalg.solve(M,A.T))
        if np.max(v)<=rank+1+1.e-5:break
        w*=v/(rank+1);w=np.maximum(w,1.e-10);w/=w.sum()
    M=(A*w[:,None]).T@A;lever=np.einsum('ij,ji->i',aug,np.linalg.solve(M,aug.T))-1.
    u=x[ids]-w@x[ids];v=y[ids]-w@y[ids];cross=(v*w[:,None]).T@u
    U,d,Vh=np.linalg.svd(cross);R=U@Vh
    # Full O(3) fitted alignment, including the weighted optimal translation.
    err=y-w@y[ids]-(x-w@x[ids])@R.T
    pair=np.triu_indices(len(ids),1);dx=u[pair[0]]-u[pair[1]];dy=v[pair[0]]-v[pair[1]]
    dif=np.sum(dy**2-dx**2,axis=1);order=np.argsort(abs(dif))[::-1]
    winners=[]
    for p in order:
        a,b=ids[pair[0][p]],ids[pair[1][p]]
        if any(a in (i,j) or b in (i,j) for i,j,_ in winners):continue
        winners.append((int(a),int(b),float(dif[p])))
        if len(winners)==3:break
    residual=z-(z@V[:rank].T)@V[:rank]
    return dict(indices=ids,weights=w,numerical_rank=rank,discarded_joint_residual=float(np.linalg.norm(residual,axis=1).max()),
                joint_rotation=R,joint_fitted_finite_upper=float(np.linalg.norm(err,axis=1).max()),
                finite_centered_leverage=float(max(0.,lever.max())),finite_squared_chord_peak=float(np.max(abs(dif))),
                reference_label_count=len(x),signed_pairs=winners,design_is_certified_on_continuum=False)


@measured('R940_complete_physical_quadratic_chord_rows_on_a_joint_endpoint_design')
def changing_pairs(d,obs):
    j,source,target,_=obs['alignment'];q=np.zeros(d.count);parts=d.parts(q)
    x=d.value(parts,source,0,False)[:,0];y=d.value(parts,target,j,False)[:,0];result=design(x,y)
    if result is None:return [],None
    rows=[]
    for a,b,f in result['signed_pairs']:
        A=source[[a,b]];B=target[[a,b]];dx=x[a]-x[b];dy=y[a]-y[b]
        C=np.diff(-d.columns(A,0)[:,0],axis=0)[0];E=np.diff(-d.columns(B,j)[:,0],axis=0)[0]
        J=2*(dy@E-dx@C);sgn=1. if f>=0. else -1.
        rows.append((A,B,f,J,C,E,sgn))
    result.update(phase=j,material_source=source[result['indices']],material_target=target[result['indices']])
    return rows,result


def finite_pair_values(rows,q):
    out=[]
    for A,B,f,J,C,E,sgn in rows:
        dx=C@q;dy=E@q
        out.append(dict(source=A,target=B,old=f,first=float(J@q),second=float(dy@dy-dx@dx),
                        updated_signed_squared_difference=float(f+J@q+dy@dy-dx@dx)))
    return out

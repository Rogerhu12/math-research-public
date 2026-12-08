"""Truthful two-grid evaluation of *new* complete physical trials in the 26-parent raw material rows.
The prescribed stationary hard strip coordinates and the material period must be carried unchanged."""
import numpy as np
from refined_whole_parent import Fine
from composed_static import ComposedStatic

def evaluate_raw_world_trial(world_six_global_rows, pole_six, material_s, period,
                             loaded_grid, order=6, return_world_gradient=False):
    """Return J and map checks for a new trial. loaded_grid is either retained 26-load NPZ mapping.
    For basis pullbacks use the returned parent_flat_ids and the jet-0 world_gradient only.
    No target-coordinate or target-density coefficients enter this physical objective."""
    w=np.asarray(world_six_global_rows);poles=np.asarray(pole_six);s=np.asarray(material_s).reshape(-1)
    rr=np.asarray(loaded_grid['material_rows'],dtype=int);aa=np.asarray(loaded_grid['material_angle_ids'],dtype=int)
    ids=np.asarray(loaded_grid['parent_flat_ids'],dtype=int);nr,na=w.shape[:2]
    if w.shape!=(nr,na,6,3) or poles.shape!=(2,6,3) or len(s)!=na:
        raise ValueError('Expected raw [rows,angles,6,3] with six=(X,Xs,Xv,Xss,Xsv,Xvv), two regular pole jets and one s per angle')
    S=Fine(w,poles,s,float(period),2,rr,aa);S.solve()
    first=int(np.argmin(np.linalg.norm(poles[:,0]-w[rr[0],:,0].mean(axis=0),axis=1)))
    actual=np.r_[(rr[:,None]*na+aa[None,:]).ravel(),[nr*na+first,nr*na+1-first]]
    if not np.array_equal(ids,actual):raise ValueError('Changed input material/pole order')
    M=ComposedStatic(S,order)
    f=S.f;q=S.qraw
    det=np.einsum('ij,ij->i',q[f[:,0]],np.cross(q[f[:,1]],q[f[:,2]]))
    den=1+np.einsum('ij,ij->i',q[f[:,0]],q[f[:,1]])+np.einsum('ij,ij->i',q[f[:,1]],q[f[:,2]])+np.einsum('ij,ij->i',q[f[:,2]],q[f[:,0]])
    degree=float(np.sum(2*np.arctan2(det,den))/(4*np.pi))
    # M belongs to PSL(2,C), so its pointwise composition on each triangle preserves the raw degree and face orientation.
    report=dict(J=M.value,base_reversed_faces=M.base_flips,raw_degree=degree,minimum_oriented_determinant=M.base_min,
                minimum_sampled_Mobius_scale=M.minimum_scale,maximum_sampled_Mobius_scale=M.maximum_scale,
                global_Mobius_nonsingularity=float(abs(M.k*S.vt*(M.wn-M.ws))),moments=M.moments)
    if return_world_gradient:report.update(world_gradient=M.physical_gradient(),parent_flat_ids=actual)
    return report

"""An actual coupled Cartesian shear-and-volume descent of the last true cubic time edges."""
import numpy as np
from scipy.optimize import linprog
from r938_actual_terminal_affine_motion_and_spherical_support_cuts_on_the_cubic_helix import terminal_table_maps
from r938_simultaneous_upper_and_lower_gram_supports_for_four_cubic_cartesian_controls import weights
from r938_certified_inner_hull_volumes_and_complete_target_mixed_supports_of_the_real_helical_endpoints import affine_support_cut


def mixed_shape_direction(table,gram,physical,peaks,outer,template,limit,arcs,volume_weight,mean_rows,mean_weight,marker_rows,marker_weight):
    maps=terminal_table_maps(table,arcs)
    X=.5*(outer.lo+outer.hi)
    # Translate the floating proposal cloud freely. The mixed row sums to zero
    # under any common translation, including after a trial affine map.
    X=X-X.mean(axis=0)
    K0=np.zeros((3,3));base,_,_=affine_support_cut(X,K0,template)
    if base<=0:return None,None,dict(reason='nonpositive mixed volume proposal')
    A=[];b=[]
    def row(k,val,J):
        v=np.zeros(16);v[:9]=J.ravel()/peaks[k];v[9+k]=-1;A.append(v);b.append(-val/peaks[k])
    for val,e,side,J,origin in gram:
        d=np.einsum('hij,hijk->k',J,maps[3*e:3*e+4])
        row(0 if side==1 else 3,val-float(np.sum(J*origin)),d)
    for family,val,e,h,J in physical:
        if family in (1,2):row(family,val,np.einsum('h,ij,hijk->k',weights(h),J,maps[3*e:3*e+4]))
    # The signed integral is evaluated on each material grid using its own actual six jets.
    # Its change is compared to that grid's fixed initial surface. Both signs share slack 14.
    for delta,J,scale in mean_rows:
        g=np.einsum('ij,ijk->k',J,maps[-1])
        for sign in (-1.,1.):
            v=np.zeros(16);v[:9]=sign*g/scale;v[14]=-1.;A.append(v);b.append(-sign*delta/scale)
    # The magnitude of a measured moment vector is differentiated at the actual parent.
    # Each of the two globally consistent normal signs has its own row on each cubature.
    # These are first derivatives, with no finite-step claim for the nonlinear mean functions.
    for amplitude,J,scale in marker_rows:
        g=np.einsum('ij,ijk->k',J,maps[-1])
        v=np.zeros(16);v[:9]=-g/scale;v[15]=1.;A.append(v);b.append(amplitude/scale)
    records=[];K=K0
    for _ in range(9):
        actual,constant,g=affine_support_cut(X,K,template)
        v=np.zeros(16);v[:9]=g.ravel()/base;v[13]=-1.;A.append(v);b.append(-constant/base)
        sol=linprog(np.r_[np.zeros(9),1.,.42,.52,.38,volume_weight,mean_weight,-marker_weight],A_ub=np.asarray(A),b_ub=b,
                    bounds=[(-limit,limit)]*9+[(0.,1.04)]*6+[(None,None)],method='highs')
        if not sol.success:return None,None,dict(status=sol.status,message=sol.message,iterations=records)
        K=sol.x[:9].reshape(3,3);measured,_,_=affine_support_cut(X,K,template)
        records.append(dict(proposed=sol.x[13],actual_polytope_support=measured/base,physical=sol.x[9:13].tolist(),mean_integral_envelope=sol.x[14],common_signed_material_moment_model=sol.x[15]))
        if measured/base<=sol.x[13]+1.e-7:break
    return np.einsum('...k,k->...',maps,K.ravel()),K,dict(iterations=records)

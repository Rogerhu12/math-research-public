"""Finite spatial rotations of a measured normal driven by smooth, independent material windows."""
import numpy as np
from r940_free_tangent_phase_and_conformal_scale_of_a_measured_closed_sphere_normal import about_normal
from r940_rotated_differentials_positive_scalar_integrating_factors_and_curvature_windows import normal_pair,polar_data,rotated_data
from r940c_quadratic_darboux_residual_and_consistent_spherical_direction_two_jets import dotjets,power,times
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def spatial_gate(S,b):
    b=np.asarray(b,float);b=b/np.linalg.norm(b);h=S@b
    # Strictly positive from 0.07 to 0.93 on the complete unit sphere, with smooth unequal values on the two sides.
    return .5+.43*h[:,0],.43*h[:,1:3]


def apply_gate(x,R,dR,orient,S,axis,material_axis,amount,center,band):
    n0,dn,density=normal_pair(x);n0*=orient[:,None];dn*=orient[:,None,None]
    n=np.einsum('nij,nj->ni',R,n0)
    der=np.einsum('nkij,nj->nki',dR,n0)+dn@R.swapaxes(1,2)
    a=np.asarray(axis,float);a=a/np.linalg.norm(a)
    q=n@a;dq=der@a;z=(q-center)/band
    # A signed quadratic cap with Gaussian decay. The full derivative includes the changing material window.
    gauss=np.exp(-.5*z*z);F=amount*band*gauss;fp=-amount*z*gauss;fpp=amount*(z*z-1.)*gauss/band
    w,dw=spatial_gate(S,material_axis)
    theta=w*fp;dt=dw*fp[:,None]+(w*fpp)[:,None]*dq
    beta=w*(F-q*fp);db=dw*(F-q*fp)[:,None]-(w*q*fpp)[:,None]*dq
    B,Bk=about_normal(n,der,beta,db)
    fixed=np.broadcast_to(a,n.shape);O,Ok=about_normal(fixed,np.zeros_like(der),theta,dt)
    V=O@B;Vk=Ok@B[:,None]+O[:,None]@Bk
    Z=V@R;Zk=Vk@R[:,None]+V[:,None]@dR
    conn=F[:,None]*dw
    jacobian=-fp*(dq[:,0]*dw[:,1]-dq[:,1]*dw[:,0])*orient/density
    return Z,Zk,conn,jacobian


def rules(x,y):
    c=x[:,0].mean(axis=0);_,_,axes=np.linalg.svd(x[:,0]-c,full_matrices=False)
    d=y[:,0]-x[:,0];d-=d.mean(axis=0);_,_,field=np.linalg.svd(d,full_matrices=False)
    return [(field[0],axes[2],1.85,.12,.51),(field[1],-axes[0],-1.35,-.32,.40)]


@measured('B0_composed_world_axis_rotations_with_true_material_times_and_signed_Gauss_connection_change')
def compose(x,R,dR,sign,S,ops,t,factor):
    clock=t**3*(10.+t*(-15.+6.*t));conn=np.zeros((len(x),2));area=np.zeros(len(x))
    for a,b,angle,c,band in ops:
        R,dR,dc,da=apply_gate(x,R,dR,sign,S,a,b,factor*clock*angle,c,band);conn+=dc;area+=da
    return R,dR,dict(maximum_native_connection_shift=float(np.max(abs(conn))),
                     maximum_absolute_signed_Gauss_area_density_shift=float(np.max(abs(area))),
                     sign_charts=list(map(int,np.unique(sign))))


@measured('B0_actual_spatial_two_jet_calibration_against_a_smooth_conformal_world_motion')
def conformal_identity(x,D):
    # Two inversions with an intervening translation, composed in a cancellation-free single spatial expression.
    X=x.copy();X[:,0]-=x[:,0].mean(axis=0)
    a=np.array((.11,-.08,.06))/D;s=dotjets(X,X)
    den=-2.*(X@a)+float(a@a)*s;den[:,0]+=1.
    if den[:,0].min()<=.1:raise ArithmeticError('test conformal map is too close to its inversion point')
    ell=power(den,-1.);Y=times(ell,X-s[:,:,None]*a)
    src=polar_data(X,Y);d=rotated_data(X,src['R'],src['dR']);a0=(d['L']@ell[:,1:3,None])[:,:,0]/ell[:,0,None]
    norm=np.max(abs(a0-d['alpha']))
    stiff=np.max(abs(d['nu']))
    actual=Y[:,1:3]@Y[:,1:3].swapaxes(1,2)
    g=X[:,1:3]@X[:,1:3].swapaxes(1,2)
    return dict(relative_Gram_identity=float(np.max(abs(d['L']@(actual-ell[:,0,None,None]**2*g)@d['L'].swapaxes(1,2)))),
                derivative_polar_alpha_error=float(norm),normal_component_of_true_curl=float(stiff),
                native_derivatives_and_true_spatial_map=True)

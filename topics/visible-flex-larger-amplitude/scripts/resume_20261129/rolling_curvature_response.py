"""Marked curvature measures, twice-integrated loads, two-sided physical returns and their genuine weak shape columns."""
import numpy as np
from numpy.polynomial import Legendre
from rolling_true_lip_sweep import Sweep
from calibrated_rolling_physical_modes import Columns

def trap_weight(x):
    return np.r_[(x[1]-x[0])/2,(x[2:]-x[:-2])/2,(x[-1]-x[-2])/2]

def load_matrix(x,q,r,k):
    u=x-x[0];length=x[-1]-x[0];v=2*u/length-1
    rx=[];dx=[]
    for j in range(r+1):
        p=Legendre.basis(j);rx.append(p(v));dx.append(2*p.deriv()(v)/length)
    for end,forward in ((length*.5,True),(length,True),(length*.5,False),(0.,False)):
        s=1 if forward else -1
        rx.append(np.maximum(s*(end-u),0.))
        dx.append(np.where(s*(end-u)>0,-s,np.where(abs(end-u)<=1.e-13,-s/2,0.)))
    a=np.arange(1,k+1);n=np.r_[0,a,a];phase=np.r_[0.,np.zeros(k),np.full(k,-np.pi/2)]
    z=q[:,None]*n+phase
    return np.array(rx).T,np.array(dx).T,np.cos(z),-np.sin(z)*n

def curvature_rows(data,x,q,sp,with_derivative):
    ir,dr,iq,dq=load_matrix(x,q,sp["rolling_load_radial_degree"],sp["rolling_load_angular_degree"])
    wx=trap_weight(x);weight=1/len(q)
    cur=np.einsum("xq,xr,qa,x->ra",data["curvature_measure"],ir,iq,wx,optimize=True)*weight
    if not with_derivative:return cur.ravel(),None
    eta=data["curvature_shape_current"];ep=eta[:,:,:,1];ex=eta[:,:,:,0]
    rim=np.einsum("qk,r,qa->rak",ep[-1],ir[-1],iq)-np.einsum("qk,r,qa->rak",ep[0],ir[0],iq)
    inner=np.einsum("xqk,xr,qa,x->rak",ep,dr,iq,wx,optimize=True)-np.einsum("xqk,xr,qa,x->rak",ex,ir,dq,wx,optimize=True)
    return cur.ravel(),((rim-inner)*weight).reshape(cur.size,-1)

def area_rows(data,x,q,sp,with_derivative):
    ir,dr,iq,dq=load_matrix(x,q,sp["rolling_load_radial_degree"],sp["rolling_load_angular_degree"])
    wx=trap_weight(x);dx=np.diff(x);da=2*np.pi/len(q)
    def corners(z):
        avg=(z[:-1]+z[1:])/2
        return (avg+np.roll(avg,-1,axis=1))/2
    scale=np.sqrt(dx[:,None]/(len(q)*(x[-1]-x[0])))
    B=data["signed_area_measure"]
    cells=corners(B)*scale
    wide=np.einsum("xq,xr,qa,x->ra",B,ir,iq,wx,optimize=True)/len(q)
    if not with_derivative:return cells.ravel(),None,wide.ravel(),None
    mass=data["area_shape_volume"];form=data["area_shape_current"]
    a,b=form[:,:,:,0],form[:,:,:,1]
    # Cellwise Stokes flux on the four true edges. The last longitude edge
    # uses the first line at its full angular-period lift.
    bx=(b[1:]-b[:-1])/dx[:,None,None]
    by=(bx+np.roll(bx,-1,axis=1))/2
    ax=(a+np.roll(-a,-1,axis=1))/da
    current=corners(mass)+by+(ax[:-1]+ax[1:])/2
    cellJ=(scale[:,:,None]*current).reshape(cells.size,-1)
    rim=np.einsum("qk,r,qa->rak",b[-1],ir[-1],iq)-np.einsum("qk,r,qa->rak",b[0],ir[0],iq)
    inside=np.einsum("xqk,xr,qa,x->rak",mass,ir,iq,wx,optimize=True)-np.einsum("xqk,xr,qa,x->rak",b,dr,iq,wx,optimize=True)+np.einsum("xqk,xr,qa,x->rak",a,ir,dq,wx,optimize=True)
    wideJ=((rim+inside)/len(q)).reshape(wide.size,-1)
    return cells.ravel(),cellJ,wide.ravel(),wideJ

def area_to_shear(data,x,start_index):
    w=data["source_width"];omega=data["source_tangent_turn"];d=data["signed_area_ratio"]-1
    c=data["mixed_shear"];wc=w*c
    def integrate(v):
        pr=np.concatenate((np.zeros_like(v[:1]),np.cumsum(np.diff(x)[:,None]*(v[1:]+v[:-1])/2,axis=0)),axis=0)
        return pr-pr[start_index]
    restored=(wc[start_index]+integrate(omega*w*d))/w
    transfer=float(np.max(abs(integrate(abs(omega)*w))/w))
    initial=float(np.max(abs(wc[start_index])/w));eta=float(np.max(abs(d)))
    z=initial+transfer*eta;V=2*eta+eta**2+z**2
    epsilon=1.e-6
    A=(1+epsilon)*transfer**2+epsilon;B=2*((1+epsilon)*initial*transfer+epsilon)
    C=(1+epsilon)*initial**2-epsilon**2
    permitted=float(-2*C/(B+np.sqrt(B*B-4*A*C))) if C<=0 else None
    return dict(maximum_true_rolling_area_ratio_error=eta,full_initial_mixed_seed_cost=initial,
         actual_integrated_reference_turn_width_cost=transfer,actual_rolling_shear=float(np.max(abs(c))),
         maximum_shear_reconstructed_from_signed_area=float(np.max(abs(restored))),
         quadrature_error_in_transport_identity=float(np.max(abs(c-restored))),
         measured_area_based_Gram_upper=(V+np.sqrt(V*V+4*z*z))/2,
         permitted_uniform_area_ratio_using_sampled_constants=permitted,
         curvature_free_continuum_assumptions_enclosed=False)

def envelope(data):
    return dict(maximum_abs_curvature_measure=float(np.max(abs(data["curvature_measure"]))),
        maximum_abs_double_primitive=float(np.max(abs(data["double_curvature_primitive"]))),
        maximum_abs_curvature_difference_at_true_target=float(np.max(abs(data["physical_curvature_difference"]))),
        maximum_predicted_full_Gram_operator=float(np.max(data["exact_Gram_operator"])),
        maximum_abs_mixed_shear=float(np.max(abs(data["mixed_shear"]))),
        minimum_signed_rolling_area=float(np.min(data["signed_area_ratio"])),
        maximum_first_derivative=float(np.max(abs(data["first_map_jacobian"]))),
        maximum_angular_connection=float(np.max(abs(data["angular_connection"]))))

def shot(world,side,t,nx,nq,step,columns=None,keep=False):
    p=1+2*side;sp=world.sp
    x=np.linspace(p,p+1,nx);q=2*np.pi*np.arange(nq)/nq
    read=lambda time,u,v:world.base.read_pairs(u,v,time)
    left=Sweep(read,t,p,q,columns).integrate(x,step)
    right=Sweep(read,t,p+1,q,columns).integrate(x[::-1],step)
    right={k:v[::-1] for k,v in right.items()}
    residual=[];jac=[];with_derivative=columns is not None
    for d in (left,right):
        r,J=curvature_rows(d,x,q,sp,with_derivative)
        rate=sp["rolling_curvature_load_weight"]/np.sqrt(len(r))
        residual.append(rate*r)
        if with_derivative:jac.append(rate*J)
        ca,cJ,ar,aJ=area_rows(d,x,q,sp,with_derivative)
        cr=sp["rolling_area_cell_weight"];aw=sp["rolling_area_load_weight"]/np.sqrt(len(ar))
        residual.extend((cr*ca,aw*ar))
        if with_derivative:jac.extend((cr*cJ,aw*aJ))
    mid=(nx-1)//2
    peak_position=0.;peak_angle=0.;peak_world=0.;peak_slope=0.
    for index in sorted(set([0,mid-1,mid,mid+1,nx-1])):
        a,b=left,right
        diff=a["y"][index]-b["y"][index]
        ang=a["frame_angle"][index]-b["frame_angle"][index]
        pos_weight=sp["rolling_weld_position_weight"]/np.sqrt(nq)
        rot_weight=sp["rolling_weld_frame_weight"]/np.sqrt(nq)
        residual.extend([pos_weight*diff.ravel(),rot_weight*np.sin(ang),rot_weight*(1-np.cos(ang))])
        peak_position=max(peak_position,float(np.max(np.linalg.norm(diff,axis=-1))))
        peak_angle=max(peak_angle,float(np.max(abs(np.arctan2(np.sin(ang),np.cos(ang))))))
        peak_world=max(peak_world,float(np.max(np.linalg.norm(a["physical_world_position"][index]-b["physical_world_position"][index],axis=-1))))
        peak_slope=max(peak_slope,float(np.max(abs(a["first_map_jacobian"][index]-b["first_map_jacobian"][index]))))
        if with_derivative:
            ds=a["position_variation"][index]-b["position_variation"][index]
            da=a["angle_variation"][index]-b["angle_variation"][index]
            jac.extend([pos_weight*ds.transpose(0,2,1).reshape(2*nq,-1),rot_weight*np.cos(ang)[:,None]*da,rot_weight*np.sin(ang)[:,None]*da])
    residual=np.concatenate(residual)
    info=dict(left=envelope(left),right=envelope(right),left_true_area_to_shear=area_to_shear(left,x,0),
        right_true_area_to_shear=area_to_shear(right,x,-1),true_area_cell_rows_per_sweep=(len(x)-1)*len(q),true_phase=t,piece=p,
        maximum_overlap_or_endpoint_coordinate_position_difference=peak_position,
        maximum_overlap_or_endpoint_frame_angle_difference=peak_angle,maximum_overlap_or_endpoint_world_difference=peak_world,
        maximum_overlap_or_endpoint_full_first_material_derivative_difference=peak_slope,
        angular_lines=nq,radial_stations=nx,maximum_runge_kutta_step=step,
        residual_rms=float(np.linalg.norm(residual)),physical_weighted_area_targets=world.base.targets)
    return residual,np.concatenate(jac) if with_derivative else None,info,(x,q,left,right) if keep else None

def one_fit(world,sp,times,indices,need_matrix):
    rows=[];columns=[];records=[];bad=[]
    dg=Columns(world.base,indices) if need_matrix else None
    for t in times:
        for side in (0,1):
            try:
                r,J,info,_=shot(world,side,float(t),sp["rolling_train_radial"],sp["rolling_train_angular"],
                                  sp["rolling_training_radial_step"],dg)
                rows.append(r);records.append(info)
                if need_matrix:columns.append(J)
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:
                bad.append(dict(phase=float(t),side=side,message=str(e)))
    rf=[] if dg is None else [dict(side=i,phase=t,**{k:v for k,v in z.items() if k not in ("s","E","dE","ds")})
                                for (i,t),z in dg.data.items()]
    return (np.concatenate(rows) if rows else None,np.concatenate(columns) if columns else None,records,bad,rf)

def optimize(world,sp,initial):
    world.install_rolling_words(initial)
    z=initial.copy();indices=np.arange(z.size);hist=[];times=np.linspace(0,1,sp["intervals"]+1)
    for iteration in range(sp["rolling_physical_iterations"]):
        r,J,record,fail,rf=one_fit(world,sp,times,indices,True)
        entry=dict(iteration=iteration,measured_true_crossings=record,actual_nonreturned=fail,
                   active_root_variation=rf,accepted_fraction=0.,requested_crossings=2*len(times))
        hist.append(entry)
        if r is None or J is None:break
        anchor=[(s["true_phase"],s["piece"]) for s in record]
        damp=sp["rolling_physical_damping"]
        vector=np.linalg.solve(J.T@J+damp*damp*np.eye(len(indices)),-J.T@r).reshape(z.shape)
        size=np.linalg.norm(vector)
        vector*=sp["rolling_physical_step"]/np.sqrt(size*size+sp["rolling_physical_step"]**2)
        before=float(np.linalg.norm(r));entry.update(initial_norm=before,weak_Jacobian_shape=list(J.shape),
            smallest_true_response_singular=float(np.min(np.linalg.svd(J,compute_uv=False))),
            unrelaxed_vector_norm=float(size))
        for power in range(sp["rolling_physical_line_search"]):
            fraction=2.**(-power);candidate=z+fraction*vector
            world.install_rolling_words(candidate)
            rr,_,out,errors,_=one_fit(world,sp,times,indices,False)
            ok=rr is not None and [(v["true_phase"],v["piece"]) for v in out]==anchor
            score=float(np.linalg.norm(rr)) if ok else None
            entry.setdefault("actual_trial_search",[]).append(dict(fraction=fraction,norm=score,additional_domain_failures=errors))
            if ok and score<before:
                z=candidate;entry.update(accepted_fraction=fraction,actual_new_norm=score);break
        world.install_rolling_words(z)
        if entry["accepted_fraction"]==0:break
    return z,dict(physical_word_identity_shape=list(z.shape),history=hist,
            scope="Curvature-measure derivatives are the weak continuum responses evaluated on the genuine strength of the finite quadrature; all predicted updates are tested on the real nonlinear root and both complete rolling sweeps.")

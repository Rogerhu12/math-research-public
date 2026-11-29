"""Independent physical area, actual two-rim area registration and whole initial-metric anisotropy measurements."""
from types import SimpleNamespace
import numpy as np
from numpy.polynomial.legendre import leggauss
import central_cartesian_shape_facts as previous
from harmonic_lip_coordinates import scalar_metric, TAU, gate
from area_registered_lip_world import density

positive=previous.positive
identity,measure_flow=previous.identity,previous.measure_flow
independent_prefix_and_collars=previous.independent_prefix_and_collars
summarize_screened=previous.summarize_screened

def summarize(w,phases):
    result=previous.summarize(w,phases)
    result["first_material_map_scope"]="Open collar bounds and the stored contraction in this report apply to the harmonic map before the area map. The reported world boundary jets and periodic Cartesian read are for the final complete map. Its new possibly narrower identity collar is determined by the separate area map."
    return result

def graph_facts(w,phases,nx,nq):
    # Compare the original graph to its own genuinely common pre-root F0.
    obj=SimpleNamespace(base=w.base.origin,graph_enclosure=w.graph_enclosure)
    return previous.graph_facts(obj,phases,nx,nq)

def certificate(w):
    original=previous.certificate(w)
    return dict(weighted_area_targets=w.base.targets,held_ratio_lower=None,whole_diameter_upper=None,
        achieved_whole_reach_verified=None,achieved_three_Gram_verified=None,
        complete_final_image_finite_measurements_in_closed_index=True,original_before_area_actuation=original,
        scope="The physical area actuator moves the finite central surface at initial time as well as later times. Complete reach, diameter, shape distance and grip ratios refer to the actual new shell. A marked diffeomorphism preserves every physical image whenever that phase is represented.")

def area_facts(w,times,nx,nq):
    z,wx=leggauss(max(7,nx))
    b=w.sp["area_collar_band"];breaks=np.array([0,b,2*b,1-2*b,1-b,1])
    x=((breaks[:-1,None]+(z+1)*np.diff(breaks)[:,None]/2)).ravel()
    wh=(np.diff(breaks)[:,None]*wx/2).ravel()
    angle=TAU*np.arange(nq)/nq
    xx,qq=np.meshgrid(x,angle,indexing="ij")
    weight=gate(xx,b);W=wh[:,None]*TAU/nq
    zones=(("whole",np.ones(xx.shape,dtype=bool)),("collar",weight<=0),
           ("transition",(weight>0)&(weight<1)),("central",weight>=1))
    results={}
    for side,label in enumerate(("outer","inner")):
        piece=1+2*side;rows=[];bad=[];ext={}
        def keep(key,val,t,mask=None):
            v=np.asarray(val)
            if mask is not None and not np.any(mask):return
            ind=np.unravel_index(np.argmax(v if mask is None else np.where(mask,v,-np.inf)),v.shape)
            value=float(v[ind])
            if key not in ext or value>ext[key]["value"]:
                ext[key]=dict(value=value,phase=float(t),local_x=float(xx[ind]),material_psi=float(qq[ind]))
        try:
            j0=w.chart(piece,xx,qq,0.);g0=scalar_metric(j0);A=np.linalg.inv(np.linalg.cholesky(g0))
            b0=density(j0);initial=float(np.sum(W*weight*b0))
        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
            bad.append(dict(phase=0.,where="real calibrated F0",message=str(e)));A=None;initial=None
        for t in times:
            t=float(t);row=dict(phase=t,finite_physical_root=None,whole_registered_Gram=None)
            try:
                root=w.base.root(side,t)[2];row["finite_physical_root"]=root
                base=w.base.chart(piece,xx,qq,t);bt=density(base)
                act=float(np.sum(W*weight*bt))
                row["independent_physical_weighted_area"]=act
                row["independent_signed_error_to_fixed_target"]=act-w.base.targets[side]
                row["independent_physical_scale_to_own_initial"]=act/initial if initial is not None else None
                if A is None:raise ArithmeticError("the calibrated phase-zero first form is unavailable")
                pre=w.prechart(piece,xx,qq,t)
                post=w.chart(piece,xx,qq,t)
                g=scalar_metric(post);eig=np.linalg.eigvalsh(A@g@np.swapaxes(A,-1,-2))
                if np.min(eig)<=0:raise ArithmeticError("final registered first form is singular")
                ratio=density(post)/b0;h=.5*np.log(eig[...,1]/eig[...,0])
                whole=np.max(abs(eig-1),axis=-1)
                target=(1-weight)*density(pre)/b0+weight*act/initial
                for name,mask in zones:
                    for key,val in (("area_error",abs(ratio-1)),("log_anisotropy",h),
                           ("Gram_operator",whole),("area_residual_to_weighted_target",abs(ratio-target))):
                        keep(name+"_"+key,val,t,mask)
                row.update(whole_registered_Gram=float(np.max(whole)),maximum_true_relative_area_error=float(np.max(abs(ratio-1))),
                    maximum_true_log_anisotropy=float(np.max(h)),integrated_registered_area=float(np.sum(W*density(post))),
                    eigen_factorization_check=float(np.max(abs(eig-np.stack((ratio*np.exp(-h),ratio*np.exp(h)),axis=-1)))))
                if t:
                    r=w.area(side,t);row["genuine_marked_map"]=r.facts
                    p,q=r.p,r.q
                    # Compare both source proxy and reference density on a grid
                    # independent of the positive tensor interpolation sites.
                    B=p.G.angular(np.mod(qq.ravel(),TAU))
                    true_pre=density(pre)
                    phat=np.sum(p.rows(xx.ravel(),p.co)*B,axis=-1).reshape(xx.shape)
                    qhat=np.sum(q.rows(xx.ravel(),q.co)*B,axis=-1).reshape(xx.shape)
                    row["independent_maximum_relative_proxy_error"]=float(np.max(abs(phat/true_pre-1)))
                    row["independent_maximum_relative_target_proxy_error"]=float(np.max(abs(qhat/(b0*target)-1)))
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
                bad.append(dict(phase=t,where="physical root or actual shared-initial registered area/shear",message=str(e)))
            rows.append(row)
        results[label]=dict(requested=len(times),physical_roots_returned=sum(r["finite_physical_root"] is not None for r in rows),
            registered_Gram_phases_returned=sum(r["whole_registered_Gram"] is not None for r in rows),extrema=ext,rows=rows,
            failures=bad,unchanged_weighted_area_target=w.base.targets[side],target_setting=w.base.pilot.get(str(side)),
            continuum_proxy_relative_error=None,continuum_Gram_upper_bound=None)
    return dict(**results,actual_F0_includes_its_own_physical_area_actuator=True,
        scope="Gauss and angular quadratures, independent target checks and shape widths are finite numerical evidence. Continuum density proxy or quadrature error requires a uniform bound on the original Cartesian density and its modulus on every cell.")
def measure(w,phases,nx,nq):
    z=previous.measure(w,phases,nx,nq)
    a=getattr(w,"stored_area_and_shear",None)
    z["weighted_area_and_shear"]=a if a is not None else area_facts(w,phases,nx,nq)
    return z

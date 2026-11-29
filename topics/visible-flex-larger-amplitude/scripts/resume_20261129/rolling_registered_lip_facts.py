"""Independent physical curvature and both complete marked returns on the actually exported shell."""
from types import SimpleNamespace
import numpy as np
import area_corrected_lip_facts as previous
from rolling_curvature_response import shot
from harmonic_lip_coordinates import scalar_metric,gate

identity,independent_prefix_and_collars=previous.identity,previous.independent_prefix_and_collars
positive,measure_flow=previous.positive,previous.measure_flow
summarize,summarize_screened=previous.summarize,previous.summarize_screened

def area_facts(world,phases,nx,nq):
    result=previous.area_facts(world.prior_area,phases,nx,nq)
    result["scope_of_registered_coordinates"]="The generating-map and Hamiltonian area readout is the independent full R104 marked map of the same NEW physical root. The actual exported map is the rolling fit, whose complete area/Gram/shear are separately reported."
    return result

def graph_facts(w,times,nx,nq):
    # The compact R102 graph has its own foundation and common phase-zero field.
    before=SimpleNamespace(base=w.base.origin.foundation,graph_enclosure=w.graph_enclosure)
    return previous.previous.graph_facts(before,times,nx,nq)

def certificate(w):
    r=previous.certificate(w)
    r["rolling_physical_model"]="A single pair of original weighted-area targets with new interior Cartesian modes, including common static modes. The marked fitted rolling map is degree one. The true physical images, initial diameter and reach are new."
    return r

def extrema(z,g0):
    g=scalar_metric(z);A=np.linalg.inv(np.linalg.cholesky(g0))
    ev=np.linalg.eigvalsh(A@g@A.swapaxes(-1,-2))
    if np.min(ev)<=0:raise ArithmeticError("singular actual calibrated rolling first form")
    ratio=np.sqrt(ev[...,0]*ev[...,1])
    return np.max(abs(ev-1),axis=-1),abs(ratio-1),.5*np.log(ev[...,1]/ev[...,0])

def rolling_facts(w,phases,nx,nq):
    nx=max(9,nx);nx+=1-nx%2
    nq=max(12,nq)
    x=np.unique(np.r_[0.,w.sp["registration_open_collar"],np.linspace(0,1,nx),1-w.sp["registration_open_collar"],1.])
    q=2*np.pi*np.arange(nq)/nq;xx,qq=np.meshgrid(x,q,indexing="ij")
    out={};counts={}
    for side,name in enumerate(("outer","inner")):
        p=1+2*side;rows=[];failures=[];largest={}
        def add(k,v,t):
            i=np.unravel_index(np.argmax(v),v.shape);a=float(v[i])
            if k not in largest or a>largest[k]["value"]:
                largest[k]=dict(value=a,phase=t,material_x=float(xx[i]+p),psi=float(qq[i]))
        try:g0=scalar_metric(w.chart(p,xx,qq,0.))
        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:
            g0=None;failures.append(dict(where="genuine calibrated initial metric",phase=0.,message=str(exc)))
        for tt in phases:
            t=float(tt);r=dict(phase=t);rows.append(r)
            try:r["physical_root"]=w.base.root(side,t)[2]
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:
                failures.append(dict(where="physical area with both actual frozen targets",phase=t,message=str(exc)))
            try:
                _,_,r["raw_rolling"],_=shot(w,side,t,nx,nq,
                   w.sp["rolling_map_radial_step"]/w.material_level)
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:
                failures.append(dict(where="independent both true rims and full curvature",phase=t,message=str(exc)))
            for tag,fun in (("final",w.chart),("prior_area",w.prior_area.chart),("physical",w.base.chart)):
                try:
                    if g0 is None:raise ArithmeticError("failed actual common initial metric")
                    op,area,shear=extrema(fun(p,xx,qq,t),g0)
                    r[tag]=dict(whole_Gram=float(np.max(op)),whole_relative_area_error=float(np.max(area)),
                                whole_log_anisotropy=float(np.max(shear)))
                    for k,z in (("Gram",op),("relative_area",area),("log_anisotropy",shear)):add(tag+"_"+k,z,t)
                    if tag=="final" and t:r["continuous_degree_one_map"]=w.rolling_map(side,t).facts
                except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:
                    failures.append(dict(where=tag+" actual whole metrics",phase=t,message=str(exc)))
        out[name]=dict(requested_phases=len(phases),actual_rolling_directions_returned=2*sum("raw_rolling" in r for r in rows),
                actual_final_Gram_phases=sum("final" in r for r in rows),actual_positive_area_roots=sum("physical_root" in r for r in rows),
                rows=rows,extrema=largest,failures=failures)
    return dict(**out,world_area_targets=w.base.targets,
         continuum_double_primitive_and_repair_Gram_bound=None,whole_embedding_and_reach_verified=None,
         scope="Complete fixed-source marked rolling gives a single measured curvature two-form. A rationally degree-one fitted map produces the actual final two-jet at all materials. No continuous physical tolerance follows from the quadrature samples.")

def measure(w,phases,nx,nq):
    r=previous.measure(w,phases,nx,nq)
    z=getattr(w,"stored_rolling",None)
    r["physical_curvature_rolling"]=z if z is not None else rolling_facts(w,phases,nx,nq)
    return r

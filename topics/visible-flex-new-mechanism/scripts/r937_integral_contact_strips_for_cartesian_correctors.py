"""Short same-side contact strips used for a true constrained spatial update."""
import numpy as np

from r937_physical_cartesian_derivatives_along_the_entire_short_contact_segment import collect,support
from r937_repair_the_verified_ordered_pairs_on_the_actual_twenty_step_shape import centres
from r937_tangent_and_second_form_correction_on_the_six_accepted_shape import Local,Dense,rows
from r937_actual_fixed_target_and_whole_shell_principal_steps import target


def trace_centres(parent,d,critical):
    preliminary=centres(d,critical)
    chosen=Local(parent,preliminary)
    _,meta=collect(parent,chosen,d,critical)
    return support(meta,d)+preliminary


def physical_rows(parent,f,d,critical):
    group,meta=collect(parent,f,d,critical)
    if not meta:return group,meta,[]
    sites=[]
    for v in meta:
        i,j=v['source'],v['target'];dt=d.t[j]-d.t[i];dp=(d.p[j]-d.p[i]+np.pi)%(2*np.pi)-np.pi
        for k in range(17):
            u=k/16;t=d.t[i]+u*dt;p=(d.p[i]+u*dp)%(2*np.pi)
            for shift in (0.,-.015625,.015625,-.03125,.03125):
                sites.append((t,(p+shift)%(2*np.pi)))
        sites.append(tuple(v['peak_label']))
    labs=np.unique(np.asarray(sites),axis=0);t,p=labs.T;y=parent.field(t,p)
    ut,ix=np.unique(t,return_inverse=True);target_data=tuple(a[ix] for a in target(ut,np.zeros(3)))
    extra=Dense((t,p),y,target_data,d.r)
    k=np.unravel_index(np.argmax(abs(extra.k)),extra.k.shape)
    localstats=dict(eta=extra.stats['eta'],curvature=extra.stats['curvature'],
        worst_label=list(map(float,labs[k[0]])),worst_direction=extra.v[k[0],:,k[1]].tolist(),total_points=len(t))
    # Only the matching target and true curvature from the added neighbourhood
    # supplement the full survey. The full survey still owns the whole pair test.
    for name,val,J in rows(f,extra):
        if name in ('gram','dense_curvature'):group.append((name,val,J))
    return group,meta,(labs,localstats,target_data,y)


def recheck_trace(cand,cc,d,meta):
    """Evaluate the winning physical shape itself at every current trace quadrature point."""
    from r937_physical_cartesian_derivatives_along_the_entire_short_contact_segment import sample_trace
    # These calls use the new field both at source and interior. Source normals
    # and signs are recomputed on the candidate, including any updated radius.
    result=[]
    for v in meta:
        z=sample_trace(cand,cc,d,v['source'],v['target'],v['sign'])
        if z is not None:result.append(dict(source=v['source'],target=v['target'],sign=v['sign'],
            least=float(np.min(z['cost'])),endpoint=z['normalized_endpoint'],gauss8=z['gauss8_integral']))
    return result

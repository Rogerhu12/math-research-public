"""Use the archived actual prefix jets to resolve the final signed curvature on fixed rays."""
from pathlib import Path
import json
import numpy as np
import r940_modify_the_original_spindle_graph_coefficients_that_generate_the_measured_transition_peaks_and_replay_all_later_physical_fields as registered
import r940_resolve_the_final_principal_curvature_into_measured_contributions_from_the_original_parameter_preserving_spindle_deformations as rays
import r940_recover_the_incident_surface_jet_of_a_verified_parameter_independent_spindle_ambient_block_by_three_affine_test_planes as ambient


def source_report(j,M,src,out):
    t=M.ts[j];node=M.parent;nodes=[]
    while len(nodes)<16:
        nodes.append(node);node=node.parent
    with np.load(src/f'earliest-measured-physical-ancestors-of-global-area-curvature-peaks-{j}.npz') as f:
        W={i:f[f'prefix_{i}_W'] for i in range(16) if f'prefix_{i}_W' in f}
        N={i:f[f'prefix_{i}_N'] for i in W}
        uv=f['UV'];target=f['world'];target_K=f['final_K']
    end=-1
    for i in range(16):
        if i not in W:break
        end=i
    if end<3:raise ArithmeticError('No consecutive registered Cartesian two-jets through the active graph levels')
    # The source definitions of stages 0,...,14 are physical deformations.
    # The evaluation also checks that all three material input planes give
    # identical spatial first jets, and checks both physical Hessian diagonals.
    stream=rays.CurvatureHistory(W[end],N[end])
    boundaries=[]
    for i in range(end-1,-1,-1):
        try:
            block=ambient.AmbientBlock(nodes[i],t,registered.full.base.core)
            stream.step(str(i)+':'+block.name,block.apply,W[i],N[i])
        except (ValueError,ArithmeticError) as err:
            if i<=2:raise
            # A failed spatial comparison at an earlier optional stage closes
            # off that portion of the decomposition. Start anew from its actual
            # measured output, retaining all remaining later verified blocks.
            boundaries.append(dict(index=i,module=type(nodes[i]).__module__,reason=str(err)))
            end=i;stream=rays.CurvatureHistory(W[i],N[i])
    ops,_=M.layers(t)
    for group,(fields,height) in enumerate(ops):
        for i,(field,c) in enumerate(fields):
            apply=lambda w,field=field,c=c:field.apply(w,c)
            nw=apply(stream.W)
            _,nn=field.move(stream.W[0],stream.N,c)
            stream.step('contact '+str(group)+'/'+str(i)+' '+field.kind,apply,nw,nn)
        if height:
            def axial(w):return registered.full.height(w,height)
            nw=axial(stream.W)
            h=registered.full.base.old.initial.axial.profile(stream.W[0,:,2],.25,.67)[0]
            nn=stream.N.copy();nn[:,2]/=1.+height*h;nn/=np.linalg.norm(nn,axis=1)[:,None]
            stream.step('axial '+str(group),axial,nw,nn)
    vals=stream.result()
    relative=float((abs(stream.W-target)/(1+abs(target))).max())
    # Different inherited surface charts may store the opposite normal.
    k=vals['principal_values'];rev=-k[:,::-1]
    align=np.max(abs(k-target_K),axis=1)<=np.max(abs(rev-target_K),axis=1)
    target_error=float(np.max(np.minimum(np.max(abs(k-target_K),axis=1),np.max(abs(rev-target_K),axis=1))))
    if relative>4e-8 or target_error>4e-7:raise ArithmeticError(('Archived material values did not return',relative,target_error))
    names=vals['names'];parts=vals['contributions']
    rows=[]
    for a in range(len(uv)):
        b=int(abs(target_K[a]).argmax())
        r=b if align[a] else 1-b
        sign=1. if align[a] else -1.
        col=sign*parts[:,a,r];signed=np.sign(target_K[a,b])*col
        sources=np.argsort(signed[1:])[::-1][:6]+1
        rows.append(dict(uv=uv[a].tolist(),final_curvature=float(target_K[a,b]),incoming_contribution=float(col[0]),
                         signed_largest_sources=[dict(block=names[i],contribution=float(col[i])) for i in sources]))
    np.savez_compressed(out/f'final-principal-ray-curvature-contributions-on-global-area-points-{j}.npz',
                        coordinates=uv,recorded_final_curvature=target_K,normal_agrees=align,names=np.array(names),
                        principal_values=vals['principal_values'],rays=vals['rays'],contributions=parts)
    report=dict(index=j,points=len(uv),blocks=len(names)-1,oldest_complete_prefix=end,omitted_earlier_boundaries=boundaries,maximum_relative_jet_error=relative,
                signed_spectrum_error=target_error,scalar_closing_error=vals['closing_error'],witnesses=rows,audits=vals['audits'])
    (out/f'final-principal-ray-physical-ancestry-{j}.json').write_text(json.dumps(report,allow_nan=False))
    return report

"""Price the actual tube conditions on the previously unchecked peak-improving physical returns."""
from pathlib import Path
import json
import numpy as np
from flint import arb,ctx
from actual_whole_ruled_torus_step import PhysicalParent
from actual_integrable_bent_cylinder_torus_step import unique_rows,points,sample_disks,designs,support_table,apply,context_at
from integrable_rotating_cylinder_world import physical_jets
from finite_cylindrical_world_cones import shape
from constant_area_parallel_repair import report


def main():
    ctx.prec=175
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    bank=PhysicalParent(p)
    if bank.index is not None:raise ArithmeticError('the prior cylindrical stage already accepted a world')
    a=json.loads((p/'full_world_shape_and_tensor_window_for_rotating_integrable_material_cylinders_on_the_registered_torus.json').read_text())
    f=np.load(p/'compact_bent_cylinder_world_and_its_one_per_gain_time_independent_material_tensor.npz')
    if a['physical_selection'] is not None or a['curvature_and_directed_secants'] or str(f['parent'])!=a['parent']:
        raise ArithmeticError('requires the original unchecked held improvements')
    C=f['coefficients']/int(f['denominator']);caps=a['endpoint_bounds']
    peaks=np.max(a['metric_sides'],axis=1);fixed=np.asarray(a['original_target_peak']);H=a['period'];rms=a['rms']
    eligible=[i for i in range(1,len(C)) if peaks[i]<peaks[0]-1e-7 and H[i] is not None and H[i][0]<H[0][0] and H[i][1]<=H[0][1]
              and min(map(arb,caps[i]['signed']))>arb(3)/10 and arb(caps[i]['image'])>0 and np.max(abs(C[i]))>0]
    table=dict()
    for i in [0,*eligible]:
        table[i]=dict(peak=float(peaks[i]),original_peak=float(fixed[i]),rms=rms[i],target_H=H[i][0],period_span=H[i][1],geometry=[],where=[],bounds=caps[i])
    if eligible:
        g=bank.g;ts=bank.ts
        geo=unique_rows(np.vstack((points((39,45),.537),points((49,57),.713),sample_disks(bank.patches,34),g['q'][::3])))
        near=np.vstack([z.center+z.ell*np.stack((np.cos(np.arange(29)*2*np.pi/29),np.sin(np.arange(29)*2*np.pi/29)),axis=1)*r for z in bank.patches for r in (.02,.17,.35,.53,.75,.87,.97)])
        geo=unique_rows(np.vstack((geo,near%1)));loc=support_table(bank.patches,geo)
        times=np.unique(np.r_[f['period_time'],ts,(np.arange(67)+.673)/67])
        maximum={i:np.zeros(4) for i in table};where={i:np.zeros((4,3)) for i in table};failure={}
        for t in times:
            ctxmat=context_at(g,ts,t,bank.layers)
            Y=physical_jets(bank.K,ts,t,ctxmat,geo,bank.area_basis)
            design=designs(bank.patches,t,loc)
            for i in table:
                if i in failure:continue
                Z=apply(Y,design,C[i]);r=float(arb(caps[i]['initial_diameter']).upper())/10
                try:k=shape(Z,g['fun'],r)[0]
                except (ArithmeticError,np.linalg.LinAlgError) as exc:
                    if i==0:raise
                    failure[i]=[float(t),str(exc)];continue
                if not np.isfinite(k).all():
                    if i==0:raise ArithmeticError('nonfinite parent geometry')
                    failure[i]=[float(t),'nonfinite two-foot and focal evaluation'];continue
                for j in range(4):
                    index=int(k[:,j].argmax())
                    if k[index,j]>maximum[i][j]:
                        maximum[i][j]=k[index,j];where[i][j]=[t,*geo[index]]
                if i and maximum[i].max()>=1:
                    failure[i]=[float(t),'sampled geometric threshold',float(maximum[i].max())]
        for i,v in table.items():v.update(geometry=maximum[i].tolist(),where=where[i].tolist(),failure=failure.get(i))
        qualified=[i for i in eligible if i not in failure and maximum[i].max()<1]
        counts=[len(times),len(geo)]
    else:qualified=[];counts=[0,0]
    # Prefer a strict decrease against the same target when there is one.
    fixed_ok=[i for i in qualified if fixed[i]<fixed[0]-1e-7]
    sel=min(fixed_ok or qualified,key=lambda i:(fixed[i] if fixed_ok else peaks[i],peaks[i])) if qualified else None
    bound=json.loads((p/'bound_complete_physical_parent.json').read_text())
    rec=dict(origin=48465574886,source_binding=bound,raw_parent=a['parent'],eligible=eligible,qualified=qualified,sites=counts,
             physical_selection=sel,metric_type=('unchanged_frozen_product' if fixed_ok else 'one_static_tensor_with_the_common_increment'),
             original_peak_all=fixed.tolist(),metric_peak_all=peaks.tolist(),actual=table)
    report(out,'previously_unchecked_true_cylindrical_geometry_at_every_eligible_metric_peak_gain.json',rec)
    print('actual finite shape price and witness at every eligible full-tensor peak gain',rec,flush=True)

if __name__=='__main__':main()

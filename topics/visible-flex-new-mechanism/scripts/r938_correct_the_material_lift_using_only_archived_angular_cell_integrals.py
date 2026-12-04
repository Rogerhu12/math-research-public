"""Correct only the periodic centering of archived source-cell primitives; no old quadrature is run."""
import json,sys,time
from pathlib import Path
import numpy as np
from r938_resolve_material_primitives_on_every_saved_world_longitude_source_cell import (
    Shear,TAU,arrays,verify,archive,plain,world_values,norm)
from r938_intersect_all_material_angle_gram_intervals_for_one_free_meridian_speed import ratio_minimum

def main():
    cfg=json.loads(Path(sys.argv[1]).read_bytes());tmp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='entered',corrections=[],old_quadrature=0,old_uniform_FFT=0,
        old_LP=0,old_amplitudes=0,old_historical_physical_reads=0)
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-start;p=out/'summary.tmp'
        p.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');p.replace(out/'summary.json')
    save()
    try:
        for folder,key in [('framebase','frame_definition'),('periodic','hessian_frame')]:
            verify(tmp/folder/cfg[key]['name'],cfg[key])
        frame=Shear.load(tmp/'framebase'/cfg['frame_definition']['name'],tmp/'periodic'/cfg['hessian_frame']['name'])
        for group in cfg['paid_integral_groups']:
            y=group['y'];co=frame.base.coefficients(np.array([y]))[0]
            raw=frame.station(y,np.array([0.,TAU]),co)[1]
            old_period=float(raw[5,1]-raw[5,0])
            lifted=world_values(frame,y,np.array([0.,TAU]),co)['U'];new_period=float(lifted[1]-lifted[0])
            # Independent nonperiodic primitive of the positive density at both endpoints.
            value=(frame.base.h.primitive(np.array([0.,TAU]))-frame.base.h.zero)@co[4]
            W=frame.functions(co,y)[0];control=frame.control.reshape(len(W),-1);coef=W@control
            direct_period=float(value[1]-value[0]+(np.sin(TAU*frame.modes)-np.sin(0.*frame.modes))@coef)
            row=dict(y=y,old_wrapped_period=old_period,lifted_period=new_period,
                unwrapped_density_period=direct_period,lift_density_disagreement=abs(new_period-direct_period),
                material_degree_one_error=abs(direct_period-TAU),levels=[])
            doc['corrections'].append(row);save();levels=[]
            for order,obj in zip(cfg['world_angle_orders'],group['objects'],strict=True):
                path=tmp/'paid'/obj['name'];verify(path,obj);data=arrays(path)
                total=data['source_prefix'][-1];delta=(new_period-old_period)*total/TAU
                parts=np.split(delta,3)
                data['J']-=parts[0];data['C']-=parts[1];data['A']-=parts[2]
                data['source_center']+=delta;data['V']=data['meanT'][None,:]-co[1]*data['J']
                data['material_period']=np.array(new_period);data['t']=np.array(co[1])
                data['uncorrected_source_sha256']=np.array(obj['sha256'])
                read=dict(order=order,source=obj,centering_correction_norms=list(map(float,norm(delta.reshape(3,3)))),
                    frame_identity_residual=float(np.max(norm(data['A']-(data['meanT'][None,:]-data['physical_T']-co[1]*data['J'])))))
                if order==cfg['world_angle_orders'][-1]:
                    read['all_speed_gram']=ratio_minimum(data['V'],data['C'],data['physical_e'],cfg['ratio_bisections'])
                    read['all_speed_gram']['worst_u']=float(data['u'][read['all_speed_gram']['worst_angle_index']])
                read['whole_functions']=archive(out,'lift-corrected-'+str(group['radial_index'])+'-'+str(order),**data)
                row['levels'].append(read);levels.append(data);save()
            a,b=levels
            row['corrected_order_comparison']={k:float(np.max(norm(a[k]-b[k]))) for k in ('J','C','A','meanT')}
            save()
        doc['status']='complete_lift_correction_using_only_paid_cell_integrals'
        doc['scope']='The source-cell quadratures are decoded, not recomputed. The periodic helper omitted one full turn at Theta=2pi. '
        doc['scope']+='Only the zero-mean centers and their consequent V,C Gram lines change, by the stored period integrals. '
        doc['scope']+='The new read compares the lifted endpoint against the nonperiodic density primitive. '
        doc['scope']+='Binary64 integral agreement and scalar feasibility are not interval enclosures of the continuous field.'
    finally:
        save();print('LIFT_CORRECTED_PRIMITIVE_RESULT',json.dumps(plain(doc),allow_nan=False),flush=True)
if __name__=='__main__':main()

"""Recover the two stored native layouts and test the hard boundary, with no new surface evolution."""
import hashlib,json,sys,time,traceback
from pathlib import Path
from fractions import Fraction
import numpy as np
import r938_test_the_full_circle_of_finite_material_rotations_using_both_physical_rim_centers as op


def info(path):
    with path.open('rb') as f:sha=hashlib.file_digest(f,'sha256').hexdigest()
    return dict(name=path.name,bytes=path.stat().st_size,sha256=sha)
def main():
    cfg=json.loads(Path(sys.argv[1]).read_bytes());tmp,out=map(Path,sys.argv[2:4]);o=cfg['all_phases'];out.mkdir(exist_ok=True)
    start=time.perf_counter_ns()
    doc=dict(status='entered',old_Cayley_reads=0,old_infinitesimal_flux_reads=0,old_core_support_scans=0,old_ruler_developments=0,
             old_metric_programs=0,old_spatial_fits=0,levels=[])
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start;p=out/'partial.tmp';p.write_text(json.dumps(doc,allow_nan=False)+'\n');p.replace(out/'summary.json')
    try:
        save()
        for rec in cfg['input_objects'].values():
            path=tmp/rec['name']
            if info(path)!=rec:raise ValueError('Changed native hard rim '+str(path))
            with np.load(path,allow_pickle=False) as d:
                n=len(d['u']);u=d['u'];j=d['j'];S,z=op.load_ring(d);q=S(op.TAU*np.arange(n)/n)
                row=dict(native_angles=n,source=rec);doc['levels'].append(row);save()
                scan,extra=op.correlated(q,o['oversample']);row['all_phase_raw_correlation']=scan
                P,v=float(d['P']),float(d['v']);row['rotational_reference_native']=op.reference(z,j,P,v)
                row['rotational_reference_uniform_check']=op.reference(q,1.,P,v)
                phases=np.unique(np.r_[np.pi*np.array(o['fractions_of_pi']),extra])
                row['independent_twojet_material_integrals']=[op.direct(S,u,j,z,h) for h in phases]
                quarter=next(p for p in row['independent_twojet_material_integrals'] if abs(p['phase']-np.pi/2)<1e-13)
                row['quarter_raw_vs_original_register']=float(quarter['independent_max']-scan['quarter_bracket'][0])
                save();print('FINITE_KILLING_PHASE_RAW',json.dumps(dict(n=n,quarter=quarter,reference=row['rotational_reference_native'],all_phase=scan)),flush=True)
                ints,coeff,model=op.dyadic_model(q,o['bits']);row['even_finite_model']=model
                defn=out/('finite-registered-hard-two-jet-series-'+str(n)+'.npz')
                np.savez_compressed(defn,fourier=ints,scale_bits=o['bits'],P=P,v=v,pinned_source=rec['sha256'],
                    columns=np.array(['Xx','Xy','Xz','Tx','Ty','Tz','ex','ey','ez','Pell','Pm']),
                    imaginary_columns=np.array([1,4,6,8,10]),material_angle_start=0.)
                model['complete_function']=info(defn);model['endpoint_polynomials']=[]
                for side,c in enumerate(coeff):
                    dd=[]
                    for degree,depth in o['bernstein']:
                        b=op.polynomial_box(c,1<<(3*o['bits']),degree,depth);dd.append(b)
                        if b['rigorous_sign_for_stored_polynomial']<0:break
                    model['endpoint_polynomials'].append(dict(side=side,checks=dd))
                checks=[k['checks'][-1] for k in model['endpoint_polynomials']]
                model['strictly_negative_for_all_nontrivial_real_phases']=all(r['rigorous_sign_for_stored_polynomial']<0 for r in checks)
                # Scale the phase polynomial by 4*2*pi only to display comparable physical units.
                model['uniform_upper_after_dividing_by_one_minus_cos_double_phase']=4*op.TAU*max(r['upper_over_4tau'] for r in checks)
                model['quarter_nearest_model_hull_upper']=8*op.TAU*max(r['quarter_over_4tau'] for r in checks)
                print('FINITE_KILLING_PHASE_ENCLOSURE',json.dumps(dict(n=n,strict=model['strictly_negative_for_all_nontrivial_real_phases'],
                   upper=model['uniform_upper_after_dividing_by_one_minus_cos_double_phase'],quarter=model['quarter_nearest_model_hull_upper'],
                   derivative_parity_errors=model['uniform_input_parity_projection_error'],object=model['complete_function'])),flush=True);save()
        doc.update(status='complete',scope='The raw correlations and direct rotated two-jet integrals use the saved finite ruler in original material labels. '
            'The exact integer bounds apply to every real phase and every independent hull origin of the explicitly archived mirror-projected dyadic two-jet series. '
            'They do not bound the original smooth shoulder or the projection error of the native finite representation. The ordinary rotational comparison uses the same rim and no receiving cap.');save()
    except BaseException as e:
        doc.update(status='partial',error=repr(e),traceback=traceback.format_exc());save();raise
    finally:
        print('FINITE_KILLING_PHASE_RESULT',json.dumps(doc,allow_nan=False),flush=True)
if __name__=='__main__':main()

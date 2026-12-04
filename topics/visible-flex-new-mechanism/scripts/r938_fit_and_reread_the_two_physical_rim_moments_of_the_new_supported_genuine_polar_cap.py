"""Test complete positive height foliations against the two physical rim moments of the new supported cap."""
import hashlib,json,sys,time,traceback
from pathlib import Path
import numpy as np
import r938_select_the_meridian_area_weight_from_a_complete_positive_gauss_foliation_and_two_spatial_rim_moments as rad


def info(path):
    with path.open('rb') as f:h=hashlib.file_digest(f,'sha256').hexdigest()
    return dict(name=path.name,bytes=path.stat().st_size,sha256=h)
def main():
    cfg=json.loads(Path(sys.argv[1]).read_bytes());tmp,out=map(Path,sys.argv[2:4]);o=cfg['moments'];out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='entered',old_evolutions=0,old_positive_cap_searches=0,old_reference_shapes=0,
        old_Herglotz_reads=0,new_primary_lp=0,new_secondary_lp=0,profiles=[])
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start;p=out/'partial.tmp';p.write_text(json.dumps(doc,allow_nan=False)+'\n');p.replace(out/'summary.json')
    try:
        data={};save()
        for key,rec in cfg['input_objects'].items():
            path=tmp/rec['name']
            if info(path)!=rec:raise ValueError('Changed input '+key)
            with np.load(path,allow_pickle=False) as f:data[key]={k:f[k] for k in f.files}
        native,core,state,left=(data[k] for k in ('native','cap','state','left'))
        if len(native['u'])!=16384 or len(state['rho'])!=16384 or core['six_physical_jets'].shape!=(6,9,393,3):raise ValueError('Changed hard rim layouts')
        if abs(float(core['S'])-o['S'])>1e-14 or abs(float(core['H'])-1.20)>1e-14:raise ValueError('Changed core selection')
        ends=rad.hard_rims(native,core,state,left);a,b=ends
        def hdr(q):
            return {k:(v.tolist() if isinstance(v,np.ndarray) else v) for k,v in q.items() if k not in ('f','j')}
        doc['hard']=[hdr(q) for q in ends]
        doc['circumference_moment']=(a['P']**2-b['P']**2)/2
        doc['spatial_area_moment']=(a['area']-b['area']).tolist()
        doc['difference_of_horizontal_isoperimetric_deficits']=rad.TAU*(doc['circumference_moment']-doc['spatial_area_moment'][2])
        print('NEW_CORE_TRUE_RIM_MOMENTS',json.dumps({k:doc[k] for k in ('hard','circumference_moment','spatial_area_moment','difference_of_horizontal_isoperimetric_deficits')}),flush=True);save()
        selected=None;score=None
        for i,params in enumerate(o['families']):
            p=dict(case=i,parameters=params);doc['profiles'].append(p);save()
            try:
                G=rad.PositiveGraph(ends,o['angle_controls'],*params)
                C=rad.AreaClock(G,o['S'],o['clock_spans'],o['work_radial'],o['work_angular'],o['B'],o['diameter_upper'])
                p.update(height_mean_shifts=G.shifts,hard_interpolation_errors=G.cubic_endpoint_error,
                         minimum_bernstein_increment=float(np.min(np.diff(G.H,axis=1))),attempts=[])
                for gate in (True,False):
                    report,c=C.solve(o['coefficient_upper'],gate);p['attempts'].append(report)
                    doc['new_primary_lp']+=1;doc['new_secondary_lp']+=int('secondary_lp' in report)
                    if c is not None:break
                if c is not None:
                    l=abs(report['area_defect']);passed=report['angular_gate'] and l<=o['area_tolerance']
                    rank=(int(not passed),l+max(0.,-report['minimum_sampled_angular_budget']),l)
                    p.update(status='selected_clock_tested',work_radius_and_area_and_angular=bool(passed))
                    if score is None or rank<score:
                        score=rank;selected=i,G,C,c
                else:p['status']='no_clock_in_positive_control_box'
            except (ValueError,FloatingPointError,ArithmeticError) as e:p.update(status='ineligible',reason=str(e))
            print('NEW_CORE_AREA_CLOCK_CASE',json.dumps(dict(case=i,parameters=params,status=p['status'],attempts=p.get('attempts',[]))),flush=True);save()
        if selected is not None:
            i,G,C,c=selected;doc['selected_case']=i
            f=out/'selected-positive-gauss-height-and-meridian-area-clock.npz'
            np.savez_compressed(f,height_controls=G.H,mean_controls=G.mean,clock_knots=C.knots,clock_coefficients=c,
                new_core=cfg['input_objects']['cap']['sha256'],native=cfg['input_objects']['native']['sha256'],
                S=C.S,B=C.B,hard_t=np.array([a['t'],b['t']]),hard_P=np.array([a['P'],b['P']]),
                hard_phase=np.array([[q['c'],q['phase']] for q in ends]),chosen_parameters=np.asarray(o['families'][i]),
                stop=C.stop,collar_start=.925,phase_adjustments=np.asarray(rad.phase_parameters(G)))
            doc['selected_object']=info(f);doc['independent_reads']=[];save()
            for nr,nu in o['independent']:
                row=rad.measure(C,c,nr,nu);doc['independent_reads'].append(row);print('NEW_CORE_AREA_CLOCK_HELD',json.dumps({k:v for k,v in row.items() if k!='radial_profile'}),flush=True);save()
        doc.update(status='complete',scope='The complete positive graphs and meters use explicit radial Bernstein and periodic angular cubic coefficients. '
          'The hard spatial area comes from the finite native shoulder and new analytic-core formula sampled on its independent uniform arc layout. '
          'Positive radial/angle controls are structural. All numerical LP, area, curvature-flux, normal-speed, frame period and center-height diagnostics have the indicated finite quadrature scope. '
          'The two original end Gauss heights and densities have explicit smoothing errors. A failed clock or tested foliation leaves other metrics and foliations open. '
          'No spatial fit or whole-surface normal-tube verification is claimed.');save()
    except BaseException as e:
        doc.update(status='partial',error=repr(e),traceback=traceback.format_exc());save();raise
    finally:print('NEW_CORE_AREA_CLOCK_FINAL',json.dumps({k:doc[k] for k in ('status','new_primary_lp','new_secondary_lp','selected_case','selected_object','inner_ns') if k in doc}),flush=True)
if __name__=='__main__':main()

"""Reweight the 25 signed .6-mm F90 path segments at five thicknesses, without reoptimizing."""
import argparse
import csv
import gzip
import hashlib
import json
from pathlib import Path
import numpy as np
import amplitude_feasible_path_4f20805d as feasible


def sha(data):
    return hashlib.sha256(data).hexdigest()


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--source',type=Path,required=True,help='full successful F90 JSON or its lossless gzip')
    p.add_argument('--out',type=Path,required=True)
    a=p.parse_args()
    source=a.source.read_bytes()
    raw=gzip.decompress(source) if a.source.suffix=='.gz' else source
    baseline=json.loads(raw)
    parent=baseline['source']
    reader_sha=sha(Path(feasible.__file__).read_bytes())
    if not baseline['complete'] or parent['reader_provenance']['script_sha256']['amplitude_feasible_path_4f20805d.py']!=reader_sha:
        raise ValueError('Use the same completed fixed-field path and verdict implementation')
    if len(parent['states'])!=25 or [l['grid'] for l in baseline['levels']]!=[[48,128,0],[96,256,0]]:
        raise ValueError('Expected 25 signed fields at both integration levels')
    original_h=.6
    bending=parent['source_F90_bending_J']
    membrane=parent['source_F90_total_J']-bending
    results=[]
    table=[]
    for h in [.1,.2,.4,.6,.8]:
        ratio=h/original_h
        powers=np.array([ratio,ratio**3,ratio,ratio**3])
        reference=membrane*ratio+bending*ratio**3
        levels=[]
        small=[]
        for native in baseline['levels']:
            values=np.array(native['segment_samples'])*powers
            bound=np.array(native['absolute_d2E_dt2_bound_J'])*max(ratio,ratio**3)
            quant={**native,'segment_samples':values.tolist(),'absolute_d2E_dt2_bound_J':bound.tolist(),
                   'temporal':[feasible.reduced(values,bound,n) for n in (8,16)]}
            levels.append(quant)
            temp=quant['temporal'][-1]
            seg=temp['segment_summary']
            own=temp['starting_F90_J']
            full=seg[0]['E_end_J']
            whole_lower=temp['sampled_max_J']
            whole_upper=temp['upper_max_on_quadrature_J']
            remaining_lower=max(float((v[:,0]+v[:,1]).max()) for v in values[1:])
            remaining_upper=max(v['max_upper_J'] for v in seg[1:])
            row=dict(h_mm=h,nr=native['grid'][0],nt=native['grid'][1],reference_F90_J=reference,
                     grid_F90_J=own,full_C_endpoint_J=full,C0_endpoint_J=seg[-1]['E_end_J'],
                     sampled_max_J=whole_lower,continuous_upper_J=whole_upper,sampled_rise_own_J=whole_lower-own,
                     upper_rise_own_J=whole_upper-own,upper_minus_reference_J=whole_upper-reference,
                     remaining_24_sampled_max_J=remaining_lower,remaining_24_upper_J=remaining_upper,
                     remaining_24_sampled_minus_full_J=remaining_lower-full,
                     remaining_24_upper_minus_full_J=remaining_upper-full,
                     nonincreasing_intervals=temp['intervals_certified_nonincreasing_on_quadrature'],
                     intervals=temp['interval_count'])
            small.append(row)
            table.append(row)
        v=feasible.verdict(levels,reference)
        if h==original_h and v!=baseline['comparison']:
            raise ValueError('Original h=.6 verdict did not reproduce')
        results.append(dict(h_mm=h,membrane_multiplier=ratio,bending_multiplier=ratio**3,
            curvature_bound_multiplier=max(ratio,ratio**3),levels=small,
            pointwise_spatial_2pct=v['adjacent_all_quantities_pointwise_spatial_2pct'],
            energy_and_upper_spatial_2pct=v['energy_and_continuous_t_envelope_spatial_2pct'],
            energy_and_upper_temporal_2pct=v['energy_and_continuous_t_envelope_temporal_2pct'],
            raw_upper_below_reference=v['raw_upper_at_or_below_reference_on_both_levels'],
            reference_test_passed=v['feasible_path_reference_test_passed'],
            no_rise_above_own_F90_on_both_finite_levels=v['no_rise_above_own_F90_on_both_finite_levels'],
            zero_rise_supported=v['zero_rise_supported_on_both_finite_levels']))
    name='F90_same_fields_thickness_4f20805d'
    a.out.mkdir(parents=True,exist_ok=True)
    dest=a.out/(name+'.csv')
    with dest.open('w',newline='') as stream:
        writer=csv.DictWriter(stream,fieldnames=table[0].keys(),lineterminator='\n')
        writer.writeheader()
        writer.writerows(table)
    report=dict(schema='q151-fixed-F90-path-thickness-v1',source_sha256=sha(raw),
        source_signature=parent['source_signature'],parent_run_receipt_sha256=parent['source_run_receipt_sha256'],
        reader_sha256=reader_sha,postprocessor_sha256=sha(Path(__file__).read_bytes()),
        original_h_mm=original_h,prescribed_reference_membrane_J=membrane,prescribed_reference_bending_J=bending,
        csv_sha256=sha(dest.read_bytes()),thicknesses=results,
        scope='The identical true F90 and 25 piecewise Cartesian mid-surface fields are used at every thickness. At fixed fields membrane energy and its t derivative scale by r, bending energy and its derivative by r cubed. Both terms in the original absolute second-derivative bound are nonnegative, so their sum multiplied by max(r,r cubed) bounds the reweighted curvature. This conservative bound applies to these quadrature integrals along this one path. An observed rise is not a lower bound on the barrier of other possible paths; no new equilibrium or thickness-specific stability is inferred.')
    (a.out/(name+'.json')).write_text(json.dumps(report,indent=2,allow_nan=False)+'\n')


if __name__=='__main__':
    main()

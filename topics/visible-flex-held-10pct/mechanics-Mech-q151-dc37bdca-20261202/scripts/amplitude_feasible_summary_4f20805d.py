"""Compact a completed F90 fixed-field path without rerunning the spatial integration."""
import argparse
import csv
import gzip
import hashlib
import json
from pathlib import Path


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--source',required=True,type=Path)
    p.add_argument('--resource',required=True,type=Path)
    p.add_argument('--out',required=True,type=Path)
    a=p.parse_args()
    raw=a.source.read_bytes()
    d=json.loads(raw)
    runtime=json.loads(a.resource.read_bytes())
    if not (d['complete'] and len(d['levels'])==2 and runtime['exit_code']==0):
        raise ValueError('Both spatial levels and the local resource receipt are required')
    a.out.mkdir(parents=True,exist_ok=True)
    name='F90_fixed_path_4f20805d'
    packed=gzip.compress(raw,mtime=0)
    (a.out/(name+'.json.gz')).write_bytes(packed)
    source=d['source']
    frozen=source['states']
    if len(frozen)!=25 or [e['index'] for e in frozen]!=list(range(25)):
        raise ValueError('Expected 25 consecutive fixed-C states')
    rows=[]
    levels=[]
    for level in d['levels']:
        times=level['t']
        if not (len(times)==17 and times[0]==0 and times[-1]==1 and len(level['segment_samples'])==25):
            raise ValueError('Expected both endpoints of each of the 25 segments')
        ls=level['temporal'][-1]
        segments=ls['segment_summary']
        end0=segments[0]['E_end_J']
        bound=max(r['max_upper_J'] for r in segments[1:])
        passed=sum(r['dE_dt_upper_J']<=0 for r in segments[1:])
        levels.append(dict(grid=level['grid'],source_F90_J=source['source_F90_total_J'],
            true_F90_on_grid_J=ls['starting_F90_J'],full_C_relaxed_J=end0,zero_C_endpoint_J=segments[-1]['E_end_J'],
            first_segment_upper_J=segments[0]['max_upper_J'],remaining_24_upper_J=bound,
            remaining_upper_minus_full_relaxed_J=bound-end0,remaining_segments_with_nonpositive_full_derivative_upper=passed,
            t8_certified_nonincreasing=level['temporal'][0]['intervals_certified_nonincreasing_on_quadrature'],
            t8_intervals=level['temporal'][0]['interval_count'],t16_certified_nonincreasing=ls['intervals_certified_nonincreasing_on_quadrature'],
            t16_intervals=ls['interval_count'],whole_upper_J=ls['upper_max_on_quadrature_J'],
            whole_upper_minus_accepted_F90_J=ls['upper_max_on_quadrature_J']-source['source_F90_total_J'],
            max_sampled_trough_to_later_peak_J=ls['sampled_largest_trough_to_later_peak_J'],
            minimum_area_ratio=min(level['min_area_ratio_per_segment']),minimum_radial_projection_mm=min(level['min_sampled_outward_radial_projection_mm_per_segment']),
            previous_25_endpoint_replay=level.get('replayed_previous_25_endpoint_components')))
        for i,seg in enumerate(segments):
            start,end=level['segment_samples'][i][0],level['segment_samples'][i][-1]
            rows.append(dict(nr=level['grid'][0],nt=level['grid'][1],order=level['grid'][2],segment=i,
                    source_sha256=sha(raw),start_C_mm=source['natural_C_mm'] if i==0 else frozen[i-1]['target_mm'],
                    end_C_mm=frozen[i]['target_mm'],start_state='prescribed_F90' if i==0 else frozen[i-1]['x_sha256'],
                    end_state=frozen[i]['x_sha256'],start_membrane_J=start[0],start_bending_J=start[1],
                    end_membrane_J=end[0],end_bending_J=end[1],**{k:v for k,v in seg.items() if k!='segment'}))
    low,high=d['levels']
    failures={}
    for i,(seg0,seg1) in enumerate(zip(low['segment_samples'],high['segment_samples'],strict=True)):
        for j,(r0,r1) in enumerate(zip(seg0,seg1,strict=True)):
            for field,u,v in zip(['membrane_J','bending_J','d_membrane_dt_J','d_bending_dt_J','total_J','d_total_dt_J'],
                                [*r0,r0[0]+r0[1],r0[2]+r0[3]],[*r1,r1[0]+r1[1],r1[2]+r1[3]],strict=True):
                obj=d['comparison']['spatial'][field]
                scale=max(abs(u),abs(v),obj['floor'])
                if abs(u-v)/scale>.02:
                    failures.setdefault(field,[]).append(dict(segment=i,t=low['t'][j],coarse=u,fine=v,
                            absolute_difference=abs(u-v),normalization=scale,relative_difference=abs(u-v)/scale))
    for field,records in failures.items():
        if len(records)!=d['comparison']['spatial'][field]['failed_count']:
            raise ValueError('Original spatial tests did not reproduce')
    table=a.out/(name+'_segments.csv')
    with table.open('w',newline='') as out:
        w=csv.DictWriter(out,fieldnames=rows[0].keys(),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
    checked={r['path']:r['sha256'] for level in d['levels'] for r in level['area_min_squared_npz']}
    for path,expected in checked.items():
        if sha((a.source.parent/path).read_bytes())!=expected:
            raise ValueError('Area-block digest differs: '+path)
    result=dict(schema='q151-fixed-F90-path-compact-4f20805d-v1',source_document_sha256=sha(raw),
            compressed_source_file=name+'.json.gz',compressed_source_sha256=sha(packed),
            segment_csv=table.name,segment_csv_sha256=sha(table.read_bytes()),small_source_script_sha256=sha(Path(__file__).read_bytes()),
            archive=source['source_archive'],parent_commit=source['source_revision'],parent_receipt_sha256=source['source_run_receipt_sha256'],
            parent_path_sha256=source['source_document_sha256'],parent_checkpoint_signature=source['source_signature'],
            reference=dict(file=source['reference_file'],sha256=source['reference_sha256'],F90_total_J=source['source_F90_total_J']),
            execution=runtime,reader=source['reader_provenance'],selected_inputs=len(frozen),
            identity=dict(F90_material_ring_CS_mm=source['true_F90_native_C_S_mm'],F90_frame_residual=source['true_F90_native_frame'],
                          F90_registration_min_eigen_mm2=source['true_F90_registration_min_eigen_mm2'],
                          maximum_fixed_C_residual_mm=max(abs(r['C_mm']-r['target_mm']) for r in frozen),
                          maximum_fixed_S_residual_mm=max(abs(r['S_mm']) for r in frozen),
                          maximum_native_projected_gradient=max(r['native_projected_inf'] for r in frozen)),
            levels=levels,comparison=d['comparison'],pointwise_spatial_failures=failures,
            area_blocks_verified=len(checked),scope='One continuous piecewise-affine field path at fixed h=.6 mm and two finite spatial quadratures. Segment zero connects two full-amplitude fields. Segments 1 through 24 decrease the prescribed amplitude. The archived states are reused without minimization. The area arrays are reproducible from the parent inputs; only their digests are included in the compressed result.')
    (a.out/(name+'_summary.json')).write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')


if __name__=='__main__':
    main()

"""Use the observed H150/.8 exterior peaks to load the exact 4107-coordinate field and extend its basis."""
import argparse
import json
from pathlib import Path
from types import SimpleNamespace

import numpy as np

import amplitude_measured_face_extrema_meridian_continuation_4f20805d as previous
import amplitude_two_shoulder_states_from_archived_native_grid_4f20805d as recovery

source, solve = previous.inputs, previous.relaxation
radial, require, signed = source.radial, source.require, source.signed
FIELD = 'H150_h080-a90-i00'


def location(base, request, run_files=None):
    producer = request['location_source']
    run, attempt, case, _, _ = producer['producer'].split('/')
    folder = (run_files or base)/'results'/'runs'/run/('extension-'+attempt+'-'+case)
    manifest = signed(folder,'run.json',producer['manifest_sha256'])
    plan = signed(base,*request['location_plan'])
    family, = plan['families']
    args = manifest['job']['args']
    require([str(manifest['run_id']),str(manifest['attempt']),manifest['case'],manifest['solver_step'],
             manifest['source_sha'],manifest['script_sha256']] == [run,attempt,case,'success',producer['source_sha'],producer['entry_sha256']]
            and request['location_plan']==[args[args.index('--plan')+1],args[args.index('--plan-sha')+1]]
            and family['selected']=={FIELD:['exterior']} and family['producer']==request['metric_owner'],
            'Different measured exterior profile or physical parent')
    members = manifest['outputs']
    def read(n):
        return signed(folder/'output',n,members[n]['sha256'])
    summary = read('summary.json')
    entry = summary['measured']['H150']
    profile = read(entry['document'])
    lift = read('H150/coordinate_replay.json')['corrected_embedding']
    field = profile['fields'][FIELD]
    require(summary['requested_families']==1 and entry['sha256']==members[entry['document']]['sha256']
            and entry['contract']==profile['contract'] and profile['source_blocks']==1110
            and profile['profile_sha256']==members['H150/panel_profiles.npz']['sha256']
            and field['points'][1]==family['point_sha256'][FIELD] and lift['source_x_sha256']==field['x'][1]
            and [lift['old_dimension'],lift['new_dimension']]==[4107,4173]
            and max(lift['six_jet_relative'])<=1e-9, 'Changed measured field, basis or source panels')
    face = profile['actual_fields_and_faces'][FIELD]['exterior']
    peaks = [*face['adjacent_surface_peaks'],face['pointwise_absolute_change_maximum']]
    for i,peak in enumerate(peaks):
        traces=[r for r in face['checks_on_both_equator_and_material_ring_traces'] if r['level']==i]
        require({(r['side'],r['trace']) for r in traces}=={(side,t) for side in (1,-1) for t in ('equator','material_ring')}
                and peak['value']==max(face['sampled_peaks'][i]['value'],*(r['value'] for r in traces)),
                'Incomplete material extrema')
    relative=abs(peaks[1]['value']-peaks[0]['value'])/peaks[1]['value']
    require(relative>.02 and all(v['chart']=='shoulder' for v in peaks) and
            all(abs(peak['q']-band['source_q'][2])<.0032 for peak,band in zip(peaks[1:],request['supports'],strict=True)),
            'New support centers miss the measured peak or pointwise change')
    return dict(field=FIELD,h_mm=.8,source=producer,old_new_dimensions=[3711,4107],control=field['held_control'],
                field_sha256=field['x'],point_sha256=field['points'],coarse_peak=peaks[0],fine_peak=peaks[1],
                fine_relative_peak_difference=relative,largest_pointwise_change=peaks[2],source_blocks=1110,
                profile_sha256=profile['profile_sha256'],coordinate_replay_sha256=members['H150/coordinate_replay.json']['sha256'])


def prepare(a, request, tmp):
    row = location(a.base,request)
    solve.write(a.out/'applied_exterior_location.json',row)
    owner=request['metric_owner']
    family,=signed(a.base,*request['location_plan'])['families']
    original=signed(a.base,*family['physical_plan'])
    recovery.install_grid(a,signed(a.base,*family['grid_envelope']),tmp)
    claim,subreg=source.docs(a,owner,['source.json','shoulder_only_reference.json'],tmp)
    preceding,=source.docs(a,original['field_owner'],['source.json'],tmp)
    require(claim['old_contract']==preceding['contract'],'Changed preceding physical space')
    wide,rules=source.wide_model(a,original,preceding)
    cfg=signed(a.base,*original['inserted_science_plan'])
    middle,space=source.inner.survey.inserted.build(wide,cfg['target_positive_band_knots'],cfg['maximum_knot_offset'])
    midreg,=source.docs(a,original['metric_owner'],['source.json'],tmp)
    source.check_basis(middle,space,midreg,rules)
    prototype,space=solve.border.appended(middle,original)
    source.check_basis(prototype,space,claim,rules)
    parent,ids,_,restricted=solve.shoulder_subset(prototype,original,{})
    require(parent.size==request['parent_dimension']==4107 and prototype.size==4173 and
            parent.size==subreg['coordinates'] and FIELD in subreg['field_labels'] and
            radial.digest(ids)==subreg['physical_indices_sha256'] and
            restricted['physical_parent_index_sha256']==subreg['basis']['physical_parent_index_sha256'] and
            [r['actual_q'] for r in restricted['bands']]==[r['actual_q'] for r in subreg['basis']['bands']],
            'Different shoulder-only principal subspace')
    arrays=source.matrix(a,request,prototype,rules,tmp)
    require(set(arrays)=={'membrane','bending'} and subreg['complete_source_reference']==request['metric_reference'],
            'Different natural reference')
    direct=None
    for key,weight in (('membrane',.8),('bending',.8**3)):
        saved=arrays.pop(key)[np.ix_(ids,ids)]
        require(radial.digest(saved)==subreg['component_sha256'][key],'Different retained physical unit matrix '+key)
        if direct is None:
            direct=weight*saved
        else:
            direct+=weight*saved
        del saved
    new,info=solve.border.appended(parent,request)
    model=source.paths.shared.geo.material(new,.8)
    require(model.size==4239 and model.parent.size==4107 and model.h==model.parent.h==.8,'Wrong material or basis')
    label='points/'+FIELD
    doc,=source.docs(a,owner,[label+'/result.json'],tmp)
    f=doc['actual_field']
    state=f['x_sha256']
    witness=label+'/states/'+state+'-witness.npz'
    files,entries=source.contents(a,owner,[label+'/progress.json',witness,f['member']],tmp)
    rec=signed(files[label+'/progress.json'].parent,'progress.json',entries[label+'/progress.json']['sha256'])
    require(entries[label+'/result.json']['sha256']==row['point_sha256'][1] and state==row['field_sha256'][1] and
            rec['contract']==doc['contract'] and rec['field']==f and rec['sample_witness']['file']==witness and
            rec['sample_witness']['sha256']==entries[witness]['sha256'] and
            entries[f['member']]['npy_raw_payload_sha256']['x.npy']==state and entries[f['member']]['sha256']==f['npz_sha256']
            and doc['control']==row['control'] and doc['h_mm']==.8 and all(doc['complete_and_retained_stationarity'].values()),
            'Different accepted 4107 field or controls')
    x=source.inputs.nested.checked_x(files[f['member']],state,rec['contract'])
    witness_root=files[witness].parents[len(Path(witness).parts)-1]
    source.paths.corrector.verify_witness(SimpleNamespace(out=witness_root),rec,model.parent,doc['control'],x)
    y,transfer=solve.border.mer.embed(model,x,doc['control']['degree'])
    point=dict(x=y,h=.8,row=doc['control'],document=doc,point=row['point_sha256'][1],
               transfer=[dict(parent_witness=rec['resume_six_jet_relative']),transfer])
    info.update(actual_retained_dimension=4107,metric_parent_dimension=4107,
                original_unit_principal_sha256=subreg['component_sha256'],original_principal_indices_sha256=radial.digest(ids))
    return model,rules,info,{FIELD:point},{'direct':direct},claim


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--base',type=Path,required=True)
    ap.add_argument('--plan',type=Path,required=True)
    ap.add_argument('--run-files',type=Path)
    ap.add_argument('--out',type=Path,required=True)
    a=ap.parse_args()
    rec=location(a.base,json.loads(a.plan.read_bytes()),a.run_files)
    a.out.write_text(json.dumps(rec,indent=2,allow_nan=False)+'\n')

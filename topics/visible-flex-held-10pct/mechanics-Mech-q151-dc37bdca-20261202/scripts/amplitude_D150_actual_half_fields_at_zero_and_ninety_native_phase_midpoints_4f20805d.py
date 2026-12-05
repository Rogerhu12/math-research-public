"""Read the D150 half fields at 0 and 90 degrees on their own refined material chart."""
import inspect
import json
import subprocess
from io import BytesIO
from pathlib import Path
from types import SimpleNamespace
from zipfile import ZipFile

import numpy as np
from scipy.linalg import qr

import amplitude_actual_i12_measured_material_corrections_4f20805d as diameter
import amplitude_half_fields_shared_material_midpoint_sources_4f20805d as shared

radial, require, native = diameter.radial, diameter.require, diameter.native
mid = shared.mid


def translated(function, changes, **extra):
    source = inspect.getsource(function)
    for old, new in changes:
        require(source.count(old) == 1, 'Changed registered function ' + function.__name__)
        source = source.replace(old, new)
    scope = dict(function.__globals__, **extra)
    exec(compile(source, function.__code__.co_filename, 'exec'), scope)
    return scope[function.__name__]


def accept_original(p, identity, result, archive):
    require(identity['total'] == 3009 and identity['fixed_amplitude_directions'] == 3001 and
            identity['contract'] == result['contract'] == p['original_contract'] and
            identity['roster'] == ['D150_h060-a%d-i12' % d for d in (0,30,45,60,90)] and
            identity['field_source'] == p['physical_producer'] and result['all_five_stationary'],
            'Different D150 reference or fixed half-field roster')
    h0 = identity['assembled_matrix']
    require(len(h0) == 64 and all(c in '0123456789abcdef' for c in h0), 'Missing D150 native metric identity')
    p['accepted_joint_matrix_sha256'] = h0
    p['old_identity'] = identity
    execution = json.loads(archive.read('mapped_execution.json'))
    require(execution['physical_family'] == 'D150' and
            execution['physical_plan_sha256'] == p['half_physical_plan'][1] and
            execution['actual_parent'] == p['actual_parent'], 'Different physical family or continuation')


def archive_fields(a,p,group,tmp):
    original = """require(identity['contract']==result['contract']==p['original_contract'] and
                identity['h_mm']==p['h_mm'] and identity['physical_dimension']==3009 and
                identity['fixed_amplitude_directions']==3001 and
                identity['joint_matrix_sha256']==p['accepted_joint_matrix_sha256'],'Different half-field reference')"""
    read = translated(shared.archive_fields, [
        (original,'accept_original(p, identity, result, z)'),
        ("key='H150_h%03d-a%d-i12'%(round(100*p['h_mm']),degree)", "key='D150_h060-a%d-i12'%degree"),
        ("row['stationary_at_both_rules']", "row['source_stationarity']")], accept_original=accept_original)
    return read(a,p,group,tmp)


def old_model(a,p,tmp):
    physical = shared.document(a,p['half_physical_plan'])
    setup = shared.document(a,physical['screen_plan'])
    require(setup['size']=='D150' and all(radial.sha(a.base/path)==value
            for path,value in {**physical['operators'],**setup['operators']}.items()),
            'Different D150 geometry or original constitutive source')
    shell,rules,(direct,other),(cm,cb),_,geometry = diameter.screen.geometry(a,setup,tmp)
    require(other is None and shell.h==shell.canonical.h==.6 and
            0<shell.scale<1 and shell.scale==shell.canonical.homothety_ratio and
            shell.canonical_indices.tolist()==list(range(15,39)), 'Different homothetic D150 shell')
    packet=p['original_metric_archive']
    file=tmp/'D150_actual_half_metric.zip'
    shared.received.source.archive_download(packet,file)
    with ZipFile(file) as archive:
        require(len(archive.namelist())==len(set(archive.namelist())), 'Duplicate D150 original metric member')
        data={name:archive.read(name) for name in ('screen_source.json','screen_results.json','prefix/G3.npz')}
    file.unlink()
    require(all(shared.received.source.digest(raw)==physical['members'][name] for name,raw in data.items()),
            'Different original D150 natural metric data')
    source=json.loads(data['screen_source.json'])
    result=json.loads(data['screen_results.json'])
    base=source['geometry']
    require(source['contract']==result['contract']==p['old_identity']['screen_contract'] and result['size']=='D150' and
            source['material_scale']==shell.scale and geometry['chart']==base['chart'] and
            geometry['legacy_reference']['square_matrix_sha256']==base['legacy_reference']['square_matrix_sha256'] and
            geometry['legacy_reference']['current_numerical_axes']==base['legacy_reference']['current_numerical_axes'] and
            geometry['canonical_unit_tensor_sha256']==base['canonical_unit_tensor_sha256'] and
            all(geometry['canonical_D_mapping'][key]==base['canonical_D_mapping'][key]
                for key in ('native_extra_sha256','gauge_sha256','natural_jets_sha256')),
            'Changed physical columns, six rigid rows or D150 quadrature')
    require([r.meta for r in rules]==p['old_identity']['rules'],'Different original D150 quadrature')
    record=result['G3_blocks']
    keys=sorted(source['fields'])
    sig=diameter.screen.signature([source['contract'],rules[0].meta,keys,[k in record['legacy_vectors_reused'] for k in keys]])
    with np.load(BytesIO(data['prefix/G3.npz']),allow_pickle=False) as z:
        require(str(z['contract'])==sig and int(z['done'])==record['same_field_source_blocks']==328 and
                record['rule']==rules[0].meta and np.max(z['replay'])<1e-7,'Different original natural reference border')
        cross={k:z[k].copy() for k in ('forward','reverse','actions')}
    canonical=.6*cm+.6**3*cb
    H,audit=diameter.screen.assembled(direct,canonical,cross,0,shell.canonical_indices)
    identity=p['old_identity']
    require(radial.digest(direct)==identity['old_matrix'] and radial.digest(canonical)==identity['canonical_matrix']
            and radial.digest(H)==p['accepted_joint_matrix_sha256'],'Different old D150 natural metric')
    actual,solver,_=diameter.screen.path.shared.make_solvers(shell.legacy,.6,direct,None)
    shell.legacy=actual
    norm=diameter.natural.extend(shell,H,solver)
    ref=shell.canonical.homothety_source
    canonical_norm=diameter.natural.install(shell.canonical,canonical,ref.whitener(ref.gauge))
    chart=shell.canonical
    axis=chart.grid.u
    er=np.column_stack((np.cos(axis),np.sin(axis),np.zeros_like(axis)))
    rows=[]; offset=[]
    for trig in (np.cos,np.sin):
        shape=np.zeros_like(chart.grid.y0[0])
        shape[chart.rings]=er*(2*trig(2*axis)/(len(axis)*len(chart.rings)))[:,None]
        rows.append(chart.position_adjoint(shape)); offset.append(np.vdot(shape,chart.grid.y0[0]).real)
    rows=np.asarray(rows);offset=np.asarray(offset)
    require(np.max(abs(rows-chart.observables))<1e-8 and np.max(abs(offset-chart.natural_observables))<1e-8 and
            abs(chart.natural_C*.5-p['fixed_C_mm'])<1e-8, 'Changed two D150 physical material rings or natural C')
    max_seed_error=0.
    for degree in np.arange(0.,185.,5.):
        x=chart.phase_seed(float(degree))
        require(np.array_equal(x,chart.homothety_ratio*ref.phase_seed(float(degree))), 'Different D150 material seed')
        live=offset+rows@x
        expected=chart.homothety_ratio*(ref.natural_observables+ref.observables@ref.phase_seed(float(degree)))
        max_seed_error=max(max_seed_error,float(np.max(abs(live-expected))))
    require(max_seed_error<1e-8, 'D150 seed controls disagree with the two physical equatorial rings')
    return shell,radial.PathSolver(shell,SimpleNamespace(stationarity=radial.GATE,maxiter=0)),rules,dict(
        old_matrix_sha256=radial.digest(H),original_natural_actions=audit,old_frame=norm,canonical_frame=canonical_norm,
        current_physical_rows_sha256=radial.digest(rows),current_registered_rows_sha256=radial.digest(chart.observables),
        original_registered_rows_sha256=base['canonical_D_mapping']['observables_sha256'],
        max_D150_seed_error_mm=max_seed_error,scale=shell.scale)


def native_frame(a,p,tmp,model):
    chart=model.canonical
    folder=a.out/'D150_material_midpoints'
    folder.mkdir(parents=True,exist_ok=True)
    contract=diameter.screen.signature([a.plan_sha,model.scale,radial.digest(chart.grid.y0),
        radial.digest(chart.gauge),radial.digest(chart.observables),[radial.digest(v) for v in chart.basis.extra]])
    frame,rows,error,replay,_=mid.frame_data(chart,folder,contract)
    require(frame['rank']==36 and rows.shape==(8,36) and
            max(np.max(error),np.max(replay))<=mid.angles.material.SAMPLER_GATE,'Independent D150 analytic midpoint jets did not replay')
    J=np.vstack((model.gauge,model.observables))
    scales=np.linalg.norm(J,axis=1)
    require(np.all(scales>0),'Invalid D150 physical control rows')
    normalized=J/scales[:,None]
    ids=qr(normalized,mode='economic',pivoting=True,check_finite=True)[2][:8]
    corrections=np.linalg.solve(normalized[:,ids],-rows/scales[:,None])
    remaining=float(np.max(abs(J[:,ids]@corrections+rows)))
    require(remaining<1e-8,'D150 midpoint motions violate the fixed controls')
    return frame,ids,corrections,dict(original_coordinate_indices=ids.tolist(),feasible_rows_inf=remaining,
         transformed_native_rank=frame['rank'],joint_rows_sha256=radial.digest(J),raw_extra_rows_sha256=radial.digest(rows),
         canonical_centers_sha256=radial.digest(frame['centers']),transformation_sha256=radial.digest(frame['transform']),
         native_chart_sha256=radial.sha(folder/'native_chart.npz'),native_angular_values_deg=mid.angles.DEGREES.tolist(),
         native_reconstruction_by_jet=np.max(error,axis=0).tolist(),normalized_midpoint_replay_by_jet=np.max(replay,axis=0).tolist())


def run(a,p,tmp):
    name,checksum=p['measured_D150_fields']
    path=a.base/name
    data=path.read_bytes() if path.is_file() else subprocess.check_output(
        ['git','-C',str(a.base),'show',p['measured_D150_publication']+':./'+name])
    require(len(data)==p['measured_D150_bytes'] and shared.received.source.digest(data)==checksum,
            'Different original D150 readback bytes')
    actual=json.loads(data)
    require(actual['source']==p['groups'][0]['archive'] and actual['physical_contract']==p['original_contract']
            and actual['all_five_stationary'] and actual['actual_parent']==p['actual_parent'] and p['degrees']==[0,90],
            'Different D150 readback or target fields')
    for item in p['groups'][0]['fields']:
        parent=actual['outputs'][str(item['degree'])]
        require(item['document_sha256']==parent['original_document_sha256'] and item['x_sha256']==parent['field']['x_sha256']
                and item['previous_x_sha256']==parent['parent']['field']['x_sha256']
                and all(item['gradient_sha256'][tag]==parent['source'][tag]['archive']['joined_gradient_sha256']
                        for tag in ('G3','G5')), 'Different accepted D150 field or physical force')
    bound_measure=native.proxy(shared.measure,frame=native_frame)
    restore=native.bind(shared.restore,__file__=__file__)
    work=translated(shared.work,[("p['h_mm'] in (.2,.8)","p['h_mm']==.6 and p['physical_family']=='D150'")],
        old_model=old_model,archive_fields=archive_fields,measure=bound_measure,restore=restore)
    work(a,p,tmp)


if __name__=='__main__':
    native.bind(shared.held.joint.main,run=run)()

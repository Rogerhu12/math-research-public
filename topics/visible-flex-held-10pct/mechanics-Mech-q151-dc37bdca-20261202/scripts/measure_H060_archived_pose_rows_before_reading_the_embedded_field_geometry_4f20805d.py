"""Compare measured six-row pose data at M20 and M28 on the signed H060 field."""
import argparse
from copy import copy
import inspect
from hashlib import sha256
from io import BytesIO
import json
import os
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from zipfile import ZipFile

import contact_H080_neighbour_registered_coordinate_inputs_4f20805d as io

HERE = Path(__file__).resolve()
RESULT = 'H060_original_M20_and_observed_M28_pose_row_comparison.json'


def downloaded(transport, registration, folder):
    path, _, _ = transport.backup_file(registration, folder)
    io.require(path.stat().st_size == registration['archive_bytes'] and
               io.digest(path) == registration['archive_sha256'], 'Different registered source archive')
    return path


def read_sources(p, mobile, work):
    import numpy as np
    transport = io.module(mobile['transport'])
    copies = work / 'archives'
    copies.mkdir(parents=True, exist_ok=True)
    data = io.doc(p['input_547'])
    construction = io.doc(p['input_554'])
    actual = io.doc(mobile['current'])
    original = io.doc(mobile['M28_summary'])
    mid = io.doc(p['original_M24_summary'])
    source20 = data['A']
    io.require(data['complete'] and data['A_H0_verified'] and source20['byte_identical'] and
               source20['actual_raw_sha256'] == mid['parent']['registered_control']['A_sha256'] and
               source20['shape'] == [6,2967], 'Different original H060 M20 pose source')
    io.require(construction['complete'] is False and construction['A']['matches_original'] is False and
               construction['expected']['A_sha256'] == original['target_frame_identity']['A_sha256'] and
               construction['current_field_material_integrations'] == construction['new_equilibria'] == 0 and
               construction['physical_inputs'] == io.doc(io.doc(mobile['original_request'])['frozen_model'])['source_fields_sha256'],
               'Different observed M28 constructor or frozen geometry')
    with ZipFile(downloaded(transport, p['archives']['observed_554'], copies)) as pack:
        name = 'coordinates/original_M28_target/'
        r = p['input_554']
        io.require(json.loads(io.signed_member(pack, [name+'construction.json',p['construction_bytes'],r[1]])) ==
                   construction, 'Different archived target constructor record')
        row = construction['A']
        observed = io.array(pack,[name+row['file'],row['bytes'],row['sha256']])
        source = mobile['archives']['field']
        io.require(source == io.spec(actual['archive']), 'Different complete embedded point archive')
        prefix = 'physical_inputs/' + str(source['archive_id']) + '/'
        index = json.loads(pack.read(prefix+'index.json'))
        io.require(index['source'] == source, 'Different embedded 545 archive registration in 554')
        total = 0
        retained = work/'retained_545.zip'
        with retained.open('wb') as stream:
            for i,(leaf,nb,h,offset,payload_hash) in enumerate(index['parts']):
                io.require(leaf == '%04d.npz'%i and nb < 5000000 and total == offset,
                           'Different embedded archive offsets')
                v = io.array(pack,[prefix+leaf,nb,h],key='archive_bytes')
                io.require(v.dtype == np.uint8 and v.shape == (min(io.CHUNK,source['archive_bytes']-total),),
                           'Different embedded archive payload shape')
                body = v.tobytes()
                io.require(sha256(body).hexdigest() == payload_hash,'Different embedded archive bytes')
                stream.write(body)
                total += len(body)
        io.require(total == source['archive_bytes'] and io.digest(retained) == source['archive_sha256'],
                   'Different reassembled original 545 ZIP')
    with ZipFile(downloaded(transport,p['archives']['original_547'],copies)) as pack:
        actual_copy = io.signed_member(pack,[Path(p['input_547'][0]).name,p['copy_bytes'],p['input_547'][1]])
        io.require(json.loads(actual_copy) == data and data['complete_frame_verified'] is False,
                   'Different 547 genuine copied inputs')
        contents = io.fields(pack,source20['output'])
        values = [v for v in contents.values() if list(v.shape)==source20['shape'] and v.dtype.str==source20['dtype']]
        io.require(len(values)==1,'Missing or ambiguous original 547 pose matrix payload')
        A20 = values[0]
    io.require(observed.shape == (6,4119) and A20.shape == (6,2967) and
               all(v.dtype.str == '<f8' and np.isfinite(v).all() for v in (observed,A20)) and
               all(sha256(v.tobytes('C')).hexdigest() == h for v,h in
                   ((A20,source20['actual_raw_sha256']),(observed,construction['A']['raw']))),
               'Different actual coordinate row values')
    return A20, observed, retained, original, mid


def compare(original, other, coefficients, labels):
    import numpy as np
    delta = other-original
    norms = np.linalg.norm(original,axis=1)
    io.require(np.all(norms>0), 'Zero original pose row')
    rows = []
    for i,label in enumerate(labels):
        where = int(np.argmax(abs(delta[i])))
        def maximum(part):
            return float(np.max(np.abs(part)))
        rows.append(dict(row=label, original_norm=float(norms[i]), compared_norm=float(np.linalg.norm(other[i])),
                         absolute_inf=maximum(delta[i]), absolute_l2=float(np.linalg.norm(delta[i])),
                         relative_l2=float(np.linalg.norm(delta[i])/norms[i]), argmax_column=where,
                         original_at_argmax=float(original[i,where]),compared_at_argmax=float(other[i,where]),
                         changed_entries=int(np.count_nonzero(original[i].view(np.uint64)!=other[i].view(np.uint64))),
                         regular_2952_absolute_inf=maximum(delta[i,:2952]),
                         last_15_absolute_inf=maximum(delta[i,2952:])))
        if coefficients is not None:
            rows[-1].update(original_applied=float(original[i]@coefficients),
                            compared_applied=float(other[i]@coefficients),
                            difference_on_subfield_divided_by_original_row_norm=float(delta[i]@coefficients/norms[i]))
    return dict(rows=rows, absolute_frobenius=float(np.linalg.norm(delta)),
                relative_frobenius=float(np.linalg.norm(delta)/np.linalg.norm(original)))


def six_integrals(shell, x, density):
    """Use the original patch density and center, with a primal physical displacement."""
    import numpy as np
    weights = shell.weights*np.broadcast_to(density,shell.weights.shape)
    weights = weights/weights.sum()
    y0 = shell.grid.y0[0]
    centered = y0-(weights[...,None]*y0).sum(axis=(0,1))
    directions = [weights[...,None]*e for e in np.eye(3)]
    directions += [weights[...,None]*np.cross(e,centered) for e in np.eye(3)]
    displacement = shell.basis.apply(x)[0]
    direct = np.asarray([np.sum(f*displacement) for f in directions])
    rows = shell.frame(density)
    norms = np.linalg.norm(rows,axis=1)
    io.require(rows.shape == (6,4227) and np.all(norms>0) and np.isfinite(direct).all(),
               'Different original field or six physical moments')
    return dict(physical_direct=direct.tolist(),row_action=(rows@x).tolist(),row_norm=norms.tolist(),
                normalized_direct=(direct/norms).tolist(),
                normalized_original_evaluation=((rows/norms[:,None])@x).tolist(),
                abs_direct_minus_row_per_norm=(abs(direct-rows@x)/norms).tolist(),
                direct_max_normalized=float(np.max(abs(direct)/norms)),
                calculated_rows_raw=sha256(rows.tobytes('C')).hexdigest())


def retained_coefficients(record, physical, original, source_plan):
    import numpy as np
    current = original.signed(source_plan['stage_request'])['archive']
    spec = record['saved_inventory']
    with ZipFile(physical) as pack:
        ledger=json.loads(io.signed_member(pack,[spec['member'],spec['bytes'],spec['sha256']]))
        rows = {v['member']:v for v in ledger}
        io.require(len(rows)==len(ledger), 'Duplicate original 545 work member')
        r=rows['point_inputs/completed_4197_original_zip.npz']
        capsule=io.array(pack,[r['member'],r['bytes'],r['sha256']],key='data')
    io.require(capsule.dtype==np.uint8 and capsule.shape==(current['archive_bytes'],) and
               sha256(capsule.tobytes()).hexdigest()==current['archive_sha256'],
               'Different previously measured 4197 original ZIP')
    primary = record['report']['sources']['g5t8192']
    r = primary['parent_member']
    with ZipFile(BytesIO(capsule.tobytes())) as previous:
        state = io.fields(previous,[r['member'],r['bytes'],r['sha256']])
    xx,dd=state['x'],state['d']
    io.require(xx.shape==(4203,) and dd.shape==(2,) and np.all(dd==0) and np.isfinite(xx).all() and
               sha256(xx.tobytes('C')).hexdigest()==primary['retained_x'] and
               sha256(dd.tobytes('C')).hexdigest()==primary['travel'], 'Different current physical point')
    return xx,primary


def compare_geometric_rows(original, diagnostics, persist):
    """Use registered physical columns for pose measurements; report recalculated auxiliary arrays separately."""
    import numpy as np
    from contact_footprint_shell_embedding_4f20805d import _native_columns

    def observed(saved, rebuilt):
        comparisons={}
        for key, now in (('gauge',rebuilt.gauge[:,4131:]),('observables',rebuilt.observables[:,4131:])):
            then=saved[key]
            io.require(now.shape==then.shape and np.isfinite(now).all() and np.isfinite(then).all(),
                       'Different auxiliary geometric row shape or nonfinite values')
            comparisons[key]=dict(shape=list(then.shape),signed_raw=sha256(then.tobytes('C')).hexdigest(),
                                  calculated_raw=sha256(now.tobytes('C')).hexdigest(),
                                  same_values=bool(np.array_equal(now,then)),
                                  max_abs_difference=float(np.max(np.abs(now-then))),
                                  rowwise_l2=np.linalg.norm(now-then,axis=1).tolist())
        diagnostics['auxiliary_rows']=comparisons
        persist()

    def physical_basis(bulk,foot):
        shell=copy(bulk)
        shell.basis=copy(bulk.basis)
        cols=_native_columns(bulk,foot)
        shell.basis.extra=list(bulk.basis.extra)+list(np.moveaxis(cols,-1,0))
        shell.size=bulk.size+foot.size
        io.require(bulk.size==4155 and foot.size==72 and shell.size==4227 and
                   len(shell.basis.extra)==123, 'Different full physical basis for the six moments')
        return shell

    body=inspect.getsource(original.chart)
    before="    check(np.array_equal(newrows['gauge'],fine.gauge[:,4131:]) and\n          np.array_equal(newrows['observables'],fine.observables[:,4131:]),'Different recorded F51 geometric rows')"
    assemble='    shell=augmented_shell(fine,foot)'
    io.require(body.count(before)==1 and body.count(assemble)==1,'Different registered physical chart observation sites')
    body=body.replace(before,'    observe_auxiliary(newrows,fine)').replace(assemble,'    shell=observation_basis(fine,foot)')
    scope=dict(original.chart.__globals__,observe_auxiliary=observed,observation_basis=physical_basis)
    exec(compile(body,original.chart.__code__.co_filename+'::pose_observation_only','exec'),scope)
    proxy=SimpleNamespace(**vars(original))
    proxy.chart=scope['chart']
    return proxy


def run(a):
    ref = [a.plan.resolve().relative_to(io.BASE).as_posix(),a.plan_sha256]
    p = io.doc(ref)
    io.CACHE = a.grid_dir/'registered_git'
    io.FIXED = {row['path']:row for row in p['fixed_sources']}
    mobile = io.doc(p['source_554_plan'])
    io.FIXED.update({row['path']:row for row in mobile['fixed_sources']})
    io.require(io.signed(p['entry']) == HERE and p['schema'] == 'q151-H060-observe-archived-pose-rows-before-reconstructing-the-signed-field-v2',
               'Different pose comparison request')
    jobpath = a.plan.with_name(a.plan.stem+'_job.json')
    job = json.loads(jobpath.read_bytes())
    io.require(job['name']==os.environ['CASE'] and job['script']==HERE.name and
               job['args']==['--plan','{task}/'+ref[0],'--plan-sha256',ref[1],'--cache','{cache}',
                             '--grid-dir','{grid}','--out','{out}'], 'Different actual pose comparison job')
    report = dict(schema=p['schema'],entry=p['entry'],request=ref,execution=dict(run=int(os.environ['GITHUB_RUN_ID']),
                  job=[jobpath.relative_to(io.BASE).as_posix(),io.digest(jobpath)],case=job['name'],
                  source=os.environ['GITHUB_SHA'],attempt=int(os.environ['GITHUB_RUN_ATTEMPT'])),
                  archives=p['archives'],sources=[p['source_554_plan'],p['input_547'],p['input_554'],
                  p['original_M24_summary'],mobile['M28_summary'],mobile['current']],
                  complete=False,source_equilibrium_solves=0,current_field_material_integrations=0,
                  reference_stiffness_called=False,original_M28_high_order_rows_recovered=False)
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    io.save(a.out/RESULT,report)
    previous = io.doc(p['actual_556_stop'])
    io.require(previous['error']=='Different recorded F51 geometric rows' and
               io.doc(p['actual_556_report'])['complete'] is False,'Different preceding observation')
    original = io.module(mobile['original_worker'])
    source_plan = original.request(mobile['original_request'])
    freezer = original.module(source_plan['freezer'])
    manifest = original.signed(source_plan['frozen_model'])
    io.require({k:io.digest(a.cache/io.safe(k)) for k in manifest['source_fields_sha256']} ==
               manifest['source_fields_sha256'], 'Different original material geometry')
    A20,A554,field,m28,m24 = read_sources(p,mobile,a.grid_dir)
    import numpy as np
    current = io.doc(mobile['current'])
    keep = np.r_[np.arange(2952),np.arange(4104,4119)]
    labels = ['translation_x','translation_y','translation_z','rotation_x','rotation_y','rotation_z']
    bound24=m24['inclusion']['relative_A_restriction']
    bound28=m28['inclusion']['relative_A_restriction']
    io.require(bound28==0. and m28['parent']['registered_control']['A_sha256']==m24['target_frame_identity']['A_sha256'],
               'Different original M24/M28 relation')
    report.update(stage='both archived matrices compared before field or geometry reconstruction',
                  original_control_tolerance=1.e-7,
                  registered_pose=current['report']['pose'],predecessor_stop=p['actual_556_stop'],
                  rows=dict(original_M20=sha256(A20.tobytes('C')).hexdigest(),
                      observed_M28=sha256(A554.tobytes('C')).hexdigest(),original_M28=m28['target_frame_identity']['A_sha256']),
                  retained_physical_columns=dict(regular=[0,2952],first_15_geometry=[4104,4119],
                      old_M20_to_M24_relative_frobenius=bound24,old_M24_to_M28_relative_frobenius=bound28,
                      old_M20_to_M28_absolute_frobenius=float(bound24*np.linalg.norm(A20))),
                  observed_M28_restricted_against_original_M20=compare(A20,A554[:,keep],None,labels))
    io.save(a.out/RESULT,report)
    retained_x,primary = retained_coefficients(current,field,original,source_plan)
    report.update(stage='archived row comparisons applied to the signed physical coefficients',
                  physical_x=primary['retained_x'],
                  observed_M28_restricted_against_original_M20=compare(A20,A554[:,keep],retained_x[keep],labels))
    io.save(a.out/RESULT,report)
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        frozen,_ = freezer.freeze(Path(tmp),manifest)
        sys.path.insert(0,str(frozen))
        try:
            from contact_cycle_4f20805d import FreeShell, Contact, Experiment
            from q151_geometry import Q151Geometry
            from q151_ritz import D
            import numpy as np
            for cls in (FreeShell,Contact,Experiment,Q151Geometry):
                f = Path(sys.modules[cls.__module__].__file__).resolve()
                io.require(f.parent==frozen and io.digest(f)==manifest['source_files_sha256']['scripts/'+f.name],
                           'Different source for '+cls.__name__)
            with TemporaryDirectory(dir=a.grid_dir) as grid:
                fresh = FreeShell(a.cache,16,128,24,20,.6,grid_dir=Path(grid))
                fresh._geom = Q151Geometry.from_cache(a.cache)
                same = fresh.frame(((fresh.grid.d<=.1*D)&(fresh.grid.side>0))[:,None])
            io.require(fresh.basis.shape==(41,24,3) and fresh.size==2967,'Different fresh comparison basis')
            report['rows']['fresh_M20']=sha256(same.tobytes('C')).hexdigest()
            report['fresh_M20_against_original']=compare(A20,same,retained_x[keep],labels)
            report['stage']='archived and fresh M20 comparisons saved before F51 observations'
            io.save(a.out/RESULT,report)
            stage = original.module(original.STAGE)
            driver = original.module(original.DRIVER)
            frame = io.module(mobile['frame_worker'])
            proxy=compare_geometric_rows(original,report,lambda:io.save(a.out/RESULT,report))
            _,source,_,reg,base,_,_,_,_,_,_,_ = frame.originals(
                mobile,{'field':field},a,proxy,stage,driver)
            x,shell=reg['x'],reg['shell']
            io.require(x.shape==(4227,) and source==primary and not np.any(x[stage.J]) and
                       np.array_equal(x[stage.I],retained_x) and base.basis.shape==(57,24,3) and base.size==4119 and
                       np.array_equal(base.basis.m[:41],fresh.basis.m) and base.enrichment==fresh.enrichment and
                       base.enrichment==shell.enrichment[:15], 'Different original physical coordinate embedding')
            density = ((shell.grid.d<=.1*D)&(shell.grid.side>0))[:,None]
            measured_base = base.frame(((base.grid.d<=.1*D)&(base.grid.side>0))[:,None])
            base_delta = measured_base-A554
            registration = original.signed(original.signed(source_plan['stage_request'])['native_capture'])
            cap = a.grid_dir/'registered_embedded_point'/'point_inputs'/'capture'
            restored=original.chart_specs(registration)
            unavailable=sorted(set(registration['arrays'])-set(restored))
            io.require(set(unavailable)=={'basis_'+k+'_'+str(i) for k in ('B','H') for i in range(3)} and
                       len(restored)==78,'Different native capture inventory')
            evidence={}
            for key,spec in restored.items():
                parts=[(cap/name).read_bytes() for name in original.chart_names(key)]
                value=original.chart_array(key,spec,parts)
                evidence[key]=sha256(value.tobytes('C')).hexdigest()
            report['retained_capture']=dict(actual_78_raw=evidence,registered_only=unavailable)
            basis = dict()
            pairs=[('basis_B_'+str(i),fresh.basis.B[i][:,:17,:12]) for i in range(3)]
            pairs.extend([('basis_H_'+str(i),fresh.basis.H[i][:,:17]) for i in range(3)])
            pairs.extend((('weights',fresh.weights),('grid_y0',fresh.grid.y0),('extra_0',fresh.basis.extra[0]),
                          ('extra_14',fresh.basis.extra[14])))
            for key,now in pairs:
                spec=registration['arrays'][key]
                expected=spec['raw_sha256']
                actual=sha256(now.tobytes('C')).hexdigest()
                io.require(list(now.shape)==spec['shape'] and now.dtype.str==spec['dtype'],'Different capture shape '+key)
                item=dict(original_raw=expected,fresh_raw=actual,same_raw=(expected==actual),shape=list(now.shape),
                          original_values_available=key in restored)
                if key in restored:
                    value=original.chart_array(key,spec,[(cap/(key+'.npz')).read_bytes()])
                    item['max_abs_difference']=float(np.max(abs(now-value)))
                basis[key]=item
            physical = six_integrals(shell,x,density)
            archived_target = None
            measured_raw = sha256(measured_base.tobytes('C')).hexdigest()
            if measured_raw == m28['target_frame_identity']['A_sha256']:
                buffer = BytesIO()
                np.savez_compressed(buffer,values=measured_base)
                data = buffer.getvalue()
                io.require(len(data)<5000000,'Oversized restored M28 pose matrix')
                filename = 'coordinates/M28_rows_from_registered_F27_geometry.npz'
                io.write(a.out/filename,data)
                archived_target = [filename,len(data),sha256(data).hexdigest()]
            report.update(complete=True,original_M28_high_order_rows_recovered=archived_target is not None,
                          recovered_original_M28_member=archived_target,physical_x=primary['retained_x'],embedded_x=primary['point'],
                          reproduced_model=source_plan['frozen_model'],
                          documented_F27_factor_comparisons=basis,
                          M28_after_restoring_original_15_F27_geometric_columns=dict(
                              raw=sha256(measured_base.tobytes('C')).hexdigest(),
                              exact_original=sha256(measured_base.tobytes('C')).hexdigest()==m28['target_frame_identity']['A_sha256'],
                              compared_to_554_regular_per_row=np.max(abs(base_delta[:,:4104]),axis=1).tolist(),
                              compared_to_554_last_15_per_row=np.max(abs(base_delta[:,4104:]),axis=1).tolist()),
                          full_embedded_physical_pose=physical,stage='complete numerical observations',
                          same_point_direct_normalized_with_observed_rows=physical['direct_max_normalized'],
                          normalization='Computed each of the six full F51 pose row norms on this chart.',
                          scope='The 547 original M20 and the observed 554 M28 have 2967 corresponding physical columns. The 1152 additional harmonic columns have no stored historical comparison array. The separately checked full M28 digest records whether the original target matrix was recovered. The reported six physical integrals concern the actual signed embedded point. This observation does not decide the original projected residual, the full M28 matrix, or the F51 spatial test.')
            io.save(a.out/RESULT,report)
        finally:
            sys.path.remove(str(frozen))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','cache','grid-dir','out'):
        parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    args=parser.parse_args()
    try:
        run(args)
    except Exception as error:
        import traceback
        io.save(args.out/'H060_pose_row_comparison_stop.json',
                dict(error=str(error),type=type(error).__name__,trace=traceback.format_exc()[-4000:]))
        raise

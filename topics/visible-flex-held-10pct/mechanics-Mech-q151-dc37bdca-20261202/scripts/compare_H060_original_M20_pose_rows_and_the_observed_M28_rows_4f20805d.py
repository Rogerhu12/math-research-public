"""Compare measured six-row pose data at M20 and M28 on the signed H060 field."""
import argparse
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
                         last_15_absolute_inf=maximum(delta[i,2952:]),
                         original_applied=float(original[i]@coefficients),
                         compared_applied=float(other[i]@coefficients),
                         difference_on_subfield_divided_by_original_row_norm=float(delta[i]@coefficients/norms[i])))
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


def run(a):
    ref = [a.plan.resolve().relative_to(io.BASE).as_posix(),a.plan_sha256]
    p = io.doc(ref)
    io.CACHE = a.grid_dir/'registered_git'
    io.FIXED = {row['path']:row for row in p['fixed_sources']}
    mobile = io.doc(p['source_554_plan'])
    io.FIXED.update({row['path']:row for row in mobile['fixed_sources']})
    io.require(io.signed(p['entry']) == HERE and p['schema'] == 'q151-H060-observe-original-M20-and-measured-M28-pose-v1',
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
    original = io.module(mobile['original_worker'])
    source_plan = original.request(mobile['original_request'])
    freezer = original.module(source_plan['freezer'])
    manifest = original.signed(source_plan['frozen_model'])
    io.require({k:io.digest(a.cache/io.safe(k)) for k in manifest['source_fields_sha256']} ==
               manifest['source_fields_sha256'], 'Different original material geometry')
    A20,A554,field,m28,m24 = read_sources(p,mobile,a.grid_dir)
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
            stage = original.module(original.STAGE)
            driver = original.module(original.DRIVER)
            frame = io.module(mobile['frame_worker'])
            _,primary,_,reg,base,_,_,_,_,old,_,_ = frame.originals(
                mobile,{'field':field},a,original,stage,driver)
            x = reg['x']
            shell = reg['shell']
            io.require(x.shape==(4227,) and np.count_nonzero(x[stage.J])==0 and
                       sha256(x[stage.I].tobytes('C')).hexdigest()==primary['retained_x'],
                       'Different accepted physical coordinates')
            with TemporaryDirectory(dir=a.grid_dir) as grid:
                fresh = FreeShell(a.cache,16,128,24,20,.6,grid_dir=Path(grid))
                fresh._geom = Q151Geometry.from_cache(a.cache)
                same = fresh.frame(((fresh.grid.d<=.1*D)&(fresh.grid.side>0))[:,None])
            io.require(base.basis.shape==(57,24,3) and fresh.basis.shape==(41,24,3) and
                       base.size==4119 and fresh.size==2967 and
                       np.array_equal(base.basis.m[:41],fresh.basis.m) and base.enrichment==fresh.enrichment and
                       base.enrichment==shell.enrichment[:15], 'Different signed harmonic or enrichment order')
            keep = np.r_[np.arange(2952),np.arange(4104,4119)]
            density = ((shell.grid.d<=.1*D)&(shell.grid.side>0))[:,None]
            bound24 = m24['inclusion']['relative_A_restriction']
            bound28 = m28['inclusion']['relative_A_restriction']
            io.require(bound28==0. and m28['parent']['registered_control']['A_sha256']==
                       m24['target_frame_identity']['A_sha256'], 'Different original M24/M28 relation')
            measured_base = base.frame(((base.grid.d<=.1*D)&(base.grid.side>0))[:,None])
            base_delta = measured_base-A554
            basis = dict()
            registration = original.signed(original.signed(source_plan['stage_request'])['native_capture'])
            cap = a.grid_dir/'registered_embedded_point'/'point_inputs'/'capture'
            for key,now in (('basis_B_0',fresh.basis.B[0][:,:17,:12]),('basis_H_0',fresh.basis.H[0][:,:17]),
                            ('weights',fresh.weights),('grid_y0',fresh.grid.y0),('extra_0',fresh.basis.extra[0]),
                            ('extra_14',fresh.basis.extra[14])):
                old_value = original.chart_array(key,registration['arrays'][key],[(cap/(key+'.npz')).read_bytes()])
                io.require(now.shape==old_value.shape,'Different overlapping physical factor shape '+key)
                basis[key]=dict(original=registration['arrays'][key]['raw_sha256'],
                                fresh=sha256(now.tobytes('C')).hexdigest(),shape=list(now.shape),
                                max_abs_difference=float(np.max(abs(now-old_value))))
            labels = ['translation_x','translation_y','translation_z','rotation_x','rotation_y','rotation_z']
            physical = six_integrals(shell,x,density)
            primary_pose = io.doc(mobile['current'])['report']['pose']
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
                          rows=dict(original_M20=sha256(A20.tobytes('C')).hexdigest(),
                                    observed_M28=sha256(A554.tobytes('C')).hexdigest(),
                                    original_M28=m28['target_frame_identity']['A_sha256'],
                                    fresh_M20=sha256(same.tobytes('C')).hexdigest()),
                          retained_physical_columns=dict(regular=[0,2952],first_15_geometry=[4104,4119],
                               old_M20_to_M24_relative_frobenius=bound24,old_M24_to_M28_relative_frobenius=bound28,
                               old_M20_to_M28_absolute_frobenius=float(bound24*np.linalg.norm(A20))),
                          documented_F27_factor_comparisons=basis,
                          M28_after_restoring_original_15_F27_geometric_columns=dict(
                              raw=sha256(measured_base.tobytes('C')).hexdigest(),
                              exact_original=sha256(measured_base.tobytes('C')).hexdigest()==m28['target_frame_identity']['A_sha256'],
                              compared_to_554_regular_per_row=np.max(abs(base_delta[:,:4104]),axis=1).tolist(),
                              compared_to_554_last_15_per_row=np.max(abs(base_delta[:,4104:]),axis=1).tolist()),
                          fresh_M20_against_original=compare(A20,same,x[keep],labels),
                          observed_M28_restricted_against_original_M20=compare(A20,A554[:,keep],x[keep],labels),
                          full_embedded_physical_pose=physical,registered_pose=primary_pose,original_control_tolerance=1.e-7,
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

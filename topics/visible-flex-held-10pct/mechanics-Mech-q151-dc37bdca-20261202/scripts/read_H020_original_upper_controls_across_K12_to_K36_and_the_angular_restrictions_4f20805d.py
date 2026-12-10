"""Read original upper controls from two preserved archives and check the historical H020/H060 matrix identities."""
import argparse
from hashlib import file_digest, sha256
import importlib
from io import BytesIO
import json
import os
from pathlib import Path
from zipfile import ZipFile

import numpy as np

HERE = Path(__file__).resolve()
BASE = HERE.parents[1]
CASE = 'read-H020-H060-original-upper-control-columns-from-two-measured-frames'
SCHEMA = 'q151-literal-upper-control-column-comparison-v1'
REPORT = 'actual_upper_control_columns_from_preserved_matrices.json'
H4 = ['scripts/access_H040_original_fixed_return105_frame_from_the_verified_synchronous_capture_4f20805d.py',
      'be514a055984c4a0f7691b0a97b3a71e93275a030e7f6a23c56404eb3f1c94f7']
H8 = ['scripts/materialize_H080_return310_original_rows_and_peak_blocks_from_606_4f20805d.py',
      '1c4b8ac8b6af9eebadd0e8a3315765961158b0bbfbdfe75ba8a2743b0a0a7973']
H8_REQUEST = ['parameters/materialize_H080_return310_original_rows_and_peak_blocks_from_606_4f20805d.json',
              '0b3a02585ad7e97892840d393ed4888a0fb0fa216fbc3501a757f81964371794']
MATRIX = 'field/control_rows/actual_seven_rows.npz'
ROWS_JSON = 'field/control_rows/rows.json'
MATRIX_SHA = '91ed3d491f6ff49b8d91d92d23b89bb924a46be8f495159240fb66e98393a183'
ROWS_SHA = '6ae26cc3894fb5b207b4f209a4eda7b41aaa309a43b4f9e80f75c37c6df1f4cc'
OLD_A = 'reference_arrays/old_A_sync.npz'
PHASE_A = 'reference_arrays/A_sync.npz'


def require(value, reason):
    if not value:
        raise ValueError(reason)


def file_sha(path):
    with path.open('rb') as stream:
        return file_digest(stream, 'sha256').hexdigest()


def signed(ref):
    path = (BASE/ref[0]).resolve()
    require(path.is_relative_to(BASE) and file_sha(path) == ref[1], 'Different input ' + ref[0])
    return path


def document(ref):
    return json.loads(signed(ref).read_bytes())


def module(ref):
    path = signed(ref)
    result = importlib.import_module(path.stem)
    require(Path(result.__file__).resolve() == path, 'Different module ' + path.name)
    return result


def raw(v):
    return sha256(np.ascontiguousarray(v).tobytes()).hexdigest()


def member(z, name, size, signature):
    require(z.getinfo(name).file_size == size and 0 < size < 5000000, 'Different member size')
    body = z.read(name)
    require(sha256(body).hexdigest() == signature, 'Different member ' + name)
    return body


def matrix(z, name, meta):
    with np.load(BytesIO(member(z, name, meta['bytes'], meta['sha256'])), allow_pickle=False) as src:
        require('values' in src.files, 'Missing saved matrix')
        out = np.ascontiguousarray(src['values'])
    require(out.dtype == np.dtype('<f8') and list(out.shape) == meta['shape'] and
            np.isfinite(out).all() and raw(out) == meta['raw'], 'Different matrix ' + name)
    return out


def input_matrices(a, p):
    h4 = module(H4)
    cfg = h4.signed(h4.REQUEST)
    spec = h4.originals(cfg)[0]
    backup = h4.signed(p['H040_preserved_input'])['preserved_input']
    require(spec['archive_id'] == 15897957702 and backup['archive']['archive_id'] == 16331937437 and
            backup['receipt']['sha256'] == '520b5ef406c1887d3b01aa0426bb8f3a2679c7d220a0b9d9bdbd3bfb085a6c91',
            'Different original H040 archive or its backup')
    folder = a.grid_dir/'original_H040_upper_control_source'
    folder.mkdir(parents=True, exist_ok=True)
    original = folder/'15897957702.zip'
    h4.place_preserved(cfg, backup, spec, original, folder/'preserved')
    require(original.stat().st_size == spec['archive_bytes'] and file_sha(original) == spec['archive_sha256'],
            'Different H040 ZIP after delivery')
    with ZipFile(original) as z:
        require(len(set(z.namelist())) == len(z.namelist()), 'Duplicate H040 ZIP member')
        old = matrix(z, OLD_A, p['H040_arrays'][OLD_A])
        phase = matrix(z, PHASE_A, p['H040_arrays'][PHASE_A])
    access = module(H8)
    spec8 = access.ORIGINALS[15953569350]
    entries = [v for v in document(H8_REQUEST)['bindings'] if v['original']['archive_id'] == 15953569350]
    require(len(entries) == 1 and entries[0]['original'] == spec8, 'Different original H080 control source')
    folder = a.grid_dir/'original_H080_upper_control_source'
    folder.mkdir(parents=True, exist_ok=True)
    archive = folder/'15953569350.zip'
    access.materialize(H8_REQUEST, spec8, archive, folder/'backup')
    require(archive.stat().st_size == spec8['archive_bytes'] and file_sha(archive) == spec8['archive_sha256'],
            'Different original H080 ZIP after delivery')
    with ZipFile(archive) as z:
        require(len(set(z.namelist())) == len(z.namelist()), 'Duplicate H080 ZIP member')
        registration = json.loads(member(z, ROWS_JSON, 2512, ROWS_SHA))
        with np.load(BytesIO(member(z, MATRIX, 230316, MATRIX_SHA)), allow_pickle=False) as bank:
            r = np.ascontiguousarray(bank['rows'])
            kept = bank['retained_indices'].copy()
            added = bank['new_indices'].copy()
    require(r.shape == (7,3591) and r.dtype == np.dtype('<f8') and np.isfinite(r).all() and
            raw(r) == registration['current_full_A_sha256'] == '5d896897dcf4889a44ba5188218737de0b398f2c240136ab2700a340b3c244dd' and
            registration['archive_bytes'] == 230316 and registration['archive_sha256'] == MATRIX_SHA and
            kept.dtype == added.dtype == np.dtype('<i8') and np.array_equal(kept, np.r_[0:2952,3528:3555]) and
            np.array_equal(added, np.arange(2952,3528)) and not np.any(r[:,3555:]), 'Different H080 column map')
    r3555 = np.ascontiguousarray(r[:,:3555])
    require(raw(r3555) == registration['current']['current_A_raw'] == registration['current']['parent_A_raw'] ==
            '08a56a0b79901f32b695e5cde225c6fa07ba9e1646e8ca24ed82c20437aa12f8' and
            raw(r[:,kept]) == registration['retained_input_payload_sha256'] ==
            'a355886c6f10f16f61266d00f1fa32afdb1c0de7f14acbd8829e1ce44835e974',
            'Different historical retained or M24 matrix')
    sources = dict(H040=dict(original=spec, backup=backup, members=p['H040_arrays']),
                   H080=dict(original=spec8, materializer=H8, request=H8_REQUEST,
                             member=[MATRIX,230316,MATRIX_SHA], receipt=[ROWS_JSON,2512,ROWS_SHA],
                             matrix_raw=raw(r), A3555_raw=raw(r3555), retained_indices=raw(kept),
                             added_indices=raw(added), original_layout='rows[0:6,0:3528] has shape (6,3528); columns are (49,24,3), harmonic, radial, XYZ',
                             upper_3528_raw=raw(r3555[:6,:3528]),
                             upper_2952_raw=raw(r3555[:6,:2952]), upper_6_rows='[:6,:] of the seven-row source; the seventh lower yaw row is retained only in source identities',
                             H040_15_tail_raw=raw(old[:6,612:627]), H040_phase12_tail_raw=raw(phase[:6,627:639])))
    return old, phase, r3555, sources


def radial_control(a, p):
    """Load the six measured long radial rows from the original K36 fixed-free archive."""
    parent = document(p['K36_consumer'])
    original = parent['archive']
    saved = document(p['K36_preserver'])
    selected = [v for v in saved['archives'] if v['archive_id'] == 15957079978]
    require(len(selected) == 1 and all(selected[0][k] == original[k] for k in
            ('archive_id', 'archive_name', 'archive_bytes', 'archive_sha256', 'run_id', 'source_commit')),
            'Different original K36 input')
    group = document(p['K36_preserved_input'])['preserved'][0]
    ref = group['preservation']
    rec = document(ref)
    require(rec['request'] == p['K36_preserver'] and rec['all_preserved'] and
            [v['original'] for v in rec['archives']] == saved['archives'] and
            group['archive']['archive_id'] == 16408513089, 'Different signed K36 preservation')
    receipt = dict(member='preserved_registered_original_archive_byte_chunks.json',
                   bytes=signed(ref).stat().st_size, sha256=ref[1])
    # This original helper accepts an exact preservation request and materializes
    # one selected ZIP through its fully signed byte inventory.
    folder = a.grid_dir/'original_radial_K36'
    folder.mkdir(parents=True, exist_ok=True)
    arc = folder/'15957079978.zip'
    module(H4).place_preserved(dict(preservation_request=p['K36_preserver']),
                               dict(archive=group['archive'], receipt=receipt),selected[0],arc,folder/'backup')
    require(arc.stat().st_size == original['archive_bytes'] and file_sha(arc) == original['archive_sha256'],
            'Different delivered K36 source')
    with ZipFile(arc) as z:
        require(len(set(z.namelist())) == len(z.namelist()), 'Duplicate radial source member')
        body = member(z,'natural_radial_frame.json',z.getinfo('natural_radial_frame.json').file_size,
                      parent['members']['natural_radial_frame.json'])
        natural = json.loads(body)
        entry = natural['files']['A']
        require(entry['path']=='reference_arrays/A.npz' and entry['shape']==[6,1863] and
                entry['npz_sha256']==parent['members'][entry['path']]==p['K36_matrix']['sha256'] and
                entry['raw_sha256']==p['K36_matrix']['raw'], 'Different long radial control matrix')
        A = matrix(z,entry['path'],p['K36_matrix'])
    inventory = dict(original=original, archive=group['archive'], receipt=receipt, request=p['K36_preserver'],
                     member=entry['path'], container=p['K36_matrix'], natural_frame_sha256=sha256(body).hexdigest())
    return A,inventory


def registered_targets(ref):
    request = document(ref)
    sources = request['sources']
    def load(name):
        return document(sources[name])
    phase = load('phase_reference')
    return dict(K12=load('anchor_K12')['anchor']['physical_frame']['A_sha256'],
                K16=request['registered_K16_summary']['value']['A_sha256'],
                phase16=phase['phase_K16']['target_frame_identity']['A_sha256'],
                bulk20=phase['bulk_K20']['target_frame_identity']['A_sha256'],
                K20=load('K20exact')['checkpoint']['target_frame_identity']['A_sha256'],
                bulk24=load('K24request')['bulk_K24']['target_frame_identity']['A_sha256'],
                K24=load('K28request')['source_K24_frame']['A_sha256'],
                K28=load('K32request')['source_K28_frame']['A_sha256'],
                K32=load('K36request')['source_K32_frame']['A_sha256'],
                K36=load('terminal')['frame_identity']['A_sha256'])


def array_file(out, label, values):
    path = out/(label+'.npz')
    tmp = path.with_suffix('.part')
    with tmp.open('wb') as stream:
        np.savez_compressed(stream, values=np.ascontiguousarray(values))
    tmp.replace(path)
    with np.load(path, allow_pickle=False) as bank:
        require(raw(bank['values']) == raw(values), 'Different stored values after writing ' + label)
    return dict(member=path.name, bytes=path.stat().st_size, sha256=file_sha(path), raw=raw(values), shape=list(values.shape))


def run(a):
    ref=[a.plan.resolve().relative_to(BASE).as_posix(),a.plan_sha256]
    p=document(ref)
    require(p['schema'] == SCHEMA and p['case'] == os.environ['CASE'] == CASE and
            signed(p['entry']) == HERE and p['donor_access'] == [H4,H8] and
            p['H080_request'] == H8_REQUEST and a.out.resolve() != a.grid_dir.resolve(),
            'Different control-input request')
    desired_job = dict(name=CASE, script=HERE.name, args=['--plan','{task}/'+ref[0],
                       '--plan-sha256',ref[1],'--grid-dir','{grid}','--out','{out}'])
    job_file = a.plan.with_name(a.plan.stem+'_job.json')
    require(json.loads(job_file.read_bytes())==desired_job and
            BASE==(Path(os.environ['GITHUB_WORKSPACE'])/os.environ['TASK']).resolve(), 'Different requested program')
    master = os.environ.get('REQUEST','extension_jobs_4f20805d.json')
    require(Path(master).name==master and master.endswith('.json') and
            [j for j in json.loads((BASE/'parameters'/master).read_bytes())['jobs'] if j['name']==CASE]==[desired_job],
            'Different actual case command')
    targets = registered_targets(p['H020_registration'])
    h6 = p['H060_witness']['registered']
    current_h6 = BASE/p['H060_witness']['source'][0]
    if current_h6.exists() and file_sha(current_h6)==p['H060_witness']['source'][1]:
        require(document(p['H060_witness']['source'])['registered'][:2]==h6, 'Different H060 control registration')
    p15 = document(p['H060_radial_registration'])['seed']
    require(p15['k'] == 12 and p15['m'] == 8 and p15['size'] == 627 and p15['A'] == targets['K12'],
            'Different historical F15 control anchor')
    old, phase, r, sources = input_matrices(a,p)
    radial, sources['H080_K36'] = radial_control(a,p)
    a.out.mkdir(parents=True, exist_ok=True)
    report = dict(schema=SCHEMA, request=ref, H060_registration=p['H060_witness'], sources=sources, cases={},
                  new_geometry_evaluations=0, new_stiffness_assemblies=0, new_equilibrium_solves=0,
                  historical_W=None, historical_H0=None,
                  note='Only complete matrices whose raw hash equals the original registration are exported as target inputs.')
    output=a.out/REPORT
    def save():
        content=(json.dumps(report,separators=(',',':'),allow_nan=False)+'\n').encode()
        require(len(content)<100000,'Oversized input analysis')
        tmp=output.with_suffix('.part')
        tmp.write_bytes(content)
        tmp.replace(output)
    angular_index = np.arange(3528,dtype='<i8').reshape(49,24,3)
    radial_index = np.arange(1836,dtype='<i8').reshape(17,36,3)
    def compare(label,k,m,extras,target):
        stems = []
        if k<=24:
            ids = angular_index[:2*m+1,:k].ravel()
            stems.append(('H080_angular',r[:6,ids],ids))
        if m<=8:
            ids = radial_index[:2*m+1,:k].ravel()
            stems.append(('H080_radial',radial[:,ids],ids))
        observed = []
        recovered = None
        def check_candidate(name, A):
            nonlocal recovered
            digest = raw(A)
            hit = digest == target
            observed.append(dict(source=name,raw=digest,matched=hit))
            if hit and recovered is None:
                recovered = array_file(a.out,'original_upper_'+label,A)
        tails = dict(H080_angular=r[:6,3528:3528+extras],H080_radial=radial[:,1836:1836+extras])
        if extras==15:
            tails['H040_old_F15']=old[:6,612:627]
            tails['H040_phase_F15']=phase[:6,612:627]
        else:
            tails['H040_phase27']=phase[:6,612:639]
            tails['H040_old_F15_and_phase12']=np.column_stack((old[:6,612:627],phase[:6,627:639]))
        if k==12 and m==8 and extras==15:
            check_candidate('H040_direct_seven_rows_first_six',old[:6])
        stem_sources = {}
        for name,regular,indices in stems:
            stem_sources[name] = dict(regular_raw=raw(regular),index_raw=raw(indices),
                                      physical_rows=regular.shape[1],ordering='harmonic,radial,Cartesian')
            for added,tail in tails.items():
                check_candidate(name+'+'+added,np.column_stack((regular,tail)))
        report['cases'][label]=dict(registered=target,K=k,M=m,shape=[6,(2*m+1)*k*3+extras],
            regular_sources=stem_sources,extra_columns=extras,candidates=observed,recovered=recovered)
        save()
    for label,k,n in [('K12',12,15),('K16',16,15),('phase16',16,27),('bulk20',20,15),
                      ('K20',20,27),('bulk24',24,15),('K24',24,27),('K28',28,27),('K32',32,27),
                      ('K36',36,27)]:
        compare('H020_'+label,k,8,n,targets[label])
    compare('H060_M20',24,20,15,h6[0]['A_sha256'])
    compare('H060_M24',24,24,15,h6[1]['A_sha256'])
    return report


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','grid-dir','out'):
        parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    run(parser.parse_args())

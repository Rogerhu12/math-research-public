"""Read the measured 90-degree M11 thinner-wall sections and both conditional flanks."""
import inspect
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from types import FunctionType
from zipfile import ZipFile

import receive_a90_actual_positive_neighbor_wall_archive_4f20805d as wall


def cursors(z):
    result={}
    for name in sorted(z.namelist()):
        if not name.startswith('points/') or not name.endswith(
                ('/progress.json','/physical_stop.json','/states/blocks/full_section/index.json',
                 '/states/blocks/fixed_wall_k_C/index.json')):
            continue
        raw=z.read(name)
        doc=json.loads(raw)
        keys=('status','h_mm','C_mm','order','completed','total','parent','x_sha256','checkpoint_sha256','contract_sha256','reason')
        result[name]=dict(bytes=len(raw),sha256=wall.digest(raw),**{k:doc[k] for k in keys if k in doc})
    return result


def original_record(spec):
    path = wall.BASE / spec['path']
    if path.is_file():
        raw = path.read_bytes()
    else:
        raw = subprocess.check_output(['git', 'show', spec['ref'] + ':./' + spec['path']], cwd=wall.BASE)
    wall.require(len(raw) == spec['bytes'] and wall.digest(raw) == spec['sha256'], 'Different original center record')
    return json.loads(raw)


def m11_state_reader():
    body = inspect.getsource(wall.state)
    old = "m['M']==9"
    wall.require(body.count(old) == 1, 'Changed source-state reader')
    body = body.replace(old, "m['M']==11").replace('original_F15_plus_24_source=True',
                                                    'original_M11_F15_plus_24_source=True')
    scope = dict(wall.state.__globals__)
    exec(compile(body, wall.__file__ + '::M11_state', 'exec'), scope)
    return scope['state']


def measure_archive(z, p, original, center, parent_source):
    c = center['centers']['G5']
    native = original_record(center['inputs']['sources']['M11_middle'])['native_source']
    D = parent_source['fixed_section_D_sha256']
    L = parent_source['one_mm_radial_lift_sha256']
    wall.require(parent_source['checkpoint_sha256'] == c['state'] and parent_source['x_sha256'] == c['x'] and
                 parent_source['C_mm'] == c['C_mm'] and parent_source['h_mm'] == c['h_mm'] and
                 parent_source['order'] == 5 and parent_source['K'] == 65 and parent_source['M'] == 11 and
                 parent_source['angle_deg'] == 90 and D == native['fixed_basis_sha256'] and
                 parent_source['source_block_coverage']['full_section'] == c['full_section'] and
                 parent_source['parent'] == c['parent'], 'Different measured M11 parent or original source coverage')
    names=set(z.namelist())
    wall.require(len(names)==len(z.namelist()),'Duplicate archive member')
    if 'measured_wall_side.json' not in names:
        report=dict(status='original_wall_report_absent',measured_minimum=None,flanks={})
        for name in ('identity.json','incomplete.json'):
            if name in names:
                report[name]=json.loads(z.read(name))
        report.update(producer={k:p[k] for k in ('run_id','job_id','archive_id','archive_bytes','archive_sha256')},
                      original_physical_cursors=cursors(z))
        return report
    state = m11_state_reader()
    measure = FunctionType(wall.measure.__code__, dict(wall.measure.__globals__, state=state), wall.measure.__name__)
    body = inspect.getsource(wall.read)
    left = "    identity=document('identity.json')"
    right = '    parent=first'
    wall.require(body.count(left)==body.count(right)==1,'Different source traversal')
    start, end = body.index(left), body.index(right)
    head = """    identity=document('identity.json')
    raw=document('measured_wall_side.json')
    first=(c['state'],c['x'],c['C_mm'],c['h_mm'])
    h,ratio=original['target_h_mm'],original['relative_wall']
    src=raw['source']
    saved=raw['original_reference_and_seed']
    require(identity['request_sha256']==p['producer_request'][1] and
            raw['contract']==identity['contract']==src['study'] and
            raw['parent']==original['parent_state_sha256']==saved['center_G5_state']==first[0] and
            raw['parent_source']==center['inputs']['source'] and
            raw['parent_source_linear_h_envelope_mm']==center['local_source_linear_h_envelope_mm'] and
            saved['center_full_section']==c['full_section'] and not saved['original_G5_tangent_reassembled'] and
            saved['source_tangent']['H_sha256']==c['full_tangent']['H_sha256'] and
            not saved['source_tangent']['original_full_tangent_reassembled'] and
            raw['measured_fold_source']==original['measured_fold'] and
            raw['finite_space_registration']==native['natural_reference']['new_sha256'] and
            c['h_mm']==raw['local_fold_h_mm']==center['local_M11_fold_h_mm'] and
            raw['target_h_mm']==h==ratio*c['h_mm'] and raw['relative_wall']==ratio==.99 and
            raw['side']==original['side']=='thinner' and src['angle_deg']==90 and
            src['K']==65 and src['M']==11 and src['physical_h_mm']==h and
            src['source']==parent_source['source_sha256'] and src['fixed_section']==D and src['radial_lift']==L and
            center['physical_dimension']==4524 and center['fixed_section_dimension']==4516,
            'Different measured M11 source, center or control frame')
    setup=dict(contract=identity['contract'],h_mm=h,degree=90,old_native_columns=4500,added_columns=24,
               fixed_section_dimension=4516,source=src['source'],D=D,L=L)
"""
    body=body[:start]+head+body[end:]
    for before, after in [('physical_columns=3744,fixed_C_and_S_directions=3736','physical_columns=4524,fixed_C_and_S_directions=4516'),
                          ("original_eight_row_projector_error=replay['old_to_current_projector_error']",
                           "original_D_sha256=D,original_radial_lift_sha256=L,original_H_sha256=c['full_tangent']['H_sha256']")]:
        wall.require(body.count(before)==1,'Changed original wall report format')
        body=body.replace(before,after)
    before="if flank['measured_reaction_sign']==1 and flank['measured_slope_sign']==sign:"
    wall.require(body.count(before)==1,'Changed original flank registration')
    body=body.replace(before,before[:-1]+" and side in raw.get('positive_flanks',{}):")
    scope=dict(wall.read.__globals__,measure=measure,c=c,D=D,L=L,native=native,parent_source=parent_source)
    exec(compile(body, wall.__file__+'::M11_thinner_wall','exec'),scope)
    result=scope['read'](z,p,original,center,wall.observation_reader(p))
    result['original_physical_cursors']=cursors(z)
    return result


def run(a, p):
    for path, value in p['operators'].items():
        wall.archived.original(wall.BASE/path, value)
    original = wall.registered(p['producer_request'])
    job = wall.registered(p['producer_job'])
    wall.require(job['name']==p['case'] and job['script']==p['producer_script'] and
                 job['args'][job['args'].index('--request-sha')+1]==p['producer_request'][1],'Different M11 side execution')
    center = wall.registered(original['measured_fold'])
    parent = original_record(center['inputs']['sources']['G5_progress'])
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.out.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        archive=Path(tmp)/'original.zip'
        wall.archived.archive_download(p,archive)
        with ZipFile(archive) as z:
            result=measure_archive(z,p,original,center,parent)
    wall.archived.save(a.out/'actual_90_degree_M11_thinner_wall_and_conditional_flanks.json',result)
    print(json.dumps(dict(status=result['status'],minimum=result['measured_minimum'],flanks=list(result['flanks'])),
                     allow_nan=False,separators=(',',':')),flush=True)
    return result

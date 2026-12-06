"""Read the two registered K81 neighboring walls from their own original archives."""
import inspect
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from types import FunctionType
from zipfile import ZipFile

import read_a90_M11_actual_thinner_neighbor_wall_and_conditional_flanks_4f20805d as previous


wall, require = previous.wall, previous.wall.require


def checked_center(p):
    original = wall.registered(p['producer_request'])
    job = wall.registered(p['producer_job'])
    require(job['script'] == p['producer_script'] and job['name'] == p['case'] and
            job['args'][job['args'].index('--request-sha')+1] == p['producer_request'][1],
            'Different original K81 wall execution')
    fold = next(row for row in wall.registered(original['measured_fold'])['cases'] if row['degree'] == 30)
    archive = next(row for row in wall.registered(original['fold_registration'])['cases']
                   if (row['run'], row['job']) == (fold['run'], fold['job']))
    sources = archive['sources']
    center = previous.original_record(sources['report'])
    m = previous.original_record(sources['G5_progress'])
    registration = previous.original_record(sources['material'])
    c = center['measured_centers']['G5']
    g = fold['by_rule']['G5']
    require((fold['K'], fold['M'], fold['physical'], fold['fixed']) == (81,9,4656,4648) and
            fold['archive_sha256'] == archive['archive_sha256'] and
            center['contract'] == m['profile_contract'] and
            center['source_G3_G5_at_same_h_C'] and
            m['checkpoint_sha256'] == c['npz_sha256'] == g['state'] == original['parent_state_sha256'] and
            m['x_sha256'] == c['x_sha256'] == g['x_sha256'] and
            m['parent']['state_sha256'] == center['measured_centers']['G3']['npz_sha256'] == fold['by_rule']['G3']['state'] and
            m['source_block_coverage']['full_section']['index_sha256'] == g['H_index'] and
            m['source_block_coverage']['full_section']['completed_blocks'] == 556 and
            (m['order'],m['angle_deg'],m['K'],m['M'],m['mode'],m['status']) == (5,30,81,9,'section','solved') and
            m['h_mm'] == c['h_mm'] == fold['local_fold_h_mm'] and m['C_mm'] == c['C_mm'] and
            c['full_tangent']['H_sha256'] == g['H_sha256'] and registration['natural_h_mm'] == .05,
            'Different physical source, local center or natural reference')
    owner = {k:v for k,v in archive.items() if k != 'sources'}
    owner.update(run_id=archive['run'],job_id=archive['job'])
    return original,center,m,registration,owner


def setup_at_wall(document,p,original,center,m,registration,owner):
    identity = document('identity.json')
    replay = document('actual_K81_center_replay.json')
    raw = document('measured_wall_side.json')
    source = raw['source']
    c = center['measured_centers']['G5']
    first = (c['npz_sha256'],c['x_sha256'],c['C_mm'],c['h_mm'])
    h,ratio = original['target_h_mm'],original['relative_wall']
    require(identity['request_sha256'] == p['producer_request'][1] and
            raw['contract'] == identity['contract'] == source['study'] and
            raw['original_reference_and_seed'] == replay and raw['parent_source'] == owner and
            replay['original_parent'] == raw['parent'] == first[0] and
            raw['parent_source_linear_h_envelope_mm'] == center['local_source_linear_h_envelope_mm'] and
            raw['measured_fold_source'] == original['measured_fold'] and
            raw['local_fold_h_mm'] == first[3] and raw['target_h_mm'] == source['physical_h_mm'] == h == ratio*first[3] and
            raw['side'] == original['side'] and raw['relative_wall'] == ratio == {'thinner':.99,'thicker':1.01}[original['side']] and
            raw['finite_space_registration'] == registration['reference_sha256'] and
            replay['source_full_section'] == m['source_block_coverage']['full_section'] and
            replay['original_D'] == m['fixed_section_D_sha256'] and replay['original_L'] == m['one_mm_radial_lift_sha256'] and
            replay['original_radial_tangent'] == c['full_tangent']['radial_tangent_sha256'] and
            replay['original_wall_tangent'] == c['full_tangent']['wall_tangent_sha256'] and
            not replay['center_H_reassembled'] and replay['source_tangent']['H_sha256'] == c['full_tangent']['H_sha256'] and
            (source['K'],source['M'],source['angle_deg']) == (81,9,30) and source['source'] == m['source_sha256'] and
            source['fixed_section'] == replay['current_D'] and source['radial_lift'] == replay['current_L'],
            'Different actual K81 wall, control, source or parent')
    setup = dict(contract=identity['contract'],h_mm=h,degree=30,old_native_columns=4632,added_columns=24,
                 fixed_section_dimension=4648,source=source['source'],D=source['fixed_section'],L=source['radial_lift'])
    return first,raw,h,ratio,setup,replay


def read(z,p,original,center,m,registration,owner):
    names = set(z.namelist())
    require(len(names) == len(z.namelist()),'Duplicate member in original source archive')
    if 'measured_wall_side.json' not in names:
        result = dict(status='wall_report_absent',measured_minimum=None,flanks={})
        for name in ('identity.json','incomplete.json','actual_K81_center_replay.json'):
            if name in names:
                result[name] = json.loads(z.read(name))
    else:
        state_source = inspect.getsource(wall.state)
        require(state_source.count("m['K']==65") == 1,'Changed K81 state checker')
        state_scope = dict(wall.state.__globals__)
        exec(compile(state_source.replace("m['K']==65","m['K']==81"),wall.__file__+'::K81','exec'),state_scope)
        measure = FunctionType(wall.measure.__code__,dict(wall.measure.__globals__,state=state_scope['state']),wall.measure.__name__)
        body = inspect.getsource(wall.read)
        start,end = "    identity=document('identity.json')","    parent=first"
        require(body.count(start) == body.count(end) == 1,'Changed original wall traversal')
        head = '    first,raw,h,ratio,setup,replay = setup_at_wall(document,p,original,center,m,registration,owner)\n'
        body = body[:body.index(start)]+head+body[body.index(end):]
        for old,new in (
            ('controls=dict(degree=90,physical_columns=3744,fixed_C_and_S_directions=3736',
             'controls=dict(degree=30,physical_columns=4656,fixed_C_and_S_directions=4648'),
            ("original_eight_row_projector_error=replay['old_to_current_projector_error']",
             "original_H_sha256=replay['source_tangent']['H_sha256'],current_D=setup['D'],current_L=setup['L']"),
            ("if flank['measured_reaction_sign']==1 and flank['measured_slope_sign']==sign:",
             "if flank['measured_reaction_sign']==1 and flank['measured_slope_sign']==sign and side in raw.get('positive_flanks',{}):")):
            require(body.count(old) == 1,'Changed original wall readback or conditional flank')
            body=body.replace(old,new)
        scope=dict(wall.read.__globals__,measure=measure,setup_at_wall=setup_at_wall,m=m,registration=registration,owner=owner)
        exec(compile(body,wall.__file__+'::K81_wall','exec'),scope)
        result=scope['read'](z,p,original,center,wall.observation_reader(p))
    result['original_physical_cursors']=previous.cursors(z)
    return result


def run(a,p):
    for name,sha in p['operators'].items():
        wall.archived.original(wall.BASE/name,sha)
    inputs=checked_center(p)
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        path=Path(tmp)/'original.zip'
        wall.archived.archive_download(p,path)
        with ZipFile(path) as z:
            result=read(z,p,*inputs)
    wall.archived.save(a.out/'actual_a30_K81_neighbor_wall_and_flank_fields.json',result)
    return result

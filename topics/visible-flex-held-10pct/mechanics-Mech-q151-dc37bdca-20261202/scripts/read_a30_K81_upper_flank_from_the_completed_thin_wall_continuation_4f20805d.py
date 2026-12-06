"""Read the continuation of the upper flank at 99 percent of the measured 30-degree K81 fold thickness."""
import argparse
import inspect
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from types import FunctionType
from zipfile import ZipFile

import read_a30_K81_two_measured_neighbor_walls_and_conditional_flanks_4f20805d as first

wall, require = first.wall, first.require


def read(z, registration, proof, previous):
    names = set(z.namelist())
    require(len(names) == len(z.namelist()), 'Repeated original member')
    documents = {}
    def document(name):
        raw = z.read(name)
        documents[name] = dict(bytes=len(raw), sha256=wall.digest(raw))
        return json.loads(raw)
    result = dict(producer=registration, original_documents=documents, controls=proof['controls'],
                  measured_minimum=proof['measured_minimum'], lower_flank=proof['flanks']['lower_C'],
                  upper_flank=None, upper_steps=[], original_physical_cursors=first.previous.cursors(z))
    if 'incomplete.json' in names:
        result['incomplete'] = document('incomplete.json')
    if 'measured_wall_side.json' not in names:
        result['status'] = 'continued_wall_report_absent'
        return result
    raw = document('measured_wall_side.json')
    identity = document('identity.json')
    seed = document('K81_retained_upper_source.json')
    cursor = proof['original_physical_cursors']['points/section-022/G3/progress.json']
    head = proof['original_physical_cursors']['points/section-022/G3/states/blocks/full_section/index.json']
    h = proof['controls']['h_mm']
    origin = raw['source']
    continued = raw['upper_continuation_source']
    require(identity['request_sha256'] == previous['producer_request'][1] and
            identity['contract'] == raw['contract'] == origin['study'] == continued['study'] and
            raw['target_h_mm'] == h == .99*raw['local_fold_h_mm'] and raw['parent'] == proof['original_center']['state_sha256'] and
            raw['minimum'] == proof['measured_minimum'] and raw['minimum']['measured_reaction_sign'] == -1 and
            (origin['K'],origin['M'],origin['angle_deg']) == (81,9,30) and
            seed['original_source'] == origin and seed['current_source'] == continued and
            origin['source'] == continued['source'] and origin['fixed_section'] == proof['current_D'] and
            origin['radial_lift'] == proof['current_L'] and
            seed['original_first_upper'] == cursor['parent']['state_sha256'] and
            seed['pending_state'] == cursor['checkpoint_sha256'] and seed['original_95_blocks'] == head and
            (head['completed'],head['total']) == (95,328), 'Different actual branch or saved G3 prefix')
    lower = result['lower_flank']
    for key in ('h_mm','C_mm','measured_force_interval_N','measured_slope_interval_N_per_mm'):
        require(raw['positive_flanks']['lower_C'][key] == lower[key], 'Different retained lower flank')
    state_src = inspect.getsource(wall.state)
    require(state_src.count("m['K']==65") == 1, 'Different fixed-section source reader')
    state_env = dict(wall.state.__globals__)
    exec(compile(state_src.replace("m['K']==65","m['K']==81"),wall.__file__+'::K81','exec'),state_env)
    measure = FunctionType(wall.measure.__code__,dict(wall.measure.__globals__,state=state_env['state']),wall.measure.__name__)
    compare = wall.observation_reader(previous)
    minimum = next(row for row in proof['local_sections'] if row.get('status') == 'local_minimum_measured')
    parent = (minimum['by_rule']['G5']['state_sha256'], minimum['by_rule']['G5']['x_sha256'], minimum['C_mm'], h)
    positive = raw.get('positive_flanks',{}).get('upper_C')
    for i,step in enumerate(raw['flank_steps']['upper_C']):
        if not step.get('continuation_accepted'):
            continue
        source = origin if i == 0 else continued
        setup = dict(contract=raw['contract'],degree=30,h_mm=h,old_native_columns=4632,added_columns=24,
                     fixed_section_dimension=4648,source=source['source'],D=source['fixed_section'],L=source['radial_lift'])
        _,child,parents,field = measure(z,step['measurement'],setup,parent,compare)
        edge = step['local_continuation']
        require((edge['parent_checkpoint'],edge['parent_x'],edge['parent_C_mm']) == parent[:3] and
                edge['literal_G3_parent'] == parents['G3'] and edge['literal_G5_parent'] == parents['G5'] and
                edge['oriented_actual_increment'] > 0 and edge['correction_to_predictor_ratio'] <= 1 and
                field['C_mm'] > parent[2], 'Broken continuation from the measured negative minimum')
        if i == 0:
            require(child[0] == seed['original_first_upper'] and edge['source_path'] == 'section-021',
                    'Different first upper field')
        elif i == 1:
            require(edge['source_path'] == 'section-022' and field['C_mm'] == cursor['C_mm'],
                    'Different second upper control')
        result['upper_steps'].append(dict(parent=parent[0], source_path=edge['source_path'], measurement=field))
        parent = child
        if positive and all(field[k] == positive[k] for k in ('h_mm','C_mm','measured_force_interval_N','measured_slope_interval_N_per_mm')):
            require(field['measured_reaction_sign'] == field['measured_slope_sign'] == 1,
                    'Different measured sign at the upper flank')
            result['upper_flank'] = field
    require((positive is None) == (result['upper_flank'] is None), 'Reported upper flank lacks its two original source states')
    result['seed'] = dict(original_index=head, parent=cursor['parent'], original_partial_state=cursor['checkpoint_sha256'])
    result['status'] = raw['status']
    return result


def run(a,p):
    for name,signature in p['operators'].items():
        wall.archived.original(wall.BASE/name,signature)
    request = wall.registered(p['producer_request'])
    job = wall.registered(p['producer_job'])
    previous = wall.registered(request['archive_registration'])
    proof = first.previous.original_record(request['actual_readback'])
    require(job['name'] == p['case'] and job['script'] == p['producer_entry'][0].split('/')[-1] and
            job['args'][job['args'].index('--request-sha')+1] == p['producer_request'][1] and
            proof['producer']['archive_sha256'] == previous['archive_sha256'] and
            proof['controls']['physical_columns'] == 4656 and proof['controls']['fixed_C_and_S_directions'] == 4648 and
            set(proof['flanks']) == {'lower_C'}, 'Different K81 wall continuation')
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as folder:
        path = Path(folder)/'upper.zip'
        wall.archived.archive_download(p,path)
        with ZipFile(path) as z:
            stamp = {key:p[key] for key in ('case','run_id','job_id','source_commit','archive_id','archive_bytes','archive_sha256')}
            result = read(z,stamp,proof,previous)
    wall.archived.save(a.out/'actual_a30_K81_continued_thin_upper_flank.json',result)
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for flag in ('out','grid-dir','request'):
        parser.add_argument('--'+flag,type=Path,required=True)
    parser.add_argument('--request-sha',required=True)
    args = parser.parse_args()
    run(args,wall.registered([str(args.request),args.request_sha]))

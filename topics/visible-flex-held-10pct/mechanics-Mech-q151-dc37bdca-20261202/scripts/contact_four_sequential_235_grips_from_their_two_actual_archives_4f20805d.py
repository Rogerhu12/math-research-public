"""Continue a held solution from the two signed chronological archives which contain its actual parent."""
import argparse
import json
import re
from pathlib import Path
from types import FunctionType
from unittest.mock import patch
from zipfile import ZipFile

import contact_four_actual_223_archives_to_first_return_4f20805d as donor
import contact_H040_fixed_free_H080_soft_sync_from_both_actual_232_sources_4f20805d as archives

HERE = Path(__file__).resolve()
BASE = HERE.parents[1]
DONOR = 'b76fb8f40b842a0592d6927ca11b3fb4868906899b6fe62c03866cdcfd12a1d9'
POINTER = '29d2c663aac84880089b598d26b88f4c1d2bd697cdda09578d37347fef13b18a'
check, digest = archives.check, archives.digest


def direct(a, source, key, count):
    import contact_H020_fixed_sync_H040_soft_free_selected_material_and_allocated_tiles_4f20805d as free
    import contact_H040_fixed_sync_639_original_pad_rules_and_current_G5_search_4f20805d as fixed
    archived = free.old
    change = archived.changed
    def apply(fn, edits, **scope):
        if fn is archived.previous.restore_archive:
            old = "len(reg['previous_nodes'])==source['accepted_count']"
            edits = [*edits, (old, "len(reg['previous_nodes'])==actual_parent_count")]
            scope['actual_parent_count'] = count
        return change(fn, edits, **scope)
    with patch.object(archived, 'changed', apply):
        if key == (.4, 'fixed-sync'):
            check(digest(Path(fixed.__file__).read_bytes()) == donor.FILES[Path(fixed.__file__).name][2],
                  'Different fixed synchronous material source')
            with patch.object(fixed, 'HERE', source):
                return fixed.main(a)
        check(key in ((.2, 'fixed-sync'),(.4, 'H040-compliant-free')) and
              digest(Path(free.__file__).read_bytes()) == donor.FILES[Path(free.producer.__file__).name][2],
              'Different original held material search')
        with patch.object(free.producer, 'HERE', source):
            return free.run(a)


def synchronous_six(a, source, count):
    import contact_H060_639_measured_prefix_retained_cartesian_source_4f20805d as worker
    check(digest(Path(worker.__file__).read_bytes()) == donor.FILES[Path(worker.__file__).name][2],
          'Different measured 0.6 mm source')
    if a.stage == 'select':
        # Let the original CPU profile selector dispatch this entry. The child's argv still carries the signed request.
        original = worker.previous.owner.main
        selector = FunctionType(original.__code__, dict(original.__globals__, __file__=str(HERE)),
                                original.__name__, original.__defaults__, original.__closure__)
        return selector(a)
    bind = worker.changed
    def original_body(function, old, new, **names):
        if function is worker.previous.restore:
            # The original physical request in Git was signed before its count existed.
            # The earlier archive pointer supplies that count, after the full predecessor comparison in run().
            marker = '"len(reg[\'previous_nodes\'])==source[\'parent\'][\'last_accepted_index\']+1"'
            import inspect
            text = inspect.getsource(function)
            check(text.count(marker)==1 and text.count(old)==1,'Changed complete-archive restoration')
            scope = dict(function.__globals__, **names)
            code = text.replace(marker, '"len(reg[\'previous_nodes\'])=='+str(count)+'"').replace(old,new)
            exec(compile(code,str(HERE)+'::signed_archive_restore','exec'),scope)
            return scope[function.__name__]
        return bind(function,old,new,**names)
    with patch.object(worker,'HERE',source), patch.object(worker,'changed',original_body):
        return worker.run(a)


def run(a):
    nested = a.plan is not None
    key = 'plan' if nested else 'resume'
    path, signature = getattr(a,key),getattr(a,key+'_sha256')
    raw = path.read_bytes()
    check(digest(raw)==signature and digest(Path(donor.__file__).read_bytes())==DONOR and
          digest(Path(archives.__file__).read_bytes())==POINTER,'Different material operator or archive request')
    plan = json.loads(raw)
    reg = plan['actual_archive'] if nested else plan
    original_path, original_sha = reg['producer_entry']
    original = BASE/original_path
    check(digest(original.read_bytes())==original_sha and
          ((original.resolve()==Path(donor.__file__).resolve() and reg['run_id']==47595560239 and
            reg['source_commit']=='6525aad02042abbc3ec2083feb5519edaab81050') or original.resolve()==HERE),
          'Different numerical producer')
    previous_path, previous_sha = reg['producer_request']
    signed = (BASE/previous_path).read_bytes()
    check(digest(signed)==previous_sha,'Different original numerical request')
    older_plan = json.loads(signed)
    parent = older_plan['actual_archive'] if nested else older_plan
    if nested:
        a.registration_sha256=plan['physical_sha256']
    check(parent['archive_id']!=reg['archive_id'] and reg['archive_bytes']==reg['zip_bytes'] and
          reg['source_registration_sha256']==parent['source_registration_sha256']==a.registration_sha256 and
          reg['physical_model']==parent['physical_model'],'Different physical parent or material control problem')
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    before, before_sha, _ = archives.pointer(a,parent)
    current, current_sha, size = archives.pointer(a,reg)
    prior, nodes = before['nodes'],current['nodes']
    archive = a.grid_dir/('original_'+str(reg['archive_id'])+'.zip')
    inherited_file = ('resolved_223_original_chronological_registration.json' if original_sha==DONOR else
                      'resolved_chronological_registration_from_two_measured_archives.json')
    with ZipFile(archive) as z:
        document=json.loads(z.read(inherited_file))
        received = document['actual_archive'] if nested else document
        stops = {}
        for member in z.namelist():
            if re.fullmatch(r'failure(?:_[a-z]+)*\.json', member):
                payload = z.read(member)
                failure = json.loads(payload)
                stops[member] = dict(sha256=digest(payload), bytes=len(payload),
                    kind=failure.get('type',failure.get('error')), message=failure.get('message',failure.get('error')))
    a.out.mkdir(parents=True,exist_ok=True)
    proof = dict(archive_id=reg['archive_id'],archive_sha256=reg['archive_sha256'],
                 previous_archive_id=parent['archive_id'],prior_count=len(prior),current_count=len(nodes),
                 current_pointer_sha256=current_sha,prior_pointer_sha256=before_sha,stop_records=stops)
    (a.out/'same_control_original_archive_stop_and_counts.json').write_text(json.dumps(proof,indent=2)+'\n')
    check(any(row['kind']=='TimeoutError' for row in stops.values()),'Original chronological solver did not report a time limit')
    check(received['archive_id']==parent['archive_id'] and received['archive_sha256']==parent['archive_sha256']
          and received['pointer_sha256']==before_sha and received['accepted_count']==len(prior)
          and received['physical_model']==before['physical_model'],'Different archived incoming parent')
    check(0<len(prior)<=len(nodes)<145 and all(prior.get(i)==v for i,v in received['previous_nodes'].items()) and
          all(nodes.get(i)==v for i,v in prior.items()),'Different original chronological prefix')
    model = current['physical_model']
    reg.update(previous_nodes=prior,accepted_count=len(nodes),pointer_sha256=current_sha,producer_output_bytes=size,
               physical_model=model,previous_actual_pointer_sha256=before_sha)
    if nested:
        check((model['fixture'], reg['allowed_shell'],reg['spring_coordinates'])==('H060-fixed-sync',632,0),
              'Different 0.6 mm control')
        plan.update(parent=dict(last_accepted_index=len(nodes)-1,physical_model=model,zip_bytes=reg['archive_bytes']),
                    producer_output_bytes=size,parent_producer=original_sha)
    a.out.mkdir(parents=True,exist_ok=True)
    resolved=a.out/'resolved_chronological_registration_from_two_measured_archives.json'
    resolved.write_text(json.dumps(plan,indent=2,allow_nan=False)+'\n')
    setattr(a,key,resolved)
    setattr(a,key+'_sha256',digest(resolved.read_bytes()))
    if nested:
        return synchronous_six(a,original,len(prior))
    h = model.get('h_mm', .4 if model['fixture']=='H040-compliant-free' else None)
    return direct(a,original,(h,model['fixture']),len(prior))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('cache','grid-dir','out'):
        parser.add_argument('--'+name,type=Path,required=True)
    parents=parser.add_mutually_exclusive_group(required=True)
    for name in ('plan','resume'):
        parents.add_argument('--'+name,type=Path)
        parser.add_argument('--'+name+'-sha256')
    parser.add_argument('--registration',type=Path)
    parser.add_argument('--registration-sha256')
    parser.add_argument('--stage',choices=('select','probe','execute'),default='select')
    parser.add_argument('--profile',default='selection')
    parser.add_argument('--through-index',type=int,default=144,choices=range(145))
    parser.add_argument('--kernel-cache-mib',type=float,default=-1.)
    parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--minutes',type=float,default=270.)
    args=parser.parse_args()
    try:
        raise SystemExit(run(args))
    except Exception as error:
        import traceback
        args.out.mkdir(parents=True,exist_ok=True)
        issue=dict(type=type(error).__name__,error=str(error),trace=traceback.format_exc()[-6000:])
        (args.out/'failure_after_original_archive.json').write_text(json.dumps(issue,indent=2)+'\n')
        raise

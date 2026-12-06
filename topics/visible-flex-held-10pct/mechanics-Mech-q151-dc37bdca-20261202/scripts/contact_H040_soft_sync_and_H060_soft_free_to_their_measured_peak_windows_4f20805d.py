"""Continue the 0.4 mm synchronous and 0.6 mm free-pole grip histories through their measured peak intervals."""
import argparse
import inspect
import json
from pathlib import Path
import sys
from types import FunctionType
from unittest.mock import patch

import contact_four_sequential_235_grips_from_their_two_actual_archives_4f20805d as archived
import contact_H040_soft_sync_639_current_G5_from_registered_quadratures_4f20805d as soft

HERE = Path(__file__).resolve()
SOFT4 = '6f8af8bc55263097bc25e82c4e47e5476d9312857353e1e55f58b2ecd90ad55f'
SOFT6 = 'b76fb8f40b842a0592d6927ca11b3fb4868906899b6fe62c03866cdcfd12a1d9'
check = archived.check


def four_mm(a, source, key, count):
    check(key == (.4, 'compliant-sync') and archived.digest(Path(soft.__file__).read_bytes()) ==
          'e96c8538548e50391d73ca732b2f89646a7de962a71e6f63c24a93124b523ba1',
          'Different original 0.4 mm compliant synchronous control')
    transport = soft.measured.previous.archives
    bind = transport.changed
    def apply(fn, edits, **scope):
        if fn is transport.previous.restore_archive:
            old = "len(reg['previous_nodes'])==source['accepted_count']"
            edits = [*edits, (old, "len(reg['previous_nodes'])==actual_parent_count")]
            scope['actual_parent_count'] = count
        if fn.__name__ == 'execute' and fn.__module__ == soft.measured.OWNER:
            loop = '            for i in range(a.through_index+1):'
            edits = [*edits, (loop, '            a.through_index=23\n' + loop)]
        return bind(fn, edits, **scope)
    argv = list(sys.argv)
    argv[argv.index('--resume')+1] = str(a.resume)
    argv[argv.index('--resume-sha256')+1] = a.resume_sha256
    with patch.object(soft,'HERE',source), patch.object(transport,'changed',apply), patch.object(sys,'argv',argv):
        return soft.run(a)


def six_mm(a, source, count):
    import contact_H060_639_measured_prefix_retained_cartesian_source_4f20805d as worker
    owner = worker.previous.owner
    previous = owner.follow_measured
    def follow_window(follow, args, *state):
        # The original selector sets its complete schedule before calling this physical history.
        args.through_index = 24
        return previous(follow, args, *state)
    original = archived.synchronous_six
    child = FunctionType(original.__code__, dict(original.__globals__, HERE=HERE), original.__name__,
                         original.__defaults__, original.__closure__)
    with patch.object(owner, 'follow_measured', follow_window):
        return child(a, source, count)


def run(a):
    nested = a.plan is not None
    key = 'plan' if nested else 'resume'
    raw = getattr(a, key).read_bytes()
    check(archived.digest(raw) == getattr(a, key+'_sha256') and
          archived.digest(Path(archived.__file__).read_bytes())=='51fab416219b0e4c0b3be452fff90840164fef7ef1703fc68bc9d4cf25da82e9',
          'Different numerical request or chronological restoration')
    plan = json.loads(raw)
    reg = plan['actual_archive'] if nested else plan
    path, signature = reg['producer_entry']
    source = archived.BASE/path
    original = SOFT6 if nested else SOFT4
    case = 'H060-compliant-free' if nested else 'compliant-sync'
    first, last = (22,24) if nested else (19,23)
    window = reg['requested_window']
    check((window['first_accepted_index'],window['last_index']) == (first,last) and
          reg['physical_model']['fixture']==case and archived.digest(source.read_bytes())==signature and
          (signature==original or source.resolve()==HERE),'Different measured branch or control range')
    # The pointer and endpoint for the first dispatch were already recovered by the published load reader.
    # A resumed run verifies its own later pointer and all preceding numerical states instead.
    def verify_pointer(nodes, current_sha, current):
        if source.resolve()==HERE:
            check(first < len(nodes) <= last+1,'Different resumed control interval')
            return
        index = str(first)
        selected = nodes[index]['selected']
        state = current['candidates'][index+'/'+selected]
        check(current_sha==window['source_pointer_sha256'] and len(nodes)==first+1 and
              'path_objects/'+state['state']==window['first_endpoint'],
              'Different measured beginning of this control interval')
    method = archived.run
    body = inspect.getsource(method)
    first_source = "original.resolve()==Path(donor.__file__).resolve() and reg['run_id']==47595560239 and"
    first_commit = "reg['source_commit']=='6525aad02042abbc3ec2083feb5519edaab81050'"
    anchor = "    model = current['physical_model']"
    edits = [(first_source,"original_sha==expected_original and reg['run_id']==47618942986 and"),
             (first_commit,"reg['source_commit']=='a72c20beec7ce67848ba69c49a1159566b82d6ee'"),
             ("if original_sha==DONOR else","if original_sha==expected_original else"),
             ("('H060-fixed-sync',632,0)","('H060-compliant-free',633,2)"),
             (anchor,"    verify_pointer(nodes,current_sha,current)\n"+anchor)]
    for old, new in edits:
        check(body.count(old)==1,'Changed original chronological restoration: '+old)
        body = body.replace(old,new)
    scope = dict(method.__globals__, HERE=HERE, expected_original=original, direct=four_mm,
                 synchronous_six=six_mm, verify_pointer=verify_pointer)
    exec(compile(body,archived.__file__+'::measured_peak_intervals','exec'),scope)
    return scope['run'](a)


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

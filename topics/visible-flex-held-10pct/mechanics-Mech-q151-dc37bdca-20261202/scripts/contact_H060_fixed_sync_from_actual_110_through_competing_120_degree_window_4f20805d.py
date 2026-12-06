"""Continue the fixed, synchronous 0.6 mm grip through its measured competing 120-degree torque window."""
import argparse
import json
from pathlib import Path
from types import FunctionType
from unittest.mock import patch
from zipfile import ZipFile

import contact_four_sequential_235_grips_from_their_two_actual_archives_4f20805d as archived
import contact_H060_639_measured_prefix_retained_cartesian_source_4f20805d as worker

HERE = Path(__file__).resolve()
ORIGINAL = '51fab416219b0e4c0b3be452fff90840164fef7ef1703fc68bc9d4cf25da82e9'
check, digest = archived.check, archived.digest


def bind(function, **names):
    return FunctionType(function.__code__, dict(function.__globals__, **names), function.__name__,
                        function.__defaults__, function.__closure__)


def window(a, source, count):
    plan = json.loads(a.plan.read_bytes())
    reg = plan['actual_archive']
    period = reg['requested_window']
    first, last = period['first_index'], period['last_index']
    check((first,last)==(22,25) and (plan['fixture'],reg['allowed_shell'],reg['spring_coordinates'])==
          ('H060-fixed-sync',632,0), 'Different grip or competition window')
    archive = a.grid_dir/('original_'+str(reg['archive_id'])+'.zip')
    with ZipFile(archive) as z:
        raw = z.read('source_path_progress.json')
    current = json.loads(raw)
    nodes = current['nodes']
    check(digest(raw)==reg['pointer_sha256'] and len(nodes)==reg['accepted_count'] and
          first+1<=len(nodes)<=last+1,'Different incoming measured source')
    original_node = nodes[str(first)]
    accepted = current['candidates'][str(first)+'/'+original_node['selected']]
    check('path_objects/'+accepted['state']==period['endpoint'] and
          accepted['x_sha256']==period['x_sha256'] and accepted['d_sha256']==period['d_sha256'],
          'Different 110-degree stationary field')
    if source.resolve()!=HERE:
        check(reg['archive_id']==15986573518 and len(nodes)==first+1 and
              reg['pointer_sha256']==period['pointer_sha256'],'Different first numerical archive')
        pending = current['candidates']['23/source_predecessor']
        check(all(pending.get(k)==v for k,v in period['candidate'].items()),
              'Different saved 115-degree predecessor trial')
    previous = worker.previous.owner.follow_measured
    def follow(f, args, *model):
        args.through_index = last
        return previous(f, args, *model)
    # The original selector starts a fresh child from the registered entry before loading the physical solve.
    with patch.object(worker.previous.owner,'follow_measured',follow):
        return bind(archived.synchronous_six,HERE=HERE)(a,source,count)


def run(a):
    check(a.plan is not None and digest(a.plan.read_bytes())==a.plan_sha256 and
          digest(Path(archived.__file__).read_bytes())==ORIGINAL,'Different measured-path continuation')
    reg = json.loads(a.plan.read_bytes())['actual_archive']
    name, sha = reg['producer_entry']
    source = archived.BASE/name
    check(digest(source.read_bytes())==sha and
          ((source.resolve()==Path(archived.__file__).resolve() and sha==ORIGINAL and
            reg['run_id']==47623333369 and reg['source_commit']=='6ba3a4405679676fb2cbfedf19db735612958544') or
           source.resolve()==HERE),'Different fixed synchronous producer')
    return bind(archived.run,HERE=source,synchronous_six=window)(a)


if __name__=='__main__':
    entry = Path(archived.__file__).read_bytes()
    check(digest(entry)==ORIGINAL,'Different original command-line entry')
    marker = "if __name__=='__main__':"
    text = entry.decode('utf-8')
    check(text.count(marker)==1,'Different argument parser for the measured path')
    exec(compile(text[text.index(marker):], str(HERE)+'::arguments', 'exec'), globals())

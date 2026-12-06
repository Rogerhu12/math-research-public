"""Minimize only the two finger travels before continuing the unfinished 65-degree alternate."""
from contextvars import ContextVar
from functools import wraps
from hashlib import sha256
import inspect
import json
import sys
from pathlib import Path
from textwrap import dedent
from time import monotonic
from types import FunctionType
from unittest.mock import patch

import contact_H020_soft_sync_H080_soft_free_saved_current_material_after_220_4f20805d as previous

HERE = Path(__file__).resolve()
PARENT = Path(previous.__file__).resolve()
PARENT_SHA = 'c95e2db594a5b4b522fe7f0f4a1443516cfa597c123e081b67532a33e3d49084'
SPRINGS_SHA = 'ada87b16780766df392e7eb3148f2b45ec2ef08582a5875ac8c75bff3678a631'
SOURCE_X = 'a52381fa1fe69b7409689a703d1f11f96535cd6849ad99608e8893e66747b9f6'
SOURCE_D = '4f5796b59784a72fe67be0570c6bdfc01df99f11776a2fab4844948387cdf312'
ALTERNATE_X = '1cabb679884c7506139c5f81895cb70960bc5d7a61c49e1009fab9b4c6f3d64f'
ALTERNATE_D = '302df67140005438af1358b29f2323309d81e419bb4161b708be8c8cfaf7dc8f'
MATERIAL_G = '6364c5155887f1256d31f1b81103e45c6efadecc1d4ffab55744439649fe9503'
CURRENT_OPERATOR = '862b3f8c8df3d38cc531965b66071e9bd74a84d77e9bb813de94622a35d47f0e'
old_restore, old_execute = previous.restore, previous.execute


def restore(a, reg):
    # The source archive was produced by the old entry. A future self-resume keeps its own execution identity.
    source = PARENT if reg['producer_entry'][1] == PARENT_SHA else HERE
    scope = dict(old_restore.__globals__, HERE=source)
    return FunctionType(old_restore.__code__, scope, old_restore.__name__)(a, reg)


def install_material_timer(stack, out):
    import contact_parent_stream_rule_4f20805d as parent
    from contact_F15_30deg_fine_4f20805d import save

    cls = parent.StreamedShell
    block, evaluate = cls.block, cls.evaluate
    # A different active block implementation still runs through its original path.
    if sha256(Path(parent.__file__).read_bytes()).hexdigest() != '20f6f365554c5360b4ee05ef6de8e1f6ef405e4f075c240bdc77de9bc9c8bd4e':
        return
    try:
        body = dedent(inspect.getsource(block))
    except (OSError,TypeError):
        return
    begin = "    ref.a,ref.b,_,j=forms(data['y0'])"
    end = "    return block,j"
    if body.count(begin) != 1 or body.count(end) != 1 or block.__code__.co_filename != parent.__file__:
        return
    active = ContextVar('held_reference_material_call', default=None)
    reads = []
    path = out/'G5_material_reference_geometry_time.json'

    def finish_block(stream, started):
        row = active.get()
        if row is not None and row[0] is stream:
            row[1]['reference_geometry_seconds'] += monotonic()-started
            row[1]['reference_tiles'] += 1

    # Leave the original six statements, their inputs, their results and the original shell unchanged.
    body = body.replace(begin,'    started=_clock()\n'+begin)
    body = body.replace(end,'    _finish_reference(self,started)\n'+end)
    ns = dict(block.__globals__,_clock=monotonic,_finish_reference=finish_block)
    try:
        exec(compile(body,parent.__file__+'::reference_time','exec'),ns)
    except (ValueError,SyntaxError,TypeError):
        return
    scoped_block = ns['block']

    @wraps(block)
    def measure_block(stream, index):
        row = active.get()
        if row is None or row[0] is not stream:
            return block(stream,index)
        return scoped_block(stream,index)

    @wraps(evaluate)
    def measure(stream,x):
        if (len(reads) >= 3 or stream.size!=639 or stream.rule.get('kind')!='source' or
                stream.rule.get('order')!=5 or len(stream.u)!=512 or active.get() is not None):
            return evaluate(stream,x)
        record=dict(physical_size=stream.size,h_mm=stream.old.h,source_rule=stream.rule,
                    source_tiles=len(stream.schedule),source_points=sum(len(q)*len(stream.u) for _,_,q,_ in stream.schedule),
                    x_sha256=sha256(x.tobytes(order='C')).hexdigest(),reference_tiles=0,reference_geometry_seconds=0.,
                    completed=False)
        token=active.set((stream,record))
        started=monotonic()
        try:
            result=evaluate(stream,x)
            record['completed']=True
            return result
        finally:
            record['full_source_seconds']=monotonic()-started
            active.reset(token)
            record['natural_fraction_of_observed_source_time']=(record['reference_geometry_seconds']/record['full_source_seconds']
                                                              if record['full_source_seconds']>0 else None)
            reads.append(record)
            try:
                save(path,dict(reads=reads,scope='Original source-construction statements from natural first and second forms through positive weights, measured within actual full gradients.'))
            except (OSError,ValueError,TypeError):
                pass

    stack.enter_context(patch.object(cls,'block',measure_block))
    stack.enter_context(patch.object(cls,'evaluate',measure))


def install(stack, args, reg):
    import contact_639_chronological_chord_and_halfturn_4f20805d as chronology
    import contact_639_ordinary_spring_search_at_fixed_field_4f20805d as springs
    from contact_F15_30deg_fine_4f20805d import raw, save

    if reg['archive_id'] != 15970722981:
        return
    previous.require(previous.digest(Path(springs.__file__).read_bytes()) == SPRINGS_SHA and
                     reg['archive_sha256'] == '3d598c35ed2e8b2872c6249b04c6b10ed9a63062280721ce212b60d3f034d974',
                     'Different native candidate or original fixed-shell spring solver')
    install_material_timer(stack,args.out)
    old_advance = chronology.ChronologicalSearch.advance

    @wraps(old_advance)
    def advance(search, control, predictor, fine, previous_field, native, theta_deg, index, flags,
                known, record, guard, restored=None, finish=None, **options):
        if index == 13 and restored and finish is not None:
            held = restored.get('source_predecessor')
            alternate = restored.get('same_control_native')
            history = finish.__self__
            if (held is not None and alternate is not None and held[2]['completed'] and
                    not alternate[2]['completed'] and control.operator_identity == CURRENT_OPERATOR and
                    control.soft and control.W.shape == (639,632) and history.model == reg['physical_model'] and
                    raw(held[0]) == SOURCE_X and raw(held[1]) == SOURCE_D and
                    raw(alternate[0]) == ALTERNATE_X and raw(alternate[1]) == ALTERNATE_D and
                    fine.name == 'g5t512' and ALTERNATE_X in fine.values and
                    raw(fine.values[ALTERNATE_X][1]) == MATERIAL_G):
                x, d, metadata = alternate
                note = dict(index=index,theta_deg=theta_deg,candidate='same_control_native',x=ALTERNATE_X,
                            incoming_d=ALTERNATE_D,source_gradient=MATERIAL_G,operator=CURRENT_OPERATOR,
                            branch_seed_x=metadata['seed_x'],branch_seed_d=metadata['seed_d'],
                            completed_primary_x=SOURCE_X,blocks=[],accepted_travel_steps=0,current_d=ALTERNATE_D)
                path = args.out/'native65_fixed_shell_travel.json'
                started = monotonic()
                traversals = fine.traversals

                def save_candidate(tx, td, observation):
                    record(index,'same_control_native',metadata['seed_x'],metadata['seed_d'],tx,td,observation)
                    note['current_d'] = raw(td)
                    note['accepted_travel_steps'] += 1
                    report()

                def report():
                    note.update(elapsed_seconds=monotonic()-started,
                                additional_material_traversals=fine.traversals-traversals)
                    save(path,note)

                first = control.read(fine,x,d)
                note['initial'] = springs.measured(history,fine,x,d,first)
                report()
                try:
                    for _ in range(4):
                        d, _, block = springs.spring_steps(control,fine,x,d,save_candidate,guard,history,
                                                           search.emit,index,2)
                        note['blocks'].append(block)
                        count = block['accepted_steps']
                        report()
                        if count < 2:
                            break
                    last = control.read(fine,x,d)
                    note['after'] = springs.measured(history,fine,x,d,last)
                finally:
                    report()
                if note['accepted_travel_steps']:
                    # Reload the true saved iterate with its unchanged original native seed and operator.
                    restored = history.candidates(index)
            else:
                save(args.out/'native65_fixed_shell_travel.json',dict(index=index,attempted=False,
                     operator=control.operator_identity,reason='The specific unfinished archived alternate is unavailable'))
        return old_advance(search,control,predictor,fine,previous_field,native,theta_deg,index,flags,
                           known,record,guard,restored=restored,finish=finish,**options)

    stack.enter_context(patch.object(chronology.ChronologicalSearch,'advance',advance))


def execute(*args):
    values = sys.argv
    resume = Path(values[values.index('--resume')+1]).read_bytes()
    previous.require(previous.digest(resume) == values[values.index('--resume-sha256')+1],
                     'Different signed archive continuation')
    archive_registration = json.loads(resume)
    original = previous.previous.install_after_freeze

    def after(stack, options, registration):
        original(stack,options,registration)
        install(stack,options,archive_registration)

    with patch.object(previous.previous,'install_after_freeze',after):
        return old_execute(*args)


if __name__ == '__main__':
    previous.require(previous.digest(PARENT.read_bytes()) == PARENT_SHA, 'Different original chronological worker')
    with patch.object(previous,'HERE',HERE), patch.object(previous,'execute',execute), patch.object(previous,'restore',restore):
        previous.main()

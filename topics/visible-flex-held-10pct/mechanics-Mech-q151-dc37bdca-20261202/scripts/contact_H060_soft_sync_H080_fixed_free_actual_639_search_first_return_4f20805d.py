"""Resume the measured H060 two-spring or H080 fixed-gap loop with its own physical fields."""
import argparse
import inspect
import json
from pathlib import Path
import sys
import traceback
from types import FunctionType

import contact_H060_soft_sync_H080_fixed_free_chronological_resume_4f20805d as previous

HERE=Path(__file__).resolve()
PARENT='ebae8ae6169a8fd562b79a898bf1406869a806dece93159ed7eba15bd5890e0c'
HELPERS={
    'contact_639_previous_accepted_G5_material_4f20805d.py':'ce53d910fc058e14a5c025b76ae781423334eae7ed8ab1df36583eab53af8630',
    'contact_639_ordinary_spring_search_at_fixed_field_4f20805d.py':'ada87b16780766df392e7eb3148f2b45ec2ef08582a5875ac8c75bff3678a631',
    'contact_H080_fixed_gap_local_material_relax_4f20805d.py':'b2c367ec890ca0b91886fcde828ecdb778622b41f5caa7287bf815773e71acef',
    'contact_639_retained_cartesian_cross_adjoint_4f20805d.py':'6337a1798c205d527392435b56f6b475ce00179ea98ae6c827cd545d0b1c731f',
    'contact_639_measured_material_search_call_times_4f20805d.py':'e7ad76c7eaf861ab6eb4c26ef91fa7b7bea15e036660dfa7d68cc0a553c44be5',
}


def install(stack,a,reg):
    # The owner has just inserted its checked frozen shell directory. Its own
    # imports, including the H080 local relaxer, happen after this hook returns.
    import contact_639_previous_accepted_G5_material_4f20805d as carry
    from contact_639_retained_cartesian_cross_adjoint_4f20805d import install as retained
    from contact_639_measured_material_search_call_times_4f20805d import install as time_sources
    model=reg['physical_model']
    carry.install(stack)
    if model['fixture']=='H060-compliant-sync':
        import contact_639_ordinary_spring_search_at_fixed_field_4f20805d as springs
        previous.check((model['allowed_shell'],model['spring_coordinates'])==(632,2),'Different compliant source')
        springs.install(stack)
    else:
        import contact_H080_fixed_gap_local_material_relax_4f20805d as same_angle
        import contact_source_predict_correct_4f20805d as physical
        previous.check(model['fixture']=='H080-fixed-free' and
                       (model['allowed_shell'],model['spring_coordinates'])==(633,0),'Different fixed source')
        same_angle.install(physical,stack)
    retained(stack,a.out)
    time_sources(stack,a.out)


def restored(a,reg,reader):
    reader(a,reg)
    p=json.loads((a.out/'source_path_progress.json').read_bytes())
    old=reg['previous_nodes']
    previous.check(all(p['nodes'].get(str(i))==old[str(i)] for i in range(len(old))) and
          len(old)>0 and len(old)<=len(p['nodes'])==reg['accepted_count'],'Different accepted chronological prefix')
    model=p['physical_model']
    previous.check(p['request_sha256']==a.registration_sha256 and model==reg['physical_model'] and
                   model['source_rule']=='g5t512' and model['shape_dimension']==639,
                   'Different physical source or shape space')
    last=len(p['nodes'])-1
    key=str(last)
    row=json.loads((a.out/'path_objects'/p['nodes'][key]['summary']).read_bytes())
    selected=p['nodes'][key]['selected']
    current=p['candidates'][key+'/'+selected]
    previous.check(current['completed'] and current['state']==row['endpoint'].split('/')[-1] and
          row['actual']['x_sha256']==current['x_sha256'] and row['actual']['d_sha256']==current['d_sha256'] and
          row['operator_identity']==current['operator_identity'] and row['actual']['projected_inf']<=2e-5,
          'Different last stationary source field')
    previous.save(a.out/'received_physical_prefix.json',
        dict(source=reg['receipt_sha256'],pointer=reg['pointer_sha256'],last=last,x=current['x_sha256'],
             d=current['d_sha256'],operator=current['operator_identity'],source_rule=model['source_rule']))


def run(a):
    check=previous.check
    check(previous.digest(previous.__file__)==PARENT and all(previous.digest(HERE.with_name(k))==v for k,v in HELPERS.items()),
          'Different original physical continuation or registered numerical adapter')
    # The previous reader verifies actual archive size and SHA, the run manifest,
    # the numerical producer, the pointer, the W/A/model, and all consumed members.
    reader=previous.restore_path
    text=inspect.getsource(reader)
    old='PREVIOUS[reg[\'owner_module\']],digest(__file__))'
    check(text.count(old)==1,'Different previous execution identity test')
    env=dict(reader.__globals__,successor_entry_sha256=previous.digest(HERE))
    exec(compile(text.replace(old,"PREVIOUS[reg['owner_module']],digest(__file__),successor_entry_sha256)"),
                 str(HERE)+'::restore','exec'),env)
    restore=env['restore_path']
    execute=previous.execute
    code=inspect.getsource(execute)
    anchor='                from contact_parent_stream_rule_4f20805d import StreamedShell'
    check(code.count(anchor)==1,'Different frozen-shell import or chronological selector')
    env=dict(execute.__globals__,install_measured=install,restore_path=lambda args,reg:restored(args,reg,restore))
    exec(compile(code.replace(anchor,anchor+'\n                install_measured(stack,a,reg)'),str(HERE)+'::physical','exec'),env)
    # Re-point only the child executable. The verified original numerical entry
    # and its physical owner still come from the incoming registration.
    entry=previous.run
    scope=dict(entry.__globals__,execute=env['execute'],__file__=str(HERE))
    start=FunctionType(entry.__code__,scope,entry.__name__,entry.__defaults__,entry.__closure__)
    return start(a)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for k in ('registration','cache','grid-dir','out','resume'):
        parser.add_argument('--'+k,type=Path,required=True)
    for k in ('registration','resume'):
        parser.add_argument('--'+k+'-sha256',required=True)
    parser.add_argument('--through-index',type=int,default=144,choices=range(145))
    parser.add_argument('--minutes',type=float,default=270.)
    parser.add_argument('--kernel-cache-mib',type=float,default=-1.)
    parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--stage',choices=('select','probe','execute'),default='select')
    parser.add_argument('--profile',default='selection')
    args=parser.parse_args()
    try:
        raise SystemExit(run(args))
    except Exception as exc:
        previous.save(args.out/('failure_'+args.stage+'.json'),dict(type=type(exc).__name__,error=str(exc),
                      trace=traceback.format_exc()[-6000:]))
        raise

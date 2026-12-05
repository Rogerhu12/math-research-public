"""Resume two first-return fixtures from the numerical fields in their own original ZIP."""
import argparse
import inspect
import json
from pathlib import Path
import re
import traceback
from types import FunctionType
from zipfile import ZipFile

import contact_H060_soft_sync_H080_fixed_free_actual_639_search_first_return_4f20805d as previous
import contact_190_compliant_chronological_archives_to_measured_return_4f20805d as archive

HERE=Path(__file__).resolve()
shared=previous.previous
check=shared.check
EXPECTED={
    'contact_H060_soft_sync_H080_fixed_free_actual_639_search_first_return_4f20805d.py':'f064c4d53a7f16ea5a05f815b218f54721bc015c9cbe66ba999a1819ddd86945',
    'contact_190_compliant_chronological_archives_to_measured_return_4f20805d.py':'5fd926c193213feedd1af94034c71685c7f219a7eb76511787cad37816514178',
    'contact_previous_G5_early_trial_and_independent_material_4f20805d.py':'62e68d096df8c4e59c98158d45c852d9b0a5baddf5869cacd78fcdb45ff2f8ab',
    'contact_639_save_selected_materials_for_the_original_history_4f20805d.py':'831d9e4ef288bf8580a786602c89d24d5a610dc00681dfdac06de3aa7151e736',
}


def restored(a,reg):
    expected={'H060-compliant-sync':(632,2),'H080-fixed-free':(633,0)}
    model=reg['physical_model']
    check(model['fixture'] in expected and
          (model['allowed_shell'],model['spring_coordinates'])==expected[model['fixture']] and
          model['shape_dimension']==639 and model['source_rule']=='g5t512' and
          reg['producer_entry'][1] in (EXPECTED[Path(previous.__file__).name],shared.digest(HERE)) and
          reg['archive_bytes']==reg['zip_bytes'],'Different original numerical case or archive registration')
    # The original full-archive reader verifies each predecessor, endpoint, operator,
    # full G5 derivative and quadrature cache. Both fixtures always have a length-two
    # travel array, with zero travel in the fixed-gap case.
    parent=archive.restore_archive
    body=inspect.getsource(parent)
    old="model['spring_coordinates']==2,"
    check(body.count(old)==1,'Different archive control identity test')
    env=dict(parent.__globals__,expected_spring=expected[model['fixture']][1])
    exec(compile(body.replace(old,"model['spring_coordinates']==expected_spring,"),str(HERE)+'::archive','exec'),env)
    env['restore_archive'](a,reg)
    pointer=json.loads((a.out/'source_path_progress.json').read_bytes())
    sig=shared.digest(a.out/'source_path_progress.json')
    if reg.get('pointer_sha256') is not None:
        check(sig==reg['pointer_sha256'],'Different original progress document')
    if model['spring_coordinates']==0:
        import numpy as np
        for item in pointer['candidates'].values():
            with np.load(a.out/'path_objects'/item['state'],allow_pickle=False) as f:
                check(not np.any(f['d']),'Different fixed-gap travel')
    combined=a.grid_dir/('original_'+str(reg['archive_id'])+'.zip')
    with ZipFile(combined) as z:
        for name in z.namelist():
            field=re.fullmatch(r'independent_material/(g3t512|g5t256)/[0-9a-f]{64}\.npz',name)
            if name=='selected_previous_G5_material.npz' or field:
                dest=a.out/name
                dest.parent.mkdir(parents=True,exist_ok=True)
                dest.write_bytes(z.read(name))
        for name in ('actual_material_search_call_times.json','material_tangent_refreshes.json'):
            if name in z.namelist():
                data=z.read(name)
                print('ORIGINAL_SEARCH_TIMING '+json.dumps(dict(member=name,sha256=archive.digest(data),
                      data=json.loads(data)),separators=(',',':'),allow_nan=False),flush=True)
                (a.out/('predecessor_'+name)).write_bytes(data)


def measured_owner(owner,reg):
    # Build the same verified producer including its band and G5 source replay.
    # The receiving source constructor compiles the two documented substitutions.
    fn=shared.measured_owner
    text=inspect.getsource(fn)
    anchor='    environment=dict(owner.execute.__globals__,'
    inserted="""    change('            for i in range(a.through_index+1):',
           '            read_physics=record_own_reads(read_physics,hist,identity,model_id,param)\\n'
           '            for i in range(a.through_index+1):')
"""
    check(text.count(anchor)==1,'Different original physical setup')
    text=text.replace(anchor,inserted+anchor.replace('__,','__,record_own_reads=record_own_reads,'))
    from contact_639_save_selected_materials_for_the_original_history_4f20805d import independent_reads
    env=dict(fn.__globals__,record_own_reads=independent_reads)
    exec(compile(text,str(HERE)+'::own_readback','exec'),env)
    return env['measured_owner'](owner,reg)


def run(a):
    check(shared.digest(shared.__file__)==previous.PARENT and
          all(shared.digest(HERE.with_name(k))==v for k,v in {**EXPECTED,**previous.HELPERS}.items()),
          'Different original physical source or chronological search method')
    def after_freeze(stack,args,reg):
        previous.install(stack,args,reg)
        from contact_639_save_selected_materials_for_the_original_history_4f20805d import keep_selected_matrix
        keep_selected_matrix(stack,args.out)
    fn=shared.execute
    source=inspect.getsource(fn)
    anchor='                from contact_parent_stream_rule_4f20805d import StreamedShell'
    check(source.count(anchor)==1,'Different original frozen stream binding')
    context=dict(fn.__globals__,restore_path=restored,install_after_freeze=after_freeze)
    exec(compile(source.replace(anchor,anchor+'\n                install_after_freeze(stack,a,reg)'),str(HERE)+'::own_physical','exec'),context)
    parent=shared.run
    scope=dict(parent.__globals__,execute=context['execute'],measured_owner=measured_owner,__file__=str(HERE))
    return FunctionType(parent.__code__,scope,parent.__name__,parent.__defaults__,parent.__closure__)(a)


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
        shared.save(args.out/('failure_'+args.stage+'.json'),dict(type=type(exc).__name__,error=str(exc),
                      trace=traceback.format_exc()[-6000:]))
        raise

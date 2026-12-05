"""Resume two compliant first-return histories with their own accepted material blocks."""
import json
from pathlib import Path
import re
from types import FunctionType
from zipfile import ZipFile

import contact_H020_soft_sync_H080_soft_free_actual_639_search_first_return_4f20805d as previous

HERE = Path(__file__).resolve()
archive = previous.previous
require, digest = archive.require, archive.digest
OWNER = 'cbbb7a0a91d206731a68a995d844fc59fcf37d1992449bc5dc5e095788e9792b'
SAVED = '831d9e4ef288bf8580a786602c89d24d5a610dc00681dfdac06de3aa7151e736'
EARLY = '62e68d096df8c4e59c98158d45c852d9b0a5baddf5869cacd78fcdb45ff2f8ab'


def restore(a, reg):
    require(reg['producer_entry'][1] in (OWNER, digest(HERE.read_bytes())) and
            reg['archive_bytes'] == reg['zip_bytes'], 'Different compliant continuation owner')
    archive.restore_archive(a, reg)
    require(digest((a.out/'source_path_progress.json').read_bytes()) == reg['pointer_sha256'],
            'Different actual accepted chronological pointer')
    path = a.grid_dir/('original_'+str(reg['archive_id'])+'.zip')
    with ZipFile(path) as z:
        for name in z.namelist():
            if (name == 'selected_previous_G5_material.npz' or
                    re.fullmatch(r'independent_material/(g3t512|g5t256)/[0-9a-f]{64}\.npz', name)):
                dest = a.out/name
                dest.parent.mkdir(exist_ok=True, parents=True)
                dest.write_bytes(z.read(name))
        for name in ('actual_material_search_call_times.json','material_tangent_refreshes.json'):
            if name in z.namelist():
                raw = z.read(name)
                (a.out/('predecessor_'+name)).write_bytes(raw)
                print('ORIGINAL_SEARCH_TIMING '+json.dumps(dict(member=name,sha256=digest(raw),
                      data=json.loads(raw)),separators=(',',':'),allow_nan=False),flush=True)


def own_reads(read, history, identity, model, param):
    from contact_previous_G5_early_trial_and_independent_material_4f20805d import record_independent_calls
    require(history.model == model and digest(json.dumps(model,sort_keys=True).encode())==identity,
            'Different material history for the independent read')
    if model['fixture'] == 'compliant-sync':
        source = dict(chart_source=model['source_geometry'],material_capture=model['material'])
        require(model['h_mm']==param.h==.2 and model['shell']==639 and model['allowed_shell']==632,
                'Different 0.2 mm synchronized source')
    else:
        require(model['fixture']=='H080-compliant-free' and model['shape_dimension']==639 and
                model['allowed_shell']==633 and param.h==.8,'Different 0.8 mm free-pole source')
        source = dict(chart_source=model['chart_source'],material_capture=model['material_capture'])
    return record_independent_calls(read,history,identity,source,param.h)


def execute(shared, args, registration, owner, physical, profile, target):
    def install(stack, args, reg):
        previous.install_after_freeze(stack,args,reg)
        from contact_639_save_selected_materials_for_the_original_history_4f20805d import keep_selected_matrix
        keep_selected_matrix(stack,args.out)
    fn=previous.execute
    scope=dict(fn.__globals__,HERE=HERE,install_after_freeze=install)
    return FunctionType(fn.__code__,scope,fn.__name__,fn.__defaults__,fn.__closure__)(
        shared,args,registration,owner,physical,profile,target)


def main():
    parent = archive.retained
    code = parent.ORIGINAL.read_bytes()
    require(digest(Path(previous.__file__).read_bytes()) == OWNER and
            digest(Path(archive.__file__).read_bytes()) == previous.ORIGINAL and
            digest(Path(parent.__file__).read_bytes()) == archive.CARRY and digest(code) == parent.ORIGINAL_SHA and
            all(digest(HERE.with_name(name).read_bytes()) == expected for name,expected in
                {**previous.HELPERS,'contact_previous_G5_early_trial_and_independent_material_4f20805d.py':EARLY,
                 'contact_639_save_selected_materials_for_the_original_history_4f20805d.py':SAVED}.items()),
            'Different physical continuation or search adapter')
    source=code.decode('utf8')
    anchor='    namespace = dict(owner.execute.__globals__,'
    attach="""    change('            for i in range(a.through_index+1):',
           '            read_physics=own_reads(read_physics,hist,identity,model_id,param)\\n'
           '            for i in range(a.through_index+1):')
"""
    for old,new in (
        ('shared.restore_path=restore_path','shared.restore_path=restore'),
        ('return shared.execute(a,receiving,owner,physical,profile,target)',
         'return execute(shared,a,receiving,owner,physical,profile,target)'),
        (anchor,attach+anchor+'own_reads=own_reads,')):
        require(source.count(old)==1, 'Different chronological source binding')
        source=source.replace(old,new)
    scope=dict(__name__='__main__',__file__=str(HERE),execute=execute,restore=restore,own_reads=own_reads)
    exec(compile(source,str(HERE)+'::original_compliant_owner','exec'),scope)


if __name__=='__main__':
    main()

"""Resume a fixed/free or compliant/synchronous first-return history from its own material fields."""
import argparse
from contextlib import ExitStack
import hashlib
import json
from pathlib import Path
import re
import traceback
from unittest.mock import patch
from zipfile import ZipFile

import contact_H040_fixed_free_H080_soft_sync_639_measured_search_first_return_4f20805d as producer

HERE = Path(__file__).resolve()
old = producer.previous
SOURCES = {
    'contact_H040_fixed_free_H080_soft_sync_639_measured_search_first_return_4f20805d.py': '18a484e73b41ff00d60da960733e010dce0394c464f250d43b832000fc127c9e',
    'contact_639_save_selected_materials_for_the_original_history_4f20805d.py': '831d9e4ef288bf8580a786602c89d24d5a610dc00681dfdac06de3aa7151e736',
    'contact_previous_G5_early_trial_and_independent_material_4f20805d.py': '62e68d096df8c4e59c98158d45c852d9b0a5baddf5869cacd78fcdb45ff2f8ab',
}


def restore(a, registration, restore_physical):
    restore_physical(a,registration)
    pointer=a.out/'source_path_progress.json'
    old.check(old.digest(pointer)==registration['pointer_sha256'],'Different actual chronological pointer')
    source=a.grid_dir/('original_'+str(registration['archive_id'])+'.zip')
    with ZipFile(source) as z:
        for name in z.namelist():
            if (name=='selected_previous_G5_material.npz' or
                    re.fullmatch(r'independent_material/(g3t512|g5t256)/[0-9a-f]{64}\.npz',name)):
                out=a.out/name
                out.parent.mkdir(parents=True,exist_ok=True)
                out.write_bytes(z.read(name))
        for name in ('actual_material_search_call_times.json','material_tangent_refreshes.json'):
            if name in z.namelist():
                raw=z.read(name)
                (a.out/('predecessor_'+name)).write_bytes(raw)
                print('ORIGINAL_SEARCH_TIMING '+json.dumps(dict(member=name,sha256=hashlib.sha256(raw).hexdigest(),
                      data=json.loads(raw)),separators=(',',':'),allow_nan=False),flush=True)


def attach_reads(read,history,identity,model,param):
    from contact_previous_G5_early_trial_and_independent_material_4f20805d import record_independent_calls
    old.check(history.model==model and identity==hashlib.sha256(json.dumps(model,sort_keys=True).encode()).hexdigest(),
              'Different material owner for the independent source')
    if model['fixture']=='H040-fixed-free':
        old.check(param.h==.4 and model['spring_coordinates']==0,'Different 0.4 mm fixed/free control')
        owner=dict(chart_source=model['geometry'],material_capture=model['capture'])
    else:
        old.check(model['fixture']=='H080-compliant-sync' and param.h==.8 and
                  model['spring_coordinates']==2,'Different 0.8 mm synchronized control')
        owner=dict(chart_source=model['chart_source'],material_capture=model['material_capture'])
    return record_independent_calls(read,history,identity,owner,param.h)


def read_at_original_points(indent):
    loop=indent+'for i in range(a.through_index+1):'
    return loop,indent+'read_physics=attach_reads(read_physics,hist,identity,model_id,param)\n'+loop


def run(a):
    old.check(all(old.digest(HERE.with_name(name))==digest for name,digest in SOURCES.items()),
              'Different original continuation or selected material helper')
    expected = SOURCES[Path(producer.__file__).name]
    current = old.changed(producer.run,[
        ("document['producer_entry'][1] in (ORIGINAL, previous.digest(HERE))",
         "document['producer_entry'][1] in (expected, previous.digest(HERE))")],
        expected=expected,HERE=HERE)
    entry=json.loads(a.resume.read_bytes())
    with ExitStack() as stack:
        physical_restore=old.restore
        install_previous=producer.install_search
        def after_freeze(stack,args,registration):
            install_previous(stack,args,registration)
            from contact_639_save_selected_materials_for_the_original_history_4f20805d import keep_selected_matrix
            keep_selected_matrix(stack,args.out)
        stack.enter_context(patch.object(producer,'install_search',after_freeze))
        stack.enter_context(patch.object(old,'restore',lambda args,r:restore(args,r,physical_restore)))
        if entry['owner_module']==old.FIXED:
            import contact_639_first_return_4f20805d as common
            bind=old.changed
            def change(function,replacements,**scope):
                if function is common.follow:
                    replacements=[*replacements,read_at_original_points('        ')]
                    scope['attach_reads']=attach_reads
                return bind(function,replacements,**scope)
            stack.enter_context(patch.object(old,'changed',change))
        else:
            import contact_H080_actual_path_resume_original_band_values_4f20805d as bands
            bind=bands.changed
            def change(function,replacements,scope):
                if function.__name__=='execute' and function.__module__==old.SYNCHRONOUS:
                    replacements=[*replacements,read_at_original_points('            ')]
                    scope=dict(scope,attach_reads=attach_reads)
                return bind(function,replacements,scope)
            stack.enter_context(patch.object(bands,'changed',change))
        return current(a)


if __name__=='__main__':
    import inspect
    source=inspect.getsource(producer)
    main="if __name__=='__main__':"
    old.check(source.count(main)==1,'Different original command-line interface')
    exec(compile(source[source.index(main):],str(HERE)+'::command_line','exec'),
         dict(__name__='__main__',argparse=argparse,Path=Path,run=run,previous=old,traceback=traceback))

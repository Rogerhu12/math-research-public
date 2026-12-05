"""Attach verified geometry mappings, return-edge proposals and short source searches to one existing history."""
from pathlib import Path
import inspect

import amplitude_actual_corrector_numeric_resume_4f20805d as numeric
import amplitude_actual_return_edge_predictor_4f20805d as edge
import amplitude_actual_source_short_krylov_search_4f20805d as search
import amplitude_cached_canonical_history_resume_4f20805d as cached
import amplitude_H060_five_half_fields_private_mapped_resume_4f20805d as saved
import amplitude_private_mapped_samples_4f20805d as mapped

require=numeric.require
bind,proxy=saved.bind,saved.proxy


def mapped_transport():
    """Only change the private geometry cache factory; source_blocks stays with its actual owner."""
    source=inspect.getsource(cached.install_transport)
    old='cache = storage.FrozenSampleCache(model, identity,'
    require(source.count(old)==1,'The fixed-history source transport changed')
    scope=dict(cached.install_transport.__globals__,_mapped_cache=mapped.MappedSampleCache)
    exec(compile(source.replace(old,'cache = _mapped_cache(model, identity,'),cached.__file__+'::mapped_source', 'exec'),scope)
    return scope['install_transport']


def attached(previous,runner,entry):
    original=runner.__globals__
    require(original['cached'] is cached and original['increment'].adapted_work is edge.ordinary.adapted_work and
            original['numerical'].adapted_corrector is numeric.adapted_corrector,
            'The requested physical history uses a different iteration interface')
    ctx={}
    def install(history,a,p,driver):
        transport=p['fixed_sample_transport']
        spec=transport['actual_return_search']
        require(isinstance(spec['source_operators'],dict) and
                all(cached.sha(a.base/'scripts'/n)==digest==p['operators'][n]
                    for n,digest in spec['source_operators'].items()) and
                cached.sha(Path(previous.__file__))==spec['previous_driver_sha256'] and
                cached.sha(Path(cached.__file__))==spec['source_operators'][Path(cached.__file__).name] and
                cached.sha(Path(__file__))==spec['source_operators'][Path(__file__).name] and
                cached.sha(Path(edge.__file__))==spec['source_operators'][Path(edge.__file__).name] and
                cached.sha(Path(search.__file__))==spec['source_operators'][Path(search.__file__).name] and
                cached.sha(Path(mapped.__file__))==spec['source_operators'][Path(mapped.__file__).name],
                'Different original driver or numerical source transport')
        path,manifest=history.manifest_for(a,a.resume)
        saved_parent=spec['first_parent']
        if a.resume==saved_parent['producer']:
            require(cached.sha(path)==saved_parent['manifest_sha256'] and
                    manifest['source_sha']==saved_parent['source_sha'] and
                    manifest['script_sha256']==saved_parent['entry_sha256'] and
                    saved_parent['execution_plan_sha256'] in manifest['job']['args'] and
                    manifest['solver_step']=='success' and
                    all(manifest['outputs'][n]['sha256']==v for n,v in saved_parent['members'].items()),
                    'Different actual return-history checkpoint')
            driver['accepted_previous_cache_entries']=list(dict.fromkeys(
                    [*driver['accepted_previous_cache_entries'],saved_parent['entry_sha256']]))
        else:
            require(manifest['script_sha256']==driver['execution_entry_sha256'] and
                    driver['execution_parameter_sha256'] in manifest['job']['args'],
                    'Different actual return continuation')
        driver.update(private_mapping_sha256=cached.sha(Path(mapped.__file__)),
            original_source_blocks_and_physical_program_preserved=True,
            original_retry_and_Armijo_reused=True,numerical_search_direction_changed=True,
            actual_initial_parent_registration=saved_parent,
            return_edge_implementation=cached.sha(Path(edge.__file__)),
            numerical_direction_implementation=cached.sha(Path(search.__file__)))
        ctx['args']=a
        close=mapped_transport()(history,a,p,driver)
        def finish():
            try:
                final=ctx.get('finish')
                if final is not None:
                    final()
            finally:
                close()
        return finish

    def corrector(driver,spec):
        opt,ctx['finish']=search.adapter(ctx['args'])
        module,info=opt.adapted_corrector(driver,spec)
        module.correct=saved.retain_last_trial(module.correct)
        return module,info

    bind(runner,__file__=entry,cached=proxy(cached,install_transport=install),
         increment=proxy(original['increment'],adapted_work=edge.adapted_work),
         numerical=proxy(numeric,adapted_corrector=corrector))()


def run(previous,entry):
    """Attach to an already selected per-wall history with the original event handling intact."""
    if previous.main.__globals__.get('cached') is cached:
        return attached(previous,previous.main,entry)
    # H.1 first binds the original H.8 event and physical history to its own
    # verified H.1 source. Let that process finish before attaching to the loop.
    require(hasattr(previous,'bind_registered') and hasattr(previous,'history_template'),
            'No direct numerical adapter for this physical event driver')
    def register(function,replacements,**bindings):
        produced=previous.bind_registered(function,replacements,**bindings)
        if function is previous.history_template.main:
            return lambda:attached(previous,produced,entry)
        return produced
    return bind(previous.main,bind_registered=register)()

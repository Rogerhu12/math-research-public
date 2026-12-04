"""Resume the two shoulder-only fields using the signed 4,173-coordinate source metric."""
from copy import copy
from pathlib import Path
import json
import shutil

import amplitude_archived_canonical_material_frame_4f20805d as binding
import amplitude_measured_local_peak_relaxation_4f20805d as measured

radial, require = measured.radial, measured.require


def resume_fields(a, envelope, tmp):
    plan_path, original_hash = envelope['physical_plan']
    plan = measured.signed(a.base, plan_path, original_hash)
    require(radial.sha(Path(__file__)) == envelope['resume_program_sha256'] and
            radial.sha(Path(measured.__file__)) == envelope['physical_program_sha256'],
            'Changed shoulder recovery or core physics')
    new_plan_hash = a.plan_sha
    source = envelope['initial_producer']
    a.resume = a.resume or source
    a.plan_sha = original_hash

    def restore(args, contract, directory):
        run, attempt, case, _, _ = args.resume.split('/')
        file = args.base/'results'/'runs'/run/f'extension-{attempt}-{case}'/'run.json'
        mf = json.loads(file.read_bytes())
        original = args.resume == source
        expected = envelope['physical_program_sha256'] if original else envelope['resume_program_sha256']
        prior_args = mf['job']['args']
        require(mf['script_sha256'] == expected and str(mf['run_id']) == run and mf['case'] == case and
                prior_args[prior_args.index('--plan-sha')+1] == (original_hash if original else new_plan_hash),
                'Wrong previous execution or section bank')
        if original:
            require(radial.sha(file) == envelope['manifest_sha256'] and mf['solver_step'] == 'failure' and
                    mf['source_sha'] == envelope['source_commit'] and
                    all(mf['outputs'][k]['sha256'] == v for k,v in envelope['registered_members'].items()),
                    'Different material, initial stop or accepted full-amplitude state')
        outputs = mf['outputs']
        selected = {n for n in outputs if n in ('source.json','physical_metric.json','summary.json',
                      'shoulder_only_reference.json') or n.startswith('reference_matrices/') or
                      n.startswith('shoulder_preconditioners/') or
                      n.endswith(('/progress.json','/cursor.json','/result.json','/first_block_validation.json',
                                  '/corrector_resume_cache.json','/corrector_resume_cache.npz'))}
        # Only these source caches enter the resumed numerical work; the legacy 4,173 native
        # preconditioner was for the completed field and is never passed to a 4,107 model.
        root, _ = measured.original.spectra.fetch_members(args,args.resume,sorted(selected),directory)
        require(json.loads((root/'source.json').read_bytes())['contract'] == contract,
                'Physical source signature differs from the accepted 4,173-coordinate reference')
        related = set()
        for name in selected:
            if name.endswith('/progress.json'):
                pr = json.loads((root/name).read_bytes())
                related.update((pr['field']['member'],pr['sample_witness']['file']))
            if name.endswith('/cursor.json'):
                cursor = json.loads((root/name).read_bytes())
                related.add(str(Path(name).parent/cursor['file']))
        if related:
            measured.original.spectra.fetch_members(args,args.resume,sorted(related),directory)
        for name in selected | related:
            dest = args.out/name
            dest.parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(root/name,dest)

    def reference(args, bank, model, cm, cb, identity):
        require(identity == envelope['metric_identity'] and model.size == 4173 and cb is not None,
                'Unknown complete physical source metric')
        saved = measured.border.sweeps.take_metric(args.out,identity,model.size)
        require(saved is not None and saved[1]['component_sha256'] == envelope['unit_components_sha256'] and
                saved[1]['source_blocks'] == 328 and
                all(radial.digest(v) == envelope['unit_components_sha256'][k] for k,v in saved[0].items()),
                'Complete measured unit components are absent or changed')
        return saved

    def preconditioner(args, model, physics):
        scoped = copy(args)
        scoped.out = args.out/'shoulder_preconditioners'/physics
        require(model.size == 4107 and model.h in (.2,.8),'Unexpected active shoulder-only model')
        return measured.native_preconditioner(scoped,model,physics)

    correct = binding.bind(measured.correct_fields,native_preconditioner=preconditioner)

    def fields(args, model, rules, nold, components, items, bank, sig, ident, solver, states, final, count):
        if model.size == 4173:
            name = envelope['accepted_full_case']
            require(set(items) == {name},'Changed completed full-case roster')
            old = json.loads((args.out/'summary.json').read_bytes())
            label = old['final'][name]
            doc_file = args.out/label['result']
            doc = json.loads(doc_file.read_bytes())
            require(old['contract'] == sig and label['sha256'] == radial.sha(doc_file) ==
                    envelope['registered_members'][label['result']] and label['source_stationarity'] and
                    all(doc['complete_and_retained_stationarity'].values()) and
                    doc['parent_point_sha256'] == items[name]['point'] and doc['actual_field'] == label['field'] and
                    radial.sha(args.out/label['field']['member']) == label['field']['npz_sha256'],
                    'Incorrect retained completed full-amplitude field')
            states[name] = old['G3_states'][name]
            final[name] = label
            return
        require(model.size == 4107 and set(items) == set(envelope['remaining_labels']),
                'Wrong unknown shoulder-only fields')
        correct(args,model,rules,nold,components,items,bank,sig,ident,solver,states,final,count)

    def bank(model, rule, cache):
        # The completed full field and its full source reference need no second geometry sweep.
        return measured.radial.SplitQuadrature(model,rule,cache and model.size != 4173)

    binding.bind(measured.run,restore=restore,radial=binding.proxy(radial,SplitQuadrature=bank),
                 border=binding.proxy(measured.border,enlarged=reference),correct_fields=fields)(a,plan,tmp)


if __name__ == '__main__':
    binding.bind(measured.main,run=resume_fields)()

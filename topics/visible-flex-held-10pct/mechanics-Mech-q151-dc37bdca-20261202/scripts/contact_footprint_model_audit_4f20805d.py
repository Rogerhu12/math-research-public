"""Compare the original L1 model to the imported modules of the archived footprint readback.

Both scopes below are immutable versions inside the engineering scripts directory.
Pass --producer-dir and --readback-dir if the corresponding Git objects have
already been exported to scratch. Only Python source is inspected.
"""
import argparse
import ast
import hashlib
import json
from pathlib import Path
import subprocess


HERE = Path(__file__).resolve()
BASE = HERE.parents[1]
REPO = BASE.parents[2]
PRODUCER = '2dbfd5ae0002e0ccff069ff78026f31084988ea0'
READBACK = '8157d29530b4c63a283618e538148292369d1e64'
ORIGINAL_SHELL = 'ff894c079d6be06925096a90ab8570f370fdf68fa26683419da69146d96c3530'
ACTUAL_SHELL = 'fd283fd75c3074ea49d5b8e2f29943662d89eab08002035a1597c6d6b724b8bd'
COMPONENTS = ('free_shell_4f20805d.py','contact_waist_4f20805d.py','q151_geometry.py','q151_ritz.py','ritz_tangent.py','koiter.py')


def sha(data):
    return hashlib.sha256(data).hexdigest()


def load_sources(root,rev):
    prefix = HERE.parent.relative_to(REPO)
    return {name:(root/name).read_bytes() if root else subprocess.check_output(
        ['git','-C',str(REPO),'show',f'{rev}:{prefix/name}']) for name in COMPONENTS}


def members(tree):
    return {n.name:n for n in tree.body if isinstance(n,(ast.ClassDef,ast.FunctionDef))}


def syntax(node):
    return ast.dump(node,include_attributes=False)


def assignment(node):
    if isinstance(node,ast.Assign) and len(node.targets)==1:
        target = node.targets[0]
        if isinstance(target,ast.Attribute) and isinstance(target.value,ast.Name) and target.value.id=='self':
            return target.attr
    return None


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--producer-dir',type=Path)
    p.add_argument('--readback-dir',type=Path)
    p.add_argument('--out',type=Path,required=True)
    args = p.parse_args()
    old,new = [load_sources(path,rev) for path,rev in
               ((args.producer_dir,PRODUCER),(args.readback_dir,READBACK))]
    hashes={k:dict(producer=sha(old[k]),readback=sha(new[k])) for k in COMPONENTS}
    if hashes['free_shell_4f20805d.py']!={'producer':ORIGINAL_SHELL,'readback':ACTUAL_SHELL}:
        raise ValueError('Unexpected original or footprint FreeShell source')
    for dep in ('q151_geometry.py','q151_ritz.py','ritz_tangent.py','koiter.py'):
        if old[dep]!=new[dep]:
            raise ValueError('Changed calculation dependency: '+dep)
    trees = [members(ast.parse(s['free_shell_4f20805d.py'])) for s in (old,new)]
    classes = [members(t['FreeShell']) for t in trees]
    changes = [n for n in sorted(classes[0].keys()|classes[1].keys()) if
               n not in classes[0] or n not in classes[1] or syntax(classes[0][n])!=syntax(classes[1][n])]
    if set(changes)!={'__init__','strains','whitener'} or syntax(trees[0]['Field'])!=syntax(trees[1]['Field']):
        raise ValueError('Unexpected changes to the shell model')
    diagnostics = {'registration_weights','registration_template'}
    constructor=classes[1]['__init__']
    removed=[assignment(n) for n in constructor.body if assignment(n) in diagnostics]
    constructor.body=[n for n in constructor.body if assignment(n) not in diagnostics]
    if set(removed)!=diagnostics or len(removed)!=2 or syntax(constructor)!=syntax(classes[0]['__init__']):
        raise ValueError('Basis construction differs beyond the recorded diagnostic assignments')
    waist = [members(ast.parse(s['contact_waist_4f20805d.py'])) for s in (old,new)]
    shared = {f:sha(syntax(waist[0][f]).encode()) for f in ('rotate_z','skin')}
    for f in shared:
        if syntax(waist[0][f])!=syntax(waist[1][f]):
            raise ValueError('Changed footprint contact function: '+f)
    out=dict(schema='q151-selected-footprint-model-provenance-v1',
        summary_sha256='e4502723da6d620bcda910075a3e50a0bb706b8f417ab7482f90cef5d509f135',
        scope='Source audit of 16 saved L1 states in the fixed/free and compliant/free footprint readbacks.',
        coefficient_producer_commit=PRODUCER,readback_modules_matching_commit=READBACK,
        recorded_main_kernel_sha256=['e4b17527c6418b4132090bf9dd09dffb4cdc7afade2f6c3cd69f7bad25e63525',
                                     '9aeb66a09be03eddc2c46935439f3a98a355e724cd9dbcfb932fc41465f6f072'],
        imported_module_sha256=hashes,producer_and_reader_shell_file_identical=False,
        changed_shell_methods=changes,constructor_diagnostic_assignments=removed,
        same_constructor_after_removing_two_unused_assignments=True,identical_Field_class=True,
        free_shell_sample_ast_sha256=sha(syntax(classes[0]['sample']).encode()),
        contact_function_ast_sha256=shared,
        interpretation='The footprint reader imported the later shell and waist modules. The coefficient basis, sampled jets and the two waist functions it calls have the same definitions. The reader does not call FreeShell.strains or FreeShell.whitener. A frozen producer module is available for explicit original-source readbacks.')
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(out,sort_keys=True,indent=2,allow_nan=False)+'\n')


if __name__=='__main__':
    main()

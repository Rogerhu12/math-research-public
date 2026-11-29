"""Read the checked-out R850/R852 Python closure before receiving the large original donors."""
import argparse
import ast
import hashlib
import json
import sys
from pathlib import Path

# These three frozen implementations load local Python source by a computed path.
# Their source identities bind the resolver and its call sites. The concrete local
# targets are checked alongside ordinary imports and every declared .py literal.
DYNAMIC = {
    'r740_weak_material_disk': (
        '0dbb3fb63f941f733f62350b9e3063c773df1f07b210d51f29ff4adc16ec96cb',
        ('r732_compensated_pulses', 'r732_closed_ring', 'r732_physical_disk', 'r732_disk_fields')),
    'r743_early_material_disk': (
        '9513d8fb67459f4338bf494be0d88a07b848ed6da98cd9975fbac523b5d9ca0c',
        ('r740_weak_material_disk', 'r740_material_rotation_space')),
    'r750_annulus_solver': (
        '7a5a66ca2d539700966b819e78b3bcc1863933ec0f4dd0d1a90dd56fef23e9c9',
        ('r743_native_disk_solver',)),
}


def require(test, explanation):
    if not test:
        raise ValueError(explanation)


def bindings(request):
    modules = {}
    for name, expected in request['source_sha256'].items():
        path = Path(name)
        if path.suffix != '.py':
            continue
        require(path.stem not in modules, 'Ambiguous source basename ' + name)
        source = path.read_bytes()
        digest = hashlib.sha256(source).hexdigest()
        require(digest == expected, 'Different bound Python source ' + name)
        modules[path.stem] = (digest, ast.parse(source, filename=name))
    return modules


def symbols(tree):
    names = set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            names.add(node.name)
        elif isinstance(node, ast.Name) and isinstance(node.ctx, ast.Store):
            names.add(node.id)
        elif isinstance(node, ast.alias):
            names.add(node.asname or node.name.split('.')[0])
    return names


def verify(request):
    modules = bindings(request)
    external = set(sys.stdlib_module_names) | set(request['runtime']['packages'])
    declared = {name: symbols(tree) for name, (_, tree) in modules.items()}
    imports, local_files, dynamic = [], [], []
    for owner, (digest, tree) in modules.items():
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                uses = [(x.name, ()) for x in node.names]
            elif isinstance(node, ast.ImportFrom):
                require(node.level == 0 and node.module,
                        'Unresolved relative source in ' + owner)
                uses = [(node.module, [a.name for a in node.names])]
            else:
                uses = []
            for dotted, names in uses:
                module = dotted.split('.')[0]
                if module in external:
                    continue
                require(module in modules, f'{owner} imports missing {dotted}')
                missing = set(names) - declared[module] - {'*'}
                require(not missing, f'{owner} requests absent local names {module}.{sorted(missing)}')
                imports.append((owner, module, node.lineno))
            if isinstance(node, ast.Constant) and isinstance(node.value, str):
                name = node.value
                if name.endswith('.py') and Path(name).name == name and name[:-3].isidentifier():
                    require(name[:-3] in modules, f'{owner} names unbound local file {name}')
                    local_files.append((owner, name, node.lineno))
            if isinstance(node, ast.Call):
                call = node.func
                name = call.attr if isinstance(call, ast.Attribute) else getattr(call, 'id', '')
                if name in ('__import__', 'import_module', 'spec_from_file_location', 'run_path', 'SourceFileLoader'):
                    model = DYNAMIC.get(owner)
                    require(model and digest == model[0] and name == 'spec_from_file_location',
                            f'Unreviewed dynamic import in {owner}:{node.lineno}')
                    require(set(model[1]) <= modules.keys(), 'Missing dynamic target in ' + owner)
                    dynamic.append((owner, node.lineno, model[1]))
    return dict(python_sources={k:v[0] for k,v in sorted(modules.items())},
                local_imports=sorted(imports), named_local_files=sorted(local_files),
                pinned_dynamic_sites=sorted(dynamic), scientific_modules_executed=0)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--request', type=Path, required=True)
    parser.add_argument('--receipt', type=Path, required=True)
    args = parser.parse_args()
    report = verify(json.loads(args.request.read_bytes()))
    args.receipt.write_text(json.dumps(report, sort_keys=True, separators=(',', ':'))+'\n')
    print('STATIC_PYTHON_CLOSURE', len(report['python_sources']), len(report['local_imports']),
          len(report['named_local_files']), len(report['pinned_dynamic_sites']), flush=True)


if __name__ == '__main__':
    main()

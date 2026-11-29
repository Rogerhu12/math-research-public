"""Validate the complete R850-242 closure and its four finite local loading sites."""
import argparse
import ast
import hashlib
import json
import sys
from pathlib import Path
from r754_ranged_zip import api
from r850_verified_transitive_material_source_bindings import bindings,require,symbols

ORIGINAL=Path('topics/visible-flex-new-mechanism/computations/request-r850-complete-545-leaves-original-annulus-20261129.json')
SOURCE=dict(run=46286772452,job=141421079787,head='3b53068d5cd85bb7c834c0b3886a265e0ee95ead',
            completed_at='2026-11-29T16:56:45Z')
PINS={
    "r732_compensated_pulses": "8df0b12620daf51978873d29319da4b05028088803de570c0995ad98448c7f11",
    "r732_closed_ring": "58c04599e8d24b0aee8204426491fb0d0132922900b2014fdcbab0f4b1a578e0",
    "r732_physical_disk": "752165ed2eac07e18c9993ede8218a15de16a8820d42210f1cf801d346d10369",
    "r732_disk_fields": "c403b3d979273760fe5ccfd68ba5f7c929f56a28d9113df4770e5a346a109d71",
    "r732_disk_qualification": "08feb20d441a5695b6d07e531d71ad3569afe7f874637ef8926a23041855a033",
    "r732_disk_solver": "ed1dd8910eaf8dba190308d7717a4ec9053302f62e1181d10b446f9b24257472",
    "r740_weak_material_disk": "0dbb3fb63f941f733f62350b9e3063c773df1f07b210d51f29ff4adc16ec96cb",
    "r740_material_rotation_space": "6121a9463ce13505177387b40e59a6fd2ea5d983d4f12d2b856592768bd66a94",
    "r743_early_material_disk": "9513d8fb67459f4338bf494be0d88a07b848ed6da98cd9975fbac523b5d9ca0c",
    "r743_native_disk_solver": "a83c42cdbeded98836e539fdb98664475b2798e4919511a39f9d78328e766f18",
    "r750_annulus_solver": "7a5a66ca2d539700966b819e78b3bcc1863933ec0f4dd0d1a90dd56fef23e9c9",
    "r850_verified_transitive_material_source_bindings": "59b79ca8f5bd52ff942c5bf55c12d2c3dc508313cfbcead4cb4c3896bdb1662c",
    "r811_r850_restore_the_third_complete_annulus_checkpoint": "4038c6d8e35fbf7e87a2d090ff8b4490fc3934606d54906d5d5f8eddbf8a064f",
    "r811_read_third_complete_material_column_endpoint": "0fe19109566892013477d3f3c186f7a7ac62a2109418138d2ab2504320f06931",
    "r850_read_third_complete_annulus_endpoint_and_costs": "d3edbd8c4b15f6d9b82fb6a6cc256e97fac70625410a3cfb547ad6692f99278b"
}
READERS={'r811':'r811_read_third_complete_material_column_endpoint',
         'r850':'r850_read_third_complete_annulus_endpoint_and_costs'}
SITES={
    'r740_weak_material_disk':(32,'importlib.util.spec_from_file_location(label,HERE/name)',
        ('r732_compensated_pulses','r732_closed_ring','r732_physical_disk','r732_disk_fields',
         'r732_disk_qualification','r732_disk_solver')),
    'r743_early_material_disk':(28,'importlib.util.spec_from_file_location("_r743_"+path.stem,path)',
        ('r740_weak_material_disk','r740_material_rotation_space')),
    'r750_annulus_solver':(208,'importlib.util.spec_from_file_location("_r750_paid_driver",HERE/"r743_native_disk_solver.py")',
        ('r743_native_disk_solver',)),
    'r811_r850_restore_the_third_complete_annulus_checkpoint':(175,'import_module(READERS[a.case])',tuple(READERS.values())),
}


def sha(raw):return hashlib.sha256(raw).hexdigest()


def save(p,obj):p.write_text(json.dumps(obj,indent=2,sort_keys=True)+'\n',encoding='utf-8')


def fetch(path):
    with api(path) as response:return json.load(response)


def failed_allocation(out):
    run=fetch('/actions/runs/'+str(SOURCE['run']))
    job=fetch('/actions/jobs/'+str(SOURCE['job']))
    artifacts=fetch('/actions/runs/'+str(SOURCE['run'])+'/artifacts?per_page=100')
    require(run['id']==job['run_id']==SOURCE['run'] and job['id']==SOURCE['job'] and
            run['head_sha']==job['head_sha']==SOURCE['head'] and
            job['conclusion']==run['conclusion']=='failure' and run['status']==job['status']=='completed'
            and job['completed_at']==SOURCE['completed_at'] and artifacts['total_count']==0 and not artifacts['artifacts'],
            'Different 242 source-gate allocation, completion or artifact count.')
    steps={r['name']:r['conclusion'] for r in job['steps']}
    failed='Verify the complete scientific schedule and every previous and current source'
    skipped=('Bootstrap the pinned wide-directory uploader',
             'Reserve the full live checkpoint, future output and kernel transport space',
             'Authenticate all external material providers and preserve their original accounting',
             'Recover the whole original live state and verify each current semantic header',
             'Open the original immutable operands and resume the unchanged full annulus solve')
    require(steps.get(failed)=='failure' and all(steps.get(k)=='skipped' for k in skipped),
            'Different source-gate or science status.')
    save(out/'actual242-source-gate-only.json',dict(run=run,job=job,artifacts=artifacts,
         original_commenced_scientific_units=0,scientific_logs_read=0))


def parse_readers(tree):
    table=[n for n in tree.body if isinstance(n,ast.Assign) and len(n.targets)==1
           and isinstance(n.targets[0],ast.Name) and n.targets[0].id=='READERS']
    require(len(table)==1 and table[0].lineno==21 and ast.literal_eval(table[0].value)==READERS,
            'Different original reader dispatch table.')
    guard=ast.parse("p.add_argument('--case',choices=tuple(READERS),required=True)",mode='eval').body
    require(any(isinstance(n,ast.Call) and n.lineno==167 and ast.dump(n)==ast.dump(guard) for n in ast.walk(tree)),
            'Different original CLI case domain.')
    require(any(isinstance(n,ast.ImportFrom) and n.module=='importlib' and n.lineno==5 and
                len(n.names)==1 and n.names[0].name=='import_module' and n.names[0].asname is None
                for n in tree.body),'Different loader binding.')


def verify(request):
    modules = bindings(request)
    external = set(sys.stdlib_module_names) | set(request['runtime']['packages'])
    for owner,digest in PINS.items():
        require(owner in modules and modules[owner][0]==digest,'Different reviewed local source '+owner)
    parse_readers(modules['r811_r850_restore_the_third_complete_annulus_checkpoint'][1])
    seen=set()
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
                if module == 'fuse':
                    require(owner=='visible_verified_read_only_paid_zip' and
                            digest=='b3939c610ea254fbc6a8b2f1b9a92eef800a2925211879b18cf6dea5fba4d655'
                            and isinstance(node,ast.ImportFrom) and names==['FUSE','FuseOSError','Operations'],
                            'Different native fusepy import')
                    continue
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
                    require(owner in SITES and owner not in seen,f'Unreviewed dynamic import in {owner}:{node.lineno}')
                    line,expression,targets=SITES[owner]
                    require(digest==PINS[owner] and node.lineno==line and
                            ast.dump(node)==ast.dump(ast.parse(expression,mode='eval').body),
                            f'Different reviewed call in {owner}:{node.lineno}')
                    require(all(t in modules and modules[t][0]==PINS[t] for t in targets),
                            'Unbound source for a reviewed dynamic target in '+owner)
                    seen.add(owner);dynamic.append((owner,line,targets))
    require(seen==set(SITES),'Missing frozen dynamic call.')
    return dict(python_sources={k:v[0] for k,v in sorted(modules.items())},
                local_imports=sorted(imports), named_local_files=sorted(local_files),
                pinned_dynamic_sites=sorted(dynamic), scientific_modules_executed=0)



def main():
    p=argparse.ArgumentParser();p.add_argument('--request',type=Path,required=True)
    p.add_argument('--out',type=Path,required=True);a=p.parse_args()
    a.out.mkdir(parents=True,exist_ok=True)
    parent=ORIGINAL.read_bytes();old=json.loads(parent);req=json.loads(a.request.read_bytes())
    require(len(parent)==51702 and sha(parent)=='a84b90ffeb3ccaa5f89b2c87352f6adfd7de2d91db94907ab9eeb68dc9d138b8'
            and req['source_sha256'][ORIGINAL.as_posix()]==sha(parent)
            and len(old['source_sha256'])==242 and len(req['source_sha256'])==246 and
            all(req['source_sha256'].get(k)==v for k,v in old['source_sha256'].items())
            and all(req[k]==old[k] for k in ('runtime','entry_point','scope','common_parameters','lanes'))
            and req['runtime']['packages']=={'numpy':'2.3.5','scipy':'1.17.0'},'Different original scientific request.')
    (a.out/'actual-242-request.json').write_bytes(parent)
    failed_allocation(a.out)
    report=verify(req);save(a.out/'complete-source-closure.json',report)
    print('R850_REVIEWED_NATIVE_READER_CLOSURE',len(report['python_sources']),len(report['local_imports']),
          len(report['pinned_dynamic_sites']),flush=True)


if __name__=='__main__':main()

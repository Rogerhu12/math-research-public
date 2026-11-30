"""Take one literal original spatial solve through the final moving-frame stage.

Each completed subprocess remains on disk with the SHA-256 of its stdout,
command, producer file and actual NPZ. Identifications of an original published
pair require its own four hashes. A different pair is a new fixed problem.
"""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import sys


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load(path):
    spec = importlib.util.spec_from_file_location('material_archives', path)
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--source', required=True, type=Path)
    parser.add_argument('--work', required=True, type=Path)
    parser.add_argument('--producer-list', type=Path, default=Path(__file__).with_name('3f95_r262_waist_material_archives.py'))
    o = parser.parse_args()
    p = load(o.producer_list)
    work = o.work.resolve()
    work.mkdir(parents=True, exist_ok=True)
    source = o.source.resolve()
    stages = []
    for index, entry in enumerate(p.PRODUCERS):
        script, *args = entry.split()
        args = [str(work / arg[1:]) if arg.startswith('@') else arg for arg in args]
        if index < 9:
            output = Path(args[args.index('--out')+1])
        else:
            output = Path(args[2])
        field = output / 'field.npz'
        log = work / f'prefix-{index:02}.log'
        receipt = work / f'prefix-{index:02}.json'
        old = json.loads(receipt.read_text()) if receipt.exists() else {}
        sources = {x.name:sha(x) for x in sorted(source.glob('*.py'))}
        key = dict(index=index, argv=[str(source/script),*args], ancestor=p.SCIENCE,
                   source_sha256=hashlib.sha256(json.dumps(sources,sort_keys=True).encode()).hexdigest(),
                   preceding_archives=[z['field'][1] for z in stages])
        if not all(old.get(k)==v for k,v in key.items()) or not field.exists() or list(p.identity(field))!=old.get('field') or sha(log)!=old.get('log'):
            print(json.dumps(dict(stage='starting-physical-producer',index=index,script=script)),flush=True)
            with log.open('w') as stdout:
                result = subprocess.run([sys.executable,'-u',str(source/script),*args],stdout=stdout,stderr=subprocess.STDOUT)
            if result.returncode:
                print(log.read_text()[-2400:],flush=True)
                raise RuntimeError(f'original physical producer {index} returned {result.returncode}')
            old = dict(**key, field=p.identity(field), log=sha(log))
            tmp = receipt.with_suffix('.new')
            tmp.write_text(json.dumps(old)+'\n')
            tmp.replace(receipt)
        stages.append(old)
        print(json.dumps(dict(stage='physical-position',index=index,field=old['field'])),flush=True)
    parents = p.identity(work/'frame2/field.npz')
    refs = p.identity(work/'richdesign/field.npz')
    label = next((k for k,v in p.CASES.items() if tuple(v[:4])==(*parents,*refs)),None)
    out = dict(stage='actual-moving-frame-parent',historical=label,positions=parents,
               metric=refs,parent_path=str(work/'frame2/field.npz'),reference_path=str(work/'richdesign/field.npz'),
               intermediates=[v['field'] for v in stages],producer_list_sha256=sha(o.producer_list))
    (work/'parent.json').write_text(json.dumps(out)+'\n')
    print(json.dumps(out),flush=True)


if __name__ == '__main__':
    main()

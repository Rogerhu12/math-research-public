"""Extract small measured field tables from the complete numerical ZIPs, unchanged.
Usage from engineering root: python scripts/held_original_field_tables_4f20805d.py PLAN ZIP_DIR
"""
from pathlib import Path
from zipfile import ZipFile
from hashlib import sha256
import json, sys

def recover(item, directory):
    src = directory/(str(item['archive_id'])+'.zip')
    h = sha256()
    with src.open('rb') as raw:
        for block in iter(lambda:raw.read(1024*512),b''):
            h.update(block)
    if h.hexdigest()!=item['archive_sha256'] or src.stat().st_size!=item['archive_bytes']:
        raise ValueError('Different run artifact')
    run,attempt,case = item['name'].removeprefix('q151-extension-').split('-',2)
    dest = Path('results/runs')/run/('extension-'+attempt+'-'+case)/'output'
    with ZipFile(src) as z:
        if len(z.namelist())!=len(set(z.namelist())):
            raise ValueError('Duplicate archive member')
        for name in item['tables']:
            if Path(name).name!=name or not name.endswith('.json') or z.getinfo(name).file_size>=100000:
                raise ValueError('Not a small table')
            data = z.read(name)
            obj = json.loads(data)
            if name.startswith('actual_'):
                if not obj['archive_read_complete'] or obj['reader']!=[str(dest/'held_material_readback_inputs.json'),
                        sha256(z.read('held_material_readback_inputs.json')).hexdigest()]:
                    raise ValueError('Incomplete field or different reader')
            if name.startswith('H080_return310_step15_'):
                if not obj['complete'] or str(obj['run'])!=run or not obj['retained_field_verified']:
                    raise ValueError('Different retained field')
            to = dest/name
            if to.exists() and to.read_bytes()!=data:
                raise ValueError('Different existing table')
            if not to.exists():
                dest.mkdir(parents=True,exist_ok=True)
                with to.open('xb') as f:
                    f.write(data)

if __name__=='__main__':
    for item in json.loads(Path(sys.argv[1]).read_bytes()):
        recover(item,Path(sys.argv[2]))

"""Archive access and restartable byte preservation for the new H080 neighbouring-point coordinates."""
from hashlib import sha256
from importlib import import_module
from io import BytesIO
import json
import os
from pathlib import Path, PurePosixPath
import subprocess
import re
from types import FunctionType
from zipfile import ZipFile

BASE = Path(__file__).resolve().parent.parent
CHUNK = 4000000
FIELDS = ('run_id', 'archive_id', 'archive_name', 'archive_bytes', 'archive_sha256', 'source_commit')
ORIGIN = 'H080_neighbour_coordinates_origin.json'


def require(ok, message):
    if not ok:
        raise ValueError(message)


def digest(path):
    with Path(path).open('rb') as stream:
        h = sha256()
        for block in iter(lambda: stream.read(1 << 20), b''):
            h.update(block)
    return h.hexdigest()


def safe(name):
    path = PurePosixPath(name)
    require(str(path) == name and not path.is_absolute() and '..' not in path.parts and '\\' not in name,
            'Unexpected member path ' + name)
    return path


def write(path, data):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + '.partial')
    tmp.write_bytes(data)
    tmp.replace(path)


def save(path, data):
    encoded = (json.dumps(data, sort_keys=True, separators=(',', ':'), allow_nan=False) + '\n').encode()
    require(len(encoded) < 100000, 'Oversized JSON ' + str(path))
    write(path, encoded)


FIXED = {}
CACHE = None


def signed(ref):
    name, fingerprint = ref
    path = BASE/safe(name)
    if path.is_file() and digest(path)==fingerprint:
        return path
    source = FIXED.get(name)
    require(isinstance(source,dict) and source['sha256']==fingerprint and source['bytes']<100000
            and re.fullmatch(r'[0-9a-f]{40}',source['commit']) is not None and CACHE is not None,
            'Different registered file ' + name)
    target = CACHE/fingerprint
    if not target.exists():
        root = Path(subprocess.check_output(['git','-C',str(BASE),'rev-parse','--show-toplevel'],text=True).strip())
        git=['git','-C',str(root)]
        commit=source['commit']
        if subprocess.run([*git,'cat-file','-e',commit+'^{commit}'],stderr=subprocess.DEVNULL).returncode:
            subprocess.run([*git,'fetch','--no-write-fetch-head','--no-tags','--depth=1',
                            '--filter=blob:none','origin',commit],check=True)
        data=subprocess.check_output([*git,'show',commit+':'+str(BASE.relative_to(root)/safe(name))])
        require(len(data)==source['bytes'] and sha256(data).hexdigest()==fingerprint,'Different fixed source '+name)
        write(target,data)
    require(target.stat().st_size==source['bytes'] and digest(target)==fingerprint,'Different fixed input cache')
    return target


def doc(ref):
    return json.loads(signed(ref).read_bytes())


def module(ref):
    path = signed(ref)
    m = import_module(path.stem)
    require(Path(m.__file__).resolve() == path.resolve(), 'Different module path')
    return m


def spec(value):
    return {k: value[k] for k in FIELDS}


def signed_member(pack, row):
    name, size, fingerprint = row[:3]
    safe(name)
    info = pack.getinfo(name)
    require(size is None or info.file_size == size, 'Different member length ' + name)
    data = pack.read(info)
    require(sha256(data).hexdigest() == fingerprint, 'Different member digest ' + name)
    return data


def array(pack, row, key='values'):
    import numpy as np
    with np.load(BytesIO(signed_member(pack, row)), allow_pickle=False) as member:
        return member[key].copy()


def fields(pack, row):
    import numpy as np
    with np.load(BytesIO(signed_member(pack, row)), allow_pickle=False) as member:
        return {key: member[key].copy() for key in member.files}


def producer(plan_ref, run, commit, attempt):
    plan = doc(plan_ref)
    jobpath = Path(plan_ref[0]).with_name(Path(plan_ref[0]).stem + '_job.json')
    job = json.loads((BASE/jobpath).read_bytes())
    args = ['--plan', '{task}/' + plan_ref[0], '--plan-sha256', plan_ref[1],
            '--cache', '{cache}', '--grid-dir', '{grid}', '--out', '{out}', '--minutes', '270']
    require(job['script'] == Path(plan['entry'][0]).name and job['args'] == args, 'Different neighbouring job')
    return dict(schema=plan['schema'], entry=plan['entry'], plan=plan_ref, job=[jobpath.as_posix(), digest(BASE/jobpath)],
                run_id=int(run), source_commit=commit, run_attempt=int(attempt), case=job['name'],
                degree=plan['degree'], original_field=plan['current'], original_archive=plan['archives']['field'])


def restore(p, a, transport):
    old = p['continued']
    if old is None:
        return
    q = doc(old['plan'])
    readback=doc(old['readback'])
    require(readback['archive_read_complete'] is True and readback['original_archive']==old['archive'] and
            readback['physical']==old['plan'] and readback['physical_job']==old['job'],
            'Different verified preceding physical readback')
    require({k:v for k,v in p.items() if k != 'continued'} == {k:v for k,v in q.items() if k != 'continued'},
            'Different restored coordinate epoch')
    arc = spec(old['archive'])
    path, _, _ = transport.backup_file(arc, a.grid_dir/'downloads')
    with ZipFile(path) as pack:
        require(len(pack.namelist()) == len(set(pack.namelist())), 'Duplicate continuation member')
        mark = json.loads(pack.read(ORIGIN))
        expected = producer(old['plan'], arc['run_id'], arc['source_commit'], mark['run_attempt'])
        require(mark == expected and old['job'] == mark['job'] and arc['archive_name'] ==
                'q151-extension-%d-%d-%s' % (mark['run_id'],mark['run_attempt'],mark['case']),
                'Different actual preceding physical execution')
        for info in pack.infolist():
            name = safe(info.filename.rstrip('/'))
            if info.is_dir() or name.parts[0] not in ('physical_inputs','coordinates','search','verification'):
                continue
            require(name.suffix in ('.npz','.json') and
                    info.file_size < (100000 if name.suffix == '.json' else 5000000), 'Oversized retained work')
            dest = a.out/name
            data = pack.read(info)
            if dest.exists():
                require(dest.read_bytes() == data, 'Different existing work ' + str(name))
            else:
                write(dest, data)


def archives(p, a, transport):
    import numpy as np
    cache = a.grid_dir/'downloads'
    cache.mkdir(parents=True, exist_ok=True)
    paths = {}
    for label, source in p['archives'].items():
        reg = spec(source)
        root = a.out/'physical_inputs'/str(reg['archive_id'])
        index = root/'index.json'
        target = cache/('registered_%d.zip' % reg['archive_id'])
        acquisition=None
        if index.exists():
            record = json.loads(index.read_bytes())
            require(record['source'] == reg, 'Different retained ZIP owner')
            total = 0
            with target.open('wb') as stream:
                for i, r in enumerate(record['parts']):
                    name = '%04d.npz' % i
                    require(r[0] == name and r[3] == total and (root/name).stat().st_size == r[1] and
                            digest(root/name) == r[2], 'Different retained ZIP part')
                    with np.load(root/name, allow_pickle=False) as block:
                        v = block['archive_bytes']
                        require(v.dtype == np.uint8 and v.shape == (min(CHUNK,reg['archive_bytes']-total),),
                                'Different retained payload layout')
                        b = v.tobytes()
                    require(sha256(b).hexdigest() == r[4], 'Different retained payload')
                    stream.write(b)
                    total += len(b)
        elif label in p['preserved']:
            binding = p['preserved'][label]
            def select(plan_ref, original):
                require(plan_ref == p['inventory'] and original == reg, 'Different original preservation spec')
                return binding
            fn = FunctionType(transport.materialize.__code__, dict(transport.materialize.__globals__,
                              original_identity=lambda x:spec(x), settings=select))
            delivery = fn(p['inventory'],reg,target,cache)
            require(delivery['original_zip_bytes_verified'], 'Missing original preservation')
            acquisition={key:delivery[key] for key in ('delivery','original_zip_bytes_verified','actual_container_verified',
                         'backup','backup_receipt','selected_original_record','chunks')}
        else:
            target, how, waited = transport.backup_file(reg,cache)
            acquisition=dict(delivery=how,original_zip_bytes_verified=True,actual_rate_wait_seconds=waited)
        require(target.stat().st_size == reg['archive_bytes'] and digest(target) == reg['archive_sha256'],
                'Different full scientific ZIP ' + label)
        if not index.exists():
            rows = []
            total = 0
            with target.open('rb') as stream:
                for i, b in enumerate(iter(lambda:stream.read(CHUNK), b'')):
                    name = '%04d.npz' % i
                    buffer = BytesIO()
                    np.savez(buffer, archive_bytes=np.frombuffer(b,dtype=np.uint8))
                    data = buffer.getvalue()
                    require(len(data)<5000000,'Oversized input container')
                    write(root/name,data)
                    rows.append([name,len(data),sha256(data).hexdigest(),total,sha256(b).hexdigest()])
                    total += len(b)
            require(total == reg['archive_bytes'],'Incomplete copied ZIP')
            save(index,dict(source=reg,parts=rows,actual_acquisition=acquisition))
        paths[label] = target
    return paths

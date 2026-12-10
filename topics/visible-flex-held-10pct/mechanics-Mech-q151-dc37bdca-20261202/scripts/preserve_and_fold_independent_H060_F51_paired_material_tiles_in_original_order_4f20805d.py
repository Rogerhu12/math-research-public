"""Produce and consume disjoint, unsummed H060 paired material tiles.

This library is for a registered execution wrapper. The wrapper supplies the
signed accepted readback, original work.npz and verified Actions archives.
Only the coordinator writes the original compensated accumulator.
"""
import ast
import builtins
import inspect
import hashlib
from io import BytesIO
import json
import os
from pathlib import Path, PurePosixPath
import platform
import sys
from types import FunctionType
from zipfile import ZipFile


SCHEMA = 'q151-H060-ordered-paired-tile-contributions-v1'
TOTAL = 4436
FACES = ('middle', 'exterior', 'interior')
MANIFEST = 'H060_paired_contributions.json'
ORIGINAL_SHELLS = '14b24ad2db3849e66c9c6769bc42c7721714953df0d5057c9aa93b8eff92151f'
BLOCK = '''        b,j=stream.block(i)
        one=SimpleNamespace(size=stream.size,schedule=[stream.schedule[i]],guard=guard,calls=0,total_seconds=0.,
                            block=lambda k:(copy(b),j))
'''
CALL = '            try:um,ub,g,ob,change=paired_tile(one,x)'
FIRST = '    start=done\n'
LOOP = '    for i in range(done,len(stream.schedule)):\n'
END = '    for i,x in enumerate(states):\n'


class ContributionsSaved(BaseException):
    """The producer has registered all of its requested tile results."""


class ContributionsConsumed(Exception):
    """Every supplied tile has entered the original atomic checkpoint."""


def check(condition, message):
    if not condition:
        raise ValueError(message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def encoded(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'), allow_nan=False).encode()


def file_sha(path):
    digest = hashlib.sha256()
    with path.open('rb') as source:
        for block in iter(lambda: source.read(1024 * 1024), b''):
            digest.update(block)
    return digest.hexdigest()


def atomic(path, writer):
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_name('.' + path.name + '.writing')
    with temp.open('wb') as output:
        writer(output)
        output.flush()
        os.fsync(output.fileno())
    os.replace(temp, path)
    parent = os.open(path.parent, os.O_RDONLY)
    try:
        os.fsync(parent)
    finally:
        os.close(parent)


def save_document(path, value):
    data = encoded(value) + b'\n'
    check(len(data) < 100000, 'Unexpected contribution manifest size')
    atomic(path, lambda stream: stream.write(data))


def raw(value):
    import numpy as np
    return sha(np.ascontiguousarray(value).tobytes())


def safe_name(name):
    p = PurePosixPath(name)
    check(isinstance(name, str) and not p.is_absolute() and '..' not in p.parts and
          p.as_posix() == name and p.parts, 'Invalid artifact member')
    return name


def tile_name(index):
    return 'paired_contributions/tile_%04d.npz' % index


def stamp(value):
    import numpy as np
    arr = np.asarray(value)
    return dict(dtype=arr.dtype.str, shape=list(arr.shape), sha256=raw(arr))


def numerical_runtime():
    import numpy as np
    return dict(python=sys.version.split()[0], numpy=np.__version__, machine=platform.machine(),
                threading={k: os.environ.get(k) for k in ('OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS',
                    'OMP_NUM_THREADS', 'BLIS_NUM_THREADS', 'OPENBLAS_CORETYPE', 'NPY_DISABLE_CPU_FEATURES')})


def schedule_stamp(stream):
    rows = [[chart, side, stamp(q), stamp(w)] for chart, side, q, w in stream.schedule]
    return dict(size=stream.size, count=len(rows), rows_sha256=sha(encoded(rows)), angular=stamp(stream.u))


def tile_owner(key, stream, i, mask, parent):
    chart, side, radial_q, weights = stream.schedule[i]
    return dict(schema=SCHEMA, parent=parent, group_identity_sha256=sha(encoded(key)),
                index=i, chart=chart, side=side, q=stamp(radial_q), weights=stamp(weights),
                angular=stamp(stream.u), input_valid=list(map(bool, mask)))


def check_ref(ref):
    check(isinstance(ref, list) and len(ref) == 3 and safe_name(ref[0]) and
          type(ref[1]) is int and ref[1] > 0 and isinstance(ref[2], str) and
          len(ref[2]) == 64 and all(c in '0123456789abcdef' for c in ref[2]), 'Invalid signed reference')


def check_parent(parent):
    check(set(parent) == {'readback', 'work', 'done'}, 'Different parent fields')
    for ref in (parent['readback'], parent['work']):
        check_ref(ref)
    check(type(parent['done']) is int and 0 <= parent['done'] < TOTAL, 'Invalid parent cursor')


def one_tile(one, paired_tile, states, valid):
    import numpy as np
    arrays, statuses = {}, []
    for a, (x, active) in enumerate(zip(states, valid)):
        if not active:
            statuses.append('inactive')
            continue
        try:
            um, ub, g, obs, change = paired_tile(one, x)
        except ValueError as err:
            if str(err) != 'Degenerate or nonfinite fine-rule field':
                raise
            statuses.append('degenerate')
            continue
        peaks = obs['quadrature_strain_extrema']
        values = dict(um=um, ub=ub, g=g, change=change, area=obs['min_area_ratio'])
        for face in FACES:
            for suffix in ('_min', '_max'):
                values[face + suffix] = peaks[face + suffix]
        for name, value in values.items():
            arr = np.asarray(value)
            check(arr.dtype.kind == 'f' and arr.dtype.itemsize == 8, 'Unexpected original component dtype')
            arrays['p%d_%s' % (a, name)] = arr
        statuses.append('valid')
    return statuses, arrays


def body(meta, arrays, stream):
    import numpy as np
    metadata = dict(meta, payload={k: stamp(v) for k, v in arrays.items()})
    np.savez(stream, metadata=np.array(encoded(metadata).decode()), **arrays)


def open_tile(data, owner, size):
    import numpy as np
    with np.load(BytesIO(data), allow_pickle=False) as bank:
        meta = json.loads(bank['metadata'].item())
        arrays = {k: bank[k].copy() for k in bank.files if k != 'metadata'}
    check(meta['owner'] == owner and meta['payload'] == {k: stamp(v) for k, v in arrays.items()},
          'Wrong contribution owner or array payload')
    statuses = meta['status']
    active = owner['input_valid']
    check(len(statuses) == len(active) == 2, 'Different paired group shape')
    expected = set()
    for a, (was_active, status) in enumerate(zip(active, statuses)):
        check(status in (('valid', 'degenerate') if was_active else ('inactive',)),
              'Different paired candidate disposition')
        if status != 'valid':
            continue
        names = ['g', 'change', 'area', 'um', 'ub']
        names.extend(face + suffix for face in FACES for suffix in ('_min', '_max'))
        for k in names:
            name = 'p%d_%s' % (a, k)
            expected.add(name)
            arr = arrays[name]
            shape = (size,) if k == 'g' else (2,) if k == 'change' else ()
            check(arr.shape == shape and arr.dtype.kind == 'f' and arr.dtype.itemsize == 8,
                  'Different original tile component layout')
    check(set(arrays) == expected, 'Unexpected paired tile components')
    return statuses, arrays


def value(record, candidate):
    statuses, arrays = record
    if statuses[candidate] == 'degenerate':
        raise ValueError('Degenerate or nonfinite fine-rule field')
    check(statuses[candidate] == 'valid', 'Original requested candidate had no evaluated tile')
    def component(name):
        arr = arrays['p%d_%s' % (candidate, name)]
        return arr if arr.ndim else arr[()]
    peaks = {face + suffix: component(face + suffix)
             for face in FACES for suffix in ('_min', '_max')}
    obs = dict(min_area_ratio=component('area'), quadrature_strain_extrema=peaks)
    return component('um'), component('ub'), component('g'), obs, component('change')


def replace_once(source, old, new):
    check(source.count(old) == 1, 'Different authenticated original loop')
    return source.replace(old, new)


def verified_base(checkpoint, parent):
    check(checkpoint is not None and checkpoint.name == 'work.npz' and checkpoint.is_file() and
          checkpoint.stat().st_size == parent['work'][1] and file_sha(checkpoint) == parent['work'][2],
          'The registered original partial is required')


class TileProducer:
    def __init__(self, destination, parent, first, stop, execution):
        check_parent(parent)
        check(type(first) is int and type(stop) is int and parent['done'] <= first < stop <= TOTAL
              and stop - first <= 128, 'Different registered block range')
        check(set(execution) == {'run_id', 'source_commit', 'attempt', 'case', 'request'}
              and all(execution.values()), 'Missing actual producer identity')
        self.root = Path(destination)
        self.parent, self.first, self.stop, self.execution = parent, first, stop, execution

    def rewrite(self, source):
        # The source factory still compiles the actual paired_tile closure and the original
        # one.block(k) construction, including copy(b) for each candidate.
        prefix, tail = source.split(LOOP)
        body_src, _ = tail.split(END)
        check(body_src.count(BLOCK) == 1 and body_src.count(CALL) == 1, 'Different original tile setup')
        prefix += ('    tile_service.begin(checkpoint,key,s,done,stream)\n'
                   '    for i in range(tile_service.first,tile_service.stop):\n'
                   '        guard()\n'
                   '        if tile_service.existing(key,stream,i,s):continue\n')
        finish = ('        tile_service.store(key,stream,i,s,one,paired_tile,states)\n'
                  '    tile_service.finish()\n')
        return prefix + BLOCK + finish

    def begin(self, checkpoint, key, state, done, stream):
        verified_base(checkpoint, self.parent)
        check(done == self.parent['done'] and len(stream.schedule) == TOTAL and
              key['schedule_length'] == TOTAL and len(state['valid']) == 2, 'Different accepted input cursor')
        self.base_valid = list(map(bool, state['valid']))
        self.index = dict(schema=SCHEMA, parent=self.parent, first=self.first, stop=self.stop,
                          group_identity_sha256=sha(encoded(key)), execution=self.execution,
                          runtime=numerical_runtime(), schedule=schedule_stamp(stream), input_valid=self.base_valid,
                          producer_source_sha256=file_sha(Path(__file__)), files=[], complete=False)
        path = self.root / MANIFEST
        if path.is_file():
            prior = json.loads(path.read_bytes())
            check({k:v for k,v in prior.items() if k not in ('files','complete')} ==
                  {k:v for k,v in self.index.items() if k not in ('files','complete')},
                  'Different existing producer registration')

    def register(self, ref):
        self.index['files'].append(ref)
        save_document(self.root / MANIFEST, self.index)

    def existing(self, key, stream, i, state):
        path = self.root / tile_name(i)
        if not path.is_file():
            return False
        data = path.read_bytes()
        open_tile(data, tile_owner(key, stream, i, state['valid'], self.parent), stream.size)
        self.register([tile_name(i), len(data), sha(data)])
        return True

    def store(self, key, stream, i, state, one, paired_tile, states):
        path = self.root / tile_name(i)
        owner = tile_owner(key, stream, i, state['valid'], self.parent)
        statuses, arrays = one_tile(one, paired_tile, states, state['valid'])
        atomic(path, lambda out: body(dict(owner=owner, status=statuses), arrays, out))
        self.register([tile_name(i), path.stat().st_size, file_sha(path)])

    def finish(self):
        check([r[0] for r in self.index['files']] == [tile_name(i) for i in range(self.first,self.stop)],
              'Incomplete producer range')
        self.index['complete'] = True
        save_document(self.root / MANIFEST, self.index)
        raise ContributionsSaved()


class TileReader:
    """Read exact producer manifests and ZIPs supplied by an authenticated outer request."""
    def __init__(self, parent, sources):
        from contextlib import ExitStack
        check_parent(parent)
        self.parent, self.spans, self.handles = parent, [], ExitStack()
        self.sources = []
        try:
            for source in sources:
                self.add(source)
            self.spans.sort(key=lambda row: row[0]['first'])
            check(self.spans and all(a[0]['covered_stop'] == b[0]['first'] for a,b in zip(self.spans,self.spans[1:])),
                  'Contribution ranges must be disjoint and contiguous')
            self.first, self.stop = self.spans[0][0]['first'], self.spans[-1][0]['covered_stop']
        except BaseException:
            self.handles.close()
            raise

    def __enter__(self):
        return self

    def __exit__(self, *args):
        self.handles.close()

    def add(self, source):
        path, spec, receipt = Path(source['path']), source['archive'], source['manifest']
        check_ref(receipt)
        check(receipt[0] == MANIFEST and receipt[1] < 100000 and path.stat().st_size == spec['archive_bytes']
              and file_sha(path) == spec['archive_sha256'], 'Different registered producer archive')
        z = self.handles.enter_context(ZipFile(path))
        check(len(z.namelist()) == len(set(z.namelist())), 'Duplicate contribution archive member')
        check(z.getinfo(MANIFEST).file_size == receipt[1], 'Different manifest size')
        data = z.read(MANIFEST)
        check(len(data) == receipt[1] and sha(data) == receipt[2], 'Different signed contribution manifest')
        m = json.loads(data)
        who = source['execution']
        check(m['schema'] == SCHEMA and type(m['complete']) is bool and m['execution'] == who and
              all(who[k] == spec[k] for k in ('run_id','source_commit')) and type(spec['job_id']) is int and
              spec['archive_name'] == 'q151-extension-%d-%d-%s' % (who['run_id'],who['attempt'],who['case']) and
              m['producer_source_sha256'] == file_sha(Path(__file__)) and m['parent'] == self.parent,
              'Different contribution producer or input')
        first, stop = m['first'], m['stop']
        check(type(first) is int and type(stop) is int and self.parent['done'] <= first < stop <= TOTAL
              and stop - first <= 128 and 0 < len(m['files']) <= stop-first and
              (not m['complete'] or len(m['files']) == stop-first) and
              [r[0] for r in m['files']] == [tile_name(i) for i in range(first, first+len(m['files']))],
              'Different contribution range or member list')
        for r in m['files']:
            check_ref(r)
            check(r[1] < 5000000 and z.getinfo(r[0]).file_size == r[1], 'Different original tile container')
        m['covered_stop'] = first + len(m['files'])
        self.spans.append((m,z))
        self.sources.append(dict(archive=spec,manifest=receipt,execution=who,first=first,covered_stop=m['covered_stop']))

    def rewrite(self, source):
        source = replace_once(source, FIRST, FIRST + '    tile_service.begin(checkpoint,key,s,done,stream)\n')
        source = replace_once(source, BLOCK, '        tile_record=tile_service.take(key,stream,i,s)\n')
        return replace_once(source, CALL, '            try:um,ub,g,ob,change=tile_service.value(tile_record,a)')

    def begin(self, checkpoint, key, state, done, stream):
        check(len(stream.schedule) == TOTAL and key['schedule_length'] == TOTAL and
              self.first <= done <= self.stop, 'Different ordered restore position')
        layout = schedule_stamp(stream)
        if done == self.parent['done']:
            verified_base(checkpoint, self.parent)
        for m,z in self.spans:
            mask = m['input_valid']
            check(m['group_identity_sha256'] == sha(encoded(key)) and m['schedule'] == layout and len(mask) == 2 and
                  all(type(v) is bool for v in mask) and all(not v or mask[a] for a,v in enumerate(state['valid'])),
                  'Different original group or candidate validity')

    def take(self, key, stream, i, state):
        if i == self.stop:
            raise ContributionsConsumed()
        for m,z in self.spans:
            if m['first'] <= i < m['covered_stop']:
                ref = m['files'][i-m['first']]
                data = z.read(ref[0])
                check(len(data) == ref[1] and sha(data) == ref[2], 'Changed contribution bytes')
                return open_tile(data,tile_owner(key,stream,i,m['input_valid'],self.parent),stream.size)
        raise ValueError('Required signed tile is unavailable')

    value = staticmethod(value)


class LocalContributions:
    """Fold immutable results from the same execution before they are uploaded."""
    def __init__(self, service):
        m = dict(service.index)
        check(m['files'] and [x[0] for x in m['files']] == [tile_name(i) for i in
              range(m['first'],m['first']+len(m['files']))], 'No complete consecutive local tiles')
        self.parent = service.parent
        self.first, self.stop = m['first'], m['first'] + len(m['files'])
        m['covered_stop'] = self.stop
        self.root = service.root
        self.spans = [(m,self)]
        path = self.root/MANIFEST
        self.sources = [dict(local_execution=m['execution'], manifest=[MANIFEST,path.stat().st_size,file_sha(path)],
                             first=self.first, covered_stop=self.stop)]

    def read(self,name):
        return (self.root/safe_name(name)).read_bytes()


def original_fold(shells_module, paired_module):
    """Get the original program's actual edit list and its unchanged reduction statements."""
    check(file_sha(Path(shells_module.__file__)) == 'b4579b5744e82cf60c4d1790c5ff9199602f740c562b67a5335665fd951a8f8e'
          and file_sha(Path(paired_module.__file__)) == '3867619f6faa00c34432fa9c00d5593217248a6e8088d895fd00849830c1d6d6',
          'Different original shared shells or material pairs')
    atomic_write = shells_module.packed.__globals__['_atomic_state']
    check(atomic_write is shells_module._atomic_state and
          file_sha(Path(inspect.getfile(atomic_write))) == '59ebee12c57568607da8feff70e896134d7105198479229c3c705a28ffeadfdd',
          'Different original atomic writer')
    tree = ast.parse(inspect.getsource(paired_module.paired_group))
    expressions = [n.value for n in tree.body[0].body if isinstance(n, ast.Assign) and
                   any(isinstance(t, ast.Name) and t.id == 'edits' for t in n.targets)]
    check(len(expressions) == 1, 'Different original paired shell transform')
    code = inspect.getsource(shells_module.shells)
    for old, new in ast.literal_eval(expressions[0]):
        code = replace_once(code, old, new)
    check(sha(code.encode()) == ORIGINAL_SHELLS, 'Different complete original paired loop')
    first = '        for a,x in enumerate(states):\n'
    check(code.count(first) == code.count('        done=i+1\n') == 1, 'Different original reduction extent')
    fold = code[code.index(first):code.index('        done=i+1\n')]
    fold = replace_once(fold, CALL, '            try:um,ub,g,ob,change=value(record,a)')
    # Strip one indentation level only. The candidate validity, arrays, ufuncs, extrema
    # and Neumaier correction are exactly those produced by the original 386/b457 edits.
    fold = '\n'.join(line[4:] for line in fold.splitlines()) + '\n'
    env = dict(shells_module.shells.__globals__, value=value)
    exec(compile("def apply(s,record):\n    states=range(len(s['valid']))\n"+fold,
                 str(Path(__file__))+'::original_ordered_reduction','exec'),env)
    return env['apply']


def fold_original_partial(reader, shells_module, paired_module, readback_path, original_partial,
                          original_ref, starting_done, output, progress_path, physical_inputs, sources_root):
    """Fold already evaluated tiles without constructing a material block or calling search.

    The wrapper verifies and supplies physical_inputs (the true current and direction refs)
    and the original or subsequent authenticated work.npz for this starting cursor. Output
    is a new pending material input, suitable for a separately bound physical continuation.
    """
    import numpy as np
    check_ref(original_ref)
    root = Path(sources_root)
    for ref in (physical_inputs['current'], physical_inputs['direction']):
        check_ref(ref)
        path = root / ref[0]
        check(path.resolve().is_relative_to(root.resolve()) and path.stat().st_size == ref[1] and file_sha(path) == ref[2],
              'Different signed pending physical state or direction')
    current = json.loads((root/physical_inputs['current'][0]).read_bytes())
    with np.load(root/physical_inputs['direction'][0], allow_pickle=False) as direction:
        dm=json.loads(direction['metadata'].item())
        check(raw(direction['delta']) == dm['delta'] and raw(direction['displacement']) == dm['physical_displacement'],
              'Different signed original pending direction payload')
    readback_path, original_partial = Path(readback_path), Path(original_partial)
    check(readback_path.stat().st_size == reader.parent['readback'][1] and
          file_sha(readback_path) == reader.parent['readback'][2], 'Different original accepted readback')
    check(original_partial.stat().st_size == original_ref[1] and file_sha(original_partial) == original_ref[2]
          and original_partial.resolve() != Path(output).resolve(), 'Different signed input or overlapping output')
    if starting_done == reader.parent['done']:
        check(original_ref == reader.parent['work'], 'Different initial partial at the registered cursor')
    check(reader.first <= starting_done <= reader.stop and isinstance(starting_done,int), 'Different fold range')
    with np.load(original_partial,allow_pickle=False) as bank:
        key=json.loads(bank['metadata'].item())['identity']
    group = key['group']
    check(current['index'] == group['index'] == dm['owner']['index'] and current['sha256'] == group['parent'] == dm['owner']['state']
          and dm['owner']['operator'] == group['operator'] and dm['delta'] == group['direction']
          and [point[0] for point in group['points']] == key['state_sha256'], 'Different pending material endpoints')
    sums, meta = shells_module.unpack(original_partial,key)
    check(meta['done'] == starting_done and key['schedule_length'] == TOTAL and key['paired']['group'] == key['group']
          and len(key['state_sha256']) == 2 and set(sums) == {'valid','G','U','work','area','lo','hi'},
          'Different original paired partial')
    size = sums['G'].shape[1]
    check(sums['G'].shape == (2,size) and sums['work'].shape == (2,2,2) and sums['U'].shape == (2,2)
          and sums['lo'].shape == sums['hi'].shape == (2,3) and sums['area'].shape == sums['valid'].shape == (2,),
          'Different original partial shapes')
    layouts = [m['schedule'] for m,z in reader.spans]
    for m,z in reader.spans:
        check(m['group_identity_sha256'] == sha(encoded(key)) and m['schedule'] == layouts[0]
              and m['schedule']['size'] == size and m['schedule']['count'] == TOTAL
              and len(m['input_valid']) == 2 and all(type(b) is bool for b in m['input_valid']) and
              all(not b or m['input_valid'][a] for a,b in enumerate(sums['valid'])),
              'Different source group, schedule or active candidates')
    fold = original_fold(shells_module, paired_module)
    output = Path(output)
    output.parent.mkdir(parents=True, exist_ok=True)
    check(not output.exists(), 'Use the signed resumed partial as input and a fresh output path')
    receipt=dict(schema=SCHEMA+'/ordered-fold',parent=reader.parent,start=starting_done,
                 current_and_direction=physical_inputs,initial_work=original_ref,done=starting_done,
                 group_identity_sha256=sha(encoded(key)),schedule=layouts[0],
                 contribution_archives=reader.sources, accepted_steps_added=0,new_material_integrations=0,physical_decision=None)
    for m,z in reader.spans:
        for i in range(max(starting_done,m['first']),m['covered_stop']):
            check(i == receipt['done'], 'Nonconsecutive original numerical accumulation')
            ref = m['files'][i-m['first']]
            data = z.read(ref[0])
            check(len(data) == ref[1] and sha(data) == ref[2], 'Changed original tile bytes')
            with np.load(BytesIO(data),allow_pickle=False) as bank:
                owner=json.loads(bank['metadata'].item())['owner']
            check(owner['schema'] == SCHEMA and owner['parent'] == reader.parent and
                  owner['group_identity_sha256'] == receipt['group_identity_sha256'] and owner['index'] == i and
                  owner['input_valid'] == m['input_valid'] and owner['angular'] == m['schedule']['angular'],
                  'Different actual ordinal, angular input or original material point')
            fold(sums,open_tile(data,owner,size))
            shells_module.packed(output,key,sums,done=i+1)
            receipt.update(done=i+1, folded=i+1-starting_done, output_work=[output.name,output.stat().st_size,file_sha(output)])
            save_document(Path(progress_path),receipt)
    return receipt


def group_with_contributions(staged_group, service):
    """Attach after the signed paired_with_stage call, inside the existing geometry cache."""
    check(isinstance(service,(TileProducer,TileReader)), 'Unknown contribution service')
    def compile_shells(source, filename, mode):
        check(mode == 'exec' and filename.endswith('::paired_shell_tiles') and
              sha(source.encode()) == ORIGINAL_SHELLS, 'Different generated original paired shells')
        altered = service.rewrite(source)
        return builtins.compile(altered, filename, mode)
    def execute(code, namespace):
        check('tile_service' not in namespace and 'paired_tile' in namespace and
              'packed' in namespace, 'Different original paired scope')
        namespace['tile_service'] = service
        return builtins.exec(code, namespace)
    scope = dict(staged_group.__globals__, compile=compile_shells, exec=execute)
    return FunctionType(staged_group.__code__,scope,staged_group.__name__,
                        staged_group.__defaults__,staged_group.__closure__)

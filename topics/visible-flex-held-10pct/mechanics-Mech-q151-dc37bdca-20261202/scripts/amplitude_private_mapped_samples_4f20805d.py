"""Keep verified numerical samples in private file mappings for repeated Ritz source sweeps."""
import mmap
import os
from pathlib import Path
import shutil
from types import SimpleNamespace

import numpy as np

import amplitude_stride_preserving_samples_4f20805d as stride

base = stride.original
require = base.require


def offsets(header):
    starts = {}
    end = 0
    for key, record in header['arrays'].items():
        geometry = header['original_layouts'][key]
        shape, strides = record['shape'], geometry['strides']
        require(len(shape) == len(strides), 'Different source stride rank')
        extents = [max(n-1, 0)*s for n, s in zip(shape, strides, strict=True)]
        low = sum(min(d, 0) for d in extents)
        high = sum(max(d, 0) for d in extents)
        itemsize = np.dtype(record['dtype']).itemsize
        size = high-low+itemsize
        require(size <= max(4096, 16*int(np.prod(shape))*itemsize) and size <= 128*1024**2,
                'Unsupported sparse material sample')
        start = end-low
        start += (geometry['pointer_mod_64']-start) % 64
        starts[key] = start
        end = start+high+itemsize
    return starts, end


def views(mapping, header, starts, writable):
    arrays = {}
    for key, rec in header['arrays'].items():
        old = header['original_layouts'][key]
        a = np.ndarray(rec['shape'], dtype=rec['dtype'], strides=old['strides'],
                       offset=starts[key], buffer=mapping)
        if not writable:
            a.flags.writeable = old['writeable']
            require(stride.layout(a) == old, 'A mapped source array changed layout or alignment')
        arrays[key] = a
    return arrays


def field(arrays, header):
    view = base.Field()
    view.grid = SimpleNamespace(**{k:arrays['grid_'+k] for k in header['grid_names']})
    view.basis = b = base.Basis.__new__(base.Basis)
    b.m = arrays['basis_m']
    b.H = [arrays[f'H_{i:02d}'] for i in range(3)]
    b.B = [arrays[f'B_{i:02d}'] for i in range(3)]
    b.extra = [arrays[f'extra_{i:02d}'] for i in range(header['extra_count'])]
    b.shape = tuple(header['basis_shape'])
    b.size, view.size = header['basis_size'], header['field_size']
    return view


def stamp(fd):
    s = os.fstat(fd)
    return s.st_dev, s.st_ino, s.st_size, s.st_mtime_ns, s.st_ctime_ns, s.st_nlink


class MappedSampleCache(stride.StridePreservingSampleCache):
    """Validate every array once, then return a fresh private copy-on-write mapping for each call."""
    def __init__(self, *args, **kwargs):
        self.handles = {}
        self.examples = {}
        super().__init__(*args, **kwargs)

    def write(self, key, arrays, header):
        path = self.directory / (key+'.bin')
        starts, size = offsets(header)
        if self.stats['stored_bytes']+size > self.max_bytes or shutil.disk_usage(self.directory).free < size+self.reserve_bytes:
            self.failure('space_fallbacks', key)
            return
        stream = None
        try:
            with path.open('xb+') as out:
                # Reserve the actual disk blocks before assigning through the mapping.
                os.posix_fallocate(out.fileno(), 0, size)
                with mmap.mmap(out.fileno(), size, access=mmap.ACCESS_WRITE) as mapping:
                    dest = views(mapping, header, starts, True)
                    for name, value in arrays.items():
                        np.copyto(dest[name], value, casting='no')
                    del dest
                os.fchmod(out.fileno(), 0o400)
            stream = path.open('rb')
            path.unlink()
            fingerprint = stamp(stream.fileno())
            require(fingerprint[-1] == 0, 'The private backing file still has a path')
            self.handles[path] = (stream, starts, fingerprint)
            sample = self.load(path, header)
            rebuilt, proof = stride.pack_with_layout(sample)
            require(proof == {k:v for k,v in header.items() if k != 'request'},
                    'Source array bytes, layout or Field/Basis inventory changed')
            del sample, rebuilt
            phase = str(header['request']['chart'])+'_'+str(header['request']['side'])
            if phase not in self.examples:
                sample_groups = {}
                for name, record in header['arrays'].items():
                    shape = (record['dtype'],tuple(record['shape']),tuple(header['original_layouts'][name]['strides']))
                    sample_groups.setdefault(shape, []).append(name)
                self.examples[phase] = dict(request=header['request'], logical_payload_sha256=base.json_digest(header['arrays']),
                    array_groups=[dict(dtype=d,shape=shape,strides=strides,names=names)
                        for (d,shape,strides),names in sample_groups.items()],
                    array_count=len(arrays), logical_bytes=sum(v.nbytes for v in arrays.values()), mapped_bytes=size)
            self.entries[key] = (path, header)
            self.entry_sizes[key] = size
            self.stats['stored_bytes'] += size
            self.stats['raw_bytes_written'] += sum(a.nbytes for a in arrays.values())
            self.stats['written_array_count'] += len(arrays)
            self.stats['writes'] += 1
        finally:
            path.unlink(missing_ok=True)
            if key not in self.entries and stream is not None:
                self.handles.pop(path, None)
                stream.close()

    def load(self, path, header):
        stream, starts, fingerprint = self.handles[path]
        require(stamp(stream.fileno()) == fingerprint, 'Private numerical geometry backing has changed')
        # Only a read-only handle survives validation; every consumer gets separate
        # writable private pages. The next load cannot inherit another call's edits.
        mapping = mmap.mmap(stream.fileno(), 0, access=mmap.ACCESS_COPY)
        return field(views(mapping, header, starts, False), header)

    def report(self):
        result = super().report()
        result.update(mapped_transport_sha256=base.hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            storage='private_unlinked_raw_file_readonly_handle_private_writable_mapping',
            full_raw_payload_digest_verified_on_every_load=False,
            full_raw_payload_and_layout_verified_before_first_reuse=True,
            private_backing_identity_checked_on_every_load=True,
            backing_descriptors_per_tile=1, backing_descriptors_current=len(self.handles),
            measured_array_examples=self.examples)
        return result

    def close(self):
        try:
            super().close()
        finally:
            for stream, _, _ in self.handles.values():
                stream.close()
            self.handles.clear()

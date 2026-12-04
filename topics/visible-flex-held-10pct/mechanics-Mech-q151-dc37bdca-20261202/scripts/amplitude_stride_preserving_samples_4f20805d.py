"""Store fixed geometry with the signed shape, bits, strides and alignment of each original array."""
from copy import copy
from pathlib import Path
from types import FunctionType

import numpy as np

import amplitude_fixed_sample_disk_cache_4f20805d as original


def bound(function, **updates):
    namespace = dict(function.__globals__, **updates)
    copy_function = FunctionType(function.__code__, namespace, function.__name__,
                                 function.__defaults__, function.__closure__)
    copy_function.__kwdefaults__ = function.__kwdefaults__
    return copy_function


def layout(array):
    a = np.asarray(array)
    return dict(strides=list(a.strides), pointer_mod_64=int(a.ctypes.data)%64,
                writeable=bool(a.flags.writeable), aligned=bool(a.flags.aligned))


def pack_with_layout(view):
    # Original pack still vets the Field/Basis classes, every key and all
    # dimensions. Its transfer buffers are contiguous; the real view is intact.
    original.require(type(view) is original.Field and set(vars(view)) == {'grid', 'basis', 'size'} and
                     type(view.grid) is original.SimpleNamespace and type(view.basis) is original.Basis and
                     set(vars(view.basis)) == {'m', 'H', 'B', 'shape', 'size', 'extra'},
                     'Unexpected fixed sample layout')
    shadow = copy(view)
    shadow.grid, shadow.basis = copy(view.grid), copy(view.basis)
    layouts = {}

    def transfer(name, array):
        original.require(isinstance(array, np.ndarray) and array.dtype.kind in 'biufc',
                         'Unexpected geometry payload')
        layouts[name] = layout(array)
        return np.ascontiguousarray(array)

    for name, array in vars(view.grid).items():
        setattr(shadow.grid, name, transfer('grid_' + name, array))
    shadow.basis.m = transfer('basis_m', view.basis.m)
    for name in ('H', 'B', 'extra'):
        values = [transfer(f'{name}_{i:02d}', array) for i, array in enumerate(getattr(view.basis, name))]
        setattr(shadow.basis, name, values)
    arrays, header = original.pack(shadow)
    header['original_layouts'] = layouts
    return arrays, header


def reconstruct(values, expected):
    if layout(values) == expected:
        return values
    strides = tuple(expected['strides'])
    original.require(len(strides) == values.ndim, 'Different stride rank')
    low = high = 0
    for count, stride in zip(values.shape, strides, strict=True):
        displacement = max(0, count-1)*stride
        low += min(displacement, 0)
        high += max(displacement, 0)
    span = high-low+values.itemsize
    original.require(span <= max(4096, 16*values.nbytes) and span <= 128*1024**2,
                     'Sparse view exceeds a temporary geometry record')
    # Recreate even reversed or broadcast axes without reading unrelated base
    # memory. Padding belongs to this newly allocated array and is never used.
    buffer = np.empty(span+64, dtype=np.uint8)
    origin = -low + (expected['pointer_mod_64'] - (int(buffer.ctypes.data)-low))%64
    result = np.ndarray(values.shape, dtype=values.dtype, buffer=buffer,
                        offset=origin, strides=strides)
    np.copyto(result, values, casting='no')
    result.flags.writeable = expected['writeable']
    original.require(layout(result) == expected and original.byte_digest(result) == original.byte_digest(values),
                     'Original array bits, alignment or strides did not replay')
    return result


class StridePreservingSampleCache(original.FrozenSampleCache):
    def model_guard(self):
        m = self.model
        return super().model_guard() + (id(getattr(m, 'phase_parent', None)),
                                        id(getattr(m, 'phase_units', None)))

    sample = bound(original.FrozenSampleCache.sample, pack=pack_with_layout)
    write = bound(original.FrozenSampleCache.write, pack=pack_with_layout)

    def load(self, path, header):
        original.require(header['storage'] == 'lossless_byte_planes_deflate1' and
                         header['arrays'].keys() == header['original_layouts'].keys(),
                         'Unrecognized stride-preserving geometry record')
        read = original.read_numeric_archive(path, header['arrays'])
        arrays = {k:reconstruct(v, header['original_layouts'][k]) for k, v in read.items()}
        return original.unpack(arrays, header)

    def report(self):
        result = super().report()
        result['stride_preserving_source_sha256'] = original.hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
        result['layout_check'] = 'Shape/dtype/payload SHA256, byte strides, address modulo 64, alignment and writeability.'
        return result

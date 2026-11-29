#!/usr/bin/env python3
"""Replay R262 with one owned normal band and verified derivative blocks.

The input source, mode ordering, arithmetic and quadrature use the historical
routines. Historical derivatives are verified chunk by chunk. A final all-finite scan and
the addition inside the transposed normal residual use bounded slices.
"""
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np


def load(path):
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def digest(a):
    return hashlib.sha256(np.ascontiguousarray(a).view(np.uint8)).hexdigest()


STREAM_SHA = '0c1b791f7c8526b366759ac86e52dd9339f8817e081b86f992ade75b6d22323c'


class DerivativeColumn:
    def __init__(self, blocks, index):
        self.blocks = blocks
        self.index = index

    def __array_function__(self, func, types, args, kwargs):
        # The original constructor creates Xt and weight with empty_like.
        # Their shapes and dtype have already been fixed by Xs and bb.
        if func is np.empty_like and len(args) == 1 and args[0] is self and not kwargs:
            return None
        return NotImplemented

    def __setitem__(self, key, value):
        self.blocks.record(self.index, key, value)

    def __getitem__(self, key):
        row, *other = key if isinstance(key, tuple) else (key,)
        if not isinstance(row, slice):
            raise ValueError('Expected a radial slice from the original Jacobian')
        start, stop, step = row.indices(self.blocks.rows)
        if step != 1 or start >= stop:
            raise ValueError('Expected a nonempty increasing contiguous radial slice')
        pieces = []
        for first in range(start // self.blocks.width * self.blocks.width,
                           stop, self.blocks.width):
            a = self.blocks.get(first)[self.index]
            pieces.append(a[max(start-first, 0):min(stop-first, len(a))])
        a = pieces[0] if len(pieces) == 1 else np.concatenate(pieces, axis=0)
        return a[(slice(None), *other)]


class DerivativeBlocks:
    names = ('Xs', 'Xt', 'bb', 'weight')

    def __init__(self, stream, basis, nodes, weights, background, coeff, N, width, counts):
        self.rows = len(nodes)
        self.width = width
        self.stream = stream
        self.background = background
        self.coeff = coeff.copy()
        self.basis = basis
        self.nodes = nodes
        self.weights = weights
        self.N = N
        self.counts = counts
        self.hashes = {}
        self.first = None
        self.values = None
        self.recording = True
        self.next_index = 0
        removed = self.rows * N * (3+3+1+1) * np.dtype(np.float64).itemsize
        counts['largest_removed_derivative_buffer_bytes'] = max(
            counts['largest_removed_derivative_buffer_bytes'], removed)

    def record(self, index, key, value):
        if not self.recording or not isinstance(key, slice):
            raise ValueError('Unexpected change to a frozen training derivative')
        first, stop, step = key.indices(self.rows)
        if (step != 1 or first % self.width or index != self.next_index
                or stop != min(first+self.width, self.rows)):
            raise ValueError('Unexpected original training block layout')
        if index == 0:
            if first != len(self.hashes)*self.width:
                raise ValueError('Training blocks must be consecutive')
            self.first, self.values = first, [None]*4
        if self.first != first:
            raise ValueError('Training derivative columns use different radial ranges')
        # A contiguous binary64 copy is exactly the original indexed assignment.
        shape = (stop-first,self.N,3) if index < 2 else (stop-first,self.N)
        if value.shape != shape or value.dtype != np.float64:
            raise ValueError('Unexpected original training derivative shape or dtype')
        self.values[index] = np.array(value, dtype=np.float64, order='C', copy=True)
        self.next_index = (index+1) % 4
        if index == 3:
            self.hashes[first] = tuple(map(digest, self.values))

    def freeze(self):
        if self.next_index or len(self.hashes) != (self.rows+self.width-1)//self.width:
            raise ValueError('The original training loop did not fill every row')
        self.recording = False
        self.first, self.values = None, None

    def get(self, first):
        if self.first != first:
            if self.recording:
                raise ValueError('The source constructor read a previous training block')
            sl = slice(first, min(first+self.width, self.rows))
            p, b = self.background(self.nodes[sl], self.N)
            p += self.stream.packet(self.basis, tuple(m[sl] for m in self.matrices),
                                    self.coeff, self.N)
            w = np.sqrt(self.weights[sl, None]*b/self.N)
            values = tuple(np.array(a, dtype=np.float64, order='C', copy=True)
                           for a in (p[:, 1], p[:, 2], b, w))
            if tuple(map(digest, values)) != self.hashes[first]:
                raise ArithmeticError('Original linearized derivative bytes changed')
            self.first, self.values = first, values
            self.counts['verified_recomputed_training_blocks'] += 1
        return self.values


def stream_class(stream, counts):
    original = stream.StreamingLinearized
    if hashlib.sha256(Path(stream.__file__).read_bytes()).hexdigest() != STREAM_SHA:
        raise ValueError('Expected the original M12 streaming source')

    class VerifiedStream(original):
        def __init__(self, basis, nodes, weights, background, coeff, N, block=24):
            self._blocks = DerivativeBlocks(
                stream, basis, nodes, weights, background, coeff, N, block, counts)
            super().__init__(basis, nodes, weights, background, coeff, N, block)
            self._blocks.matrices = (self.B0, self.B1, self.B2)
            self._blocks.freeze()

        def __setattr__(self, name, value):
            if name in DerivativeBlocks.names:
                index = DerivativeBlocks.names.index(name)
                if hasattr(self, name):
                    raise ValueError('Original derivative storage was replaced twice')
                if index in (0,2):
                    size = 3 if index == 0 else 1
                    if (not isinstance(value, np.ndarray) or value.dtype != np.float64 or
                            value.size != self._blocks.rows*self._blocks.N*size):
                        raise ValueError('Unexpected native empty derivative allocation')
                elif value is not None:
                    raise ValueError('Unexpected native empty_like allocation')
                value = DerivativeColumn(self._blocks, index)
            super().__setattr__(name, value)

    return VerifiedStream


class ChunkSum:
    """Provide the elementwise binary64 sum for exactly the requested rows."""
    def __init__(self, a, b):
        self.a, self.b = a, b

    def reshape(self, *shape):
        return ChunkSum(self.a.reshape(*shape), self.b.reshape(*shape))

    def __getitem__(self, key):
        return self.a[key]+self.b[key]


def chunked_normal(module, counts):
    np_original = module.np
    normal = module.CompleteGramRightPreconditioned
    matvec = normal.raw_matvec
    class StepVector(np.ndarray):
        def __add__(self, other):
            x = np.asarray(self)
            if isinstance(other,np.ndarray) and x.shape==other.shape and x.dtype==other.dtype==np.float64:
                counts['largest_deferred_sum_bytes'] = max(counts['largest_deferred_sum_bytes'],x.nbytes)
                return ChunkSum(x,np.asarray(other))
            return x+other
    class InputArrays:
        def __getattr__(self, name):
            return getattr(np_original, name)
        def asarray(self, a, *args, **kwargs):
            if isinstance(a, ChunkSum):
                if args or kwargs != {'dtype':float}:
                    raise ValueError('Unexpected original Jacobian sum conversion')
                return a
            return np_original.asarray(a, *args, **kwargs)
    def jv(op, coeff):
        return matvec(op, coeff).view(StepVector)
    normal.raw_matvec = jv
    module.np = InputArrays()


class FiniteScan:
    """Take the same whole-band Boolean conjunction in bounded slices."""
    def __init__(self, module, counts):
        self.module, self.counts = module, counts

    def __getattr__(self, key):
        return getattr(self.module, key)

    def isfinite(self, a, *args, **kwargs):
        if (not args and not kwargs and a.ndim == 2 and a.flags.f_contiguous
                and a.nbytes >= 64*1024**2):
            self.counts['streamed_finite_band_checks'] += 1
            return all(self.module.isfinite(a[:, lo:lo+2048]).all()
                       for lo in range(0, a.shape[1], 2048))
        return self.module.isfinite(a, *args, **kwargs)


def bounded_band_check(core, counts):
    load_module = core.load
    def load_checked(label, path):
        module = load_module(label, path)
        if label == 'm12_complete_Gram_assembly_only':
            module.np = FiniteScan(module.np, counts)
        if label == 'm12_h2_complete_normal':
            chunked_normal(module, counts)
        return module
    core.load = load_checked
    return core


def main():
    from argparse import ArgumentParser
    ap = ArgumentParser(add_help=False)
    ap.add_argument('--scripts', type=Path, required=True)
    ap.add_argument('--out', type=Path, required=True)
    args, _ = ap.parse_known_args()
    scripts = args.scripts.resolve()
    bounded = load(scripts/'3f95_r262_bounded_lm.py')
    old_provider = bounded.packet_provider
    counts = {'largest_removed_derivative_buffer_bytes': 0,
              'verified_recomputed_training_blocks': 0, 'streamed_finite_band_checks': 0,
              'largest_deferred_sum_bytes': 0}

    # In the frozen loader, WholePosition is constructed after the joint and
    # its stream module. The caller passes that same joint as the last arg.
    def provider(original, receipts):
        position_class = old_provider(original, receipts)

        class Position(position_class):
            def __init__(self, src, central, chart, tail, joint):
                super().__init__(src, central, chart, tail, joint)
                joint.stream.StreamingLinearized = stream_class(joint.stream, counts)

        return Position

    frozen_load = bounded.load
    def load_solver(path):
        module = frozen_load(path)
        if path.name == '2ecf-m12-h2-inplace-direct-lm.py':
            return bounded_band_check(module, counts)
        if path.name == '2ecf-m12-h2-c2-inplace-lm.py':
            old_core = module.load
            def load_core(label, path):
                core = old_core(label, path)
                return bounded_band_check(core, counts) if label=='frozen_M12_H2_core' else core
            module.load = load_core
        return module
    bounded.load = load_solver
    bounded.packet_provider = provider
    bounded.main()
    result = json.loads(args.out.read_text())
    result['bounded_source_base_script_sha256'] = result['script_sha256']
    result['script_sha256'] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    result['schema'] = '3f95-original-M12-inplace-H2-verified-linear-blocks-v1'
    result['linearized_derivative_recomputation'] = counts
    args.out.write_text(json.dumps(result, indent=2, allow_nan=False)+'\n')
    print(json.dumps({'field_sha256': result['field_sha256'],
                      'linearized_derivative_recomputation': counts}), flush=True)


if __name__ == '__main__':
    main()

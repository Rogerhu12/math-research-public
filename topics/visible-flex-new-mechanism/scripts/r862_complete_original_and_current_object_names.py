"""Resume the actual R862 finite-secant driver with both native ledger namespaces."""
import json
from collections import ChainMap
from pathlib import Path
import sys
from types import FunctionType

import numpy as np
from r851_native_paid_book import plain, sha
import r862_reuse_the_complete_models_with_real_finite_world_validation as scientific


class CompleteBook(scientific.Combined):
    """World keys keep their original identity. Current files keep their genuine writer identity."""

    def __init__(self, parent, child, models, old_fails):
        super().__init__(parent, child, models, old_fails)
        native_saved = {}
        with parent.z.open(parent.prefix + 'cost.jsonl') as stream:
            for line in stream:
                row = json.loads(line)
                if row['event'] == 'saved':
                    name = parent.name(row['kind'], row['key'])
                    if name != row['file'] or name in native_saved:
                        raise ValueError('incorrect or duplicate retained native name')
                    native_saved[name] = row
        prefix = parent.prefix + 'units/'
        native_files = {path[len(prefix):] for path in parent.inventory if path.startswith(prefix)}
        if len(native_saved) != 3884 or native_files != native_saved.keys():
            raise ValueError('original saved ledger and native inventory differ')

        self.bin = child.bin
        self.current_saved = {}
        self.current_failed = {}
        self.index = ChainMap(native_saved, self.current_saved, child.index)
        self.closed_domain = ChainMap(old_fails, self.current_failed, child.closed_domain)
        for row in child.index.values():
            self.add_current(self.current_saved, row)
        for row in child.closed_domain.values():
            self.add_current(self.current_failed, row)
        # A rename can precede its saved row. Index its semantic key without
        # loading the arrays. The original Journal.unit will reconcile the row
        # and recover its original run and fee on the first genuine lookup.
        for path in child.bin.glob('*.npz'):
            if path.name not in child.index:
                with np.load(path, allow_pickle=False) as archive:
                    meta = json.loads(archive['meta'].tobytes())
                if meta['id'] != child.ident:
                    raise ValueError('orphan belongs to a different writer')
                self.add_current(self.current_saved, dict(kind=meta['kind'], key=meta['key'],
                    file=path.name, seconds=meta['seconds'], run=meta['run'], bytes=path.stat().st_size))

    def __getattr__(self, name):
        if name in ('budget', 'start', 'next', 'sci', 'io', 'saved', 'used', 'rows', 'run'):
            return getattr(self.child, name)
        raise AttributeError(name)

    @staticmethod
    def child_kind(kind):
        if kind == 'r862_genuine_finite_whole_input_iteration_and_all_trials':
            return 'r862_verified_finite_secants_and_full_physical_iteration'
        return kind

    def add_current(self, table, row):
        kind, key = row['kind'], row['key']
        name = kind + '-' + sha(plain([self.child.ident, kind, key]).encode()) + '.npz'
        if name != row['file']:
            raise ValueError('inconsistent current writer identity')
        table[self.parent.name(kind, key)] = row
        if kind == 'r862_verified_finite_secants_and_full_physical_iteration':
            table[self.parent.name('r862_genuine_finite_whole_input_iteration_and_all_trials', key)] = row

    def unit(self, kind, key, make):
        current = self.child_kind(kind)
        if current == kind:
            inherited = self.located(kind, key)
            if inherited is not None:
                return inherited
        name = current + '-' + sha(plain([self.child.ident, current, key]).encode()) + '.npz'
        try:
            return self.child.unit(current, key, make)
        finally:
            if name in self.child.index:
                self.add_current(self.current_saved, self.child.index[name])
            if name in self.child.closed_domain:
                self.add_current(self.current_failed, self.child.closed_domain[name])

    def calculated(self, kind, key):
        current = self.child_kind(kind)
        if current == kind:
            inherited = self.located(kind, key)
            if inherited is not None:
                return inherited
        name = current + '-' + sha(plain([self.child.ident, current, key]).encode()) + '.npz'
        if name in self.child.closed_domain:
            raise ValueError(self.child.closed_domain[name]['error'])
        if name not in self.child.index and not (self.child.bin/name).is_file():
            return None
        return self.unit(kind, key, None)


def administrative_check(parent_dir, receipt):
    """Exercise the lookup transitions using transport fixtures. No model is loaded."""
    from tempfile import TemporaryDirectory
    from zipfile import ZipFile
    from r862_actual_same_material_two_axis_and_full_world_solver import Journal
    from r862_locate_original_signed_field_and_clock_discrepancies import Native

    provider = json.loads((parent_dir/'complete-r862-original-provider.json').read_bytes())
    inventory = json.loads((parent_dir/'all-original-member-inventory.json').read_bytes())
    with TemporaryDirectory() as tmp, ZipFile(parent_dir/'original.zip') as archive:
        parent = Native(archive, provider, inventory)
        history = {}
        with (parent_dir/'cost.jsonl').open('rb') as lines:
            for line in lines:
                row = json.loads(line)
                if row['event'] == 'failed' and row.get('domain'):
                    history[row['file']] = row
        fixture = dict(kind='administrative-ledger-interface-fixture')
        child = Journal(Path(tmp), fixture, 180)
        book = CompleteBook(parent, child, [], history)
        original_count = len(book.index)
        def forbidden():
            raise AssertionError('a retained transport fixture would be recomputed')
        assert original_count == 3884 and child.saved == 0
        key = ['literal', 1.0]
        virtual = parent.name('transport_fixture', key)
        assert virtual not in book.index and book.calculated('transport_fixture', key) is None
        assert book.unit('transport_fixture', key, lambda: 17) == 17
        row = book.index[virtual]
        assert row['file'] in child.index and virtual != row['file']
        assert book.unit('transport_fixture', key, forbidden) == 17
        bad = 'transport_failed_fixture'
        def fail():
            raise ValueError('deliberate administrative failure')
        try:
            book.unit(bad, key, fail)
        except ValueError:
            pass
        assert parent.name(bad, key) in book.closed_domain
        # Remove only the fixture's successful journal row to simulate a crash
        # immediately after renaming its native file. The following hit must
        # recover the old row's bytes and fee through Journal.unit.
        lines = child.rows.read_bytes().splitlines(keepends=True)
        child.rows.write_bytes(b''.join(x for x in lines if json.loads(x)['event'] != 'saved'))
        reopened = Journal(Path(tmp), fixture, 180)
        again = CompleteBook(parent, reopened, [], history)
        assert virtual in again.index and again.calculated('transport_fixture', key) == 17
        assert reopened.index[row['file']]['recovered_after_rename']
        try:
            again.unit(bad, key, forbidden)
        except ValueError as ex:
            assert 'deliberate administrative failure' in str(ex)
        else:
            raise AssertionError('the original failed fixture would be forgotten')
        assert parent.byte_reads == 0 and len(reopened.index) == 1
        receipt.write_text(plain(dict(original_saved=original_count, original_failed_domains=len(history),
            original_array_bytes_read=0, recovered_child_alias=True, recovered_failed_alias=True,
            recovered_rename=True, scientific_evaluations=0))+'\n')


def main():
    # The administrative request verifies the extra bindings before passing
    # the exact original request to the original scientific entry point.
    i = sys.argv.index('--request-path') + 1
    request = json.loads(Path(sys.argv[i]).read_bytes())
    for filepath, expected in request['source_sha256'].items():
        if sha(Path(filepath).read_bytes()) != expected:
            raise ValueError('changed exact continuation binding ' + filepath)
    src = request['scope']['original_request94']
    if sha(Path(src).read_bytes()) != '6003e66616c970b9f6d396af7cf58ea92e13c40da69fcd0b83f243563b8dee2f':
        raise ValueError('changed original 94 request')
    sys.argv[i] = src
    names = dict(scientific.main.__globals__, Combined=CompleteBook)
    FunctionType(scientific.main.__code__, names, scientific.main.__name__)()


if __name__ == '__main__':
    if len(sys.argv) == 4 and sys.argv[1] == '--audit-ledger':
        administrative_check(Path(sys.argv[2]), Path(sys.argv[3]))
    else:
        main()

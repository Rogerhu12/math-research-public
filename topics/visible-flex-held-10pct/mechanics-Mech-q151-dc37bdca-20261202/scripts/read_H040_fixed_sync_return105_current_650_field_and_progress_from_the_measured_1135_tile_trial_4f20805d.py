"""Read one physical return-105 archive and publish its measured state and active material search."""
import argparse
from copy import copy
from hashlib import sha256
import json
from pathlib import Path
from tempfile import TemporaryDirectory

import receive_H040_fixed_sync_return105_current_field_and_measured_material_search_after_397_tiles_4f20805d as compact

physical_reader = compact.old
check = physical_reader.check


class GeneratedDocuments:
    """Local numerical JSON written by the signed physical reader during this execution."""

    def __init__(self, folder):
        self.files = {p.name: p for p in folder.glob('*.json') if p.is_file()}

    def read(self, name):
        return self.files[name].read_bytes()

    def namelist(self):
        return sorted(self.files)

    def signatures(self):
        refs = {}
        for name in self.namelist():
            data = self.read(name)
            refs[name] = {'bytes': len(data), 'sha256': sha256(data).hexdigest()}
        return refs


def baseline_from_receipt(prior):
    current = prior['current']
    direction = prior['latest_direction']
    trial = direction['trials'][-1]
    steps = prior['accepted_steps']
    check(prior['source_read_complete'] and prior['accepted_prefix_matches'] is True and
          len(steps) == 13 and steps[-1]['x'] == current['x'] == direction['parent_x'] and
          current['d'] == direction['d'] == trial['d'] and direction['i'] == 13 and
          trial['uniform']['done'] == 1135 and trial['uniform']['total'] == 2218 and trial['decision'] is None,
          'Different received return-105 predecessor')
    return {'persisted': {'actual_updates': [compact.fields(s, 'i x d alpha residual shift') for s in steps]},
            'directions': [direction]}


def run(a):
    p = physical_reader.signed([str(a.plan), a.plan_sha256])
    for ref, module in [(p['physical_reader'], physical_reader), (p['compact_reader'], compact)]:
        physical_reader.earlier.fixed_file(ref)
        check((physical_reader.earlier.BASE / ref[0]).resolve() == Path(module.__file__).resolve(),
              'Different numerical readback implementation')
    source = p['previous_measured_run']
    prior = physical_reader.signed([source['path'], source['sha256']])
    predecessor = baseline_from_receipt(prior)
    registered = physical_reader.signed(p['producer_plan'])
    check(p['archive'] and registered['later_archive'] == prior['physical_archive'],
          'Different physical continuation archive or registered predecessor')
    a.out.mkdir(parents=True, exist_ok=True)
    a.grid_dir.mkdir(parents=True, exist_ok=True)
    out = a.out / 'actual_H040_fixed_sync_return105_current_field_and_measured_search.json'
    with TemporaryDirectory(dir=a.grid_dir) as scratch:
        child = copy(a)
        child.out = Path(scratch) / 'measured'
        child.out.mkdir()
        error = None
        try:
            physical_reader.run(child)
        except Exception as exc:
            error = {'type': type(exc).__name__, 'message': str(exc)}
        docs = GeneratedDocuments(child.out)
        summary = {}
        if physical_reader.OUTPUT in docs.files:
            try:
                summary = compact.receive(docs, p, p, predecessor)
                summary.pop('pure_receipt_members')
                summary['previous_unfinished_trial_now'] = summary.pop('resumed_trial_at_397')
            except Exception as exc:
                error = {'type': type(exc).__name__, 'message': str(exc), 'physical_reader_error': error}
        summary.update(read_archive=p['archive'], physical_archive=p['archive'], physical_plan=p['producer_plan'],
                       previous_receipt=source, generated_documents=docs.signatures(),
                       generated_documents_origin='Temporary numerical JSON regenerated from the physical archive in this readback.',
                       document_generators=[p['physical_reader'], p['compact_reader']],
                       previous_unfinished_trial=prior['incomplete_material_cursors'][0],
                       direct_reader_error=error)
        if error or summary.get('accepted_prefix_matches') is False:
            summary['source_read_complete'] = False
        data = json.dumps(summary, ensure_ascii=False, separators=(',', ':')).encode() + b'\n'
        check(len(data) < 100000, 'Large material-search summary')
        out.write_bytes(data)
        if error:
            raise ValueError('Numerical readback incomplete: ' + str(error))


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    for name in ('plan', 'out', 'grid-dir'):
        cli.add_argument('--' + name, required=True, type=Path)
    cli.add_argument('--plan-sha256', required=True)
    run(cli.parse_args())

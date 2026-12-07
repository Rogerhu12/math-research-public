"""Receive the four original JSON members of the 438 held-field readback."""
import argparse
from hashlib import sha256
from importlib import import_module
import json
from pathlib import Path
from stat import S_ISLNK
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

BASE = Path(__file__).resolve().parents[1]
INDEX = 'held_material_archive_sources_and_measured_document_index.json'
RECEIPT = 'received_438_json_member_provenance.json'
CASES = ('H020_free295', 'H040_free75', 'H080_free50')
BUDGET = 90000


def check(ok, message):
    if not ok:
        raise ValueError(message)


def digest(data):
    return sha256(data).hexdigest()


def downloader(p):
    d, ds = p['download_helper']
    r, rs = p['recovery_helper']
    check(d == 'scripts/receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d.py' and
          r == 'topics/visible-flex-held-10pct/scripts/resume_a1252693/recover_artifacts.py',
          'Different archive helper paths')
    dp, rp = BASE / d, BASE.parents[2] / r
    check(digest(dp.read_bytes()) == ds and digest(rp.read_bytes()) == rs, 'Different archive helper bytes')
    sys.path.insert(0, str(rp.parent))
    rec = import_module(rp.stem)
    helper = import_module(dp.stem)
    check(Path(helper.__file__).resolve() == dp and Path(rec.__file__).resolve() == rp and helper.recover is rec,
          'Different imported archive helper')
    return helper.archive_download


def receive(z, p):
    files = {k: 'current_'+k+'_material_state_and_search.json' for k in CASES}
    names = {*files.values(), INDEX}
    infos = [i for i in z.infolist() if i.filename in names]
    check(len(infos) == len(names) and {i.filename for i in infos} == names, 'Missing or duplicate 438 JSON')
    check(all(not i.is_dir() and not S_ISLNK(i.external_attr >> 16) and not (i.flag_bits & 1) and
              0 < i.file_size < 100000 for i in infos) and sum(i.file_size for i in infos) <= BUDGET,
          'Invalid 438 JSON size or member type')
    data = {i.filename: z.read(i) for i in infos}
    idx = json.loads(data[INDEX])
    check(idx['reader_plan_sha256'] == p['read_plan_sha256'] and set(idx['cases']) == set(CASES) and
          not idx['unbound'] and idx['new_integrations'] == idx['new_equilibria'] == 0 and
          idx['publication'] == 'current fields and active searches', 'Different 438 source index')
    for key, name in files.items():
        entry, body = idx['cases'][key], data[name]
        doc = json.loads(body)
        check(entry['published'] == [name, len(body), digest(body)] and entry['compact_bytes'] == len(body) and
              doc['case'] == key and doc['archive'] == entry['physical_archive'] == p['physical_archives'][key] and
              doc['archive_read_complete'] == entry['archive_read_complete'], 'Different 438 JSON for '+key)
    proof = dict(archive=p['archive'], read_plan_sha256=p['read_plan_sha256'],
                 members=[dict(name=k, bytes=len(data[k]), sha256=digest(data[k])) for k in sorted(data)])
    data[RECEIPT] = (json.dumps(proof, separators=(',', ':'), allow_nan=False)+'\n').encode()
    check(sum(map(len, data.values())) <= BUDGET, '438 JSON and provenance exceed publication budget')
    return data


def run(a):
    raw = a.plan.read_bytes()
    check(digest(raw) == a.plan_sha256, 'Different 438 transport plan')
    p = json.loads(raw)
    download = downloader(p)
    a.grid_dir.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as td:
        archive = Path(td) / 'readback.zip'
        download(p['archive'], archive)
        check(archive.stat().st_size == p['archive']['archive_bytes'] and
              digest(archive.read_bytes()) == p['archive']['archive_sha256'], 'Different 438 ZIP')
        with ZipFile(archive) as z:
            data = receive(z, p)
    a.out.mkdir(parents=True, exist_ok=True)
    for name, body in data.items():
        path = a.out / name
        tmp = path.with_suffix('.writing')
        tmp.write_bytes(body)
        tmp.replace(path)


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    for name in ('plan', 'grid-dir', 'out'):
        cli.add_argument('--'+name, required=True, type=Path)
    cli.add_argument('--plan-sha256', required=True)
    run(cli.parse_args())

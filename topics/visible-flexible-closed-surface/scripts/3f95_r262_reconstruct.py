#!/usr/bin/env python3
"""Run the registered four R262 solves with a verified offline source cache.

Transport changes only. The original mesh, quadrature, solver arithmetic and
including the G12 numerical backend are those of the registered reconstruction.
"""
import argparse
import hashlib
import importlib.util
from pathlib import Path
import subprocess
import sys
import urllib.request

PIN = 'aed993f7bd33fc6f545f941171c1b78d67258cca'
REPO = 'Rogerhu12/math-research-public'
TOPIC = 'topics/visible-flexible-closed-surface'


def load(path):
    spec = importlib.util.spec_from_file_location(path.stem, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def check(raw, oid, size, digest):
    framing = b'blob ' + str(len(raw)).encode() + b'\0' + raw
    if (len(raw) != size or hashlib.sha256(raw).hexdigest() != digest or
            hashlib.sha1(framing).hexdigest() != oid):
        raise ValueError('Original raw data identity mismatch')
    return raw


def local_child(raw_dir, script, argv):
    entry = load(script)
    def lookup(producer, oid, row, transport, headers):
        return check((raw_dir / Path(row['path']).name).read_bytes(), oid, row['bytes'], row['sha256'])
    if script.name == '6a65-m12-original-tail-local-knot-suffix.py':
        original = entry.load
        def local_loader(label, path):
            module = original(label, path)
            if label == 'suffix_checked_payload_reader':
                module.recover_payload = lookup
            return module
        entry.load = local_loader
    elif script.name == '6a65-m12-stream-tail-multiple-diagnostic-windows.py':
        entry.recover_payload = lookup
    else:
        raise ValueError('Unexpected local source consumer')
    sys.argv = [str(script), *argv]
    entry.main()


def main():
    if sys.argv[1:2] == ['local-source']:
        local_child(Path(sys.argv[2]), Path(sys.argv[3]), sys.argv[4:])
        return
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--scripts', required=True, type=Path)
    parser.add_argument('--directory', required=True, type=Path)
    parser.add_argument('--prefix-file', type=Path)
    parser.add_argument('--bounded-final', action='store_true',
                        help='Recompute byte-checked packets in the same final inplace H2 core')
    args = parser.parse_args()
    work, scripts = args.directory.resolve(), args.scripts.resolve()
    prior = load(scripts / '2ecf-r262-four-field-reconstruction.py')
    original_fetch = prior.fetch_blob
    def fetch(oid, size, digest, target):
        if oid == prior.PREFIX_BLOB:
            if args.prefix_file is None:
                original_fetch(oid, size, digest, target)
                return
            raw = args.prefix_file.read_bytes()
        else:
            url = f'https://raw.githubusercontent.com/{REPO}/{PIN}/{TOPIC}/notes/{target.name}'
            with urllib.request.urlopen(url, timeout=120) as response:
                raw = response.read()
        target.write_bytes(check(raw, oid, size, digest))
    prior.fetch_blob = fetch
    original_run = subprocess.run
    def stage_run(command, *params, **kwargs):
        if len(command) >= 2 and Path(command[1]).name in (
            '6a65-m12-original-tail-local-knot-suffix.py',
            '6a65-m12-stream-tail-multiple-diagnostic-windows.py',
        ):
            command = [sys.executable, __file__, 'local-source', str(work/'raw-cache'), *command[1:]]
        if args.bounded_final and len(command)>=2 and Path(command[1]).name=='2ecf-m12-h2-inplace-cached-lm.py':
            command=[command[0],str(scripts/'3f95_r262_bounded_lm.py'),*command[2:]]
        return original_run(command, *params, **kwargs)
    subprocess.run = stage_run
    sys.argv = [str(prior.__file__), '--scripts', str(scripts), '--directory', str(work)]
    prior.main()


if __name__ == '__main__':
    main()

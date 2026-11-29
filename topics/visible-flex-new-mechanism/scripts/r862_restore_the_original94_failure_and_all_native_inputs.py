"""Restore every byte of the naturally failed 94-binding run, including its genuine ancestors."""
import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import shutil
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from completed_artifact_prefetch_20261128 import REPO, receive, require, space
from r851_native_paid_book import plain, sha
from r862_receive_all_3884_native_and_three_differentials import pin, safe


def restore(spec, original_request, out):
    require(os.environ.get('GITHUB_ACTIONS') == 'true' and
            os.environ.get('GITHUB_REPOSITORY', '').lower() == REPO.lower(), 'public original transport required')
    request = json.loads(original_request)
    require(pin(original_request) == spec['actual_request94'] and len(request['source_sha256']) == 94,
            'wrong original 94 input')
    stage = out.with_name(out.name + '.receiving')
    require(not out.exists() and not stage.exists(), 'occupied actual restore location')
    stage.mkdir(parents=True)
    source = spec['source']
    space(stage, 2*source['artifact_bytes'] + 2**30)
    with TemporaryDirectory(prefix='complete-r862-original94-', dir=out.parent) as tmp:
        archive = Path(tmp)/'whole.zip'
        transport = receive(source, archive)
        hashes = {}
        with ZipFile(archive) as z:
            names = [safe(info) for info in z.infolist()]
            ns = set(names)
            require(len(ns) == len(names), 'duplicate original file')
            roots = [n[:-len('final.json')] for n in ns if PurePosixPath(n).name == 'final.json']
            roots = [r for r in roots if {r+'input-identity.json',
                r+'original-attribution/complete-diagnostic-byte-receipt.json',
                r+'original-attribution/original/original.zip'} <= ns]
            require(len(roots) == 1, 'ambiguous R862-94 material root')
            root = roots[0]
            for info in z.infolist():
                if info.is_dir():
                    continue
                require(info.filename.startswith(root), 'unexpected sibling original file')
                n = info.filename[len(root):]
                dst = stage/n
                dst.parent.mkdir(parents=True, exist_ok=True)
                size = 0
                digest = hashlib.sha256()
                with z.open(info) as reader, dst.open('xb') as writer:
                    for piece in iter(lambda: reader.read(2**20), b''):
                        writer.write(piece)
                        size += len(piece)
                        digest.update(piece)
                require(size == info.file_size, 'incomplete native file '+n)
                hashes[n] = dict(bytes=size, sha256=digest.hexdigest())

        def read(name):
            return json.loads((stage/name).read_bytes())

        p84 = 'original-attribution/'
        p75 = p84+'original/'
        pins84 = read(p84+'whole-diagnostic-all-member-hashes.json')
        require(all(hashes[p84+n] == v for n,v in pins84.items()), 'changed original attribution file')
        report84 = read(p84+'complete-diagnostic-byte-receipt.json')
        parent = read(p75+'complete-r862-original-provider.json')
        require(report84['official_source'] == request['scope']['complete_attribution_source'] and
                report84['original_3884'] == parent['source'] and report84['all_actual_attributions'] == 18 and
                report84['original_real_attribution_cost'] == hashes[p84+'cost.jsonl'] and
                report84['actual_attribution_result'] == hashes[p84+'diagnostic.json'] and
                hashes[p75+'original.zip'] == dict(bytes=540576915,
                    sha256='37efece62cb7db9f8590728e5c89c55ffdc90c665db0d6dbd354b8b2649c895c'),
                'incomplete 84 diagnostic or original full physical archive')
        for field, doc in [('inventory','all-original-member-inventory.json'),
                           ('model_index','all-original-models-and-signed-material-units.json'),
                           ('cost','cost.jsonl'),('native_final','final.json')]:
            require(hashes[p75+doc] == parent[field], 'changed earliest native document '+doc)
        inv = read(p75+'all-original-member-inventory.json')
        pre = parent['native_root']
        inherited = {n[len(pre+'original-r860-compact/'):]:v for n,v in inv.items()
                     if n.startswith(pre+'original-r860-compact/')}
        require(bool(inherited) and all(hashes['r860-compact/'+n] ==
                dict(bytes=v['bytes'],sha256=v['sha256']) for n,v in inherited.items()),
                'different installed actual R860 donor')
        frontier = inv[pre+'raw-source-central-cover.json']
        require(hashes['raw-source-central-cover.json'] == dict(bytes=frontier['bytes'],sha256=frontier['sha256']),
                'wrong original interval frontier')
        final_bytes = (stage/'final.json').read_bytes()
        final = json.loads(final_bytes)
        ident = read('input-identity.json')
        require(final_bytes.endswith(b'\n') and pin(final_bytes[:-1]) == spec['printed_native'] and
                sha(plain(ident).encode()) == final['identity'] == spec['identity'] and
                ident['science'] == request['scope']['scientific_bindings'] and ident['parent'] == parent['identity']
                and ident['zip'] == parent['source']['artifact_sha256'] and ident['model_index'] == parent['model_index'],
                'different original scientific identity')
        state = final['actual']
        require(final['kind'] == 'scientific_error' and final['error'] == spec['error'] and
                final['next'] is None and final['all_new_units'] == final['failed_domains'] == final['new_science'] == 0
                and state['identity'] == final['identity'] and state['stage'] == state['accepted'] == 0 and
                state['q'] is None and state['current'] is None and state['frozen'] is None and state['history'] == [] and
                bool(state['raw_source']) and final['old_units_read'] == 3 and final['old_native_bytes_read'] == 345404 and
                final['old_R862']['paid_units'] == 3884 and final['old_R862']['columns'] == [106,198,506] and
                final['old_R862']['spectra'] == 3 and final['old_R862']['retained_cost'] == parent['cost'] and
                final['old_R860']['units'] == 3904 and final['old_R855']['units'] == 33,
                'incorrect actual failure frontier or paid ancestry')
        require(not any(n.startswith('units/') for n in hashes) and
                ('cost.jsonl' not in hashes or hashes['cost.jsonl'] == pin(b'')), 'unexpected 94 native science')
        if 'continuation.json' in hashes:
            require(read('continuation.json') == state, 'different recorded actual checkpoint')
        hist = stage/'previous-natural'/(str(source['run_id'])+'-1')
        hist.mkdir(parents=True, exist_ok=False)
        for n in ('final.json','input-identity.json','continuation.json','cost.jsonl','upload-bootstrap.json'):
            if n in hashes:
                shutil.copyfile(stage/n, hist/n)
        archive.replace(hist/'original.zip')
        (hist/'actual-request94.json').write_bytes(original_request)
        (hist/'all-original-member-hashes.json').write_text(plain(hashes)+'\n')
        receipt = dict(source=source, whole_transport=transport, original_members=len(hashes), original_root=root,
            members_hash=pin((hist/'all-original-member-hashes.json').read_bytes()), native_final=hashes['final.json'],
            original_cost_file=hashes.get('cost.jsonl'), original_checkpoint_file=hashes.get('continuation.json'),
            printed_native=spec['printed_native'], previous_identity=final['identity'], previous_error=final['error'],
            actual_next=final['next'], original_reads=3, original_bytes_read=345404, original_units=0,
            original_science_seconds=0, retained_attribution=report84, retained_original=parent,
            scientific_evaluations=0, old_logs_read=0)
        (hist/'complete-transport.json').write_text(plain(receipt)+'\n')
    stage.rename(out)
    print('R862_ORIGINAL94_NATIVE_FAILURE_RESTORED',plain(receipt),flush=True)


def main():
    parser=argparse.ArgumentParser()
    for arg in ('provider','request94','out'):
        parser.add_argument('--'+arg, type=Path, required=True)
    args=parser.parse_args()
    restore(json.loads(args.provider.read_bytes()), args.request94.read_bytes(), args.out)


if __name__ == '__main__':
    main()

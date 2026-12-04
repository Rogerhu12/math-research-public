"""Supply the two pruned W1 receipts from their original numerical artifact."""
from pathlib import Path
from unittest.mock import patch

import amplitude_H010_common_field_chord_work_4f20805d as chord


def restored_w2(a, plan, tmp):
    data = chord.data
    source = plan['W1_receipts']
    loader = data.wide.inputs.loader
    root, manifest = loader.manifest(a, source)
    signed = source['archived_documents']
    names = ['correction/progress.json', 'W1_native_material_capture/capture.json']
    data.require(set(signed) == set(names) and all(manifest[n] == signed[n] for n in names),
                 'Changed W1 progress or material capture registration')
    folder, proof = data.archive.fetch_members(a, source['producer'], names, tmp)
    data.require(proof['receipt_sha256'] == source['manifest_sha256'] and
                 all(proof['members'][n] == signed[n]['sha256'] for n in names),
                 'Wrong signed numerical W1 receipts')
    # Only these two small JSON documents moved out of the public tree.
    def archived_reader(original):
        def read(base, name, digest):
            for member in names:
                if Path(base) / name == root / member:
                    data.require(digest == signed[member]['sha256'], 'Different W1 document digest')
                    return original(folder, member, digest)
            return original(base, name, digest)
        return read
    native = loader.native.previous.env
    with patch.object(loader.prior, 'signed', archived_reader(loader.prior.signed)), \
         patch.object(native, 'signed', archived_reader(native.signed)):
        return original_w2(a, plan, tmp)


original_w2 = chord.data.w2

if __name__ == '__main__':
    with patch.object(chord.data, 'w2', restored_w2), patch.object(chord, '__file__', __file__):
        chord.main()

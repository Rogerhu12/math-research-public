"""Supply signed L2/L3 anchor documents absent from the current published result tree."""
from pathlib import Path
from unittest.mock import patch

import amplitude_remaining_physical_face_L2_L3_material_profiles_4f20805d as physical


def couples(a, request, tmp):
    registered, evidence = {}, {}
    for source in request['point_document_sources']:
        folder, outputs = physical.authenticate(a, source['producer'], source['manifest_sha256'])
        missing = []
        for name, digest in source['members'].items():
            parts = name.split('/')
            listed = (len(parts) == 2 and parts[0] == 'results' and
                      parts[1] in {label + '.json' for label in request['labels']})
            point = (len(parts) == 3 and parts[0] == 'points' and
                     parts[1] in request['labels'] and parts[2] in ('progress.json', 'point_result.json'))
            physical.require((listed or point) and outputs[name]['sha256'] == digest,
                             'Different signed parent document ' + name)
            if (folder/name).is_file():
                physical.require(physical.radial.sha(folder/name)==digest, 'Published parent document changed')
            else:
                missing.append(name)
        if missing:
            archive, proof = physical.original.spectra.fetch_members(a, source['producer'], missing, tmp)
            physical.require(proof['receipt_sha256']==source['manifest_sha256']
                             and all(proof['members'][n]==source['members'][n] for n in missing),
                             'Different ancestor archive or numerical parent documents')
            for name in missing:
                registered[(folder,name)] = (archive,source['members'][name])
        evidence[source['producer']] = dict(manifest_sha256=source['manifest_sha256'],
            verified_documents=source['members'], obtained_from_original_archive=missing)

    read = physical.panels.signed
    def signed(base, name, sha):
        key=(Path(base),str(name))
        if key in registered:
            folder, expected = registered[key]
            physical.require(sha==expected,'Different parent receipt requested')
            return read(folder,name,sha)
        return read(base,name,sha)

    physical.orbits.anchors.write(a.out/'original_point_documents.json',evidence)
    # The original point loader checks the state, raw coefficient, control, source and witness together.
    with patch.object(physical.panels,'signed',signed), patch.object(physical,'signed',signed):
        return physical.couples(a,request,tmp)


if __name__=='__main__':
    with patch.object(physical.panels,'couples',couples), patch.object(physical.panels,'__file__',__file__):
        physical.panels.main()

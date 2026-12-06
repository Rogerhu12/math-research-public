"""Continue the 0.8 mm synchronized history using the original signed budget archive."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
from zipfile import ZipFile

import contact_H040_fixed_free_H080_soft_sync_selected_material_from_221_4f20805d as history
import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as transport


def digest(data):
    return sha256(data).hexdigest()


def run(a):
    check = history.old.check
    check(digest(Path(history.__file__).read_bytes()) == '6ffc8bbf9d217406ee3c35d52e9e873b77e78289b394f9fa5137719099678be8'
          and digest(Path(transport.__file__).read_bytes()) == '593e9ea1b2ff8c34362da277bddc71b0ee4568c3bea64606b1f2553171000491',
          'Different original history or archive transport')
    source = a.resume.read_bytes()
    check(digest(source) == a.resume_sha256, 'Different incoming archive registration')
    reg = json.loads(source)
    check(reg['archive_id'] == 15961615371 and reg['run_id'] == 47561527976 and
          reg['job_id'] == 145803710088 and reg['archive_bytes'] == reg['zip_bytes'] == 6229966 and
          reg['archive_sha256'] == 'b8f3a1f5e3b1d83e047247cc0462a902dc663468f6a52f2411af6ab3b9cd4ad0' and
          reg['case'] == 'contact-H080-soft-sync-actual-90-and-next-field-to-first-return' and
          reg['physical_model']['fixture'] == 'H080-compliant-sync' and reg['allowed_shell'] == 632 and
          reg['spring_coordinates'] == 2 and 'accepted_count' not in reg and 'pointer_sha256' not in reg,
          'Different original synchronized fixture or already-resolved registration')
    a.grid_dir.mkdir(parents=True, exist_ok=True)
    archive = a.grid_dir / ('original_' + str(reg['archive_id']) + '.zip')
    if not archive.is_file() or archive.stat().st_size != reg['archive_bytes'] or digest(archive.read_bytes()) != reg['archive_sha256']:
        transport.archive_download(reg, archive)
    check(archive.stat().st_size == reg['archive_bytes'] and digest(archive.read_bytes()) == reg['archive_sha256'],
          'Different original archive after transport')
    with ZipFile(archive) as z:
        check(len(z.namelist()) == len(set(z.namelist())), 'Duplicate source member')
        pointer_raw = z.read('source_path_progress.json')
        pointer = json.loads(pointer_raw)
        nodes = pointer['nodes']
        count = len(nodes)
        check(pointer['schema'] == 'q151-held-source-path-progress-v1' and
              pointer['request_sha256'] == reg['source_registration_sha256'] == a.registration_sha256 and
              pointer['physical_model'] == reg['physical_model'] and
              sorted(map(int, nodes)) == list(range(count)) and
              sorted(map(int, reg['previous_nodes'])) == list(range(19)) and
              all(nodes.get(k) == v for k, v in reg['previous_nodes'].items()) and
              19 <= count < 145, 'Different material or original nineteen accepted parent states')
        reg.update(accepted_count=count, pointer_sha256=digest(pointer_raw),
                   physical_model=pointer['physical_model'],
                   producer_output_bytes=sum(member.file_size for member in z.infolist()))
    # The full original reader rechecks every x, d, G5 gradient, operator, source step and chronological predecessor.
    # Persist its exact incoming registration for a later recovery of this execution.
    path = a.out / 'resolved_221_parent_registration.json'
    a.out.mkdir(parents=True, exist_ok=True)
    reg['archive_registration_sha256'] = a.resume_sha256
    path.write_text(json.dumps(reg, indent=2, allow_nan=False) + '\n')
    a.resume, a.resume_sha256 = path, digest(path.read_bytes())
    return history.run(a)


if __name__ == '__main__':
    import inspect
    command = inspect.getsource(history.producer)
    anchor = "if __name__=='__main__':"
    history.old.check(command.count(anchor) == 1, 'Different original CLI')
    import traceback
    exec(compile(command[command.index(anchor):], __file__ + '::command_line', 'exec'),
         dict(__name__='__main__', argparse=argparse, Path=Path, run=run, previous=history.old, traceback=traceback))

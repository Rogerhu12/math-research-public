"""Restore a measured three-fixture history whose small pointer was retained only in its signed archive."""
import argparse
from hashlib import sha256
import inspect
import json
from pathlib import Path
from zipfile import ZipFile

import contact_H020_free_H080_fixed_sync_saved_material_first_return_4f20805d as history
import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as transport


def digest(data):
    return sha256(data).hexdigest()


def run(a):
    check=history.old.check
    check(digest(Path(history.__file__).read_bytes())=='eccccc3b9bf08cddf8c328f3b68ea98a4de5fad5c36d1b808a126fdb3cb4b20e' and
          digest(Path(transport.__file__).read_bytes())=='593e9ea1b2ff8c34362da277bddc71b0ee4568c3bea64606b1f2553171000491',
          'Different material history or archive transport')
    original=a.resume.read_bytes()
    check(digest(original)==a.resume_sha256,'Different archive registration')
    reg=json.loads(original)
    check(reg['run_id']==47565662588 and reg['archive_bytes']==reg['zip_bytes'] and
          reg['producer_entry']==['scripts/'+Path(history.producer.__file__).name,history.ORIGINAL] and
          reg['owner_module']==history.producer.previous.OWNER and 'accepted_count' not in reg and
          'pointer_sha256' not in reg, 'Different original history source')
    requests=history.producer.previous.BASE
    path,checksum=reg['producer_request']
    raw=(requests/path).read_bytes()
    check(digest(raw)==checksum,'Different previously accepted parent registration')
    parent=json.loads(raw)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    archive=a.grid_dir/('original_'+str(reg['archive_id'])+'.zip')
    if not archive.is_file() or archive.stat().st_size!=reg['archive_bytes'] or digest(archive.read_bytes())!=reg['archive_sha256']:
        transport.archive_download(reg,archive)
    check(archive.stat().st_size==reg['archive_bytes'] and digest(archive.read_bytes())==reg['archive_sha256'],
          'Different original archive')
    with ZipFile(archive) as z:
        check(len(z.namelist())==len(set(z.namelist())),'Duplicate source member')
        raw_pointer=z.read('source_path_progress.json')
        ptr=json.loads(raw_pointer)
        actual=json.loads(z.read('actual_original_chronological_prefix_from_archive.json'))
        rows=actual['nodes']
        known=parent['accepted_count']
        nodes=ptr['nodes']
        check(actual['archive_id']==parent['archive_id'] and actual['archive_sha256']==parent['archive_sha256'] and
              actual['case']==parent['case'] and len(rows)==known and
              ptr['request_sha256']==reg['source_registration_sha256']==a.registration_sha256 and
              ptr['physical_model']==parent['physical_model']==reg['physical_model'] and
              ptr['schema']=='q151-held-source-path-progress-v1' and
              sorted(map(int,nodes))==list(range(len(nodes))) and known<=len(nodes)<145 and
              all(nodes[k]==node for k,node in parent['previous_nodes'].items()),
              'Different original field model, predecessor or controls')
        prior={}
        for index,row in enumerate(rows):
            key=str(index)
            node=nodes[key]
            candidate=ptr['candidates'][key+'/'+node['selected']]
            check(row['index']==index and row['source_step_sha256']+'.json'==node['summary'] and
                  row['detail_sha256']+'.json'==node['detail'] and candidate['completed'] and
                  row['endpoint']=='path_objects/'+candidate['state'] and row['x_sha256']==candidate['x_sha256'] and
                  row['d_sha256']==candidate['d_sha256'] and
                  (index==0 or row['source_predecessor']==rows[index-1]['endpoint']),
                  'Different incoming actual field at '+key)
            prior[key]=node
        reg.update(previous_nodes=prior,accepted_count=len(nodes),pointer_sha256=digest(raw_pointer),
                   physical_model=ptr['physical_model'],producer_output_bytes=sum(m.file_size for m in z.infolist()),
                   archive_registration_sha256=a.resume_sha256)
    path=a.out/'resolved_222_parent_registration.json'
    a.out.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(reg,indent=2,allow_nan=False)+'\n')
    a.resume,a.resume_sha256=path,digest(path.read_bytes())
    return history.run(a)


if __name__=='__main__':
    source=inspect.getsource(history.producer)
    anchor="if __name__ == '__main__':"
    history.old.check(source.count(anchor)==1,'Different original CLI')
    exec(compile(source[source.index(anchor):],__file__+'::command_line','exec'),
         dict(__name__='__main__',argparse=argparse,Path=Path,run=run,previous=history.producer.previous))

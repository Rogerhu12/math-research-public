"""Resume the actual 4131-coordinate path when its latest producer published only the numerical archive."""
import inspect
import json
from pathlib import Path
from unittest.mock import patch
from zipfile import ZipFile

import contact_H060_4131_chronological_return_from_own_full_archive_4f20805d as previous

HERE=Path(__file__).resolve()
PARENT='b31bbf027985222115732d9ecb9a7b3a89ecd6d73db082723b6232c8c855e7d0'
check,digest=previous.check,previous.digest


def main():
    source=previous.source
    check(digest(previous.__file__)==PARENT and digest(source.__file__)==previous.SOURCE,
          'Different high-space history or archived-state reader')
    fn=source.source_registration
    body=inspect.getsource(fn)
    before="entry.name == req['entry_name'] or bindings['entry'][1] == '90782036882c941a27c7aa8becdde0320b46da9710a2d0c2fa3b729e5ee3e01d'"
    after="entry.name == req['entry_name'] or (entry.name==actual_parent_name and bindings['entry'][1]==actual_parent_sha)"
    scope=dict(fn.__globals__,actual_parent_name=Path(previous.__file__).name,actual_parent_sha=PARENT)
    exec(compile(previous.single(body,before,after),str(HERE)+'::producer','exec'),scope)
    verify=scope['source_registration']
    original_read=source.from_archive

    def registration(a,req):
        original,path=verify(a,req)
        check(req['count_from_signed_source_pointer'] is True,'Different archive registration')
        with ZipFile(path) as package:
            data=package.read('source_path_progress.json')
            pointer=json.loads(data)
            check(pointer['request_sha256']==req['physical_plan_sha256'] and
                  pointer['physical_model']==req['physical_model'] and
                  json.loads(package.read('failure_small.json'))['type']=='TimeoutError',
                  'Different physical history or original numerical stop')
            count=len(pointer['nodes'])
            if original.get('count_from_signed_source_pointer'):
                saved=json.loads(package.read('received_4131_archive_count.json'))
                prefix=json.loads(package.read('original_4131_archive_prefix_and_search.json'))
                check(saved['registration_sha256']==req['producer']['registration'][1] and
                      saved['archive']==original['source_archive']==prefix['archive'] and
                      saved['pointer_sha256']==prefix['pointer_sha256'] and
                      saved['node_objects']==prefix['completed_node_objects_sha256'] and
                      saved['accepted_count']==len(prefix['accepted']),
                      'Different earlier signed archive or accepted prefix')
                original=dict(original,accepted_count=saved['accepted_count'])
            check(sorted(map(int,pointer['nodes']))==list(range(count)) and
                  original['accepted_count']<=count<=145,'Different measured chronological node sequence')
            req['accepted_count']=count
        return original,path

    def read(a,req):
        out=original_read(a,req)
        # The original reader has now validated each state, its material gradient, the old prefix,
        # every adjacent physical predecessor, the unfinished candidate and the optional matrix.
        source.owner.save(a.out/'received_4131_archive_count.json',dict(
            registration_sha256=a.resume_sha256,archive=req['source_archive'],
            pointer_sha256=req['pointer_sha256'],node_objects=req['completed_node_objects_sha256'],
            accepted_count=req['accepted_count']))
        return out

    with patch.object(previous,'HERE',HERE),patch.object(source,'source_registration',registration), \
         patch.object(source,'from_archive',read):
        return previous.main()


if __name__=='__main__':
    main()

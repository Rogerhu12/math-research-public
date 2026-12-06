"""Publish completed M15 branch and 60-degree saddle numerical documents without new material evaluations."""
import argparse
import json
from pathlib import Path, PurePosixPath
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import publish_original_small_numerical_documents_from_completed_298_readers_4f20805d as ordinary

BASE=Path(__file__).resolve().parents[1]


def run(a):
    signed=ordinary.original.previous.signed
    p=signed([str(a.plan),a.plan_sha256])
    require=ordinary.require
    require(p['session']=='Mech-q151-4f20805d-20261202' and p['new_equilibria']==p['new_source_integrations']==0,
            'Different ordinary numerical receipt operation')
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    received={}
    for label,item in p['cases'].items():
        require(PurePosixPath(label).parts==(label,), 'Unexpected case directory')
        arc=item['archive'];job=item['producer_job']
        entry=item['producer_entry']
        require(ordinary.digest((BASE/entry[0]).read_bytes())==entry[1] and
                job['script']==Path(entry[0]).name and arc['archive_name']==
                'q151-extension-'+str(arc['run_id'])+'-1-'+job['name'] and
                arc['run_id'] in (47707167941,47712100813), 'Different completed producer')
        request=signed(item['producer_request'])
        require(isinstance(request,dict) and item['producer_request'][1] in job['args'] and
                any(arg.endswith(item['producer_request'][0]) for arg in job['args']),
                'Different original producer request')
        all_members=item['required']+item.get('optional',[])
        require(len(all_members)==len(set(all_members)), 'Duplicate requested numerical member')
        with TemporaryDirectory(dir=a.grid_dir) as temporary:
            archive=Path(temporary)/'original.zip'
            ordinary.original.source.archive.archive_download(arc,archive)
            with ZipFile(archive) as z:
                names=z.namelist()
                require(len(names)==len(set(names)), 'Duplicate archived member')
                require(all(member in names for member in item['required']),
                        'Missing original required numerical document')
                members={}
                for name in all_members:
                    if name not in names:
                        continue
                    data,value=ordinary.document(z,name)
                    target=PurePosixPath(label)/name
                    ordinary.save(a.out/str(target),data)
                    members[name]=dict(destination=str(target),bytes=len(data),sha256=ordinary.digest(data))
                if label=='a90_M15':
                    for role in ('minimum','saddle'):
                        _,branch=ordinary.document(z,role+'/actual_independent_branch.json')
                        for section in branch.get('sections',[]):
                            leaf=PurePosixPath(section['member'])
                            require(leaf.parts==(leaf.name,) and leaf.name.startswith('section_')
                                    and leaf.suffix=='.json', 'Unexpected original section document')
                            name=role+'/'+leaf.name
                            require(name not in members, 'Duplicate section document')
                            data,value=ordinary.document(z,name)
                            require(ordinary.digest(data)==section['sha256'], 'Different original material section')
                            target=PurePosixPath(label)/name
                            ordinary.save(a.out/str(target),data)
                            members[name]=dict(destination=str(target),bytes=len(data),sha256=ordinary.digest(data))
                received[label]=dict(archive=arc,producer_entry=entry,producer_request=item['producer_request'],
                                     original_whole_documents=members,
                                     optional_absent=[name for name in item.get('optional',[]) if name not in names])
    data=json.dumps(dict(cases=received,new_equilibria=0,new_source_integrations=0),
                    separators=(',',':'),allow_nan=False).encode()+b'\n'
    require(len(data)<ordinary.LIMIT,'Oversized original document index')
    ordinary.save(a.out/'completed_M15_and_a60_saddle_numerical_document_sources.json',data)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('plan','out','grid-dir'):
        parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    run(parser.parse_args())

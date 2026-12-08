"""Publish the signed small products of the completed 493 membrane-space reader."""
import argparse
from hashlib import sha256
import importlib
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

HERE=Path(__file__).resolve()
BASE=HERE.parents[1]
ACTUAL='actual_H080_soft_sync90_657_middle_membrane_field_and_common_grid.json'
RESTORE='restore_H080_soft_sync90_657_middle_membrane_work.json'
STOP='H080_sync90_middle_membrane_stop.json'
INDEX='received_original_493_membrane_readback_sources.json'


def check(ok,message):
    if not ok:
        raise ValueError(message)


def digest(data):
    return sha256(data).hexdigest()


def signed(ref):
    data=(BASE/ref[0]).read_bytes()
    check(digest(data)==ref[1],'Different registered source '+ref[0])
    return data


def identity(name,data):
    return [name,len(data),digest(data)]


def encoded(value):
    return (json.dumps(value,separators=(',',':'),allow_nan=False)+'\n').encode()


def member(z,name):
    check(name==Path(name).name and name.endswith('.json') and
          0<z.getinfo(name).file_size<100000,'Invalid small reader member '+name)
    return z.read(name)


def run(a):
    ref=[a.plan.resolve().relative_to(BASE).as_posix(),a.plan_sha256]
    p=json.loads(signed(ref))
    check(p['schema']=='q151-receive-completed-493-membrane-reader-v1' and
          p['entry']==[HERE.relative_to(BASE).as_posix(),digest(HERE.read_bytes())],'Different receiver')
    signed(p['reader'])
    request=json.loads(signed(p['reader_plan']))
    job=json.loads(signed(p['reader_job']))
    arc=p['archive']
    check(request['entry']==p['reader'] and job['script']==Path(p['reader'][0]).name and
          job['args']==['--plan','{task}/'+p['reader_plan'][0],'--plan-sha256',p['reader_plan'][1],
                        '--grid-dir','{grid}','--out','{out}'] and
          arc['run_id']==48122609983 and arc['job_id']==147677108547 and arc['archive_id']==16196717077 and
          arc['archive_name']=='q151-extension-'+str(arc['run_id'])+'-1-'+job['name'],
          'Different completed pure reader or archive')
    signed(p['transport'])
    transport=importlib.import_module(Path(p['transport'][0]).stem)
    check(Path(transport.__file__).resolve()==(BASE/p['transport'][0]).resolve() and
          Path(transport.recover.__file__).resolve()==(BASE/p['archive_helper'][0]).resolve() and
          digest(Path(transport.recover.__file__).read_bytes())==p['archive_helper'][1],
          'Different original archive downloader')
    actual_job=transport.recover.metadata('/actions/jobs/'+str(arc['job_id']))
    check([actual_job[k] for k in ('id','name','run_id','head_sha')]==
          [arc['job_id'],job['name'],arc['run_id'],arc['source_commit']],'Different reader execution')
    steps={r['number']:r['conclusion'] for r in actual_job['steps']}
    check([steps.get(i) for i in (7,10,11,12)]==['success','success','success','failure'],
          'Different reader or publication result')
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as folder:
        archive=Path(folder)/'completed_reader.zip'
        transport.archive_download(arc,archive)
        check(archive.stat().st_size==arc['archive_bytes'] and
              digest(archive.read_bytes())==arc['archive_sha256'],'Different complete reader ZIP')
        with ZipFile(archive) as z:
            names=z.namelist()
            check(len(names)==len(set(names)),'Duplicate archived member')
            products={ACTUAL:member(z,ACTUAL)}
            doc=json.loads(products[ACTUAL])
            check(doc['archive']==request['archive'] and doc['request']==request['expected_execution'] and
                  doc['physical_plan']==request['physical_plan'] and doc['physical_job']==request['physical_job'] and
                  type(doc['read_complete']) is bool and doc['new_source_integrations']==doc['new_equilibria']==0,
                  'Different original pure readback')
            pages=doc.get('source_pages',[])+doc.get('search_pages',[])+doc.get('previous_work_coverage',{}).get('changed_cursor_pages',[])
            for page in pages:
                check(identity(page[0],member(z,page[0]))==page,'Different registered pure data page')
            rec=doc.get('continuation')
            check((RESTORE in names)==bool(rec),'Different presence of the original restoration')
            if rec:
                data=member(z,RESTORE)
                check(rec==identity(RESTORE,data) and json.loads(data)['archive']==request['archive'],
                      'Different registered restoration member')
                products[RESTORE]=data
            stop=doc.get('physical_stop')
            sref=doc.get('stop_source')
            stop_method=None
            if stop is not None:
                check(sref and sref[0]==STOP,'Different original physical stop reference')
                if STOP in names:
                    data=member(z,STOP)
                    stop_method='separate member of the completed pure archive'
                else:
                    # The reader saves the decoded physical stop and its actual
                    # original member signature. Re-emit only byte-exact output.
                    data=encoded(stop)
                    stop_method='original bytes reconstructed from signed pure JSON and matched to the physical member'
                if identity(STOP,data)==sref and json.loads(data)==stop:
                    products[STOP]=data
                else:
                    stop_method='embedded stop and original signature in the unmodified actual readback only'
            index=dict(schema=p['schema'],receiver=ref,entry=p['entry'],reader=p['reader'],
                       reader_plan=p['reader_plan'],reader_job=p['reader_job'],reader_archive=arc,
                       original_physical_archive=request['archive'],original_read_complete=doc['read_complete'],
                       original_reader_steps={str(i):steps[i] for i in (7,10,11,12)},
                       copied_original_members=[identity(n,b) for n,b in products.items() if n!=STOP or STOP in names],
                       original_physical_stop_source=sref,stop_representation=stop_method,
                       original_pages_verified_in_reader_archive=pages,new_source_integrations=0,new_equilibria=0)
            products[INDEX]=encoded(index)
    a.out.mkdir(parents=True,exist_ok=True)
    for name,data in products.items():
        check(len(data)<100000,'Oversized received JSON')
        dest=a.out/name
        tmp=dest.with_suffix('.writing')
        tmp.write_bytes(data)
        tmp.replace(dest)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for k in ('plan','out','grid-dir'):
        parser.add_argument('--'+k,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    run(parser.parse_args())

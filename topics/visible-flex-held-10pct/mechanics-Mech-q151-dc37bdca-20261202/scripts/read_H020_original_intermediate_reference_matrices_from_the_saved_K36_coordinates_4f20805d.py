"""Read consecutive radial restrictions of the saved K36 matrices without a new shell assembly."""
import argparse
from hashlib import file_digest, sha256
import importlib
import json
import os
from pathlib import Path
from zipfile import ZipFile

import numpy as np

HERE=Path(__file__).resolve()
BASE=HERE.parents[1]
CASE='read-H020-exact-intermediate-natural-matrices-from-the-K36-archive'
SCHEMA='q151-H020-nested-natural-reference-restrictions-v1'
REPORT='actual_H020_historical_matrices_in_the_terminal_K36_archive.json'
STAGES=(('K12',12,15),('K16',16,15),('phase16',16,27),('bulk20',20,15),
        ('K20',20,27),('bulk24',24,15),('K24',24,27),('K28',28,27),
        ('K32',32,27),('K36',36,27))


def require(ok,message):
    if not ok:
        raise ValueError(message)


def digest(path):
    with path.open('rb') as stream:
        return file_digest(stream,'sha256').hexdigest()


def raw(array):
    return sha256(np.ascontiguousarray(array).tobytes()).hexdigest()


def source(ref):
    path=(BASE/ref[0]).resolve()
    require(path.is_relative_to(BASE) and digest(path)==ref[1],'Different source '+ref[0])
    return path


def load_module(ref):
    path=source(ref)
    module=importlib.import_module(path.stem)
    require(Path(module.__file__).resolve()==path,'Different module '+path.name)
    return module


def json_member(bank,member):
    name=member['member']
    size=member['bytes']
    require(bank.getinfo(name).file_size==size and 0<size<100000,'Different JSON size '+name)
    data=bank.read(name)
    require(sha256(data).hexdigest()==member['sha256'],'Different JSON input '+name)
    return json.loads(data)


def write_doc(path,obj):
    data=(json.dumps(obj,indent=2,allow_nan=False)+'\n').encode()
    require(0<len(data)<100000,'Oversized reference inventory')
    temporary=path.with_suffix('.part')
    temporary.write_bytes(data)
    temporary.replace(path)
    return dict(member=path.name,bytes=len(data),sha256=sha256(data).hexdigest())


def fetch(a,p):
    spec=p['original_input']
    arc=spec['archive']
    e=spec['original_execution']
    require(e['run_id']==48538204851 and e['job_id']==149123168528 and e['attempt']==1 and
            e['source_commit']=='0709e00b29fc428d7f872caef8985855562772d5' and
            all(e[k]==arc[k] for k in ('run_id','job_id','source_commit')) and
            arc['archive_id']==16403801241 and arc['archive_name']=='q151-extension-%d-1-%s'%(e['run_id'],e['case'])
            and spec['original_step_conclusions']=={str(k):'success' for k in (7,10,11,12)},
            'Different 649 registration')
    dest=a.grid_dir/'independent_K36.zip'
    provider=load_module(p['provider'])
    require(provider.CASE==e['case'] and provider.entry()==p['provider'] and provider.STORAGE==p['storage'],
            'Different terminal matrix producer')
    result=load_module(p['transport']).original_download(spec,dest)
    require(result['name']==e['case'] and result['conclusion']=='success' and
            dest.stat().st_size==arc['archive_bytes'] and digest(dest)==arc['archive_sha256'],
            'Different completed 649 measurement')
    return dest


def read_terminal(a,p,guard):
    guard()
    archive=fetch(a,p)
    reader=load_module(p['provider'])
    storage=load_module(p['storage'])
    with ZipFile(archive) as bank:
        require(len(set(bank.namelist()))==len(bank.namelist()),'Duplicate original member')
        report=json_member(bank,p['original_report'])
        require(report['schema']==reader.SCHEMA and report['entry']==p['provider'] and
                report['case']==reader.CASE and report['plan']==p['original_plan'] and report['job']==p['original_job'] and
                report['source_commit']==p['original_input']['archive']['source_commit'] and
                report['run_id']==str(p['original_input']['archive']['run_id']) and
                int(report['attempt'])==1 and report['expected']==p['registered'] and report['independent_ready'],
                'Different signed independent reference')
        reader.check_independent(report,p['registered'])
        by={r['stage']:r for r in report['checks']}
        metrics={}
        for label in ('K20','K24','K28','K32','K36'):
            info=by[label]['native_checks']['sidecar']
            page=json_member(bank,info)
            require(page['stage']==label and page['subspace']==by[label]['native_checks']['subspace'] and
                    page['native']['inclusion']['old_columns_retained_exact'] is True and
                    page['native']['inclusion']['relative_H0_restriction']==0,'Different archived embedding '+label)
            facts=dict(sidecar=info,old_W=page['native']['inclusion']['old_W_sha256'],
                       current_W=page['native']['inclusion']['fine_W_sha256'])
            if label in ('K20','K24'):
                m=page['native']['metric']
                require(m['common_H0_exact'] is True and m['common_H0_max_abs']==0 and
                        m['signed_bulk_H0']==p['registered']['bulk'+label[1:]]['H0'],
                        'Bulk metric not retained at '+label)
                facts.update(common_H0_exact=True,signed_bulk_H0=m['signed_bulk_H0'],
                             original_cross=m['new_cross_sha256'])
            metrics[label]=facts
        values={}
        for key,shape in [('A',[6,1863]),('W',[1863,1857]),('H0',[1863,1863])]:
            guard()
            index=report['matrices'][key]
            require(index['shape']==shape and index['raw_sha256']==report['terminal_raw'][key] and
                    [row['member'] for row in index['parts']]==[
                        'reference_cache/%s_%d.npz'%(key,i) for i in range(0,shape[0],64)],
                    'Different terminal matrix layout')
            values[key]=storage.matrix_read(bank,index)
    return values,by,metrics


def indices(k,extra):
    regular=np.arange(1836,dtype=np.int64).reshape(17,36,3)[:,:k,:].ravel()
    return np.r_[regular,np.arange(1836,1836+extra,dtype=np.int64)]


def candidate(values,name,ids):
    if name=='A':
        return np.ascontiguousarray(values['A'][:,ids])
    if name=='H0':
        return values['H0'][np.ix_(ids,ids)]
    # Each nested tangent carries the old allowed columns as its first columns,
    # including zero coefficients at the appended physical coordinates.
    width=len(ids)-6
    outside=np.ones(values['W'].shape[0],dtype=bool)
    outside[ids]=False
    require(not np.any(values['W'][outside,:width]),'Different zero extension of retained W')
    return np.ascontiguousarray(values['W'][ids,:width])


def run(a):
    ref=[a.plan.resolve().relative_to(BASE).as_posix(),a.plan_sha256]
    p=json.loads(source(ref).read_bytes())
    require(p['schema']==SCHEMA and p['case']==os.environ['CASE']==CASE and source(p['entry'])==HERE and
            BASE==(Path(os.environ['GITHUB_WORKSPACE'])/os.environ['TASK']).resolve(),'Different reader or case')
    job=dict(name=CASE,script=HERE.name,args=['--plan','{task}/'+ref[0],'--plan-sha256',ref[1],
                                             '--grid-dir','{grid}','--out','{out}'])
    master=os.environ.get('REQUEST','extension_jobs_4f20805d.json')
    require(json.loads(a.plan.with_name(a.plan.stem+'_job.json').read_bytes())==job and Path(master).name==master and
            [v for v in json.loads((BASE/'parameters'/master).read_bytes())['jobs'] if v['name']==CASE]==[job],
            'Different registered command')
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.out.mkdir(parents=True,exist_ok=True)
    require(not a.grid_dir.resolve().is_relative_to(a.out.resolve()),'Temporary archive within published output')
    values,by,metrics=read_terminal(a,p,lambda:None)
    report=dict(schema=SCHEMA,entry=p['entry'],request=ref,
                execution=dict(run_id=os.environ.get('GITHUB_RUN_ID'),source_commit=os.environ.get('GITHUB_SHA'),
                               case=CASE,attempt=os.environ.get('GITHUB_RUN_ATTEMPT')),
                source_archive=p['original_input']['archive'],source_report=p['original_report'],inclusions=metrics,
                source_terminal={k:raw(v) for k,v in values.items()},stages={},complete=False,
                new_HVPs=0,new_material_integrations=0,new_equilibrium_solves=0)
    storage=load_module(p['storage'])
    for label,k,extra in STAGES:
        ids=indices(k,extra)
        row=by[label]
        require(len(ids)==row['coordinates'] and len(np.unique(ids))==len(ids),'Different physical row count')
        stage=dict(K=k,M=8,extra=extra,selector='(17,36,3)[:,:K,:] in C order, then first extra entries after 1836',
                   selector_raw=raw(ids),matrices={})
        for key,registered in p['registered'][label].items():
            val=candidate(values,key,ids)
            observed=raw(val)
            original=observed==registered
            rec=dict(shape=list(val.shape),registered_raw=registered,observed_raw=observed,original=original,
                     same_as_649_stage=observed==row['raw'][key],exported=None)
            if original:
                index=storage.matrix_write(a.out,label+'_'+key,val)
                rec['exported']=write_doc(a.out/('original_'+label+'_'+key+'_index.json'),index)
            stage['matrices'][key]=rec
        report['stages'][label]=stage
        write_doc(a.out/REPORT,report)
    expected_hits={x:report['stages'][x]['matrices']['H0']['original'] for x in ('phase16','bulk20','bulk24')}
    report['observed_preserved_H0']=expected_hits
    report['complete']=True
    write_doc(a.out/REPORT,report)
    require(all(expected_hits.values()),'An expected original embedded reference did not match; see the raw observations')
    return 0


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('plan','grid-dir','out'):
        parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    raise SystemExit(run(parser.parse_args()))

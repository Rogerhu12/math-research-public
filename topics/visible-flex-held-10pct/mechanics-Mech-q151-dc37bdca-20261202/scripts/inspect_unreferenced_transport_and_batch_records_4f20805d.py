"""Inventory small, historical, administrative transport and diagnostic files.

This job cannot move files. It reads a fixed checkout, checks tracked identities,
and reports candidates for a separate review. It never fetches objects, follows
remote links, checks out additional paths or opens numerical arrays.
"""
import argparse
from hashlib import sha1,sha256
import json
import os
from pathlib import Path
import re
import subprocess
import traceback

HERE=Path(__file__).resolve()
BASE=HERE.parents[1]
RELATIVE='topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202'
WORKFLOW='.github/workflows/mechanics-q151-extension-4f20805d.yml'
OWNER='Mech-q151-4f20805d-20261202'
SCHEMA='q151-transport-and-batch-candidate-identities-v1'
CASE='inspect-unreferenced-transport-and-batch-records'
OUTPUT='older_transport_batch_and_diagnostic_file_identities.json'
CUTOFF=48538448940
FIRST_BATCH,LAST_BATCH=584,649
MAX_REPORT=45000
FAMILIES=('administrative_preload','administrative_delivery','old_unreferenced_diagnostic','old_batch_registration')
NOTE=re.compile(r'notes/batch([0-9]{3})_[a-zA-Z0-9._-]+_4f20805d\.json')
OUTPUT_FILE=re.compile(r'results/runs/([1-9][0-9]*)/extension-[1-9][0-9]*-[A-Za-z0-9._-]+/output/([A-Za-z0-9._-]+\.json)')
DIAGNOSTIC=re.compile(r'(?:[a-z0-9.-]+_)*(?:stop|failure_context|failure_diagnosis|diagnostics?|diagnostic_stop|runtime_probe|timing|timings|cache_stats|runtime_statistics|resource_usage|call_times|profile_comparison|transport_audit)(?:_4f20805d)?\.json')
PRELOAD=re.compile(r'(?:[a-z0-9.-]+_)*(?:prefetch|prefetch_summary|preload|preloaded_archives|prefetched_archives|preload_summary|prefetch_status|preload_status|preload_audit|preload_log|input_transport|transport_summary|input_delivery_manifest|input_archive_deliveries)(?:_4f20805d)?\.json')
DELIVERY=re.compile(r'(?:[a-z0-9.-]+_)*(?:delivery|deliveries|delivery_manifest|delivery_status|transport_delivery|archive_retrieval|source_access|archive_access|restored_input_paths|download_diagnostics|download_summary)(?:_4f20805d)?\.json')
EXCLUDE_NAME=('publication','merge','preserved_registered','preservation','manifest_merge','inventory',
              'figure','diagram','plot_','table_','_final','terminal','branch_solution','force_record',
              'experimental','acceptance','equilibrium_field','_comparison_table','release_source')
BINARY={'.png','.pdf','.jpeg','.jpg','.gif','.npy','.npz','.gz','.zip','.tar','.bin','.mp4','.woff','.ttf'}
POINTERS=(b'pointer-v1',b'exact-git-historical',b'exact-alias-pointer',b'record-location-v1',
          b'"git_location"',b'"archived_at"',b'"historical_git"',b'"restore_script"')
ROLES=('documents','scripts','parameters','notes','registry','workflow','run_output','manifest','other')
TOKEN=re.compile(rb'[A-Za-z0-9_./-]+')
HEX=re.compile(rb'(?<![0-9a-f])(?:[0-9a-f]{64}|[0-9a-f]{40})(?![0-9a-f])')

def require(value,message):
    if not value:raise ValueError(message)


def compact(value):
    return (json.dumps(value,separators=(',',':'),ensure_ascii=False,allow_nan=False)+'\n').encode('utf-8')


def save(path,value):
    body=compact(value)
    require(len(body)<MAX_REPORT,'Oversize receipt inventory')
    path.parent.mkdir(parents=True,exist_ok=True)
    tmp=path.with_name(path.name+'.partial')
    tmp.write_bytes(body)
    tmp.replace(path)


def blob(data):
    return sha1(b'blob '+str(len(data)).encode('ascii')+b'\0'+data).hexdigest()


def register(a):
    ref=a.plan.resolve().relative_to(BASE).as_posix()
    data=a.plan.read_bytes()
    require(len(data)<100000 and sha256(data).hexdigest()==a.plan_sha256,'Different inventory request')
    q=json.loads(data)
    actual=[HERE.relative_to(BASE).as_posix(),sha256(HERE.read_bytes()).hexdigest()]
    require(os.environ['CASE']==CASE and q==dict(schema=SCHEMA,case=CASE,entry=actual,owner=OWNER,
        exclusive_run_cutoff=CUTOFF,report_size_exclusive=MAX_REPORT,
        batch_interval=[FIRST_BATCH,LAST_BATCH],families=list(FAMILIES),
        purpose='Review older preload, delivery, diagnostic and batch records for exact recovery eligibility'),'Different administrative scope')
    job=a.plan.with_name(a.plan.stem+'_job.json')
    require(json.loads(job.read_bytes())==dict(name=CASE,script=HERE.name,
            args=['--plan','{task}/'+ref,'--plan-sha256',a.plan_sha256,'--out','{out}']),
            'Different receipt usage job')
    return q,[ref,a.plan_sha256]


def tracked(root,commit):
    # Tree metadata only, no lazy blob retrieval in a partial checkout.
    command=['git','ls-tree','-r','-z','--full-tree',commit,'--',RELATIVE,WORKFLOW]
    run=subprocess.run(command,cwd=root,stdout=subprocess.PIPE,stderr=subprocess.PIPE,
                       timeout=120,check=False,env=dict(os.environ,GIT_NO_LAZY_FETCH='1'))
    require(run.returncode==0,'Cannot enumerate tracked project files')
    out={}
    for row in run.stdout.split(b'\0'):
        if not row:continue
        header,raw=row.split(b'\t',1)
        mode,kind,oid=header.decode('ascii').split(' ')
        path=raw.decode('utf8')
        require(path==WORKFLOW or path.startswith(RELATIVE+'/'),'Unexpected tree path')
        rel=path if path==WORKFLOW else path[len(RELATIVE)+1:]
        require(rel not in out and '..' not in rel.split('/'),'Repeated or invalid project path')
        out[rel]=(mode,kind,oid)
    return out


def family(path):
    if 'merge' in path.lower():return None
    match=NOTE.fullmatch(path)
    if match and FIRST_BATCH<=int(match[1])<=LAST_BATCH:return 3
    m=OUTPUT_FILE.fullmatch(path)
    if not m or int(m[1])>=CUTOFF:return None
    name=m[2].lower()
    if any(marker in name for marker in EXCLUDE_NAME):return None
    if PRELOAD.fullmatch(name):return 0
    if DELIVERY.fullmatch(name):return 1
    if DIAGNOSTIC.fullmatch(name):return 2
    return None


def role(path):
    if path==WORKFLOW or path.startswith('workflows/'):return 'workflow'
    if Path(path).suffix.lower() in ('.md','.rst','.html','.htm','.tex','.ipynb','.svg','.txt','.csv','.tsv'):return 'documents'
    if path.startswith('scripts/'):return 'scripts'
    if path.startswith('parameters/'):return 'parameters'
    if path.startswith('notes/'):return 'notes'
    if path.startswith('results/source_receipts/'):return 'registry'
    if path.startswith('results/runs/'):
        return 'run_output' if '/output/' in path else 'manifest'
    return 'other'


def candidates(tree):
    paths={}
    names={}
    identities={}
    for path,(mode,kind,oid) in sorted(tree.items()):
        if mode!='100644' or kind!='blob':continue
        group=family(path)
        if group is None:continue
        file=BASE/path
        if file.is_symlink() or not file.is_file() or not file.resolve().is_relative_to(BASE):continue
        if not 1800<file.stat().st_size<100000:continue
        data=file.read_bytes()
        if blob(data)!=oid or any(marker in data for marker in POINTERS):continue
        try:
            record=json.loads(data.decode('utf-8'))
        except ValueError:
            continue
        if not isinstance(record,dict) or not record:continue
        if {'registry','original','restore'}<=record.keys():continue
        digest=sha256(data).hexdigest()
        # Keys only distinguish format, they do not supply scientific values.
        keys=sha256(compact(sorted(record))).hexdigest()
        paths[path]=[len(data),oid,digest,group,keys,0,0,0,False]
        names.setdefault(file.name.encode('ascii'),set()).add(path)
        for h in (oid,digest):
            identities.setdefault(h.encode('ascii'),set()).add(path)
    return paths,names,identities


def scan(root,tree,paths,names,identities):
    counts={}
    skipped=[]
    linked=set()
    seen=sha256()
    for path,(mode,kind,oid) in sorted(tree.items()):
        file=(root if path==WORKFLOW else BASE)/path
        if mode=='120000' and file.is_symlink():
            target=file.resolve()
            if target.is_relative_to(BASE):linked.add(target.relative_to(BASE).as_posix())
            continue
        if file.suffix.lower() in BINARY:continue
        if kind!='blob' or mode not in ('100644','100755') or not file.is_file() or file.is_symlink():
            skipped.append(path)
            continue
        data=file.read_bytes()
        if blob(data)!=oid:
            skipped.append(path)
            continue
        label=role(path)
        bit=1<<ROLES.index(label)
        counts.setdefault(label,[0,0])
        counts[label][0]+=1
        counts[label][1]+=len(data)
        seen.update(compact([path,oid,len(data)]))
        # Independent occurrences of an exact path or content hash block selection.
        # A job's automatic inventory is distinguished from a separate consumer.
        if b'.json' in data:
            for token in set(TOKEN.findall(data)):
                if b'.json' not in token:continue
                token=token[:token.find(b'.json')+5]
                name=token.rsplit(b'/',1)[-1]
                if name not in names:continue
                explicit=token.decode('ascii')
                for prefix in ('results/runs/','notes/'):
                    if prefix in explicit:
                        explicit=explicit[explicit.index(prefix):]
                        break
                else:
                    explicit=None
                for row in names[name]:
                    if row==path:continue
                    if explicit is not None and explicit!=row:continue
                    v=paths[row]
                    if v[3]!=3 and path==row.rsplit('/output/',1)[0]+'/run.json':
                        v[8]=True
                    else:
                        v[5 if explicit else 6]|=bit
        for h in set(HEX.findall(data)):
            for row in identities.get(h,()):
                if row==path:continue
                v=paths[row]
                if v[3]!=3 and path==row.rsplit('/output/',1)[0]+'/run.json':
                    v[8]=True
                else:
                    v[7]|=bit
    return counts,skipped,seen.hexdigest(),linked


def run(a):
    q,ref=register(a)
    root=Path(os.environ['GITHUB_WORKSPACE']).resolve()
    require((root/os.environ['TASK']).resolve()==BASE and BASE.relative_to(root).as_posix()==RELATIVE,
            'Different project checkout')
    commit=os.environ['GITHUB_SHA']
    require(re.fullmatch('[0-9a-f]{40}',commit),'Missing checkout source')
    tree=tracked(root,commit)
    paths,names,identities=candidates(tree)
    counts,skipped,signature,links=scan(root,tree,paths,names,identities)
    totals=[[0,0] for _ in FAMILIES]
    numbers=[[0,0] for _ in FAMILIES]
    review=[]
    protected=sum(1<<ROLES.index(t) for t in ('documents','workflow','parameters','other'))
    for path,v in paths.items():
        size,oid,digest,group,key,direct,bare,proof,in_manifest=v
        totals[group][0]+=1
        totals[group][1]+=size
        if path in links or direct or proof:continue
        if bare and (group>=2 or (bare & protected)):continue
        numbers[group][0]+=1
        numbers[group][1]+=size
        review.append([path,size,oid,digest,group,key,bare,int(in_manifest)])
    review.sort(key=lambda row:(-row[1],row[6]!=0,row[4],row[0]))

    def report(n):
        dirs={}
        formats={}
        chosen=[]
        for path,size,oid,digest,group,key,bare,own in review[:n]:
            folder,leaf=path.rsplit('/',1)
            chosen.append([dirs.setdefault(folder,len(dirs)),leaf,size,oid,digest,group,
                           formats.setdefault(key,len(formats)),bare,own])
        return dict(schema=SCHEMA,source_commit=commit,owner_session=OWNER,entry=q['entry'],request=ref,
            scan_by_role_files_bytes=counts,scan_names_and_blobs_sha256=signature,
            unscanned_file_count=len(skipped),first_unscanned=skipped[:8],
            exclusions='No merge or older pointer. Excludes symlink targets and independent literal path, Git blob or SHA256 hits. Excludes all independent basename hits for notes and diagnostics. Administrative hits by basename alone are flagged and require review. Excludes documents, workflow and parameter basename hits.',
            role_bits_least_significant_first=list(ROLES),classes=list(FAMILIES),
            eligible_before_reference_screen=totals,class_count_bytes=numbers,
            columns=['directory_index','basename','bytes','git_blob','sha256','class','key_hash_index',
                     'unqualified_basename_mask','own_run_manifest_hit'],
            directories=list(dirs),top_level_key_set_sha256=list(formats),rows=chosen,listed_files=len(chosen),
            listed_bytes=sum(r[2] for r in chosen),mode='100644',
            scope='Current checkout only. The original job inventory is shown separately. Review dynamic consumers, outside references, missing checkout paths and historical status before any selection. No authorization to move any file.')
    lo,hi=0,len(review)+1
    while hi-lo>1:
        mid=(lo+hi)//2
        if len(compact(report(mid)))<MAX_REPORT:lo=mid
        else:hi=mid
    save(a.out/OUTPUT,report(lo))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--plan',required=True,type=Path)
    parser.add_argument('--plan-sha256',required=True)
    parser.add_argument('--out',required=True,type=Path)
    args=parser.parse_args()
    try:
        run(args)
    except Exception as exc:
        save(args.out/'older_transport_inventory_stop.json',
             dict(type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-2400:]))
        raise

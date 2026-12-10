"""Read-only census of closed 4f20805d receipt candidates and direct references.

Only the current checkout is read. No object is retired, rewritten or fetched.
A text hit is a direct reference, not a determination of ongoing scientific use.
"""
import argparse
from hashlib import sha1,sha256
import json
import os
from pathlib import Path
import re
import stat
import subprocess
import traceback

HERE=Path(__file__).resolve()
BASE=HERE.parents[1]
RELATIVE='topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202'
FOLDER='results/source_receipts/'
PATTERN=re.compile(r'(?:H010|a(?:30|45|60|90))_[A-Za-z0-9_.-]+_4f20805d\.json')
WORKFLOW='.github/workflows/mechanics-q151-extension-4f20805d.yml'
OWNER='Mech-q151-4f20805d-20261202'
SCHEMA='q151-inventory-closed-intermediate-receipt-usage-v1'
CASE='inspect-historical-intermediate-receipt-usage'
ORIGIN='3a8b6053b03f31328b2a734e543de767992d4cfd'
OUTPUT='historical_intermediate_receipt_usage.json'
NUMBER=79
TOTAL=2130297
COHORT='be8a628daf5bacf8c9a73dc18f23665435879502058ee08fafee7108221858f9'


def require(value,message):
    if not value:raise ValueError(message)


def compact(value):
    return (json.dumps(value,separators=(',',':'),ensure_ascii=False,allow_nan=False)+'\n').encode('utf-8')


def save(path,value):
    body=compact(value)
    require(len(body)<100000,'Oversize receipt inventory')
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
        candidate_metadata_commit=ORIGIN,folder=FOLDER,candidate_git_blobs=q['candidate_git_blobs'],
        cohort_sha256=COHORT),'Different administrative scope')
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


def select(tree,requested):
    names={}
    wanted=set(requested)
    require(len(wanted)==len(requested)==NUMBER and all(re.fullmatch('[0-9a-f]{40}',x) for x in wanted),
            'Different number of receipt identifiers')
    records=[]
    for path,(mode,kind,oid) in sorted(tree.items()):
        if not path.startswith(FOLDER) or oid not in wanted:continue
        name=path[len(FOLDER):]
        require((mode,kind)==('100644','blob') and PATTERN.fullmatch(name) and
                not any(k in name for k in ('H020','H040','H060','H080','H150','D150')),
                'Different owner, mode or receipt family')
        candidate=BASE/path
        info=candidate.lstat()
        require(stat.S_ISREG(info.st_mode) and not (stat.S_IMODE(info.st_mode)&0o111) and
                10000<info.st_size<100000 and candidate.resolve().is_relative_to(BASE),
                'Expected one complete historical receipt')
        data=candidate.read_bytes()
        require(blob(data)==oid,'Different historical receipt bytes')
        value=json.loads(data.decode('utf8'))
        keys=sorted(value) if isinstance(value,dict) else []
        top=('object' if isinstance(value,dict) else 'array' if isinstance(value,list) else 'scalar')
        typ='pointer' if isinstance(value,dict) and ('pointer' in str(value.get('schema','')).lower()
             or ('restore' in value and 'original' in value)) else 'document'
        names[name]=len(records)
        records.append([name,len(data),sha256(data).hexdigest(),oid,mode,kind,top,typ,len(keys),
                        [k for k in keys if re.fullmatch('[A-Za-z_][A-Za-z0-9_]{0,55}',k)][:8],[]])
    require(len(records)==NUMBER and {r[3] for r in records}==wanted and
            sum(r[1] for r in records)==TOTAL and
            sha256(compact([[r[0],r[1],r[3]] for r in records])).hexdigest()==COHORT,
            'Different original names, lengths or identities')
    return names,records


def group(path):
    ext=Path(path).suffix.lower()
    if ext in ('.md','.rst','.html','.htm'):return 'documents'
    if path==WORKFLOW or path.startswith('workflows/'):return 'workflow'
    if path.startswith('scripts/'):return 'scripts'
    if path.startswith('parameters/'):return 'parameters'
    if path.startswith(('notes/','figures/')):return 'note_or_figure_text'
    if path.startswith(FOLDER):return 'other_receipt'
    if '/' not in path:return 'project_root'
    if path.startswith('results/') and path.count('/')==1:return 'result_index'
    return None


def usage(root,tree,names,records):
    lookup={k[:-5].encode('ascii'):j for k,j in names.items()}
    pattern=re.compile(b'|'.join(re.escape(k) for k in sorted(lookup,key=len,reverse=True)))
    totals={}
    paths=[]
    skipped=[]
    scanned=sha256()
    for path,(mode,kind,oid) in sorted(tree.items()):
        role=group(path)
        if role is None:continue
        if Path(path).suffix.lower() in ('.png','.pdf','.jpg','.jpeg','.gif','.npz','.npy','.gz','.zip'):
            continue
        loc=(root if path==WORKFLOW else BASE)/path
        if kind!='blob' or mode not in ('100644','100755') or not loc.is_file() or loc.is_symlink():
            skipped.append([path,'unavailable or indirect'])
            continue
        data=loc.read_bytes()
        if blob(data)!=oid:
            skipped.append([path,'different checkout bytes'])
            continue
        total=totals.setdefault(role,[0,0])
        total[0]+=1
        total[1]+=len(data)
        scanned.update(compact([path,oid,len(data)]))
        found=sorted(set(lookup[m.group(0)] for m in pattern.finditer(data)))
        direct=[i for i in found if path!=FOLDER+records[i][0]]
        if direct:
            index=len(paths)
            paths.append([path,role])
            for i in direct:records[i][-1].append(index)
    return totals,paths,skipped,scanned.hexdigest()


def run(a):
    q,ref=register(a)
    root=Path(os.environ['GITHUB_WORKSPACE']).resolve()
    require((root/os.environ['TASK']).resolve()==BASE and BASE.relative_to(root).as_posix()==RELATIVE,
            'Different project checkout')
    commit=os.environ['GITHUB_SHA']
    require(re.fullmatch('[0-9a-f]{40}',commit),'Missing checkout source')
    tree=tracked(root,commit)
    names,rows=select(tree,q['candidate_git_blobs'])
    totals,paths,skipped,signature=usage(root,tree,names,rows)
    untouched=[r for r in rows if not r[-1] and r[7]=='document']
    output=dict(schema=SCHEMA,case=CASE,owner_session=OWNER,entry=q['entry'],request=ref,
        execution=[int(os.environ['GITHUB_RUN_ID']),int(os.environ['GITHUB_RUN_ATTEMPT']),commit],
        candidate_metadata_commit=ORIGIN,cohort_sha256=COHORT,folder=FOLDER,
        names_and_git_identities_verified=True,bytes=TOTAL,number=NUMBER,
        columns=['basename','bytes','sha256','git_blob','mode','type','json_root','record',
                 'top_key_count','first_identifier_keys','direct_reference_indexes'],
        rows=rows,reference_columns=['path','role'],references=paths,unscanned=skipped,
        reference_method='Case-sensitive exact basename stem including the owner suffix. References exclude self.',
        scope='Tracked text in reports, code, plans, workflows, notes, figures, source receipts, project root and result indexes. No dynamic or transitive inference.',
        scope_columns=['files','bytes'],scanned=totals,scan_manifest_sha256=signature,
        no_direct_hit_count=len(untouched),no_direct_hit_bytes=sum(r[1] for r in untouched),
        retirement_decision=None,repository_writes=0,scientific_values_reported=0,
        new_material_integrations=0,new_equilibria=0)
    save(a.out/OUTPUT,output)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--plan',required=True,type=Path)
    parser.add_argument('--plan-sha256',required=True)
    parser.add_argument('--out',required=True,type=Path)
    args=parser.parse_args()
    try:
        run(args)
    except Exception as exc:
        save(args.out/'historical_intermediate_receipt_usage_stop.json',
             dict(type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-2400:]))
        raise

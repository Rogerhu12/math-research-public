"""Read-only census of older same-project intermediate readback files.

Only the current checkout is read. No object is retired, rewritten or fetched.
A text hit is a direct reference, not a determination of ongoing scientific use.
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
PATTERN=re.compile(r'results/runs/([1-9][0-9]*)/extension-[1-9][0-9]*-([A-Za-z0-9._-]+)/output/((?:[A-Za-z0-9_.-]+/)*[A-Za-z0-9_.-]+\.json)')
WORKFLOW='.github/workflows/mechanics-q151-extension-4f20805d.yml'
OWNER='Mech-q151-4f20805d-20261202'
SCHEMA='q151-storage-older-intermediate-readbacks-v1'
CASE='inspect-older-intermediate-readback-storage'
OUTPUT='older_intermediate_readback_file_identities.json'
CUTOFF=48444734063
MAX_REPORT=48500
EXCLUDED=('/states/','/reference_matrices/','/captured_pad_weights/','/natural_frame/',
          '/path_objects/','/release_source/','normalized_source_column_samples',
          'common_material_angles','/w1_native_material_capture/','/reference_arrays/',
          '/native_arrays/','/source_fields/','/raw_fields/','/geometry/','/figures/',
          '/final/','/final_','/source_columns/','/proof_samples/','/tables/')
NON_INTERMEDIATE={'terminal.json','source.json','index.json','point_result.json',
                  'spectrum.json','figures.json','result.json','summary.json','identity.json',
                  'frame.json','progress_final.json','ritz_result.json','source_result.json',
                  'original.json','resolution.json','operator.json','model.json','field.json',
                  'accepted.json','decision.json','direction.json','state.json','coordinate.json'}
FAMILIES=('inspection_or_preservation','restore_or_manifest','readback_work_page',
          'progress','older_readback_for_review')
DISCARD=('final_','_final.','figure','table_','_table.','_table_','_summary','diagram','plot_','_report.',
         'common_material_angles','normalized_source_column_samples','_raw_array','_converged.',
         'geometry_probe','equilibrium_field','_source_samples','_native_arrays','_states.')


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
        exclusive_run_cutoff=CUTOFF,report_size_exclusive=MAX_REPORT,
        patterns=list(FAMILIES),purpose='Identify intermediate files for exact whole-body Git recovery review'),'Different administrative scope')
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


def role(path):
    if path==WORKFLOW or path.startswith('workflows/'):return 'workflow'
    ext=Path(path).suffix.lower()
    if ext in ('.md','.rst','.html','.htm','.tex','.ipynb','.svg','.txt'):return 'documents'
    if ext in ('.png','.pdf','.jpg','.jpeg','.gif','.npz','.npy','.gz','.zip','.bin'):return None
    if path.startswith('scripts/'):return 'scripts'
    if path.startswith('parameters/'):return 'parameters'
    if path.startswith('figures/'):return 'figures'
    if path.startswith('results/source_receipts/'):return 'registry'
    if path.startswith('notes/'):return 'notes'
    if '/' not in path or (path.startswith('results/') and path.count('/')==1):return 'index'
    return None


def references(root,tree):
    # Search for literal paths. Retain separate basename hits for dynamic or generic loaders.
    by_role={}
    rows={}
    skipped=[]
    linked=set()
    seen=sha256()
    pattern=re.compile(rb'[A-Za-z0-9_./-]+\.json')
    for path,(mode,kind,oid) in sorted(tree.items()):
        file=(root if path==WORKFLOW else BASE)/path
        if mode=='120000' and file.is_symlink():
            target=file.resolve()
            if target.is_relative_to(BASE):linked.add(target.relative_to(BASE).as_posix())
        name=role(path)
        if name is None:continue
        if kind!='blob' or mode not in ('100644','100755') or not file.is_file() or file.is_symlink():
            skipped.append(path)
            continue
        data=file.read_bytes()
        if blob(data)!=oid:
            skipped.append(path)
            continue
        info=rows.setdefault(name,[0,0])
        info[0]+=1
        info[1]+=len(data)
        seen.update(compact([path,oid,len(data)]))
        paths,names=by_role.setdefault(name,(set(),set()))
        for token in pattern.findall(data):
            token=token.decode('ascii')
            p=token.find('results/runs/')
            if p>=0:paths.add(token[p:])
            else:
                names.add(token.rsplit('/',1)[-1])
                if '/output/' in token:paths.add(token[token.index('/output/'):])
    return by_role,rows,skipped,seen.hexdigest(),linked


def family(case,tail):
    name=tail.rsplit('/',1)[-1]
    if name in NON_INTERMEDIATE or any(x in name for x in DISCARD):return None
    if any(x in name for x in ('receipt','readback_done','preserv','archive_delivery','_prefetch',
                               'source_access','inventory','_handoff','publication_merge',
                               'verified_inputs','_execution','execution_','capture_manifest',
                               'source_manifest','registered_input','prefetched_','_delivery.',
                               'backup_proof','_file_list','failure_context')):return 0
    if any(x in name for x in ('restore','manifest','_diagnostic','_audit','_replay',
                               '_checkpoint','_provenance','_registration','_inputs.')):return 1
    if 'progress' in name:return 3
    if not case.startswith(('read-','receive-','audit-','inspect-','preserve-','review-','recover-')):
        return None
    if any(x in name for x in ('search','paired_work','_trial','_cursor','_history','continued_',
                               'continuation','_prefix','_field_and_','_work','_stage',
                               'traversal','projected_residual','_integrations','_increment')):return 2
    return 4


def run(a):
    q,ref=register(a)
    root=Path(os.environ['GITHUB_WORKSPACE']).resolve()
    require((root/os.environ['TASK']).resolve()==BASE and BASE.relative_to(root).as_posix()==RELATIVE,
            'Different project checkout')
    commit=os.environ['GITHUB_SHA']
    require(re.fullmatch('[0-9a-f]{40}',commit),'Missing checkout source')
    tree=tracked(root,commit)
    refs,counts,skipped,signature,links=references(root,tree)
    roles=sorted(refs)
    review=[]
    numbers=[[0,0] for key in FAMILIES]
    protected=('documents','workflow','figures','registry')
    for path,(mode,kind,oid) in sorted(tree.items()):
        m=PATTERN.fullmatch(path)
        if not m or int(m[1])>=CUTOFF or kind!='blob' or mode!='100644' or path in links:continue
        if any(s in path.lower() for s in EXCLUDED) or '..' in path.split('/'):continue
        i=family(m[2].lower(),m[3].lower())
        if i is None:continue
        full=BASE/path
        if not full.is_file() or full.is_symlink() or not full.resolve().is_relative_to(BASE):continue
        if not 2000<full.stat().st_size<100000:continue
        basename=full.name
        direct=bare=0
        reject=False
        for bit,name in enumerate(roles):
            paths,names=refs[name]
            if path in paths or '/output/'+m[3] in paths:
                direct|=1<<bit
                if name in protected:reject=True
            if basename in names:
                bare|=1<<bit
                if name in ('documents','workflow','figures'):reject=True
        if reject:continue
        data=full.read_bytes()
        if blob(data)!=oid:continue
        data.decode('utf8')
        if any(key in data for key in (b'complete-output-pointer-v1',b'exact-git-historical',
                    b'exact-alias-pointer',b'publication-record-location-v1')):continue
        numbers[i][0]+=1
        numbers[i][1]+=len(data)
        review.append([path,len(data),oid,sha256(data).hexdigest(),i,direct,bare])
    review.sort(key=lambda r:(r[4]==4,-r[1],r[4],r[5]!=0,r[0]))

    def report(n):
        dirs={}
        chosen=[]
        for path,*values in review[:n]:
            folder,name=path.rsplit('/',1)
            chosen.append([dirs.setdefault(folder,len(dirs)),name]+values)
        return dict(schema=SCHEMA,source_commit=commit,owner_session=OWNER,entry=q['entry'],request=ref,
            scan_by_role_files_bytes=counts,scan_names_and_blobs_sha256=signature,
            unscanned_file_count=len(skipped),first_unscanned=skipped[:8],
            exclusions='No candidate with literal project path in scanned document, figure, workflow or registry. Basenames in documents, figures and workflows excluded. Symlink targets excluded.',
            role_bits_least_significant_first=roles,classes=list(FAMILIES),class_count_bytes=numbers,
            columns=['directory_index','basename','bytes','git_blob','sha256','class','direct_path_mask','unqualified_basename_mask'],
            directories=list(dirs),rows=chosen,listed_files=len(chosen),listed_bytes=sum(r[2] for r in chosen),
            scope='Candidates only. Name and literal-path screening does not establish historical completion or absence of dynamic consumers. No retirement decision and no numerical or repository change.')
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
        save(args.out/'older_intermediate_readback_inspection_stop.json',
             dict(type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-2400:]))
        raise

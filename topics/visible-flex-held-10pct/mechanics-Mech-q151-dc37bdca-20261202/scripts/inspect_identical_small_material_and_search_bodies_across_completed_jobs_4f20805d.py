"""Find exact duplicate historical job outputs. No numerical work or checkout changes."""
from pathlib import Path
from hashlib import sha1,sha256
from collections import defaultdict,Counter
import argparse,json,os,re,subprocess

HERE=Path(__file__).resolve()
BASE=HERE.parents[1]
CASE='inspect-repeated-unmodified-material-input-and-search-bodies'
PATTERN=r'results/runs/([1-9][0-9]*)/extension-[1-9][0-9]*-[A-Za-z0-9._-]+/output/(?:[A-Za-z0-9._-]+/)*[A-Za-z0-9._-]+\.json'
LIMIT=48571347196


def require(ok,why):
    if not ok:
        raise ValueError(why)


def encode(x):
    return (json.dumps(x,separators=(',',':'),ensure_ascii=True)+'\n').encode()


def run(a):
    body=a.plan.read_bytes()
    p=json.loads(body)
    require(os.environ['CASE']==p['case']==CASE and
            sha256(body).hexdigest()==a.plan_sha256 and
            p['entry']==[HERE.relative_to(BASE).as_posix(),sha256(HERE.read_bytes()).hexdigest()] and
            p['maximum_run']==LIMIT,'Different repeated-body request')
    listing=subprocess.check_output(['git','-C',BASE,'ls-tree','-r','-z','HEAD','--','.'])
    blobs=defaultdict(list)
    references=set()
    if b'results/runs/' not in listing:raise ValueError('Missing physical run inventory')
    for row in listing.split(b'\0'):
        if not row:continue
        mark,rel=row.split(b'\t',1)
        mode,kind,oid=mark.split()
        if kind!=b'blob':continue
        path=rel.decode()
        m=re.fullmatch(PATTERN,path)
        item=BASE/path
        if mode==b'120000':
            if item.is_symlink() and item.resolve().is_relative_to(BASE):
                references.add(item.resolve().relative_to(BASE).as_posix())
            continue
        if mode!=b'100644' or not item.is_file():continue
        if m and int(m[1])<=LIMIT and 3400<item.stat().st_size<100000:
            blobs[oid.decode()].append(path)
        if (path.endswith(('.md','.py','.json','.mjs','.csv')) and not path.startswith('results/runs/')):
            for ref in re.findall(rb'results/runs/[0-9]+/extension-[^"\s<>\x27()]+?\.json',item.read_bytes()):
                references.add(ref.decode('utf-8','ignore'))
    candidates=[]
    for oid,paths in blobs.items():
        if len(paths)<2:continue
        paths.sort()
        canonical=paths[0]
        other=[path for path in paths[1:] if path not in references and
               path.split('/output/')[1]==canonical.split('/output/')[1]]
        if not other:continue
        full=(BASE/canonical).read_bytes()
        size=len(full)
        require(sha1(b'blob '+str(size).encode()+b'\0'+full).hexdigest()==oid,'Different Git body')
        if b'q151-exact-git-historical' in full or b'q151-exact-historical-material-alias' in full:continue
        require(all((BASE/name).read_bytes()==full for name in other),'Different equal-blob content')
        candidates.append((size*len(other),canonical,other,size,oid,sha256(full).hexdigest()))
    report=dict(source=os.environ['GITHUB_SHA'],pattern=PATTERN,limit=LIMIT,
                duplicate_bytes=sum(x[0] for x in candidates),families=len(candidates),
                referenced_paths=len(references),prefix=[],tail=[],groups=[],listed_bytes=0)
    for gross,path,others,n,blob,h in sorted(candidates,reverse=True):
        trial=json.loads(encode(report))
        def place(value):
            root,tail=value.split('/output/')
            if root not in trial['prefix']:trial['prefix'].append(root)
            if tail not in trial['tail']:trial['tail'].append(tail)
            return [trial['prefix'].index(root),trial['tail'].index(tail)]
        trial['groups'].append([place(path),[place(x) for x in others],n,blob,h])
        trial['listed_bytes']+=gross
        if len(encode(trial))<48000:report=trial
    a.out.mkdir(parents=True,exist_ok=True)
    (a.out/'exact_repeated_small_material_and_search_files.json').write_bytes(encode(report))


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    for k in ('plan','out'):parser.add_argument('--'+k,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    run(parser.parse_args())

"""Identify which existing material segment pivot counts change between the two ordered faces."""
import argparse
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile

FINAL = '09967bb619bdc6a4b6eb022a0361621a7388746b997b7585c11ed20e7a0a29c1'
OLD_ZIP = 'acc25c83aa1295d8abd28f4cbe45c66a3edbf0ffc457bf2eb686d3ea2dbb9532'

def gather(path, manifests):
    required={str(s): (name,int(l),int(r)) for name,data in manifests.items() for l,r,s in data}
    measured={}
    with ZipFile(path) as logs:
        for entry in logs.namelist():
            if entry.endswith('/'):continue
            with logs.open(entry) as stream:
                for line in stream:
                    if b'"segmentSHA"' not in line or b'"localPivotResidual"' not in line:continue
                    start=line.find(b'{')
                    if start<0:continue
                    try: record,end=json.JSONDecoder().raw_decode(line[start:].decode('utf8','replace'))
                    except ValueError:continue
                    h=record.get('segmentSHA')
                    if h not in required:continue
                    orient,l,r=required[h]
                    side=1 if orient=='upper' else -1
                    if int(record['which'])!=side or int(record['scale'])!=6:raise ValueError('wrong face')
                    n=record['negative']
                    if not isinstance(n,int) or n<0:raise ValueError('bad pivot count')
                    if h in measured and measured[h]!=n:raise ValueError('conflicting segment record')
                    measured[h]=n
    if set(measured)!=set(required):raise ValueError(('unverified signed segments',sorted(set(required)-set(measured))))
    return {name:{(l,r):measured[s] for l,r,s in rows} for name,rows in manifests.items()}

def run(root,output):
    with ZipFile(root/'terminal.zip') as z: raw=z.read('two-directed-material-faces.json')
    if hashlib.sha256(raw).hexdigest()!=FINAL:raise ValueError('foreign terminal')
    new=json.loads(raw)
    oldzip=(root/'old-terminal.zip').read_bytes()
    if hashlib.sha256(oldzip).hexdigest()!=OLD_ZIP:raise ValueError('wrong previous terminal ZIP')
    with ZipFile(root/'old-terminal.zip') as z: old=json.loads(z.read('new-directed-material-shift.json'))
    newparts={name:new[name]['parts'] for name in ('lower','upper')}
    counts=gather(root/'large-run-logs.zip',newparts)
    counts.update(gather(root/'old-run-logs.zip',{'oldLower':old['newPanels']}))
    keys=sorted(counts['lower'])
    if len(keys)!=97 or keys[0][0]!=0 or keys[-1][1]!=4119 or any(x[1]!=y[0] for x,y in zip(keys,keys[1:])):raise ValueError('wrong mesh partition')
    if any(set(t)!=set(keys) for t in counts.values()):raise ValueError('incompatible segment endpoints')
    labels=['lower','upper','oldLower']
    total=[new['lower']['count'],new['upper']['count'],old['result']['physicalLowerInertia']]
    rows=[[l,r]+[counts[name][l,r] for name in labels] for l,r in keys]
    inner=[sum(t.values()) for t in (counts[n] for n in labels)]
    outside=[a-b for a,b in zip(total,inner)]
    results=dict(countOrder=labels,rows=rows,inside=inner,joiningAndOuterCuts=outside,total=total,
                 latestSignedDifference=[[l,r,a-b] for l,r,a,b,o in rows if a!=b],
                 lowerShiftDifference=[[l,r,a-o] for l,r,a,b,o in rows if a!=o],
                 terminal=FINAL,previousTerminalZip=OLD_ZIP)
    output.write_text(json.dumps(results,sort_keys=True,separators=(',',':'))+'\n')
    print('MATERIAL_SEGMENT_COUNT_COMPARISON',json.dumps({k:v for k,v in results.items() if k!='rows'},sort_keys=True),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('root',type=Path);p.add_argument('output',type=Path)
    a=p.parse_args();run(a.root,a.output)

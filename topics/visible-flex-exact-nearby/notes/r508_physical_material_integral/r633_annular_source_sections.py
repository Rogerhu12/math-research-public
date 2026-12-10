"""Prepare exact original row records and normal trials for each complete annular section."""
import argparse
import bisect
import gzip
import hashlib
import json
import shutil
import struct
from pathlib import Path
import numpy as np

from r633_original_material_moment_data import FACES, one
from r633_full_critical_source import GEOMETRY, verified


def prepare(root,layout,dest):
    specs=json.loads(layout.read_text())['ranges']
    geo=json.loads(gzip.decompress(verified(root,'full-material-coefficient-budgets.json.gz',GEOMETRY)))
    nodes=np.array(geo['nodes'])
    splits=[nodes[s[0]] for s in specs]+[nodes[-1]]
    if len(splits)!=53 or not np.all(np.diff(splits)>0):raise ValueError('invalid original partition')
    for side,(tid,iid) in FACES.items():
        tr=root/str(tid);meta=json.loads(one(tr,'part.json').read_text())
        if meta['kind']!=['normal','normal','transpose','transpose'] or meta['side']!=side:raise ValueError('wrong normal fields')
        u=np.load(one(tr,'values.npy'),mmap_mode='r');v=np.load(one(root/str(iid),'interiors.npy'),mmap_mode='r')
        if u.shape!=(1+len(v),355,4) or v.shape[1:]!=(5,355,4):raise ValueError('incomplete original P6 field')
        for j,(first,end,_) in enumerate(specs):
            if ('south' if first<2032 else 'north')!=side:continue
            l=first-meta['first'];r=end-meta['first']
            if not 0<=l<r<=len(v):raise ValueError('field slice out of range')
            to=dest/str(j//4)/str(j);a=to/str(tid);b=to/str(iid)
            a.mkdir(parents=True,exist_ok=True);b.mkdir(parents=True,exist_ok=True)
            (a/'part.json').write_text(json.dumps(dict(meta,first=first,end=end,originalFirst=meta['first']))+'\n')
            np.save(a/'values.npy',u[l:r+1]);np.save(b/'interiors.npy',v[l:r])
            for k in (16225684784,16226792050,16354288415):shutil.copytree(root/str(k),to/str(k))
            if first<=1216<end or first<=3159<end:
                for k in (16346103792,16351601424):shutil.copytree(root/str(k),to/str(k))
            (to/'16212781065'/'native-coefficients').mkdir(parents=True)
            (to/'16212781065'/'native-coefficients'/'rows.bin').write_bytes(b'MTERM001\x08\x04')
    items=list((root/'16212781065').rglob('rows.bin'))
    if len(items)!=24:raise ValueError('missing native original material bank')
    for f in items:
        data=f.read_bytes()
        if data[:10]!=b'MTERM001\x08\x04':raise ValueError('original bank changed')
        p=10;parts={}
        while p<len(data):
            start=p;l,r=struct.unpack_from('<2d',data,p);p+=80
            for _ in range(32):
                n=struct.unpack_from('<H',data,p)[0]
                if n>709:raise ValueError('wrong angular band')
                p+=2+8*n
            for j in range(max(0,bisect.bisect_right(splits,l)-1),min(len(specs),bisect.bisect_left(splits,r))):
                if l<splits[j+1] and r>splits[j]:
                    parts.setdefault(j,bytearray()).extend(data[start:p])
        if p!=len(data):raise ValueError('native row buffer')
        for j,buff in parts.items():
            with (dest/str(j//4)/str(j)/'16212781065'/'native-coefficients'/'rows.bin').open('ab') as w:w.write(buff)
    for j in range(len(specs)):
        local=dest/str(j//4)/str(j)
        tables={str(f.relative_to(local)):hashlib.file_digest(f.open('rb'),'sha256').hexdigest() for f in sorted(local.rglob('*')) if f.is_file()}
        (local/'section-hashes.json').write_text(json.dumps(tables,sort_keys=True)+'\n')


def summarize(folder,out):
    raw=list(folder.rglob('physical-annular-prices-*.json'))
    if len(raw)!=52:raise ValueError('incomplete annular sections')
    rows=sorted((r for f in raw for r in json.loads(f.read_text())),key=lambda r:r['cell'])
    if [q['cell'] for q in rows]!=list(range(4119)):raise ValueError('overlap or missing physical element')
    x=np.array([q['physical'] for q in rows])
    if x.shape!=(4119,8) or not np.all(np.isfinite(x)) or np.any(x<=0):raise ValueError('invalid physical slots')
    rules=[]
    for f in sorted(folder.rglob('*.rules.jsonl')):rules.extend(json.loads(s) for s in f.read_text().splitlines() if s)
    if not rules:raise ValueError('missing actual pull receipts')
    out.mkdir(exist_ok=True,parents=True)
    (out/'all-real-material-slots.json').write_text(json.dumps(rows,sort_keys=True,separators=(',',':'))+'\n')
    (out/'collected-real-material-pulls.json').write_text(json.dumps(rules,sort_keys=True)+'\n')
    score=np.max(x,axis=1)
    print('REAL_MATERIAL_RESULTS',int(np.sum(score<.001)),len(score),np.max(x,axis=0).tolist(),flush=True)
    print('HIGHEST_REAL_MATERIAL_ROWS',[(int(i),float(score[i]),rows[i]['method']) for i in np.argsort(-score)[:24]],flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('mode',choices=('prepare','summarize'));p.add_argument('input',type=Path)
    p.add_argument('out',type=Path);p.add_argument('--layout',type=Path);a=p.parse_args()
    if a.mode=='prepare':prepare(a.input,a.layout,a.out)
    else:summarize(a.input,a.out)

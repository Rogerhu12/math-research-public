"""Receive disjoint, complete negative PDE records with physical original anchor joins."""
import argparse
import hashlib
import json
from fractions import Fraction as F
from math import isqrt
from pathlib import Path


def canon(x):
    return (json.dumps(x,sort_keys=True,separators=(',',':'))+'\n').encode()


def check(test,msg):
    if not test:raise ValueError(msg)


def root(x):
    d=1<<160;n=(x.numerator*d*d+x.denominator-1)//x.denominator;k=isqrt(n)
    return F(k+(k*k<n),d)


def upward(x,den=10**18):
    return F((x.numerator*den+x.denominator-1)//x.denominator,den)


def main():
    p=argparse.ArgumentParser();p.add_argument('--work',type=Path,required=True);p.add_argument('--output',type=Path,required=True);p.add_argument('files',type=Path,nargs='+');a=p.parse_args()
    index=json.loads((a.work/'anchors/index.json').read_bytes())['negative_state_192'];data={};blocks=[]
    for filename in a.files:
        raw=filename.read_bytes();rows=[json.loads(line) for line in raw.splitlines()]
        check(rows and raw==b''.join(canon(row)for row in rows),'original whole canonical rows')
        start,end=rows[0]['cell'],rows[-1]['cell']+1
        check(start>=32 and end<=3073 and str(start) in index and str(end) in index,'true R200 restart and terminal anchors')
        for i,row in enumerate(rows,start):
            check(row['cell']==i and i not in data,'contiguous and disjoint received original cells')
            if str(i) in index: check(row['right_sha']==index[str(i)],'right original signed full anchor')
            if str(i+1) in index: check(row['left_sha']==index[str(i+1)],'left original signed full anchor')
            data[i]=row
        blocks.append({'range':[start,end],'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()})
    sums={k:[F(0)]*128 for k in ('raw','high97','each_mean','root_joint')}
    for i,row in sorted(data.items()):
        lo,hi=map(F,row['r']);l=hi-lo
        check(l>0,'physical width')
        if i+1 in data:
            check(row['left_sha']==data[i+1]['right_sha'] and F(data[i+1]['r'][1])==lo,'exact physical radial interface')
        v={k:list(map(F,q)) for k,q in row['source'].items()}
        check(all(len(q)==128 and min(q)>=0 for q in v.values()),'whole admitted column group')
        if row['root_window']:
            check(set(v)=={'mixed'},'true near-root mixed residual')
            for j,mixed in enumerate(v['mixed']):
                q=l*mixed
                for k in ('raw','high97'): sums[k][j]+=F('7.83')/F('.73524916')*q
                for k in ('each_mean','root_joint'): sums[k][j]+=F('15.85')*q
        else:
            check(set(v)=={'whole','primitive','mean'},'true strict three-source window')
            for j in range(128):
                g,t,z=[l*v[k][j]for k in ('whole','primitive','mean')]
                raw=min(F('3.24')*F('1.03')*(F('1.461990')*t+F('.275255')*z),F('2.055')*g)
                sums['raw'][j]+=raw;sums['high97'][j]+=min(raw,F('8.22')/388*g)
                sums['each_mean'][j]+=F('.73524954')*F('3.24')*F('1.03')*(F('1.055655')*t+F('1.163902')*z)
    groups={k:[str(upward(root(sum(z*z for z in group)))) for group in (q[:96],q[96:])] for k,q in sums.items()}
    g,h=map(F,groups['raw']);norm=upward(F('.990')*(13420*g+3370*h));out={'blocks':blocks,'groups':groups,'received_full_cells':len(data),'normalized_cost_on_R242':str(norm)}
    a.output.write_bytes(canon(out));print(json.dumps({**out,'sha256':hashlib.sha256(canon(out)).hexdigest()},sort_keys=True),flush=True)


if __name__=='__main__':
    main()

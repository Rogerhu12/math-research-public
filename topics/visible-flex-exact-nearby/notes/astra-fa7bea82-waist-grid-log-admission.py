"""Verify complete continuous grid groups, dyadic endpoints and all reported charges."""
import argparse
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
import hashlib
import json
from pathlib import Path
import numpy as np

def sha(s):return hashlib.sha256(s).hexdigest()
def canonical(r):return (json.dumps(r,sort_keys=True,separators=(',',':'))+'\n').encode()

def charges(pos,row,sums):
    a,b=map(F,row['r']);w=b-a
    assert w>0
    src={k:list(map(F,x)) for k,x in row['source'].items()}
    count=len(next(iter(sums.values())))
    assert all(len(x)==count and min(x)>=0 for x in src.values())
    for j in range(count):
        if pos:
            assert not row['collar'] and set(src)=={'low64','high65','mean','tent','whole'}
            l,h,m,t,g=[src[k][j] for k in ('low64','high65','mean','tent','whole')]
            fee=(w*((F('2.88918')*h)**2+(F('4.62436')*l+F('.84164')*m)**2),w*g*g,w*t)
            names=('dual_square','ordinary_square','direct')
        else:
            names=('raw','high97','mean','joint_root')
            if row['root_window']:
                assert set(src)=={'mixed'}
                m=w*src['mixed'][j];raw=F('7.83')/F('.73524916')*m
                fee=(raw,raw,F('15.85')*m,F('15.85')*m)
            else:
                assert set(src)=={'whole','primitive','mean'}
                g,i,m=[w*src[k][j] for k in ('whole','primitive','mean')]
                raw=min(F('3.24')*F('1.03')*(F('1.461990')*i+F('.275255')*m),F('2.055')*g)
                fee=(raw,min(raw,F('8.22')/388*g),F('.73524954')*F('3.24')*F('1.03')*(F('1.055655')*i+F('1.163902')*m),F(0))
        for k,v in zip(names,fee,strict=True):sums[k][j]+=v

def main():
    p=argparse.ArgumentParser();p.add_argument('--work',required=True,type=Path);p.add_argument('--output',required=True,type=Path);p.add_argument('jobs',type=int,nargs='+')
    opt=p.parse_args();work=opt.work;index=(work/'anchors/index.json').read_bytes()
    assert len(index)==63274 and sha(index)=='428acc5dc34e27467f6ddce8d943d0de766538e61924a3e8096aa1f2dc89980f'
    idx=json.loads(index)
    @lru_cache(16)
    def state(sect,i):
        raw=(work/'anchors'/sect/(str(i)+'.bin')).read_bytes();assert sha(raw)==idx[sect][str(i)] and len(raw)==385*128*8
        return np.frombuffer(raw,dtype='<f8').reshape(385,128)
    results={}
    for job in opt.jobs:
        raw=(work/'grid-logs'/(str(job)+'.log')).read_bytes()
        pos=b' WAIST_POSGRID_TERMINAL ' in raw
        run,event=('46647515267','12479506d591ce4ef08139a7d710cd668818a088') if pos else ('46639875865','0639cf560d47834e54e9c3f6bfe5107896f09d78')
        sect=('positive' if pos else 'negative')+'_state_192'
        pref=b' WAIST_'+(b'POSGRID_' if pos else b'GRID_')
        rows=defaultdict(list);groups=[];terminal=None
        for line in raw.splitlines():
            if pref not in line:continue
            tag,value=line.split(pref,1)[1].split(b' ',1)
            if tag==b'ROW':
                if pos:
                    row=json.loads(value);a,b=row['columns']
                else:
                    a,b,record=value.split(b' ',2);a,b=int(a),int(b);row=json.loads(record)
                rows[a,b].append(row)
            if tag==b'GROUP':groups.append(json.loads(value))
            if tag==b'TERMINAL':
                assert terminal is None
                terminal=json.loads(value)
        assert terminal and (terminal['run'],terminal['attempt'],terminal['event'])==(run,'1',event)
        assert [{k:v for k,v in group.items() if k!='receipt'} for group in groups]==terminal['groups'] and len(rows)==len(groups)
        for group in groups:
            a,b=group['columns'];s,t=group['range'];receipt=group['receipt']
            assert 0<=a<b<=128 and receipt['range']==[s,t] and receipt['columns']==[a,b]
            entire=rows.pop((a,b));assert [v['cell'] for v in entire]==list(range(s,t))
            assert group['row_chain']==sha(b''.join(canonical(v) for v in entire))==receipt['whole_partial_log_sha256']
            assert group['sha256']==sha(canonical(receipt)) and group['bytes']==len(canonical(receipt))
            assert str(s) in idx[sect] and str(t) in idx[sect]
            sums={k:[F(0)]*(b-a) for k in receipt['individual']};prior=None
            for row in entire:
                i=row['cell'];lo,hi=map(F,row['r'])
                left,right=('left_sha','right_sha') if pos else ('right_sha','left_sha')
                entry,exit=(lo,hi) if pos else (hi,lo)
                if prior is not None:assert prior==(entry,row[left])
                prior=(exit,row[right])
                for cut,key in ((i,left),(i+1,right)):
                    if str(cut) in idx[sect]:assert row[key]==sha(state(sect,cut)[:,a:b].tobytes())
                charges(pos,row,sums)
            assert receipt['individual']=={k:list(map(str,x)) for k,x in sums.items()}
        assert not rows
        results[job]={'side':sect,'bytes':len(raw),'sha256':sha(raw),'terminal':terminal}
        print(job,sect,len(groups),flush=True)
    data=canonical({'source':sha(Path(__file__).read_bytes()),'jobs':results})
    opt.output.write_bytes(data);print(len(data),sha(data))

if __name__=='__main__':main()

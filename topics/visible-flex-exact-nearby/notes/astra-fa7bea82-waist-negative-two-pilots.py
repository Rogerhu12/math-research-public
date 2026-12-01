"""Admit both negative prefix job logs and receive their actual separate mean rows."""
import argparse
import hashlib
import json
import math
from fractions import Fraction as F
from pathlib import Path


def sha(b): return hashlib.sha256(b).hexdigest()


def canonical(v): return (json.dumps(v,sort_keys=True,separators=(',',':'))+'\n').encode()


def root(x):
    s=1<<112
    n=(x.numerator*s*s+x.denominator-1)//x.denominator;v=math.isqrt(n)
    return F(v+(v*v<n),s)


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--work',type=Path,required=True);a=ap.parse_args()
    donors=((142601636159,256,288,785778,'4010a8437c819758f330c3f4850d00b4ede1e3be8a3dea7bd67e9f36e5ca9fd5'),
             (142601636092,1536,1568,1021443,'2338832869b3b6ab70c3e62176ffae808ab52c59c5f9b31e20169e4fe643ce2c'))
    records=[];g={'raw':[F(0)]*128,'high97':[F(0)]*128,'each_mean':[F(0)]*128,'root_joint':[F(0)]*128}
    index=(a.work/'anchors/index.json').read_bytes()
    assert len(index)==63274 and sha(index)=='428acc5dc34e27467f6ddce8d943d0de766538e61924a3e8096aa1f2dc89980f'
    idx=json.loads(index)['negative_state_192']
    for job,start,stop,size,digest in donors:
        p=a.work/f'negative-pilot-{job}.log';blob=p.read_bytes()
        assert len(blob)==size and sha(blob)==digest
        lines=blob.decode('utf-8-sig').splitlines()
        def get(tag):return [v.split(' '+tag+' ',1)[1] for v in lines if ' '+tag+' ' in v]
        rows=[json.loads(l) for l in get('WAIST_COMPLEMENT_ROW')]
        t,=map(json.loads,get('WAIST_COMPLEMENT_TERMINAL'));r=t['receipt'];rb=canonical(r);rowbytes=b''.join(canonical(x) for x in rows)
        assert (t['run'],t['attempt'],t['event'])==('46635743898','1','d83bb60510930daa342bc6ab0fb680e3eb26b9cb')
        assert t['source_sha256']=='05de73dfd9108c3c7d1fc5b408201ad80986c02dc2fa5ecfe3e104ba1b125a6a'
        assert (t['start'],t['stop'],t['receipt_bytes'],t['receipt_sha256'])==(start,stop,len(rb),sha(rb))
        assert r['range']==[start,stop] and r['columns']==[0,128] and sha(rowbytes)==r['whole_partial_log_sha256']
        assert [s['cell'] for s in rows]==list(range(start,stop))
        c={k:[F(0)]*128 for k in r['individual']}; near=0;prev=None;prev_hash=None
        for row in rows:
            i=row['cell'];l,h=map(F,row['r']);w=h-l
            assert w>0 and (prev is None or (prev==h and prev_hash==row['right_sha']))
            assert (str(i) not in idx or row['right_sha']==idx[str(i)]) and (str(i+1) not in idx or row['left_sha']==idx[str(i+1)])
            prev_hash=row['left_sha']
            prev=l;v={k:list(map(F,x)) for k,x in row['source'].items()}
            assert all(len(x)==128 and min(x)>=0 for x in v.values())
            near+=int(row['root_window'])
            for j in range(128):
                if row['root_window']:
                    assert set(v)=={'mixed'}
                    q=w*v['mixed'][j];raw=F('7.83')/F('.73524916')*q;hi=raw;joint=F('15.85')*q
                    oldmean=joint;newmean=F('8.120197')*q
                else:
                    assert set(v)=={'whole','primitive','mean'}
                    G,I,M=[w*v[key][j] for key in ('whole','primitive','mean')]
                    raw=min(F('3.24')*F('1.03')*(F('1.461990')*I+F('.275255')*M),F('2.055')*G)
                    hi=min(raw,F('8.22')/388*G);joint=0
                    oldmean=newmean=F('.73524954')*F('3.24')*F('1.03')*(F('1.055655')*I+F('1.163902')*M)
                for name,z in [('raw',raw),('high97',hi),('mean',oldmean),('joint_root',joint)]: c[name][j]+=z
                for name,z in [('raw',raw),('high97',hi),('each_mean',newmean),('root_joint',joint)]:g[name][j]+=z
        assert str(start) in idx and str(stop) in idx
        assert r['individual']=={k:list(map(str,v)) for k,v in c.items()}
        p.with_suffix('.jsonl').write_bytes(rowbytes);p.with_suffix('.receipt.json').write_bytes(rb)
        records.append([job,start,stop,near,len(rowbytes),sha(rowbytes),len(rb),sha(rb),rows[0]['r'][1],rows[-1]['r'][0]])
    groups={name:[str(root(sum(x*x for x in values[a:b]))) for a,b in ((0,96),(96,128))] for name,values in g.items()}
    blob=canonical({'source':sha(Path(__file__).read_bytes()),'blocks':records,'groups':groups})
    (a.work/'negative-two-pilots.json').write_bytes(blob)
    print(len(blob),sha(blob),flush=True)


if __name__=='__main__':main()

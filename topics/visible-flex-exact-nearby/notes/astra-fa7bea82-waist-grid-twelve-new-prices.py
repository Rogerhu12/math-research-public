"""Receive the successful original negative and positive cells before the signed low lift."""
import argparse
from collections import defaultdict
from fractions import Fraction as F
import hashlib,importlib.util,json,tempfile
from pathlib import Path

def sha(x):return hashlib.sha256(x).hexdigest()
def canon(x):return (json.dumps(x,sort_keys=True,separators=(',',':'))+'\n').encode()
def module(p,n):
    s=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m

def main():
    p=argparse.ArgumentParser()
    for n in ('repo','work','grams','out'):p.add_argument('--'+n,type=Path,required=True)
    p.add_argument('admissions',type=Path,nargs='+')
    args=p.parse_args();work=args.work;notes=Path(__file__).parent
    dual=module(notes/'astra-fa7bea82-waist-positive-local-dual.py','four_grid_dual')
    assert sha((notes/'astra-fa7bea82-waist-positive-local-dual.py').read_bytes())=='e65a65729137b14f29fcf6df897a288ae009be90370610dd3035a6d9dea9ba1b'
    reader=notes/'astra-fa7bea82-waist-grid-log-admission.py'
    lock=sha(reader.read_bytes());admissions={};jobs={}
    for p in args.admissions:
        data=p.read_bytes();a=json.loads(data);assert a['source']==lock
        assert not(set(a['jobs'])&set(jobs));jobs.update(a['jobs']);admissions[p.name]=sha(data)
    expected={'feb6738fe17107ad73dd869743c1908949fdef423a5c868df1f841ae1db7ea79','3875addd58b50c239ede85e5c040fa27a3467bfaa3573a7b1dff8bd09a48dd1b'}
    assert len(jobs)==12 and set(admissions.values())==expected
    prior=work/'grid-25-prices.json';paid=prior.read_bytes()
    assert (len(paid),sha(paid))==(22601,'3d216dc7de814ecf1361c211a95013d58b0aa6ef28bd466f46a1cad34401b1fa')
    previous=json.loads(paid);assert previous['cells']==[134144,39677] and previous['denominator']==1<<112
    protected=work/'selected-anchor-cache'
    transfer=(work/'grid-next12-transfer.json').read_bytes()
    assert len(transfer)==3201 and sha(transfer)=='2fdb7730dd7e153d6c891d86d7dcaa49964d55ea0299e1f29f31c5777a2fbd3b'
    assert set(map(int,jobs))=={v['id'] for v in json.loads(transfer)}
    counts=(32768,65536)
    seenn=set();per=defaultdict(lambda:[F(0)]*128)
    with tempfile.TemporaryDirectory() as tmp:
        tmp=Path(tmp);files=[]
        for job,v in sorted(jobs.items()):
            import gzip
            packed=(work/'grid-logs'/(job+'.log.gz')).read_bytes()
            tinfo=next(t for t in json.loads(transfer) if str(t['id'])==job)
            assert len(packed)==tinfo['gzip_bytes'] and sha(packed)==tinfo['gzip_sha256']
            raw=gzip.decompress(packed)
            assert len(raw)==v['bytes'] and sha(raw)==v['sha256']
            positive=v['side']=='positive_state_192';pref=b' WAIST_'+(b'POSGRID_' if positive else b'GRID_')
            gs=[];rows=defaultdict(bytearray)
            for line in raw.splitlines():
                if pref not in line:continue
                tag,val=line.split(pref,1)[1].split(b' ',1)
                if tag==b'ROW' and positive:
                    r=json.loads(val);rows[tuple(r['columns'])].extend(canon(r))
                if tag==b'GROUP':gs.append(json.loads(val))
            assert [{k:v for k,v in g.items() if k!='receipt'} for g in gs]==v['terminal']['groups']
            for g in gs:
                s,t=g['range'];a,b=g['columns'];rec=g['receipt']
                assert sha(canon(rec))==g['sha256']
                if positive:
                    buf=bytes(rows.pop((a,b)));assert sha(buf)==g['row_chain']
                    target=tmp/f'{job}-{a}-{b}.jsonl';target.write_bytes(buf);files.append(target)
                    continue
                pairs={(i,j) for i in range(s,t) for j in range(a,b)}
                assert not pairs&seenn;seenn|=pairs
                for k,val in rec['individual'].items():
                    for j,z in enumerate(val,a):per[k][j]+=F(z)
        rb=(work/'positive-original-radii.json').read_bytes()
        assert len(rb)==164950 and sha(rb)=='a8ea89f6a049a413506e36aa78f9b2066119cec622f80b1fbdc7efa19c39bab0'
        si=(protected/'anchors/index.json').read_bytes()
        assert sha(si)=='428acc5dc34e27467f6ddce8d943d0de766538e61924a3e8096aa1f2dc89980f'
        pos=module(notes/'astra-fa7bea82-waist-positive-residual.py','grid_pos_cuts')
        assert sha(canon(pos.CUTS))=='2295e081b38f8dd55ab5eabb85bbc5d9d2023e0399b20b64935068eb02507e29'
        rates=dual.grams(args.repo,args.grams)
        _,nc,x,_=dual.integrate(rates,json.loads(si)['positive_state_192'],protected,files,list(map(F,json.loads(rb))),pos.CUTS)
    assert (len(seenn),nc)==counts
    W=[min(F('3.877496')*dual.sqrt_up(j)+d,F('19.464492')*dual.sqrt_up(o)) for j,d,o in zip(x['J2'],x['D'],x['ordinary2'])]
    ms=[m-(1-F('8.120197')/F('15.85'))*j for m,j in zip(per['mean'],per['joint_root'])]
    raw=[n+F('7.83')/F('.73524916')*v for n,v in zip(per['raw'],W)]
    mu=[n+F('8.120197')*v for n,v in zip(ms,W)]
    channels={'weak':W,'raw':raw,'each_mean':mu,'negative_raw':per['raw'],'negative_high97':per['high97'],'negative_mean':ms}
    # Preserve all original input-row upper bounds on an explicit outward 2^-112 lattice.
    def ceil(x):
        z=x*(1<<112)
        return -(-z.numerator//z.denominator)
    new={k:list(map(ceil,z)) for k,z in channels.items()}
    def output(label,cells,values):
        data=canon({'source':sha(Path(__file__).read_bytes()),'admissions':admissions,'previous':sha(paid),'cells':cells,
                    'denominator':1<<112,'channels':values})
        (work/('grid-'+label+'-prices.json')).write_bytes(data);print(label,len(data),sha(data),flush=True)
    output('next12',list(counts),new)
    union={k:[a+b for a,b in zip(x,previous['channels'][k],strict=True)] for k,x in new.items()}
    output('37',[previous['cells'][0]+counts[0],previous['cells'][1]+counts[1]],union)
if __name__=='__main__':main()

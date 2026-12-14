"""Combine independently enclosed sectors. Check all original support tables
and every replacement domain before reporting the true retained thresholds.
"""
import json,hashlib,zipfile,subprocess,os,sys,time
from pathlib import Path
from collections import Counter

sources={
  "0": [
    "16784458408",
    "b29611049900367541bb097f76f9f7d091b4338ab3e0532c555f71abcddde73d",
    "a14677eb822d046c30f2d6faa2e76fd0f74fb11449bee3b1318e5c064c293233",
    None,
    None
  ],
  "1": [
    "16782407396",
    "dca30aa2f445abf2375115dfbb9b13bced6f3a9bff6d80b33075944885b4144a",
    "df4df513157e5ddd6e11267b316068f104407f3edb5b9f6f4b2dd1abb272b148",
    None,
    None
  ],
  "local96": [
    "16777900005",
    "658d768d6bc801e4236104a49c968d7a24e14e146dacf75febaf8877137ee980",
    "8969afe957f1e6a3cf779944835124d09083a4b15ffc1c7cc9723057bdfd5a92",
    "abead0cf93538bc6fc2749b33dccabdaa460aed560691e6b88949c7b977b4cdd",
    [
      91,
      101,
      69,
      74
    ]
  ],
  "local37": [
    "16780984662",
    "4675139786e8f1d3655334d316e05261e9fd4fb4a333109ef7b7a42b581a81bc",
    "7fa54fdc0a1ba75cbb690eac6e3b3db8002c2f143cbee4b7a4670c17b47fb48e",
    "36b35a9721df09fb5b6247ffa32d90a80a502f9545266d9f618e8437fcd0ead1",
    [
      32,
      42,
      48,
      53
    ]
  ]
}

def read(name,item):
    arc,expected,record,claim,domain=item
    target=Path('check-'+name+'.zip')
    for delay in (0,10,25,60):
        time.sleep(delay)
        with target.open('wb') as out:
            status=subprocess.run(['gh','api','/repos/'+os.environ['GITHUB_REPOSITORY']+'/actions/artifacts/'+arc+'/zip'],stdout=out).returncode
        if not status and hashlib.sha256(target.read_bytes()).hexdigest()==expected:break
    else:raise RuntimeError('missing or unexpected archive '+arc)
    with zipfile.ZipFile(target) as z:
        support=z.read('support.json')
        assert hashlib.sha256(support).hexdigest()==record
        if claim:
            data=z.read('chosen.json')
            assert hashlib.sha256(data).hexdigest()==claim
            assert all(side in (0,1) and 0<=t<284 for (side,t),x in json.loads(data))
    rows=json.loads(support)
    keys={(j,k) for j,k,*rest in rows}
    if domain:
        l,r,a,b=domain
        wanted={(j,k) for j in range(l,r) for k in range(a,b)}
    else:
        wanted={(j,k) for j in range(120) if (j//6)%5==int(name) for k in range(102)}
    assert keys==wanted and len(rows)==len(wanted)
    return {(j,k):[level,m,g,d,err,name] for j,k,level,m,g,d,err in rows}

def summary(tag,D):
    prices=Counter(z[0] for z in D.values())
    high=sorted([j,k,z[0],z[5]] for (j,k),z in D.items() if not z[0] or z[0]>74.75)
    uncertain=sorted([j,k,z[5]] for (j,k),z in D.items() if z[4] or z[3]>=.00014)
    data=json.dumps(sorted([[j,k,*z] for (j,k),z in D.items()]),separators=(',',':'),sort_keys=True).encode()
    print(tag,json.dumps(dict(count=len(D),prices=prices,high=high[:125],nhigh=len(high),
        unresolved=uncertain[:75],nbad=len(uncertain),motion=max(z[3] for z in D.values()),
        leaves=sum(z[2]['leaves'] for z in D.values()),sha=hashlib.sha256(data).hexdigest())),flush=True)
    return data

def main():
    complete={}
    for group,item in sources.items():
        if item[-1] is None:
            D=read(group,item)
            assert set(D).isdisjoint(complete)
            complete.update(D)
    summary('ORIGINAL',complete)
    touched=set()
    for key,item in sources.items():
        if item[-1] is not None:
            D=read(key,item)
            assert set(D).isdisjoint(touched)
            touched.update(D)
            common=set(complete)&set(D)
            summary('REMOVED_'+key,{i:complete[i] for i in common}) if common else None
            complete.update({i:D[i] for i in common})
    data=summary('COMBINED',complete)
    Path('merged.json').write_bytes(data)
if __name__=='__main__':main()

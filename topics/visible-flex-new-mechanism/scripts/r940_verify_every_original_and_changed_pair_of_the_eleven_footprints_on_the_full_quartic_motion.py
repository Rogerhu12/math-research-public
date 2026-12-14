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
  "2": [
    "16785167389",
    "4150a57f10b3cb8e882fbc472cd1634388b0c0f8ceb7a1008491afd02013a56f",
    "dcc0d721817ee680d7c0eda88919726aa6f7b4cc1111dc21d1b17033e6fcfb46",
    None,
    None
  ],
  "3": [
    "16790261860",
    "39d186731bb0cd40ee3d62503881eb74869d9b05d6b02e80878adbd3c89f2bf9",
    "95b374ee272c83f5a1f5b69297fb021cad84110559a57875a4c3bcc6ced22f2c",
    None,
    None
  ],
  "4": [
    "16791406583",
    "ca74b901a03655e8e24824e31bfc1bdcad63c0389469d111345088831aa76876",
    "dd9e651b5c7fc1a9353f6fd4a8e9562dfca72a207eb3e5069de1c555022f692a",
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
  ],
  "cross620": [
    "16791486797",
    "d5a1886166e69a104dc8011be5f3e7313c92755b1be9046940a9b9b9928e5bbe",
    "e4bdb5096f4f66b64698001299db8eeb75908506c8bc2ff27c8b029f8f55fa8d",
    "4375333d26aa21640dafc177c63a1c3c4cc954d94f8912e57ea923d48968a502",
    [
      56,
      68,
      69,
      74
    ]
  ],
  "nextSix0": [
    "16790538201",
    "2a9bfa79c8c9e80dbc504067ec82985385c55ab055f8912b68c24e57c61707b8",
    "bd357c426de3c2f448c4aefc1c58cde728eded2372af852d43cade143dcf17c8",
    "359167c5d40321cf9a5aa41f08d579b4dfe7ec2ea7f17781939c8cd02614cf3c",
    [
      101,
      109,
      69,
      74
    ]
  ],
  "nextSix1": [
    "16791088950",
    "5f072c4f697316f5e15939ac987642ff3fc65a437d4085a02449f9bea2d762ab",
    "fe033fb16e0bd3e7d01c617488b648ad7ed59ddaedb987473c2020d0ab3bdc42",
    "4c476515a5753510cb80f933ec8ebd2386f59fac2bb578b69a808c85ac995722",
    [
      104,
      112,
      74,
      79
    ]
  ],
  "cross621": [
    "16789358785",
    "b02e65c602e5edb955d6592e027a3a3683d5bac30b2e7eb1c41baad2f800aeed",
    "23c1d656cc7df64ddee6dad888e181fd2d76605f4de4601275da91a985ff9843",
    "a5bb685c3dc5770de5647bfeccbe77db59dac7f674d63799fb0a10bf2970467c",
    [
      58,
      66,
      48,
      53
    ]
  ],
  "end1180": [
    "16790394875",
    "5a47541a277a9150f3d5f6a93f217043c3fc575f4ec9e776f59ed49d0528f430",
    "dcf24acaf432b19d57889b281dfcd2ac385f17b6a5a3a2f43b07c327a2e9b12e",
    "054659c16484071265a4ed56d599f5df94c48745cd98443f3da2107da66677a4",
    [
      112,
      120,
      76,
      81
    ]
  ],
  "nextSix2": [
    "16792510692",
    "816fac9ed25b50e53dead8de48153048adcc3709a630d85ff12d9e41ffe731af",
    "238d7dd6f43de9832728443f18ccbc72d1942478aac09a5fca0ce33b0827f9b5",
    "15811240606df7a4f5c72811650b0b7047e5e0eb476304b1a26dcc742ea0e144",
    [
      104,
      112,
      48,
      53
    ]
  ],
  "cross622": [
    "16791593981",
    "676780585a251924027c3ce38a68044a061b3837240e7e7336c9130d05c89450",
    "64c11b3bf37ba429eb8e5cbe21b42deca7d7dca6b6e8fbd53a51c35d5173eee3",
    "3d05f5011b03f8ce688853afa9f0052c3abb0eac2088ac58844397b112458980",
    [
      93,
      101,
      48,
      53
    ]
  ],
  "nextSix3": [
    "16792787734",
    "5e925d701cc61a47a5ab4ef0c8cb003237b7a01beb770c3ad56dff845ec9aa85",
    "b9ae92b435cf8d772acc1a288e284235b517555a561573586c16fc5edf163cac",
    "f4fefc935ab85af312c2eba07441f7fa66f268ee7fcc47fe65e7f256b7e57e73",
    [
      102,
      110,
      56,
      61
    ]
  ],
  "nextSix4": [
    "16792423965",
    "373c88d6652696bec78bf1edd26d7b54f13b0ffdf4f2ac4dc13c0cf4bc248662",
    "bb8f4f36102a9a278fd768857a24527e0655469aeb9b53eadc570cc8938913c0",
    "d52d3fffc728d4f0580123a4e38d653b22185decd52f4060e7467142e8af09ce",
    [
      16,
      24,
      58,
      63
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

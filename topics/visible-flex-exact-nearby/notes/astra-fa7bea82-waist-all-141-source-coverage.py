"""Form the full original-column joint radial Gram majorants on all 141 grid jobs, retaining one changed physical trial."""
import argparse
import bisect
from fractions import Fraction as F
import gzip
import hashlib
import importlib.util
import json
from pathlib import Path
import numpy as np

def sha(b):return hashlib.sha256(b).hexdigest()
def canon(v):return (json.dumps(v,sort_keys=True,separators=(',',':'))+'\n').encode()

def main():
    p=argparse.ArgumentParser()
    for n in ('repo','work','grams'):p.add_argument('--'+n,type=Path,required=True)
    p.add_argument('--negative-admission-sha',required=True)
    a=p.parse_args();w=a.work;notes=a.repo/'topics/visible-flex-exact-nearby/notes'
    dpath=notes/'astra-fa7bea82-waist-positive-local-dual.py'
    assert sha(dpath.read_bytes())=='e65a65729137b14f29fcf6df897a288ae009be90370610dd3035a6d9dea9ba1b'
    spec=importlib.util.spec_from_file_location('original_complete_dual',dpath);du=importlib.util.module_from_spec(spec);spec.loader.exec_module(du)
    rates=du.grams(a.repo,a.grams);ends=[x[1] for x in rates]
    names=('17','4','next4','third4-negative','third8-positive')
    hashes=('07143951accee0e1db3ef6280d77b5162eb19c30c401dc6c32a03fd06efdcfaa','71dcf215c47100ab13185b321a78c5e1e114a04572f55b7642ce4e9847e22d73','b1bacd8f47823d0c25e20cf2ff7344d4ee411edaf45c111620e78b69434e4615','feb6738fe17107ad73dd869743c1908949fdef423a5c868df1f841ae1db7ea79','3875addd58b50c239ede85e5c040fa27a3467bfaa3573a7b1dff8bd09a48dd1b')
    jobs={}
    for n,h in zip(names,hashes,strict=True):
        b=(w/('grid-'+n+'-admitted.json')).read_bytes();assert sha(b)==h
        v=json.loads(b)['jobs'];assert not jobs.keys()&v.keys();jobs.update(v)
    prior=(('39-first6-negative','aaf08f129da05649f8f8839bbe6e6e738478f6d5cd307ec11f4cb3cc5c8fef38'),('39-next4-negative','4a6a745b1e280a3c7157fd7f1875e5bfb7a413b09f7742884a4662730775457c'),('39-first10-positive','e3bfc2e8a769e0f29a66c12c0f7f00ffd9c2bef5cca559becc47648e54f5893e'),('39-next19-positive','c1b3e9225d3114be62b07523f52ebbc480c9aa0ae2ec567d76f348be714f6319'))
    def extend(target,name,lock):
        data=(w/('grid-'+name+'-admitted.json')).read_bytes();assert sha(data)==lock
        entries=json.loads(data)['jobs'];assert not target.keys() & entries.keys();target.update(entries)
    for name,h in prior:extend(jobs,name,h)
    assert len(jobs)==76
    # These admissions are independent scientific row/anchor/aggregate checks, beyond the provider transport manifests.
    extra=(('next37-positive','74178bae95996582024d42a0401ed0082c2839d1762e25a5e6e0de53a08cf653'),('final11-positive','615372ca22dc7af5d4d928b60b42d27d2bfd031f77c329a932d82f9d94c4b72c'),('final17-negative',a.negative_admission_sha))
    more={}
    for name,h in extra:extend(more,name,h)
    morehash=[h for _,h in extra]
    assert len(more)==65 and not jobs.keys() & more.keys()
    def coverage(items):
        masks={'negative_state_192':[0]*3073,'positive_state_192':[0]*4655};positive_radial=set()
        for record in items.values():
            side=record['side'];groups=record['terminal']['groups']
            if side=='positive_state_192':
                s,t=groups[0]['range'];assert all(g['range']==[s,t] for g in groups)
                cells=set(range(s,t));assert positive_radial.isdisjoint(cells);positive_radial.update(cells)
            for g in groups:
                s,t=g['range'];b,e=g['columns'];bits=((1<<(e-b))-1)<<b
                for i in range(s,t):
                    assert not masks[side][i]&bits;masks[side][i]|=bits
        return masks,positive_radial
    oldmask,oldrad=coverage(jobs);newmask,newrad=coverage(more)
    def cardinal(rows):return sum(x.bit_count() for x in rows)
    assert sorted([cardinal(x) for x in oldmask.values()])==[184061,244736] and len(oldrad)==2016
    assert oldrad.isdisjoint(newrad) and all(all(not (x&y) for x,y in zip(oldmask[k],newmask[k],strict=True)) for k in oldmask)
    expected_neg=((0,32),(32,40),(256,288),(1536,1568),(3008,3040),(3040,3046))
    excluded={i for s,t in expected_neg for i in range(s,t)}
    assert len(excluded)==142
    old,new=oldmask['negative_state_192'],newmask['negative_state_192']
    assert all(x|y==(0 if i in excluded else (1<<128)-1) for i,(x,y) in enumerate(zip(old,new,strict=True)))
    pp=notes/'astra-fa7bea82-waist-positive-residual.py'
    assert sha(pp.read_bytes())=='50ab093b5aef31cc84f7604f9f29ec38b1ccbcad291d00ba72bc56d942ac7260'
    import ast
    defs=[n for n in ast.parse(pp.read_text()).body if isinstance(n,ast.Assign) and any(isinstance(k,ast.Name) and k.id=='CUTS' for k in n.targets)]
    cuts=ast.literal_eval(defs[0].value);assert len(cuts)==128
    pilots=((256,288,96,128),(1536,1568,0,32),(4384,4416,0,2),(32,40,0,32),(63,64,125,128))
    old,new=oldmask['positive_state_192'],newmask['positive_state_192']
    for i,(x,y) in enumerate(zip(old,new,strict=True)):
        before=sum(1<<j for j,c in enumerate(cuts) if 32<=i<c)
        pilot=sum(((1<<(b-a))-1)<<a for s,t,a,b in pilots if s<=i<t)
        assert (x|y)==(before^pilot) and not (x|y)&pilot and (before&pilot)==pilot
    assert sum((x|y).bit_count() for x,y in zip(old,new,strict=True))==213948
    neg={k:[F(0)]*128 for k in ('raw','mean','joint_root','high97')}
    for job,k in sorted(more.items()):
        if k['side']!='negative_state_192':continue
        log=gzip.decompress((w/'grid-logs'/(job+'.log.gz')).read_bytes())
        assert (len(log),sha(log))==(k['bytes'],k['sha256'])
        tag=b' WAIST_GRID_GROUP '
        received=0
        for line in log.splitlines():
            if tag not in line:continue
            group=json.loads(line.split(tag,1)[1]);q=group['receipt'];term=k['terminal']['groups'][received]
            assert sha(canon(q))==term['sha256'] and group['row_chain']==term['row_chain']
            b,e=q['columns'];assert q['range']==term['range'] and q['columns']==term['columns']
            for key in neg:
                v=q['individual'][key];assert len(v)==e-b
                for j,x in enumerate(v,b):neg[key][j]+=F(x)
            received+=1
        assert received==len(k['terminal']['groups'])
    def ulp(z,bits):return -((-z*(1<<bits))//1)
    cn=F('8.120197')/F('15.85')
    addneg={'raw':[ulp(x,112) for x in neg['raw']],'mean':[ulp(m-(1-cn)*r,112) for m,r in zip(neg['mean'],neg['joint_root'],strict=True)],'high97':[ulp(x,112) for x in neg['high97']]}
    oldarr=gzip.decompress((w/'original-76-modified321-radial.json.gz').read_bytes())
    assert sha(oldarr)=='b37b8202d0b8001704922feb20be627823797f02e1d8c01ec7a87dd570a64ff2'
    original=json.loads(oldarr);assert original['changed']==41085 and original['original_cells']==184061
    oldneg={k:[x+y for x,y in zip(original['negative_old'][k],original['negative_added'][k],strict=True)] for k in addneg}
    rb=(w/'positive-original-radii.json').read_bytes();assert sha(rb)=='a8ea89f6a049a413506e36aa78f9b2066119cec622f80b1fbdc7efa19c39bab0'
    rs=list(map(F,json.loads(rb)));den=1<<80
    D=[0]*128;AJ=np.zeros((128,128),dtype=object);AO=AJ.copy();mask=[0]*4655;nrow=0
    def up(z):return int(-((-z*den)//1))
    am=F(2383968743003,10**13);bm=F(1192029371497,5000000000000)+F(3,32)
    for job,k in sorted(more.items()):
        if k['side']!='positive_state_192':continue
        raw=gzip.decompress((w/'grid-logs'/(job+'.log.gz')).read_bytes())
        assert (len(raw),sha(raw))==(k['bytes'],k['sha256'])
        groups=k['terminal']['groups'];s,t=groups[0]['range'];assert all(g['range']==[s,t] for g in groups)
        v=np.zeros((4,t-s,128),dtype=object);vectors={};scales={}
        for i in range(s,t):
            lo,hi=rs[i:i+2];h=hi-lo;l,r,gH,gL,ell,z=rates[bisect.bisect_right(ends,lo)]
            assert l<=lo<hi<=r
            hi2=min(hi,bm);tent2=0 if hi2<=lo else ((bm-lo)**3-(bm-hi2)**3)/(3*(bm-am)**2)
            scales[i]=(du.sqrt_up(h*gH),du.sqrt_up(h*gL),du.sqrt_up(h),ell,z,du.sqrt_up(h*tent2))
        key=b' WAIST_POSGRID_ROW '
        for line in raw.splitlines():
            if key not in line:continue
            y=json.loads(line.split(key,1)[1]);i=y['cell'];c,e=y['columns'];src=y['source']
            assert s<=i<t and y['r']==list(map(str,rs[i:i+2])) and set(src)=={'high65','low64','mean','tent','whole'}
            bits=((1<<(e-c))-1)<<c;assert not mask[i]&bits;mask[i]|=bits
            buf=vectors.setdefault((c,e),hashlib.sha256());buf.update(canon(y))
            gH,gL,root,ell,z,spsi=scales[i]
            for j,(H,L,M,T,O) in enumerate(zip(*(map(F,src[l]) for l in ('high65','low64','mean','tent','whole')),strict=True),c):
                assert j<e and min(H,L,M,T,O)>=0
                v[:,i-s,j]=[up(gH*H),up(gL*L),up(root*(ell*L+z*M)),up(root*O)]
                D[j]+=up(spsi*T)
        assert {g['row_chain'] for g in groups}=={h.hexdigest() for h in vectors.values()}
        print(job,s,t,flush=True)
        aJ=v[:3].reshape(3*(t-s),128);aO=v[3];AJ+=aJ.T@aJ;AO+=aO.T@aO;nrow+=t-s
    assert nrow==len(newrad) and mask==newmask['positive_state_192']
    G0=original['unmodified'];G1=original['modified']
    ub={'J2':(np.array(G0['J2'],dtype=object)+AJ).tolist(),'O2':(np.array(G0['O2'],dtype=object)+AO).tolist(),'D':[x+y for x,y in zip(G0['D'],D,strict=True)]}
    counts={k:[cardinal(oldmask[k]),cardinal(newmask[k])] for k in oldmask}
    data=canon({'source':sha(Path(__file__).read_bytes()),'admissions':morehash,'base':sha(oldarr),'denominator':den,'original_cells':cardinal(oldmask['positive_state_192'])+cardinal(mask),'changed':41085,'covered':counts,'new_positive_radial':nrow,'unmodified':ub,'modified':G1,'negative_old':oldneg,'negative_added':addneg})
    (w/'complete-141-modified321-radial.json.gz').write_bytes(gzip.compress(data,compresslevel=6,mtime=0))
    print(len(data),sha(data),counts,nrow,flush=True)
if __name__=='__main__':main()

"""Receive original R156 radial dual weights against the signed R200 positive cell residuals."""
import argparse
import bisect
import gzip
import hashlib
import importlib.util
import json
import math
from functools import lru_cache
from fractions import Fraction as F
from pathlib import Path

import numpy as np


def require(ok, why):
    if not ok:
        raise ValueError(why)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def canonical(obj):
    return (json.dumps(obj,sort_keys=True,separators=(',',':'))+'\n').encode()


def load(path, name):
    spec = importlib.util.spec_from_file_location(name,path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def sqrt_up(x):
    scale = 1 << 112
    n = (x.numerator*scale*scale+x.denominator-1)//x.denominator
    r = math.isqrt(n)
    return F(r+(r*r<n),scale)


def grams(repo, work):
    root = repo/'topics/visible-flex-exact-nearby/scripts'
    audit_path = root/'fourfold_codazzi_finite_global_mean_exact_audit.py'
    require(sha(audit_path.read_bytes())=='a75ffd2b99c0e25c45e69e74a2badf8ad3ef52951afc8c6dc8f66a88b4fd3eaf','original whole row and mask identities')
    audit = load(audit_path,'historical_gram_admission')
    require(sha((root/'fourfold_codazzi_free_root_mean_gram.py').read_bytes())=='4f49fe8ee8b24265adfe1dfce2f79523c59e40b2acc18e830b518b38ef75b8a6','original outward profile arithmetic')
    charged = load(root/'fourfold_codazzi_free_root_mean_gram.py','historical_free_root')
    params = audit.PARAMETERS
    # The original full uncompressed bytes, including the integer-key order, were
    # restored from all twelve independently SHA/size-checked MATRIX jobs.
    data = gzip.decompress((work/'positive-grams.jsonl.gz').read_bytes())
    require(len(data)==params['whole_rows_bytes'] and sha(data)==params['whole_rows_sha256'],'whole immutable 4650 MATRIX rows')
    rows=[json.loads(x) for x in data.splitlines()]
    rawmask=(work/'positive-gram-mask.json').read_bytes()
    require(len(rawmask)==params['mask_bytes'] and sha(rawmask)==params['mask_sha256'],'whole original gauge')
    mask = json.loads(rawmask)
    rootlo=F(1191984371497,5000000000000);rootup=F(2383968743003,10**13)
    lo,hi=charged.lo,charged.hi
    lower=lo(F(1,2)+64*(F(rows[0][1])-rootup));upper=hi(F(1,2)+64*(F(rows[0][1])-rootlo))
    wxlo=wxhi=F(0); proof=hashlib.sha256(); rates=[]
    for i,(row,(index,k,_)) in enumerate(zip(rows,mask,strict=True)):
        require(row[0]==i==index and k in (0,1),'whole directed selection')
        l,r=map(F,row[1:3]);width=r-l
        require(l<r and (not rates or rates[-1][1]==l),'actual complete ordered body')
        qa,qb,qd,damping,err,g,h=map(audit.Fhex,row[4+k]['1'])
        qa,qd=max(0,qa),max(0,qd)
        span=F(1,100000)
        for _ in range(40):
            a,b=max(0,lower-span),min(1,upper+span)
            slope=hi(max(qa+(2*qb-damping)*x+qd*x*x for x in (a,b))+err+1)
            nl,nu=lo(lower+width*slope),hi(upper+width*slope)
            if a<=nl<=nu<=b:break
            span*=2
        else:
            raise ValueError('original affine profile failed')
        require(0<=a<=lower<=upper<=b<=1 and g>0 and h>0,'whole true collar radius and positive blocks')
        V=max(0,max(qa+2*qb*x+qd*x*x for x in (a,b)))
        nlo=lo(wxlo+width*k*F(row[3][0]));nhi=hi(wxhi+width*k*F(row[3][1]))
        whi=charged.exp_pair(max(wxhi,nhi))[1]
        # Exact majorant of completed-square three-block dual. Keep the direct low term separate.
        rates.append((l,r,whi*F(81,64)/h,whi*F(81,64)/g,
                      F(9,8)*sqrt_up(whi*V/g),b*sqrt_up(whi)))
        proof.update((json.dumps([i,k,int(slope*charged.S),str(a),str(b)])+'\n').encode())
        lower,upper,wxlo,wxhi=nl,nu,nlo,nhi
    require(len(rates)==4650 and rates[0][0]==F(1192029371497,5000000000000) and rates[-1][1]==F(25,8)
            and proof.hexdigest()=='49c32a5297388b21821854e978135db2b2688c37c63681a6c5f9d0ab68d6a4a9',
            'whole original R156 free mean and energy trajectory')
    return rates


def integrate(rates, index, work, files, radii, cuts):
    from collections import defaultdict
    widths=[s[1] for s in rates]
    bmax=F(1192029371497,5000000000000)+F(3,32); amax=F(2383968743003,10**13)
    seen=set();ends={};n=0; led=defaultdict(lambda:[F(0)]*128)
    rec=[]
    @lru_cache(maxsize=None)
    def anchors(i,j,k):
        if str(i) not in index:
            return None
        p=work/'anchors/positive_state_192'/(str(i)+'.bin')
        raw=p.read_bytes()
        require(len(raw)==385*128*8 and sha(raw)==index[str(i)],'original signed R200 anchor')
        return sha(np.frombuffer(raw,dtype='<f8').reshape(385,128)[:,j:k].tobytes())
    for f in files:
        j0=j1=first=prev=None
        dig=hashlib.sha256();total=0
        with f.open('rb') as fp:
            for data in fp:
                dig.update(data);total+=len(data)
                row=json.loads(data)
                require(data==canonical(row),'canonical signed positive row')
                i=row['cell'];a,b=row['columns'];l,r=map(F,row['r'])
                require(0<=a<b<=128 and 32<=i<4655 and not row['collar'] and l<r,'new positive body source')
                require((l,r)==(radii[i],radii[i+1]) and all(i<cut for cut in cuts[a:b]),'original selected radius and covered R235 prefix')
                if first is None:
                    first=i;j0,j1=a,b
                    require(anchors(i,a,b)==row['left_sha'],'genuine starting seam')
                require((a,b)==(j0,j1) and (prev is None or i==prev+1),'one consecutive column strip')
                for idx,key,rv in [(i,'left_sha',l),(i+1,'right_sha',r)]:
                    item=(idx,a,b);v=(row[key],rv)
                    require((item not in ends or ends[item]==v) and (anchors(idx,a,b) in (None,row[key])),
                            'authentic endpoint, exact radius and adjacent group identity')
                    ends[item]=v
                require(all((i,c) not in seen for c in range(a,b)),'disjoint signed sources')
                seen.update((i,c) for c in range(a,b))
                k=bisect.bisect_right(widths,l)
                require(0<=k<len(rates) and rates[k][0]<=l<r<=rates[k][1],'original R200 cell lies in actual MATRIX body row')
                _,_,gh,gl,ls,zs=rates[k]
                # Radial cell RMS is certified even when the tent endpoint falls inside.
                active=min(r,bmax)
                psi2=F(0) if active<=l else ((bmax-l)**3-(bmax-active)**3)/(3*(bmax-amax)**2)
                dscale=sqrt_up((r-l)*psi2)
                source={t:list(map(F,v)) for t,v in row['source'].items()}
                require(set(source)=={'low64','high65','mean','tent','whole'}
                        and all(len(v)==b-a and all(x>=0 for x in v) for v in source.values()),'five full source bands')
                for j in range(a,b):
                    high,low,mean,tent,whole=[source[t][j-a] for t in ('high65','low64','mean','tent','whole')]
                    led['J2'][j]+=(r-l)*(gh*high**2+gl*low**2+(ls*low+zs*mean)**2)
                    led['D'][j]+=dscale*tent
                    led['ordinary2'][j]+=(r-l)*whole**2
                n+=1;prev=i
        require(first is not None and anchors(prev+1,j0,j1)==ends[(prev+1,j0,j1)][0],'complete true final seam')
        rec.append([first,prev+1,j0,j1,total,dig.hexdigest()])
    return n,len(seen),led,rec


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--repo',required=True,type=Path);parser.add_argument('--work',required=True,type=Path)
    parser.add_argument('--gram-dir',required=True,type=Path)
    parser.add_argument('--out',required=True,type=Path);parser.add_argument('rows',type=Path,nargs='+')
    args=parser.parse_args()
    rates=grams(args.repo,args.gram_dir)
    notes=Path(__file__).parent
    index_bytes=(args.work/'anchors/index.json').read_bytes()
    require(len(index_bytes)==63274 and sha(index_bytes)=='428acc5dc34e27467f6ddce8d943d0de766538e61924a3e8096aa1f2dc89980f','complete original R200 array index')
    index=json.loads(index_bytes)['positive_state_192']
    proposed=notes/'astra-fa7bea82-waist-positive-residual.py'
    require(sha(proposed.read_bytes())=='50ab093b5aef31cc84f7604f9f29ec38b1ccbcad291d00ba72bc56d942ac7260','same R235 cut vector and original science')
    cuts=load(proposed,'cuts').CUTS
    require(sha(canonical(cuts))=='2295e081b38f8dd55ab5eabb85bbc5d9d2023e0399b20b64935068eb02507e29','all 128 prescribed R235 cuts')
    radial_file=args.work/'positive-original-radii.json'
    if radial_file.exists():
        radial=radial_file.read_bytes()
    else:
        ramp=load(notes/'astra-fa7bea82-waist-positive-ramp.py','ramp')
        restore=load(notes/'astra-fa7bea82-waist-restore-inputs.py','restore')
        radial=canonical(list(map(str,ramp.radii(args.repo,args.work,restore))))
    require(len(radial)==164950 and sha(radial)=='a8ea89f6a049a413506e36aa78f9b2066119cec622f80b1fbdc7efa19c39bab0','complete original 4656 positive radial endpoints')
    n,ncol,x,rec=integrate(rates,index,args.work,args.rows,list(map(F,json.loads(radial))),cuts)
    weak=[min(F('3.877496')*sqrt_up(j)+d,F('19.464492')*sqrt_up(o))
          for j,d,o in zip(x['J2'],x['D'],x['ordinary2'])]
    grp=[sqrt_up(sum(v*v for v in weak[a:b])) for a,b in ((0,96),(96,128))]
    obj={'source':sha(Path(__file__).read_bytes()),'row_streams':rec,'radial_rows':n,'column_cells':ncol,
         'weak_groups':list(map(str,grp)),'raw_groups':[str(F('7.83')/F('.73524916')*g) for g in grp],
         'each_mean_groups':[str(F('8.120197')*g) for g in grp]}
    blob=canonical(obj);args.out.write_bytes(blob)
    print(len(blob),sha(blob),flush=True)


if __name__=='__main__':
    main()

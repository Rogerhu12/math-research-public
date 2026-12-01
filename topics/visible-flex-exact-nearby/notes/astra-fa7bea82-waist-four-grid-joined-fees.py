"""Receive the genuine four-column positive sources on their disjoint macrocells."""
import argparse,bisect,gzip,hashlib,importlib.util,itertools,json
from fractions import Fraction as F
from pathlib import Path

def sha(b):return hashlib.sha256(b).hexdigest()
def canon(x):return (json.dumps(x,sort_keys=True,separators=(',',':'))+'\n').encode()
def module(p):
    s=importlib.util.spec_from_file_location('signed_local_dual',p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m

def main():
    p=argparse.ArgumentParser()
    for n in ('repo','work','grams','out'):p.add_argument('--'+n,type=Path,required=True)
    p.add_argument('--blocks',nargs=2,type=int,action='append',required=True);a=p.parse_args()
    notes=Path(__file__).parent;work=a.work;dir=work/'four-grid'
    helper=notes/'astra-fa7bea82-waist-positive-local-dual.py'
    assert sha(helper.read_bytes())=='e65a65729137b14f29fcf6df897a288ae009be90370610dd3035a6d9dea9ba1b'
    dual=module(helper);rt=dual.sqrt_up
    rates=dual.grams(a.repo,a.grams);ends=[v[1] for v in rates]
    rb=(work/'positive-original-radii.json').read_bytes()
    assert len(rb)==164950 and sha(rb)=='a8ea89f6a049a413506e36aa78f9b2066119cec622f80b1fbdc7efa19c39bab0'
    radii=list(map(F,json.loads(rb)));qraw=(notes/'astra-fa7bea82-waist-four-grid-directions.json').read_bytes()
    assert sha(qraw)=='adc3f8ed995eac3a2da7ffc73dc2befc68867e15567086723b878ac5d286b357'
    seed=json.loads(qraw);Q=[[F(x,seed['denominator']) for x in r] for r in seed['Q']]
    calib=(work/'grid-four-directions.json').read_bytes();assert sha(calib)=='f4a5d7bcf7a3cef04744b156b037b6e8f28b6c69d079bbe71f8b057d3673430f'
    f=json.loads(calib);rowbound=list(map(F,f['retained_coordinates']))
    masks=set();new={};rec={}
    supplier=notes/'astra-fa7bea82-waist-four-grid-positive-bands.py'
    for s,t in a.blocks:
        path=dir/f'positive-{s}-{t}.jsonl';src=supplier
        if (dir/f'continued-{s}-{t}.receipt.json').is_file():
            path=dir/f'continued-{s}-{t}.jsonl';src=notes/'astra-fa7bea82-waist-four-grid-positive-resume.py'
        bb=path.read_bytes();rr=path.with_suffix('.receipt.json').read_bytes();r=json.loads(rr)
        assert r['range']==[s,t] and r['source']==sha(src.read_bytes()) and r['directions']==sha(qraw)
        assert r['rows']==sha(bb) and r['bytes']==len(bb) and r['radial']==list(map(str,(radii[s],radii[t])))
        chain=r['midpoint_ends'][0];lines=bb.splitlines(keepends=True);assert len(lines)==t-s
        for i,line in enumerate(lines,s):
            z=json.loads(line);assert z['cell']==i and z['r']==list(map(str,radii[i:i+2])) and i not in new
            assert canon(z)==line and z['left']==chain;chain=z['right']
            new[i]=z['bands']
        assert chain==r['midpoint_ends'][1];rec[f'{s}:{t}']=[sha(rr),sha(bb)]
    def accum(sums,i,vals,first):
        l,r=radii[i:i+2];k=bisect.bisect_right(ends,l);lr,hr,gh,gl,ls,zs=rates[k]
        assert lr<=l<r<=hr;amax=F(2383968743003,10**13);bmax=F(1192029371497,5000000000000)+F(3,32)
        active=min(r,bmax);psi2=0 if active<=l else ((bmax-l)**3-(bmax-active)**3)/(3*(bmax-amax)**2)
        scale=rt((r-l)*psi2);names=('high65','low64','mean','tent','whole')
        assert set(vals)==set(names)
        for j,(h,v,m,tt,o) in enumerate(zip(*(map(F,vals[k]) for k in names),strict=True),first):
            assert min(h,v,m,tt,o)>=0
            sums[j][0]+=(r-l)*(gh*h*h+gl*v*v+(ls*v+zs*m)**2);sums[j][1]+=scale*tt;sums[j][2]+=(r-l)*o*o
    inc=[[F(0)]*3 for _ in range(4)]
    for i,z in sorted(new.items()):accum(inc,i,z,0)
    old=[[F(0)]*3 for _ in range(128)];remaining=[[F(0)]*3 for _ in range(128)]
    count=0
    for path,h in [('grid-17-admitted.json','07143951accee0e1db3ef6280d77b5162eb19c30c401dc6c32a03fd06efdcfaa'),('grid-4-admitted.json','71dcf215c47100ab13185b321a78c5e1e114a04572f55b7642ce4e9847e22d73'),('grid-next4-admitted.json','b1bacd8f47823d0c25e20cf2ff7344d4ee411edaf45c111620e78b69434e4615')]:
        data=(work/path).read_bytes();assert sha(data)==h
        for job,info in json.loads(data)['jobs'].items():
            if info['side']!='positive_state_192':continue
            gz=work/'grid-logs'/(job+'.log.gz');data=gzip.decompress(gz.read_bytes()) if gz.is_file() else (work/'grid-logs'/(job+'.log')).read_bytes()
            assert len(data)==info['bytes'] and sha(data)==info['sha256']
            for line in data.splitlines():
                if b' WAIST_POSGRID_ROW ' not in line:continue
                z=json.loads(line.split(b' WAIST_POSGRID_ROW ',1)[1]);i=z['cell'];j0,j1=z['columns']
                assert z['r']==list(map(str,radii[i:i+2]));count+=j1-j0
                if i in new:
                    newcells={(i,j) for j in range(j0,j1)};assert not(newcells&masks);masks|=newcells
                accum(old if i in new else remaining,i,z['source'],j0)
    assert count==39677 and all((i,j) in masks or not any(Q[j]) for i in new for j in range(128))
    def mixed(q,d,o):return min(F('3.877496')*rt(q)+d,F('19.464492')*rt(o))
    def fall(table,k):
        return [sum(abs(Q[j][k])*(rt(v[q]) if q!=1 else v[q]) for j,v in enumerate(table)) for q in range(3)]
    local=[];oldlocal=[];full=[]
    for k,(j2,dd,o2) in enumerate(inc):
        J,D,O=fall(remaining,k)
        ox,od,oo=fall(old,k);oldlocal.append(mixed(ox*ox,od,oo*oo))
        local.append(mixed(j2,dd,o2));full.append(mixed(j2+J*J,dd+D,o2+O*O))
    gr=(dir/'signed-gram.json').read_bytes()
    assert len(gr)==2792 and sha(gr)=='d00282c26934baf5a67d2e7364cf3bd934e3bbc52eb17b9489f7d1eba2f4fbb9'
    gram=json.loads(gr)
    assert gram['directions']==sha(qraw) and gram['denominator']==1<<80
    def linear(w):
        def signed(key):
            hi=F(0);g=gram['blocks'][key]
            for sign in itertools.product((-1,1),repeat=4):
                val=sum(sign[i]*sign[j]*w[i]*w[j]*g[i][j][int(sign[i]==sign[j])] for i in range(4) for j in range(4))
                hi=max(hi,val/gram['denominator'])
            return rt(hi)
        e=F('1.335')/4;delta=F('1e-18');n=rt(sum(q*q for q in w))*F('1.00002')
        eps=n*(F('1.02')*delta+60000*F('2e-13'))
        assert F('.99146')**2<F('.983')
        chart=lambda k:(F('.0000111')+F('1.017')*F('.000000246')*(4*k))/F('.99146')
        tail=(signed('T')+n*delta)*(chart(96)+e*chart(90)+rt(F('1.017'))*F('.006214'))
        return min(sum(x*y for x,y in zip(w,rowbound)),(signed('B')+eps+e*(signed('B90')+eps)+tail)/F('.73524916'))
    weak=F(f['complement']['weak'])+linear(full)
    raw=F('.002352991')+F('7.83')/F('.73524916')*weak
    mean=F('.003821755')+F('8.120197')*weak
    result={'new_retained_per_axis':list(map(str,local)),'old_comparison_per_axis':list(map(str,oldlocal)),
       'complete_retained_per_axis':list(map(str,full)),'new_local_weak':str(linear(local)),
       'old_local_weak':str(linear(oldlocal)),'complete_weak':str(weak),'all25_raw':str(raw),'all25_each_mean':str(mean)}
    o=canon({'source':sha(Path(__file__).read_bytes()),'calibration':sha(calib),'blocks':rec,'signed_gram':sha(gr),'paid_physical_column_cells':len(masks),'complete_original_positive_column_cells':count,'results':result})
    a.out.write_bytes(o);print('weak(local new, comparison), all25(raw,mean)',*[float(v) for v in (linear(local),linear(oldlocal),raw,mean)],flush=True);print(len(o),sha(o))
if __name__=='__main__':main()

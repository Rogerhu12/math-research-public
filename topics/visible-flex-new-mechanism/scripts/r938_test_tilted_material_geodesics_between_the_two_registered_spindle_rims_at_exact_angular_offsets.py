"""Directed full-frame and displacement comparison along Clairaut rays ending on original rim labels."""
import argparse
from fractions import Fraction as F
from itertools import product
import hashlib
import json
from pathlib import Path
import time
import traceback
import numpy as np
from flint import arb,ctx
import r938_compare_the_two_registered_spindle_rims_on_every_meridian_of_the_103_coefficient_radius as mer

ar=mer.ar


def enclose_cells(runs,n):
    out=[]
    for _,ds,p,acc,island,known in runs:
        for pp,cc in zip(mer.hard.data.divide(p,n),mer.hard.data.divide(acc,n),strict=True):
            P=mer.hull(pp)
            if not P>0:raise ValueError('Nonpositive Bernstein radius')
            out.append((ar(ds/n),P,-mer.hull(cc)/P,island))
    return out


def solve_shift(rows,offset,count,upper,iters):
    # On c>=0, c/(p sqrt(p^2-c^2)) increases in c and decreases in p.
    # Each side of the inverse uses one monotone endpoint of the integral enclosure.
    target=2*arb.pi()*abs(offset)/count
    def integral(q):
        c=ar(q)
        return sum(ds*c/(p*(p*p-c*c).sqrt()) for ds,p,_,_ in rows)
    if not integral(upper)>target:
        return None
    def bisect(which):
        l=F(0);h=upper
        for _ in range(iters):
            m=(l+h)/2;v=integral(m)
            if (v<target if which=='lower' else not v>target):l=m
            else:h=m
        return l if which=='lower' else h
    l=bisect('lower');h=bisect('upper')
    if not integral(l)<target or not integral(h)>target:raise ValueError('Failed signed arrival bracket')
    c=ar(l).union(ar(h))
    return (c if offset>0 else -c),dict(positive_bracket=[str(l),str(h)],target_absolute=str(target),
        arrival_at_bracket=[str(integral(l)),str(integral(h))])


def tilted_ports(ports,offset,c,pv):
    result=[]
    for end,((raw,qs,wind),(p,v)) in enumerate(zip(ports,pv,strict=True)):
        d=c/ar(p);mu=(1-d*d).sqrt()
        if not mu>0:raise ValueError('Transversality at a hard rim failed')
        ch=((1+mu)/2).sqrt();sh=d/(2*ch)
        Z=np.array([[mu,d,0],[-d,mu,0],[0,0,1]],dtype=object)
        b=[];lifts=[];n=len(raw)
        for i in range(n):
            wrap,j=divmod(i+end*offset,n)
            X,F0=raw[j];x,y,z,w=qs[j];b.append((X,F0@Z))
            q=(ch*x-sh*y,ch*y+sh*x,ch*z-sh*w,ch*w+sh*z)
            lifts.append(np.array(q,dtype=object)*(wind if wrap%2 else 1))
        result.append((b,lifts,wind))
    return result


def main():
    ap=argparse.ArgumentParser()
    for key in ('config','out','parent'):ap.add_argument('--'+key,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());op=cfg['operator']
    out=args.out;out.mkdir(exist_ok=True,parents=True);start=time.perf_counter_ns()
    doc=dict(status='enter',old_meridians_repeated=0,old_PDE=0,old_LP=0,stages=[])
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-start
        tmp=out/'summary.tmp';tmp.write_text(json.dumps(doc,allow_nan=False)+'\n');tmp.replace(out/'summary.json')
    save()
    try:
        ctx.prec=op['precision'];files=[]
        for pin in cfg['files']:
            f=args.parent/pin.get('as_name',pin['name'])
            with f.open('rb') as h:
                if f.stat().st_size!=pin['bytes'] or hashlib.file_digest(h,'sha256').hexdigest()!=pin['sha256']:
                    raise ValueError('Changed fixed operand '+pin['name'])
            files.append(f)
        with np.load(files[0],allow_pickle=False) as z:
            u=z['material_u'].copy();left=mer.asarrays(z['full_shoulder_nine'])
        with np.load(files[1],allow_pickle=False) as z:
            ref=json.loads(str(z['rational_radius_definition']));H=F.from_float(float(z['height']))
        with np.load(files[2],allow_pickle=False) as z:
            right=mer.asarrays(z['nine'])
            if not np.array_equal(u,z['u']):raise ValueError('Incompatible hard-rim labels')
        if len(u)!=512 or max(abs(u-2*np.pi*np.arange(len(u))/len(u)))>2e-12:
            raise ValueError('Angular register is not the original 512 labels')
        pv=[(F(ref[k]),F(ref[v])) for k,v in [('p0','v0'),('p1','v1')]]
        runs=mer.segments(ref);ports=mer.prepare([left,right],u);B=5/ar(H)
        positive={}
        for _,d,p,a,j,_ in runs:
            if j>=0:positive[j]=positive.get(j,F(0))+d
        ids=sorted(positive,key=lambda j:-positive[j])[:op['island_count']]
        cases=[dict(zip(ids,sg,strict=True)) for sg in product((-1,1),repeat=len(ids))]
        patterns=[('relaxed',{})]+[('islands_'+''.join('p' if k==1 else 'm' for k in sg.values()),sg) for sg in cases]
        doc.update(fixed_rim_windings=[int(i[2]) for i in ports],material_radius_sha256=hashlib.sha256(
            json.dumps(ref,sort_keys=True).encode()).hexdigest(),B=str(B),pole_height=str(H),
            total_positive_components=len(positive),tested_positive_components=ids,
            sizes_of_positive_components={j:str(v) for j,v in positive.items()},
            scope='Directed comparison of the specified two dyadic rim position and frame traces with the exact fixed metric on every chosen tilted geodesic. Ends are the original labels. The unknown global Spin sign and the unrestricted interior shape signs are common to every slope. True donor error transfer is separate.');save()
        for n in op['subdivision']:
            rows=enclose_cells(runs,n);upper=F(999,1000)*min(min(p) for _,ds,p,acc,j,sg in runs)
            st=dict(per_span=n,radial_cells=len(rows),offsets=[]);doc['stages'].append(st);save()
            rejected={name:{sg:[] for sg in ('plus','minus')} for name,_ in patterns}
            for k in op['steps']:
                if k==0:raise ValueError('Zero-slope meridian already evaluated')
                pair=solve_shift(rows,k,len(u),upper,op['bisections'])
                if pair is None:st['offsets'].append(dict(steps=k,unbracketed=True));save();continue
                c,cert=pair;tilt=tilted_ports(ports,k,c,pv)
                dt=[(ds/(1-(c/p)**2).sqrt(),K,j,0) for ds,p,K,j in rows]
                t=dict(steps=k,slope_interval=str(c),bracket=cert,cases=[]);st['offsets'].append(t)
                for name,signs in patterns:
                    rr=mer.reference(dt,B,signs)
                    read=mer.compare_directed(rr,tilt,u,pv,B)
                    peaks=read['maxima_of_certified_point_excess'];failure={}
                    for sign in ('plus','minus'):
                        bad=any(arb(peaks[tag]['interval'][0])>0 for tag in ('frame_and_chord','chord_minus_length',sign))
                        bad=bool(bad or ports[0][2]!=ports[1][2])
                        failure[sign]=bad
                        if bad:rejected[name][sign].append(k)
                    t['cases'].append(dict(name=name,signs=signs,rejections=failure,**read));save()
            st['excluded_offsets_by_common_choice']=rejected
            covered=any('cases' in t for t in st['offsets'])
            st['all_global_choices_excluded']=bool(covered and all(rejected[name][sg] for name,signs in patterns
                if name!='relaxed' for sg in ('plus','minus')))
            save()
        doc['status']='tilted_rims_compared';save()
    except Exception as exc:
        doc.update(status='failed',error=repr(exc),traceback=traceback.format_exc());save();raise

if __name__=='__main__':main()

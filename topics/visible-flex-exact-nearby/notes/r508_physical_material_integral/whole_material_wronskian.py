"""Partition the full material interval, reusing exact published panel bounds."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball,Scalar,root_table
from r508_material_taylor import Taylor
from r508_material_field import centered,radial_fields
from r518_pointwise_root_body import root_only
from verified_material_wave_panels import ScalarAngular,WaveAngular,price_cell

def enclosures(d):
    return [Ball.endpoints(*x) for x in d]

def upper(x):
    return float(np.nextafter(x.c+x.r,np.inf))

def lower(x):
    return float(np.nextafter(x.c-x.r,-np.inf))

def germ_values(row,side,left,right):
    root=Ball.endpoints(*row['root']);s=1-2*side
    t=centered(left,right,root)*s
    if upper(t.rng())>.0000200000001:raise ValueError('missing valid root Taylor coverage')
    pt=root_only(row,side)
    def field(name):
        a=enclosures(pt[name]);d=enclosures(row[name])
        return (Taylor.const(d[2])*t+a[1])*t+a[0]
    return field('u'),field('k'),None,field('w')

def interiors(xs,a,b):
    return xs[np.searchsorted(xs,a,'right'):np.searchsorted(xs,b,'left')]

def full_part(data,wave,pilot,side,m,N,part,parts,bubbles=None):
    if N<=2*(m+488):raise ValueError('angular grid too short')
    Z=Scalar(data/'meta.json',data/'jets.bin');cs=root_table(N);A=ScalarAngular(Z,N,cs)
    if bubbles is None:
        T=WaveAngular(wave,m,N,cs);bubble_hash=None
    else:
        from quartic_material_wave import BubbleWave
        T=BubbleWave(wave,m,N,cs,bubbles)
        with bubbles.open('rb') as fp:bubble_hash=hashlib.file_digest(fp,'sha256').hexdigest()
    nr=len(T.time)-1
    info=json.loads(pilot.read_text())['observations'][3+side]
    waveform=hashlib.sha256(wave.read_bytes()).hexdigest()
    same_trial=(bubbles is None and waveform==info['sha256'])
    mpath=data/'metric.ndjson'
    if hashlib.sha256(mpath.read_bytes()).hexdigest()!=info['materialMetricHash']:raise ValueError('wrong directed metric')
    rows=[json.loads(s) for s in mpath.read_text().splitlines()]
    rl=np.array([v['l'] for v in rows]);rr=np.array([v['r'] for v in rows])
    if not np.all(rl[1:]==rr[:-1]):raise ValueError('gap in metric cells')
    roots=json.loads((data/'roots.json').read_text())
    refs={tuple(row['interval']):row['upper'] for row in info['rows']} if same_trial else {}
    top=0.;where=None;total=0.;srough=0.;sroot=0.;nrough=0.;nroot=0.;real_intervals=0;used=0
    start=nr*part//parts;end=nr*(part+1)//parts
    if not (0<=start<end<=nr):raise ValueError('invalid range')
    switchlo=5.45176731631272;switchhi=5.45176731631274
    # The true transfer point is the south join plus the dyadic lower approximation to .82 in R500.
    for j in range(start,end):
        aa=float(T.time[j]);bb=float(T.time[j+1]);a=aa;b=bb
        if j==0:a=min(a,roots[0]['root'][0])
        if j+1==nr:b=max(b,roots[1]['root'][1])
        known=refs.get((a,b))
        points=sorted(set([a,b]+list(interiors(Z.times,a,b))+list(interiors(rl,a,b))+
                   [x for x in (rl[0],rr[-1],5.05,6.,switchlo,switchhi) if a<x<b]))
        for l,r in zip(points,points[1:]):
            i=int(np.searchsorted(Z.times,l,'right')-1)
            if r>Z.times[i+1]:raise ValueError('uncut scalar cell')
            ri=int(np.searchsorted(rl,l,'right')-1)
            near=0 if r<=rl[0] else (1 if l>=rr[-1] else None)
            if near is None:
                if not (0<=ri<len(rows) and rl[ri]<=l and r<=rr[ri]):raise ValueError('uncut or unknown metric cell')
                met=radial_fields(rows[ri],l,r)
            else:
                met=germ_values(roots[near],near,l,r)
            kap=(-met[1]).rng();mx=max(0.,upper(kap));mn=lower(kap)
            val=known
            if val is None:
                reg='before' if r<=5.05 else 'after' if l>=6. else 'inside'
                val=price_cell(A,T,i,j,None,l,r,reg,metric_values=met)
            else:
                used+=1
            if not (0<=val<1e50):raise ValueError('nonfinite defect')
            if val>top:top=val;where=[j,l,r]
            width=Ball(r)-Ball(l)
            def inc(a,b):
                return upper(Ball(a)+b)
            plain=Ball(val)*width
            total=inc(total,plain)
            if l<switchhi:
                # Separate displacement and momentum source weights near the true southern simple root.
                if mn>0:
                    invwidth=width/Ball(mn).sqrt()
                else:
                    truewidth=Ball(r)-Ball(roots[0]['root'][0])
                    if upper(truewidth)>.0000200000001:raise ValueError('unresolved interior curvature sign')
                    c=lower(Ball.endpoints(*roots[0]['kap'][0]))
                    if c<=0:raise ValueError('missing positive root slope')
                    # The integral of (tau-root)^(-1/2) on any interval of width d is at most 2 sqrt(d).
                    invwidth=2*(width/Ball(c)).sqrt()
                sroot=inc(sroot,Ball(val)*(invwidth+width))
                gain=Ball(mx).sqrt() if mx>0 else Ball(0.)
                srough=inc(srough,plain*(1+gain))
            if r>switchlo:
                gain=Ball(mx).sqrt() if mx>0 else Ball(0.)
                nrough=inc(nrough,plain*(1+gain))
                if mn>0:
                    north_inv=width/Ball(mn).sqrt()
                else:
                    truewidth=Ball(roots[1]['root'][1])-Ball(l)
                    if upper(truewidth)>.0000200000001:raise ValueError('unresolved northern curvature sign')
                    c=lower(Ball.endpoints(*roots[1]['kap'][0]))
                    if c<=0:raise ValueError('missing positive northern root slope')
                    north_inv=2*(width/Ball(c)).sqrt()
                nroot=inc(nroot,Ball(val)*(north_inv+width))
            real_intervals+=1
        if (j-start+1)%400==0:
            print(json.dumps(dict(progress=j+1,part=part,side=side,currentPeak=top)),flush=True)
    result=dict(side=side,part=part,parts=parts,cut=m,nodes=N,hash=waveform,steps=nr,
                indices=[start,end],times=[float(T.time[start]),float(T.time[end])],
                subcells=real_intervals,reusedCertifiedSubcells=used,peak=top,peakAt=where,
                integral=total,southReciprocal=sroot,southSqrt=srough,northSqrt=nrough,northReciprocal=nroot)

    if bubble_hash is not None:result['bubbleHash']=bubble_hash
    return result

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('data',type=Path);p.add_argument('wave',type=Path)
    p.add_argument('pilot',type=Path);p.add_argument('out',type=Path);p.add_argument('--side',type=int,required=True)
    p.add_argument('--part',type=int,required=True);p.add_argument('--parts',type=int,required=True)
    p.add_argument('--cut',type=int,default=268);p.add_argument('--nodes',type=int,default=2048)
    p.add_argument('--bubbles',type=Path)
    a=p.parse_args();q=full_part(a.data,a.wave,a.pilot,a.side,a.cut,a.nodes,a.part,a.parts,a.bubbles)
    a.out.write_text(json.dumps(q,indent=2)+'\n');print(json.dumps(q),flush=True)

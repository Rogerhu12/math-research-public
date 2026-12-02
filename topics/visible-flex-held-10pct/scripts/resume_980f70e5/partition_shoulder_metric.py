"""Checkpoint the original auxiliary-metric proof by spans. Outside the analytic lift its contribution is exactly zero."""
import argparse
from fractions import Fraction as Q
import hashlib
import inspect
import json
from pathlib import Path
import sys
import time
import numpy as np

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
sys.path.extend([str(ROOT/'resume_a1252693/twofold'),str(ROOT/'resume_605683e0/regular_prefix')])
import analytic_center_metric as center_engine
import interval_metric as metric


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def save(path,value):
    tmp=path.with_suffix('.new')
    tmp.write_text(json.dumps(value,indent=2,allow_nan=False)+'\n')
    tmp.replace(path)


def literal_loop():
    """Use the original span code verbatim, making the range of its outermost loop explicit."""
    src=inspect.getsource(metric.main)
    start=src.index('    maximum=Q(0);raw_max=Q(0)')
    end=src.index('    args.out.write_text',start)
    body=src[start:end]
    original='for i in range(len(knots)-1):'
    assert body.count(original)==1
    body=body.replace(original,'for i in range(first_span, stop_span):')
    body=body.replace('threshold=args.threshold','threshold=threshold_value')
    # For an exterior segment the center contribution has empty support by direct range validation.
    # The scalar placeholders are multiplied only in the conditional's inactive branch.
    source='def check(data,knots,end,warp,width,center,center_s,center_psi,threshold_value,first_span,stop_span):\n    started=time.monotonic()\n'+body+'    return out\n'
    space=vars(metric).copy();exec(compile(source,str(Path(metric.__file__))+':original-span-loop','exec'),space)
    return space['check']


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('data','work'):
        p.add_argument('--'+name,type=Path,required=True)
    p.add_argument('--stage',choices=['center','outer','inner','finish'],required=True)
    p.add_argument('--center',type=Path);p.add_argument('--out',type=Path)
    p.add_argument('--block',type=int,default=32)
    args=p.parse_args();assert 1<=args.block<=100
    args.work.mkdir(exist_ok=True,parents=True);threshold=Q(8,10**7)
    with np.load(args.data) as z:
        data={k:z[k] for k in z.files}
    knots=data['knots'];n=len(knots)-1;end,warp,width=map(metric.frac,(data['physical_end'],data['chart_warp'],data['lift_width']))
    assert np.all(np.diff(knots)>0) and data['jets'].shape[2]==n+1 and data['radius_jets'].shape==(3,1,n+1)
    assert abs(warp)<1 and abs(float(knots[-1])-float(end))<=8*np.spacing(max(1.,abs(float(end)))) and data['chart_Epp']==0
    tensor=sha(args.data)
    sources=dict(tensor=tensor,partitions=sha(Path(__file__)),original_radial=sha(Path(metric.__file__)),
                 original_center=sha(Path(center_engine.__file__)))
    first_outer=next(i for i,k in enumerate(knots) if Q(k)>=width)
    cpath=args.work/'center-binding.json'
    if args.stage=='center':
        if args.center:
            # The source's --center-only entry returns the raw result for exactly this command.
            raw=json.loads(args.center.read_bytes())
        else:
            raw=center_engine.AnalyticCenter(data,512).certify()
        assert raw['quarter_boxes']==raw['validated_inverse_brackets']==512 and raw['inverse_rouche_margin_lower']>0
        assert np.asarray(raw['full_circle_norms']).shape==(2,3)
        save(cpath,dict(sources=sources,center=raw,external_center_sha256=sha(args.center) if args.center else None))
        return
    csha=None;center=None;center_s=None;center_psi=None
    if args.stage!='outer':
        binding=json.loads(cpath.read_bytes());assert binding['sources']==sources;center=binding['center'];csha=sha(cpath)
        norms=[list(map(metric.frac,row)) for row in center['full_circle_norms']]
        center_s=sum(a*b for a,b in zip([Q(15,8)/width,Q(2),width/4],norms[0]))
        center_psi=sum(a*b for a,b in zip([Q(1),Q(2,5)*width,width**2/20],norms[1]))
    stages={'inner':(0,first_outer),'outer':(first_outer,n)}
    if args.stage in stages:
        first,stop=stages[args.stage]
        if args.stage=='outer':
            assert all(metric.frac(k)>=width for k in knots[first:])
        check=literal_loop()
        for a in range(first,stop,args.block):
            b=min(stop,a+args.block);part=args.work/f'spans-{a:04d}-{b:04d}.json'
            if part.exists():
                record=json.loads(part.read_bytes())
                assert record['sources']==sources and record['center_binding']==csha and record['indices']==[a,b]
                continue
            row=check(data,knots,end,warp,width,center,center_s,center_psi,threshold,a,b)
            assert row['failed_leaves']==0 and row['auxiliary_below_threshold']
            save(part,dict(indices=[a,b],sources=sources,center_binding=csha,certificate=row))
            print(a,b,row['raw_upper'],flush=True)
        return
    assert args.out is not None
    parts=[];coverage=0
    for path in sorted(args.work.glob('spans-*.json')):
        item=json.loads(path.read_bytes());a,b=item['indices']
        assert a==coverage and b>a and item['sources']==sources and item['center_binding']==(csha if a<first_outer else None)
        assert b<=first_outer if a<first_outer else b<=n
        row=item['certificate'];assert row['threshold']==float(threshold) and row['failed_leaves']==0
        coverage=b;parts.append((path,row))
    assert coverage==n and len(parts)>0
    winner=max((r for _,r in parts),key=lambda r:Q(*map(int,r['exact_upper'])))
    exact=Q(*map(int,winner['exact_upper']))
    result=dict(scope=metric.__doc__,physical_metric_transfer_paid=False,auxiliary_full_metric_upper=metric.upper(exact),
        exact_upper=[str(exact.numerator),str(exact.denominator)],center=center,
        center_differential_upper=max(r['center_differential_upper'] for _,r in parts),raw_upper=max(r['raw_upper'] for _,r in parts),
        threshold=float(threshold),auxiliary_below_threshold=True,failed_leaves=0,leaves=sum(r['leaves'] for _,r in parts),
        worst=winner['worst'],first_failures=[],exact_inverse_chart_degree=96,
        weighted_spans=[s for _,r in parts for s in r['weighted_spans']],sources=sources,center_binding=csha,
        partitions={p.name:sha(p) for p,_ in parts})
    save(args.out,result)


if __name__=='__main__':main()

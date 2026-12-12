"""Resume the static-reference affine cover on precisely its saved complement."""
from pathlib import Path
from types import SimpleNamespace
import json
import numpy as np
import first_affine_tensor_cover as cover

RUN=48941298881
HASH='4ec768b269489422bc5aa3cb66c6daa4fff0b3f2a80e62c19514d1860e2199aa'
OUT='adaptive_remaining_full_affine_tensor_on_the_fixed_embedded_reference.json'


def merge_axis(boxes,axis):
    """Join only touching intervals having the same other four endpoints."""
    if len(boxes)<2:return boxes
    lo=2*axis
    fixed=[k for k in range(6) if k not in (lo,lo+1)]
    # Retain the original 1/64 spatial tiles so that no root spans a large part of a circle.
    tile=np.floor(64*boxes[:,lo]) if axis<2 else np.zeros(len(boxes),dtype=np.int8)
    order=np.lexsort(tuple([boxes[:,lo],tile]+[boxes[:,j] for j in fixed]))
    b=boxes[order];tile=tile[order]
    join=(tile[1:]==tile[:-1])&(b[:-1,lo+1]==b[1:,lo])
    for k in fixed:join&=(b[:-1,k]==b[1:,k])
    left=np.r_[0,1+np.flatnonzero(~join)]
    right=np.r_[left[1:]-1,len(b)-1]
    ans=b[left].copy();ans[:,lo+1]=b[right,lo+1]
    return ans


def split_at_knots(boxes,knots):
    """Intersect every saved root with the exact consecutive physical time slabs."""
    if len(boxes)==0:return boxes
    first=knots.searchsorted(boxes[:,4].min(),side='right')-1
    end=knots.searchsorted(boxes[:,5].max(),side='left')
    out=[]
    for a,b in zip(knots[first:end],knots[first+1:end+1]):
        mask=(boxes[:,4]<b)&(a<boxes[:,5])
        if np.any(mask):
            q=boxes[mask].copy();q[:,4]=np.maximum(q[:,4],a);q[:,5]=np.minimum(q[:,5],b)
            out.append(q)
    return np.vstack(out)


def volume(boxes):
    if not len(boxes):return np.longdouble(0)
    return np.sum((boxes[:,1]-boxes[:,0]).astype(np.longdouble)*
                  (boxes[:,3]-boxes[:,2])*(boxes[:,5]-boxes[:,4]),dtype=np.longdouble)


def current_knots():
    meta=[int(x) for x in Path('metric-input.meta').read_text().split()]
    with open('metric-input.bin','rb') as f:
        k=np.fromfile(f,dtype='<f8',count=meta[0]+meta[3])
    with open('true-affine-law.bin','rb') as f:
        count=int(np.fromfile(f,dtype='<u4',count=1)[0])
        m=np.fromfile(f,dtype='<f8',count=count)
    return np.unique(np.r_[k,m,np.arange(33)/32])


def compact(p,summary):
    times=current_knots();out=[];offsets=[0];work=[]
    with np.load(p/'first-affine-complement.npz',allow_pickle=False) as archive:
        saved=archive['offsets'];all_boxes=archive['boxes']
        if saved.shape!=(33,) or saved[0]!=0 or min(np.diff(saved))<0 or saved[-1]!=8998456 or all_boxes.shape!=(saved[-1],6):
            raise ValueError('incorrect first affine complement')
        for j,(a,b) in enumerate(zip(saved[:-1],saved[1:])):
            q=all_boxes[a:b];v=volume(q);original=len(q)
            for repeat in range(6):
                previous=len(q)
                for axis in (2,0,1):q=merge_axis(q,axis)
                if len(q)==previous:break
            merged=len(q);q=split_at_knots(q,times)
            if abs(volume(q)-v)>3.e-15*max(1.e-20,v):
                raise ArithmeticError('the volume diagnostic disagrees with the exact box operations')
            if len(q):out.append(q)
            offsets.append(offsets[-1]+len(q));work.append([j,original,merged,len(q)])
    if not out:raise ArithmeticError('missing complement')
    with open(p/'uncertified_registered_material_time_boxes.npz','wb') as f:
        np.savez_compressed(f,offsets=offsets,boxes=np.vstack(out))
    resume=dict(summary);resume['unresolved']=offsets[-1]
    (p/'previous_registered_metric_cover_summary.json').write_text(json.dumps(resume))
    return work


def patch_verifier():
    path=Path('actual_registered_full_tensor.cpp');s=path.read_text()
    def replace(old,new):
        nonlocal s
        if s.count(old)!=1:raise ValueError(('incompatible fixed-reference interval source',old))
        s=s.replace(old,new)
    replace('if(dx<=0x1p-29||dy<=0x1p-29)return compute();','''if(dx<=0x1p-29||dy<=0x1p-29)return compute();
    auto aligned=[](double lo,double hi,double width){
        int exponent;double mantissa=frexp(width,&exponent);double i=lo/width;
        return mantissa==.5 && i==floor(i) && hi==(i+1)*width;
    };
    if(!aligned(q[0].l,q[0].h,dx)||!aligned(q[1].l,q[1].h,dy))return compute();''')
    replace('int classify(Box3 b){',Path('score_loewner_splits.hpp').read_text()+'\nint classify(Box3 b){\n    quality=-1.e100;')
    replace('if(pd(lo[0],lo[1],lo[2])&&pd(hi[0],hi[1],hi[2]))return 1;',
            'quality=min(margin2(lo[0],lo[1],lo[2]),margin2(hi[0],hi[1],hi[2]));\n    if(pd(lo[0],lo[1],lo[2])&&pd(hi[0],hi[1],hi[2]))return 1;')
    a=s.index('bool visit(Box3 b');b=s.index('void affine_audit()',a)
    adaptive=Path('continue_the_actual_registered_boxes.hpp').read_text()
    adaptive=adaptive.replace('if(counterexample.load()||std::time(nullptr)>=stop_at){pending(rest,b,c);return false;}',
                              'if(counterexample.load()||std::time(nullptr)>=stop_at||c.visits>=24000000){pending(rest,b,c);return false;}')
    path.write_text(s[:a]+adaptive+'\n'+s[b:])


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    saved=json.loads((p/'first-affine-full-cover.json').read_text())
    if (saved['world'],saved['world_sha'],saved['physical_trial'],saved['reference_trial'],saved['threshold'])!=(cover.WORLD_RUN,cover.WORLD_SHA,2,1,[3,4]):
        raise ValueError('wrong physical affine world or frozen comparison surface')
    if not saved['finished'] or saved['complete'] or saved['counterexample'] or saved['positive_boxes']!=21922583 or saved['unresolved']!=8998456:
        raise ValueError('incorrect first cover')
    expected=saved['static_curvature']
    if expected[:4]!=[9898,5461,0,0] or not (-1<expected[4]<expected[5]<1):raise ValueError('unproved comparison curvature')
    generate=cover.generate;standard_run=cover.subprocess.run;report=[]
    def new_source():
        generate();patch_verifier()
    def execute(cmd,**kwargs):
        if cmd==['./registered_tensor_cover','curvature']:
            report.extend(compact(p,saved))
            np.savetxt(out/'static-reference-curvature-range.txt',[expected],fmt='%.17g')
            print('exact coalescence and new physical time cuts',report,flush=True)
            return
        return standard_run(cmd,**kwargs)
    cover.generate=new_source;cover.subprocess=SimpleNamespace(run=execute);cover.OUT=OUT;cover.main()
    h=out/OUT;d=json.loads(h.read_text())
    if d['static_curvature']!=expected or d['positive_boxes']<saved['positive_boxes']:raise ArithmeticError('lost inherited certificate')
    d.update(first_cover=[RUN,HASH],inherited_positive_leaves=saved['positive_boxes'],
             exact_merges_and_temporal_partition=report)
    h.write_text(json.dumps(d))


if __name__=='__main__':main()

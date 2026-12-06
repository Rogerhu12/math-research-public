"""Use actual endpoint-specific errors to exclude a common unit normal from each signed rolling polar."""
from fractions import Fraction as Q
from itertools import combinations,product
from pathlib import Path
import json
import sys
import time
import numpy as np
import r940_bound_the_complete_polar_of_the_four_spindle_point_sets_and_certify_which_upstream_graphs_vanish_on_their_coordinate_balls as exact


def squared_max(rows):
    best=Q();example=None;rank=False;vertices=0
    for i,j,k in combinations(range(len(rows)),3):
        va,ba=rows[i];vb,bb=rows[j];vc,bc=rows[k]
        x=exact.cross(vb,vc);y=exact.cross(vc,va);z=exact.cross(va,vb);det=exact.dot(va,x)
        if not det:continue
        rank=True
        for s,t in product((-1,1),repeat=2):
            v=tuple(ba*x[h]+s*bb*y[h]+t*bc*z[h] for h in range(3))
            if any(abs(exact.dot(a,v))>b*abs(det) for a,b in rows):continue
            vertices+=1;q=Q(exact.dot(v,v),det**2)
            if q>best:best=q;example=dict(indices=[i,j,k],signs=[1,s,t],normal=[str(Q(a,det)) for a in v])
    if not rank or not vertices:raise ArithmeticError('The normal bands do not have a bounded nonempty vertex set')
    return best,example,vertices


def bound(points,errors,r):
    d=[exact.sub(y,points[0]) for y in points[1:]]
    lengths=[exact.sqrt_up(exact.dot(a,a)) for a in d]
    b=[(l+errors[0]+v)**2/(2*r)+v for l,v in zip(lengths,errors[1:],strict=True)]
    rows=[exact.integer_band(a,g+errors[0]) for a,g in zip(d,b,strict=True)]
    rows.extend(exact.integer_band(exact.sub(d[i],d[j]),b[i]+b[j]) for i,j in combinations(range(len(d)),2))
    return squared_max(rows)


def main(cfg,src,out):
    start=time.perf_counter();existing=json.loads((src/'directed-original-spindle-positions-through-the-final-actual-field.json').read_text())
    result=[]
    for state in existing:
        j=state['index'];indexed={}
        for p in state['points_by_original_material_seed']:
            final=p['boxes'][-1]
            if final['level']!=0:raise ArithmeticError('Incomplete ambient chain')
            l,h=[[Q(float.fromhex(a)) for a in final[k]] for k in ('lower','upper')]
            center=tuple((a+b)/2 for a,b in zip(l,h,strict=True));radius=exact.sqrt_up(sum(((a-b)/2)**2 for a,b in zip(l,h,strict=True)))
            indexed[p['id']]=(center,radius)
        cases=[v for v in json.loads((src/f'exact-normal-polars-and-rigorous-suffix-support-identities-{j}.json').read_text()) if not any(v['possible_later_maps_per_point'])]
        with np.load(src/f'actual-upstream-source-charts-and-physical-jets-of-excluded-point-sets-{j}.npz') as tab:
            names={tuple(map(float,q)):i for i,q in enumerate(tab['material'])}
            archived=tab['archived_upper'].copy()
        if len(names)!=len(indexed) or len(cases)!=(2 if j==3 else 1):raise ArithmeticError('Incorrect original source material count')
        seen=set()
        for case in cases:
            points=[];radii=[];source_errors=[]
            for item in case['source_and_targets']:
                key=tuple(float.fromhex(a) for a in item['material'])
                original_id=names[key];seen.add(original_id);center,rad=indexed[original_id]
                xyz=np.array([float.fromhex(v) for v in item['position']])
                if item['reflected']:xyz[2]*=-1
                if np.linalg.norm(xyz-archived[original_id])>1.e-13:raise ArithmeticError('The nominal physical point is attached to a different original material label')
                if item['reflected']:center=(center[0],center[1],-center[2])
                original=tuple(Q(float.fromhex(k)) for k in item['position']);d=exact.sub(center,original)
                source_errors.append(exact.sqrt_up(exact.dot(d,d))+rad)
                points.append(center);radii.append(rad)
            tested={}
            for rr in (Q(177,500),Q(1771,5000),Q(1779,5000),Q(356055,10**6)):
                v,ex,vertices=bound(points,radii,rr)
                tested[str(rr)]=dict(squared_fraction=str(v),squared_upper=float(v),excluded=bool(v<1),vertices=vertices,vertex=ex)
            lo,hi=Q(1,3),Q(2,5)
            for _ in range(24):
                if bound(points,radii,lo)[0]>=1:break
                lo/=2
            for _ in range(24):
                if bound(points,radii,hi)[0]<1:break
                hi*=2
            if bound(points,radii,lo)[0]<1 or bound(points,radii,hi)[0]>=1:raise ArithmeticError('Could not bracket this original labelled polar')
            for _ in range(23):
                mid=(lo+hi)/2
                if bound(points,radii,mid)[0]<1:hi=mid
                else:lo=mid
            allowance=Q(case['shared_source']['certified']);identity=all(k==0 for k in case['possible_later_maps_per_point'])
            row=dict(anchor=j,source=case['source'],points=len(points),coordinate_centers=[[str(q) for q in a] for a in points],
                     errors=[str(q) for q in radii],tests=tested,nonexcluding_radius=str(lo),strictly_excluded_radius=str(hi),
                     strictly_excluded_radius_float=float(hi),original_center_errors=[str(q) for q in source_errors],
                     saved_suffix_allowance=str(allowance),inside_saved_suffix_boxes=all(q<=allowance for q in source_errors),
                     all_saved_suffix_fields_inactive=identity,saved_possible=case['possible_later_maps_per_point'])
            result.append(row)
            print('REGISTERED_TRUE_ENDPOINT_POLAR',json.dumps(dict(anchor=j,source=row['source'],points=len(points),
                  critical_upper=float(hi),squared_upper_by_radius={k:v['squared_upper'] for k,v in tested.items()},
                  maximum_endpoint_radius=float(max(radii)),inside_saved_suffix_boxes=row['inside_saved_suffix_boxes'],all_saved_suffix_fields_inactive=identity)),flush=True)
        if set(indexed)!=seen:raise ArithmeticError('A true material witness was omitted')
    (out/'exact-three-normal-polars-on-final-directed-spindle-material-points.json').write_text(json.dumps(result))
    (out/'summary.json').write_text(json.dumps(dict(seconds=time.perf_counter()-start,cases=len(result))))


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))

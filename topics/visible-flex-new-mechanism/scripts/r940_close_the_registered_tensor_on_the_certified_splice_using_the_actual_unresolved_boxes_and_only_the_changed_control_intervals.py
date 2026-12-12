"""Transfer only identical source slabs of the full-gain tensor cover to the certified physical splice."""
from pathlib import Path
import json
import numpy as np
import original_full_gain_tensor_cover as old

RUN=48934138888
HASH='1d4de768de07893ebe5b6547f8ead68cde5adf03092c0228386a06c4d697f264'
PRIOR=48932285720
PRIOR_ZIP='b791cf44090db57de2871e3c8907b4cd29471f4ed10b97b72e07321304b5004f'
REPORT='certified_splicing_of_actual_physical_knot_intervals_with_a_common_endpoint_world.json'
NET='complete_globally_covered_registered_physical_world_after_temporal_splicing.npz'
OUT='complete_tensor_cover_with_only_identical_slabs_inherited_from_the_full_gain_world.json'


def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    src=old.restore(p);Y,tk,yd=src[:3]
    prior=json.loads((p/'full-gain-metric-summary.json').read_text())
    if not prior['finished'] or prior['counterexample'] or prior['world']!=old.WORLD_RUN or prior['world_sha']!=old.WORLD_SHA or prior['threshold']!=[15,16] or prior['chart']!=old.CHART_RUN or prior['chart_sha']!=old.CHART_SHA:
        raise ValueError('not the genuine previous continuous tensor audit')
    if prior['unresolved']!=3108 or prior['positive_boxes']!=159470552:raise ValueError('wrong previous material partition')
    d=json.loads((p/REPORT).read_text())
    if not d['finished'] or not d['all_continuous'] or d['source']!=old.WORLD_RUN or d['chart']!=old.CHART_RUN:
        raise ValueError('wrong physical splice on the registered full-gain object')
    with np.load(p/NET,allow_pickle=False) as z:
        if int(z['source'])!=old.WORLD_RUN or int(z['chart'])!=old.CHART_RUN or not np.array_equal(z['times'],tk) or not np.array_equal(z['selected'],d['selected']):
            raise ValueError('mismatched physical coefficients')
        X=z['controls'].copy();xd=int(z['denominator'])
    if X.shape!=Y.shape or xd<=0 or yd<=0 or (xd&(xd-1)) or (yd&(yd-1)):raise ValueError('unexpected physical control shape or denominator')
    scale=max(xd,yd)
    if max(np.max(np.abs(X))*(scale//xd),np.max(np.abs(Y))*(scale//yd))>=2**53:raise ValueError('coefficient comparison exceeds exact dyadic bound')
    match=np.all(X*(scale//xd)==Y*(scale//yd),axis=(1,2,3))
    if not match[0]:raise ValueError('different comparison surface')
    with np.load(p/old.CHART_MEM,allow_pickle=False) as z:cn=z['nodes'].copy()
    cut=np.unique(np.r_[tk,cn]);counts=np.atleast_2d(np.loadtxt(p/'full-gain-tensor-counts.txt'))
    if len(counts)!=len(cut)-1 or not np.array_equal(counts[:,0],np.arange(len(counts))) or not np.array_equal(counts[:,1],cut[:-1]) or not np.array_equal(counts[:,2],cut[1:]) or np.any(counts[:,6]):
        raise ValueError('recorded cover time partition changed')
    j=np.clip(np.searchsorted(tk,cut[:-1],side='right')-1,0,len(tk)-2)
    if np.any(cut[1:]>tk[j+1]):raise ValueError('an inherited interval crosses a physical knot')
    same=match[j]&match[j+1]
    with np.load(p/'full-gain-tensor-remainders.npz',allow_pickle=False) as z:
        offsets=z['offsets'];boxes=z['boxes']
        if len(offsets)!=len(cut) or offsets[0]!=0 or not np.array_equal(np.diff(offsets),counts[:,5]) or offsets[-1]!=len(boxes) or boxes.shape!=(3108,6):
            raise ValueError('missing raw unresolved material cells')
        pieces=[boxes[offsets[i]:offsets[i+1]] if s else np.array([[0.,1.,0.,1.,cut[i],cut[i+1]]]) for i,s in enumerate(same)]
    ends=np.cumsum([0,*map(len,pieces)],dtype=np.int64);boxes=np.concatenate(pieces)
    if not len(boxes):raise ValueError('no actual new coverage was requested')
    np.savez_compressed(p/'uncertified_registered_material_time_boxes.npz',offsets=ends,boxes=boxes)
    info=dict(original_audit=PRIOR,original_audit_sha256=PRIOR_ZIP,original_physical_world=old.WORLD_RUN,
              reference_same=bool(match[0]),identical_physical_knots=np.flatnonzero(match).tolist(),
              inherited_time_intervals=np.flatnonzero(same).tolist(),restarted_time_intervals=np.flatnonzero(~same).tolist(),
              inherited_positive_leaves=int(counts[same,4].sum()),inherited_remainders=int(counts[same,5].sum()))
    partial=dict(prior,world=RUN,world_sha=HASH,positive_boxes=info['inherited_positive_leaves'],visits=int(counts[same,3].sum()),
                 unresolved=len(boxes),complete=False,counterexample=False)
    (p/'previous_registered_metric_cover_summary.json').write_text(json.dumps(partial))
    old.restore=lambda folder:(X,tk,xd,*src[3:]);old.WORLD_RUN=RUN;old.WORLD_SHA=HASH;old.OUT=OUT
    cpp=Path('original_registered_tensor.cpp').read_text()
    header=Path('certified_cardinal_power_and_affine_law.hpp').read_text().split('vector<double> affine_knots;')[0]
    if not header.endswith('\n\n'):raise ValueError('unexpected spline interval source')
    a=cpp.index('V3 eval_cell(');b=cpp.index('V3 evaluate(',a)
    cpp=(cpp[:a]+header+cpp[b:]).replace('struct Time {int j;I w;};','struct Time {int j;I w;int last=-1;};').replace('int classify(Box3 b){','int classify(Box3 b){\n    if(box_power_cache.size()>50000)box_power_cache.clear();')
    Path('actual_registered_full_tensor.cpp').write_text(cpp)
    (o/'inheritance-of-complete-tensor-cells.json').write_text(json.dumps(info))
    old.main()
    ret=json.loads((o/OUT).read_text());ret['identity_transfer']=info;(o/OUT).write_text(json.dumps(ret))
    print('certified splice complete tensor with directly transferred source leaves',
          len(info['inherited_time_intervals']),len(info['restarted_time_intervals']),info['inherited_positive_leaves'],info['inherited_remainders'],
          ret['visits'],ret['positive_boxes'],ret['unresolved'],ret['complete'],ret['counterexample'],flush=True)


if __name__=='__main__':main()

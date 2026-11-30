"""Finish the four already accepted registered updates from their genuine final operands."""
import argparse
import io
import json
from pathlib import Path

import numpy as np

from r937_continue_the_five_spatial_repairs_with_clamped_bending_and_positive_gram_cones import (
    restore,Bands,Basis,Chart,Frozen,SpatialDictionary,Coupled,checked,member,save_state,native_json,replay_at_phases)
from r937_refined_positive_material_maps_at_the_two_hard_collars import (
    CollarBasis,Refined,composite_witness)



DIGEST='5ee5a678739ba99cfb4d0ddeb090b6d5c60453993786e47416277a8c80a9d966'


def recover(a):
    W=restore(a,a.radius_sha);bands=Bands(W,a.parent);B=Basis(15,3);Z=Basis(13,2);fine=CollarBasis()
    with checked(a.current,DIGEST) as f:
        st=json.loads(member(f,'summary.json'))
        expected=[('chart-0.0008',1.,False),('both-0.0008',1.,True),('chart-0.0008',1.,False),('both-0.0008',.125,True)]
        if st.get('complete') or st.get('error')!="NameError: name 'pullback' is not defined" or st.get('actual_spatial_steps')!=34:
            raise ValueError('the four-step checkpoint belongs to a different branch')
        if [(r['model'],r['line'],r['space_changed']) for r in st['accepted']]!=expected or not all(r['chart_changed'] for r in st['accepted']):
            raise ValueError('the saved four accepted updates differ from the original scientific result')
        final=st['accepted'][-1];trials=[z for z in st['steps'][-1]['trials'] if z['model']==final['model'] and z['line']==final['line'] and 'strict' in z]
        if len(trials)!=1:raise ValueError('last accepted complete physical observation missing')
        last=trials[0]
        if [z['eta'] for z in last['metric']]!=final['target_peaks']:raise ValueError('last accepted metric operands changed')
        with np.load(io.BytesIO(member(f,'current-refined-chart-and-spatial-operand.npz')),allow_pickle=False) as data:
            if not all(np.array_equal(data[k],v) for k,v in (('parent_knots',B.x),('residual_knots',fine.x),('spatial_knots',Z.x))):
                raise ValueError('the four-update material or spatial knot table differs')
            C=Refined(Chart(B,data['parent_chart']),Chart(fine,data['residual_chart']))
            S=Coupled(SpatialDictionary(bands,Z),np.vstack((data['two_bands'],data['broad'])))
        diagnostic={}
        for key in ('initial','final'):
            rows=json.loads(member(f,key+'-latitude-centers.json'))['two_independent_rules']
            diagnostic[key]=[dict(original=max(r['original']['eta'] for r in tab),
                recentered=max(r['recentered']['eta'] for r in tab),minimax=max(r['finite_best_bracket'][1] for r in tab),
                worst_original=max(tab,key=lambda r:r['original']['eta']),
                worst_minimax=max(tab,key=lambda r:r['finite_best_bracket'][1])) for tab in rows]
    return W,S,C,last,final,diagnostic


def run(a):
    W,S,C,last,final,diag=recover(a);M=Frozen()
    _,exact=S.collapsed()
    doc=dict(complete=False,source=DIGEST,original_spatial_parent=34,inherited_spatial_changes=2,
        inherited_chart_changes=4,new_acceptances=0,selected_error=final['target_peaks'],directed=[],
        held_and_geometry=last['observation'],true_swept_geometry=last['sweep'],prior_directed_geometry=last['strict'],
        latitude_extrema=diag,continuous_reach_verified=False)
    def save():save_state(a.out/'summary.json',doc)
    save()
    try:
        for rec in last['metric']:
            try:row=composite_witness(S,exact,C,M,*rec['location'])
            except ArithmeticError as exc:row=dict(unresolved=str(exc))
            doc['directed'].append(row);save()
        doc['phases']=replay_at_phases(S,C,M)
        doc['complete']=True
    except Exception as exc:
        doc['error']=type(exc).__name__+': '+str(exc)
        raise
    finally:
        save();print(json.dumps(dict(complete=doc['complete'],error=doc.get('error'),
            inherited_spatial=2,inherited_charts=4,new_acceptances=0,directed=doc['directed'],
            measured=doc['selected_error'],latitude={k:[{q:z[q] for q in ('original','recentered','minimax')}
                     for z in v] for k,v in diag.items()}),allow_nan=False,default=native_json,separators=(',',':')),flush=True)
if __name__=='__main__':
    ap=argparse.ArgumentParser()
    for k in ('previous_params','original','accepted_contact','six','arclength','twelve','seventeen','twenty','twenty_four',
              'radius_run','radius_sha','parent','current','out'):
        ap.add_argument(k,type=str if k.endswith('_sha') else Path)
    a=ap.parse_args();a.out.mkdir(parents=True,exist_ok=True);run(a)

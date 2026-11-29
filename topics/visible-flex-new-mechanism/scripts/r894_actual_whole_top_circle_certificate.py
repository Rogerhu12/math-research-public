"""A full-cap massive-boundary diagnostic for the actual selected R892 physical surface."""
import argparse
import json
from fractions import Fraction
from pathlib import Path
from time import monotonic_ns

import numpy as np

from r885_complete_named_scientific_operands import Book,Pause,aid,put,raw,sha
from r891_separator_support_and_whole_radial_target import SUPPORT
from r892_paid_separator_world_and_old_chart import Source
from r892_physical_heat_support_and_whole_cap_shape import Shape
from r894_actual_top_rim_massive_response_and_raw_coframe_cover import prepare
from r894_receive_original_thermal_world_for_top_boundary import ROOT


class World:
    def __init__(self):
        self.record=json.loads((ROOT/'originals/five-complete-sources.json').read_bytes())
        a=json.loads((ROOT/'originals/r891-checkpoint.json').read_bytes())
        b=json.loads((ROOT/'originals/r892-checkpoint.json').read_bytes())
        self.actual={tuple(k):float(v) for k,v in zip(a['labels'],a['q'],strict=True) if k[0] in SUPPORT}
        self.labs=[tuple(k) for k in b['labels']];self.q=np.asarray(b['q'],dtype='<f8')
        if aid(self.q)!=self.record['actual_r892_q'] or b['selected']!='thermal_on_actual_R891':
            raise ValueError('different stored physical center')
        self.names,self.values=Source.controls(self,self.labs,self.q)
    def controls(self,unused):return self.names,self.values
    def new_world(self,unused):return Shape(self.names,self.values)
    def tag(self,unused):
        return [self.record['reports']['r892']['source']['identity'],self.record['actual_r892_q'],
                self.record['reports']['r891']['source']['identity'],self.record['actual_r891_q']]


def run(book,st,config):
    if st['status'] in ('strict_integrated_top_rim_response_rejects_this_physical_world','finite_cell_schedule_complete'):
        return
    st['status']='active'
    world=World()
    st['spatial']=dict(names=list(map(list,world.names)),controls=world.values.tolist(),
                       actual_parent=world.tag(None),frozen_material=None)
    prepared={}
    for i,probe in enumerate(config['tests']):
        cuts=list(map(float,map(Fraction,config['radial_cuts'])))
        rule=(cuts,probe['degree'],probe['modes'],probe['mass'],probe['radial_order'],probe['angles'],probe['offset'])
        try:
            cover,reading=prepare(book,world,None,rule,list(map(Fraction,probe['rotation'])))
        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
            st['finite'][str(i)]=dict(error=str(e),strict_rejection=False)
            put(ROOT/'checkpoint.json',st);continue
        result=dict(estimated_ratio=float(reading['estimated_ratio']),trace=np.asarray(reading['trace']).tolist(),
                    bounds_id=cover.id,finite_only=True)
        if str(i) in st['finite'] and st['finite'][str(i)]!=result:raise ValueError('changed paid probe or boundary trace')
        st['finite'][str(i)]=result
        prepared[i]=cover
        put(ROOT/'checkpoint.json',st)
    if not prepared:raise ValueError('no finite admissible top test pair constructed')
    candidates=sorted(prepared,key=lambda i:st['finite'][str(i)]['estimated_ratio'],reverse=True)
    if st['selected'] is None:st['selected']=candidates[:config['certify_pairs']]
    if st['selected']!=candidates[:config['certify_pairs']]:raise ValueError('different original top probes')
    for i in st['selected']:
        if str(i) not in st['trees']:st['trees'][str(i)]=prepared[i].initial(config['angle_parts'])
    put(ROOT/'checkpoint.json',st)
    while st['calls']<config['max_cell_reads']:
        i=st['selected'][st['turn']%len(st['selected'])]
        key=str(i);prior=st['trees'][key]
        updated=prepared[i].advance(prior,min(config['cell_batch'],config['max_cell_reads']-st['calls']),config['target_eta'])
        st['trees'][key]=updated;st['calls']+=updated['partial_tree_queries'];st['turn']+=1
        if updated['decision'] is not None:st['last_complete'][key]=updated['decision']
        put(ROOT/'checkpoint.json',st)
        if updated['decision'] and updated['decision']['strict_rejection']:
            st['status']='strict_integrated_top_rim_response_rejects_this_physical_world';break
        if not updated['partial_tree_queries']:raise ValueError('refinement stalled without a strict complete bound')
    if st['status']=='active':st['status']='finite_cell_schedule_complete'
    put(ROOT/'checkpoint.json',st)


def main():
    p=argparse.ArgumentParser();p.add_argument('--request-path',required=True,type=Path)
    p.add_argument('--config',required=True,type=Path);args=p.parse_args()
    req=json.loads(args.request_path.read_bytes());config=json.loads(args.config.read_bytes())
    if req['source_sha256'][str(args.config)]!=sha(args.config.read_bytes()):raise ValueError('different probe schedule')
    parent=json.loads((ROOT/'originals/five-complete-sources.json').read_bytes())
    ident=sha(raw([config,req['source_sha256'],parent]))
    root=ROOT;cp=root/'checkpoint.json'
    st=json.loads(cp.read_bytes()) if cp.exists() else dict(identity=ident,finite={},selected=None,
                              trees={},calls=0,turn=0,last_complete={},status='active')
    if st['identity']!=ident:raise ValueError('different actual world, fees or admissible test space')
    put(cp,st);book=Book(root,ident,config['seconds']);start=monotonic_ns();err=None
    try:run(book,st,config)
    except Pause:
        st=json.loads(cp.read_bytes());st['status']='checkpoint_with_unpaid_cell_or_test'
    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
        err=type(e).__name__+': '+str(e);st=json.loads(cp.read_bytes());st['status']='failed'
    put(cp,st)
    size={k:dict(leaves=len(v['leaves']),pending=len(v['pending'])) for k,v in st['trees'].items()}
    out=dict(identity=ident,status=st['status'],selected=st['selected'],parent_q=parent['actual_r892_q'],
             inherited_fees={k:[v['units'],v['exclusive_ns']] for k,v in parent['reports'].items()},
             finite=st['finite'],covered_trees=size,last_complete=st['last_complete'],
             checking_error=err,unpaid_named_operand=book.next,completed_tree_queries=st['calls'],
             new_units=book.new,exclusive_scientific_ns=book.ns,archive_io_ns=book.io,wall_ns=monotonic_ns()-start,
             spatial_or_material_controls_changed=False,whole_shell_qualification=False)
    put(root/'final.json',out);print('R894_TRUE_TOP_CIRCLE_RESPONSE '+raw(out).decode(),flush=True)
    if err:raise RuntimeError(err)


if __name__=='__main__':main()

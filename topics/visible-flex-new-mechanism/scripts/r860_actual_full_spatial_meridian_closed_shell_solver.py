"""Run the complete new R860 geometry through its true material spaces and paid observations."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import time
import traceback
import numpy as np
from r851_native_paid_book import Book,ClockStop,aid,plain,save_json
from r860_receive_original_33_meridian_cut import SOURCE as PARENT
from r860_all_angle_plane_meridians import canonical_tensor
from r860_actual_cap_clocks_and_full_Cartesian_tensor import material_tensor,T0
from r860_shared_exact_hard_seam import correction,increment
from r860_whole_positive_outer_collar import PositiveCollar
from r860_full_cartesian_trial_and_material_forms import labels,prolong
from r860_complete_single_representative_and_observers import Reader
from r860_full_shape_QR_and_actual_world_trials import both,iterate,physical_goal

def digest(raw):return hashlib.sha256(raw).hexdigest()

def native(report,folder):
    cut=report['actual_cut'];pin=cut['native_pin'];contents=(folder/'native'/cut['unit']).read_bytes()
    if report['source_identity']!=PARENT or report['original_scientific_units']!=33 or digest(contents)!=pin['sha256']:
        raise ValueError('different original R855 native donor')
    import io
    with np.load(io.BytesIO(contents),allow_pickle=False) as npz:
        field=np.asarray(npz[cut['data_member'][:-4]],dtype='<f8')
        if field.shape!=(9,) or digest(field.tobytes())!=cut['nine_f64le_sha256'] or [v.hex() for v in field]!=cut['original_float64_hex']:
            raise ValueError('different genuine physical mother cut')
    return field

def shared_inputs(book,cfg,mother,identity):
    x=np.linspace(0.,1.,cfg['raw_radial']);t=T0*np.linspace(0.,1.,cfg['world_radial'])
    raw=canonical_tensor(book,x,cfg['raw_angular'],cfg['ray_order'],mother,identity)
    world,debit=material_tensor(book,raw,identity,t,cfg['world_angular'],cfg['transfer_angular'])
    patch=book.unit('r860_true_hard_two_circle_spectral_endpoint_correction',[identity,'main'],
                    lambda:correction(world))
    other=book.unit('r860_true_hard_two_circle_spectral_endpoint_correction',[identity,'comparison'],
                    lambda:correction(debit['second_literal_tensor']))
    def compare():
        P=increment(patch,debit['r'],debit['phi']);V=increment(other,debit['r'],debit['phi'])
        delta=debit['full_seven_jet_difference']+P-V
        raw=debit['same_material_world_radial_change']+P[[0,1,3]]
        return dict(two_grid_corrected_seven_jets=delta,finite_to_finite_peak=np.max(abs(delta),axis=(1,2,3)),
                    same_material_world_radial_change=raw,peak=np.max(abs(raw),axis=(1,2,3)),
                    hard_source_original_raw_differences=patch['original_differences'],
                    all_seam_correction_bounds=patch['correction_absolute_bounds'],
                    source_independent_unpaid_angular_derivative_certified=False)
    debit=book.unit('r860_both_C2_corrected_tensors_full_same_material_transfer',[identity],compare)
    world=dict(world,shared_exact=patch)
    class MemoPositive(PositiveCollar):
        def cell(self,n,upper):
            if not hasattr(self,'actual_cells'):self.actual_cells={}
            key=(n,upper)
            if key not in self.actual_cells:self.actual_cells[key]=super().cell(n,upper)
            return self.actual_cells[key]
    tail=MemoPositive(book,mother,identity,**cfg['collar'])
    info=dict(two_lattice_seven_peaks=[float(z) for z in debit['finite_to_finite_peak']],
              source_radial_peaks=[float(z) for z in debit['peak']],
              true_full_initial_end=tail.all_depth(),real_rays=len(raw['ray_records']),
              true_source_angular_clock_min=world['source_fixed_x_angle_lower'],
              true_radial_clock_min=world['source_clock_positive_lower'])
    return world,tail,info

def search(book,cfg,mother,identity,state,checkpoint):
    world,collar,receipt=shared_inputs(book,cfg,mother,identity)
    state['true_initial_source']=receipt
    origin=cfg['levels'];shared={}
    def save():save_json(checkpoint,state)
    save()
    while state['level']<len(origin):
        level=state['level'];spec=origin[level]
        degree=tuple(spec['degree']);design=spec['design_degree'];tags=labels(degree,design)
        readers=[Reader(book,world,collar,identity,degree,design,g,shared) for g in spec['grids']]
        if state['current'] is None:
            if level:
                prev=origin[level-1]
                q=prolong(state['q'],tuple(prev['degree']),prev['design_degree'],degree,design)
            else:q=np.zeros(len(tags))
            state['q']=q.tolist()
            state['current']=dict(iteration=0,trust=cfg['initial_trust'],q=aid(q),records=[])
            save()
        cur=state['current'];q=np.asarray(state['q'])
        if len(q)!=len(tags) or aid(q)!=cur['q']:raise ValueError('different actual R860 continuation vector')
        if not cur.get('source_recorded'):
            cur['initial']=both(readers,q);cur['source_recorded']=True;save()
        while cur['iteration']<spec['iterations']:
            q=np.asarray(state['q']);pair=both(readers,q)
            if physical_goal(pair,cfg['target']) and state['fixed_design'] is None:
                idx=np.asarray([i for i,v in enumerate(tags) if v[0]=='design'])
                state['fixed_design']=dict(coefficients=q[idx].tolist(),degree=design,level=level,q=aid(q),
                    applied_to_whole_material=True,hard_conditions='both finite grids and certified complete end')
                save()
            if state['fixed_design'] is not None and physical_goal(pair,cfg['solver_tolerance']):
                cur['stop']='requested_same_metric_finite_tolerance';break
            active=[i for i,v in enumerate(tags) if state['fixed_design'] is None or v[0]=='world']
            out,record=iterate(book,readers,q,active,cur['trust'],cfg)
            rec_key=[level,cur['iteration'],aid(q),active]
            book.unit('r860_complete_true_iteration_and_all_acceptance_tests',rec_key,lambda:record)
            cur['records'].append(dict(iteration=cur['iteration'],q=aid(q),reason=record['reason'],
                                checks=record.get('checks'),complete_columns=record.get('complete_columns',0),
                                steps=len(record.get('trials',[]))))
            cur['iteration']+=1
            if out is None:
                cur['stop']=record['reason'];save();break
            cur['q']=aid(out);state['q']=out.tolist();state['accepted']+=1
            cur['trust']=min(cfg['maximum_trust'],1.35*cur['trust'])
            save()
        q=np.asarray(state['q'])
        cur['last']=both(readers,q);cur['stop']=cur.get('stop','all_budgeted_iterations_completed')
        state['history'].append(dict(level=level,free_shape=sum(v[0]=='world' for v in tags),
                                    design_count=sum(v[0]=='design' for v in tags),**cur))
        state['level']+=1;state['current']=None
        save()
    return 'complete_nonrepeated_three_space_schedule'

def main():
    if not (os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()=='rogerhu12/math-research-public'):
        raise SystemExit('R860 science requires its public Actions allocation')
    p=argparse.ArgumentParser();p.add_argument('--request-path',required=True);p.add_argument('--config',required=True)
    p.add_argument('--state',default='r860-paid-state');p.add_argument('--parent',default='r860-paid-state/original-r855')
    a=p.parse_args();req=json.loads(Path(a.request_path).read_bytes());cfg=json.loads(Path(a.config).read_bytes())
    parent=Path(a.parent);raw=(parent/'r860-parent.json').read_bytes();report=json.loads(raw)
    for path,h in req['source_sha256'].items():
        if digest(Path(path).read_bytes())!=h:raise ValueError('different bound file '+path)
    native_q=native(report,parent)
    # Scientific identity is independent of run-level receive times.
    ident=dict(definition='R860 single All-angle plane graph, actual Cartesian shell and strictly positive true mother',
               source=req['scope']['scientific_bindings'],config=cfg,source_R855=PARENT,
               original_archive=report['official']['artifact_sha256'],original_cut=report['actual_cut']['native_pin']['sha256'],
               mother=report['actual_cut']['original_float64_hex'],numpy=np.__version__)
    book=Book(a.state,ident,cfg['seconds']);cp=book.root/'continuation.json'
    state=json.loads(cp.read_bytes()) if cp.exists() else dict(identity=book.ident,level=0,q=None,
                    current=None,accepted=0,fixed_design=None,history=[])
    if state['identity']!=book.ident:raise ValueError('different paid scientific input')
    error=None
    try:
        why=search(book,cfg,native_q,book.ident,state,cp)
    except ClockStop:why='paid_partial'
    except Exception as exc:
        why='scientific_error';error=repr(exc);traceback.print_exc()
    final=dict(kind=why,error=error,next=book.next if why!='complete_nonrepeated_three_space_schedule' else None,
              actual=state,identity=book.ident,original_fee=report['original_scientific_seconds'],
              original_33_separate=True,material_selected=state['fixed_design'],
              finite_two_lattice_goal=(len(state['history'])==len(cfg['levels']) and
                    physical_goal(state['history'][-1]['last'],cfg['solver_tolerance'])),
              certified_entire_closed_shell=False,paid_total=len(book.index),failed_domains=len(book.closed_domain),
              scientific_this_run=book.sci,archive_io_this_run=book.io,wall=time.monotonic()-book.start)
    save_json(book.root/'final.json',final);print('R860_FULL_ACTUAL_FINAL '+plain(final),flush=True)
    if error:raise SystemExit(1)
if __name__=='__main__':main()

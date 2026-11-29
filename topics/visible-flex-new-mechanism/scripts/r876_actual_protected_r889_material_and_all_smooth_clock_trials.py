"""Solve the complete R876 physical problem on the R889 protected material after the original budgets."""
import argparse
import json
import os
from pathlib import Path
import time
import traceback
from zipfile import ZipFile
import numpy as np
from r851_native_paid_book import ClockStop,plain,save_json,sha
from r862_actual_completed_world_donor import Original
from r862_locate_original_signed_field_and_clock_discrepancies import Native
from r876_actual_anchored_world_from_completed_finite_secants import Journal,RetainedBook
from r889_protected_material_and_full_closed_physical_reads import Source
from r889_full_material_smooth_clock_and_original_complete_physical_trials import run
from r889_actual_two_arc_and_conformal_variation_gate import protected_family
from r889_protected_radius_and_full_material_design import MATERIAL


def main():
    p=argparse.ArgumentParser()
    for name in ('request-path','config','parent','state'):p.add_argument('--'+name,type=Path,required=True)
    a=p.parse_args()
    if os.environ.get('GITHUB_ACTIONS')!='true' or os.environ.get('GITHUB_REPOSITORY','').lower()!='rogerhu12/math-research-public':
        raise SystemExit('public scientific allocation required')
    req=json.loads(a.request_path.read_bytes())
    for path,digest in req['source_sha256'].items():
        if sha(Path(path).read_bytes())!=digest:raise ValueError('different bound source '+path)
    root=a.parent;old=root/'original-attribution'/'original'
    receipt=json.loads((root/'complete-r876-physical-parent.json').read_bytes())
    r75=json.loads((old/'complete-r862-original-provider.json').read_bytes())
    inv=json.loads((old/'all-original-member-inventory.json').read_bytes())
    models=json.loads((old/'all-original-models-and-signed-material-units.json').read_bytes())
    final=json.loads((root/'final.json').read_bytes())
    cfg=json.loads(a.config.read_bytes())
    original880=root/'r880-complete'
    budget=json.loads((original880/'receipt.json').read_bytes())
    native880=(original880/'final.json').read_bytes()
    if (budget['source']!=req['scope']['actual_r880_84'] or budget['official_final']!=
        {'bytes':len(native880),'sha256':sha(native880)} or budget['counted_events']['saved']!=578):
        raise ValueError('different actual four-budget parent')
    report880=json.loads(native880)
    if (final['kind']!='finished_new_synchronized_full_shape_schedule' or final['all_new_units']!=57
        or final['next'] is not None or final['actual']['accepted']!=0 or final['actual']['frozen'] is not None):
        raise ValueError('the retained R862-105 endpoint is not the registered unchanged spatial parent')
    if not (receipt['source']==req['scope']['actual_r862_105'] and receipt['original_physical_native']>0 and receipt['identity']==final['identity']
            and receipt['original_75']==r75 and final['old_R862']['paid_units']==3884):
        raise ValueError('different original shape family or charge identity')
    old_id=json.loads((root/'input-identity.json').read_bytes())
    if cfg!=old_id['config']:raise ValueError('differing full physical schedule or tolerances')
    definition=dict(source=req['scope']['scientific_bindings'],parents=[r75['identity'],receipt['source'],receipt['identity']],
                    founder=r75['model_index'],material=MATERIAL,previous_budgets=budget['identity'],
                    original_budget_source=budget['source'],config=cfg,numpy=np.__version__)
    fresh=Journal(a.state,definition,cfg['seconds'])
    cp=a.state/'continuation.json'
    state=json.loads(cp.read_bytes()) if cp.is_file() else dict(identity=fresh.id,current=None,q=None,stage=0,
        history=[],frozen=None,accepted=0)
    if state['identity']!=fresh.id:raise ValueError('inconsistent exact new scientific state')
    reason='paid_partial';error=None
    with ZipFile(old/'original.zip') as z:
        n=Native(z,r75,inv);book=RetainedBook(root,n,final,fresh)
        try:
            key=[MATERIAL,budget['identity'],budget['official_final'],r75['identity']]
            gate=book.unit('r876_r889_predicate_for_all_design_parameters_before_full_shape_work',key,
                           lambda:protected_family(report880))
            if not gate['exact_family_gate']:raise ArithmeticError('protected metric entrance failed')
            state['material_eligibility']=key
            source=Source(book,n,models,Original(root/'r860-compact'),final,cfg,receipt['source'])
            reason=run(book,source,cfg,state,cp)
        except ClockStop:pass
        except Exception as exc:
            reason='scientific_error';error=repr(exc);traceback.print_exc()
        result=dict(kind=reason,identity=fresh.id,error=error,actual=state,next=fresh.next if reason=='paid_partial' else None,
                    new_material=MATERIAL,original_R880=dict(source=budget['source'],identity=budget['identity'],
                    charges=budget['counted_events'],original_cost=budget['cost']),old_normalized_columns_used=0,
                    old_paid=r75['paid_total'],old_columns=[len(m['columns']) for m in models],old_spectra=3,
                    original_84=receipt['original_84'],original_94_failure=receipt['original_failed_94'],
                    original_100_failure=receipt['original_failed_100'],original_105=dict(source=receipt['source'],
                        actual_native=receipt['original_physical_native'],actual_cost=receipt['original_physical_cost'],
                        accepted=receipt['accepted'],original_frontier=receipt['actual_next']),
                    original_R860=r75['original_R860'],original_R855=r75['original_R855_cost'],
                    original_parent_values_read=[len(s) for s in book.original_reads],whole_donor_verification=receipt['whole'],
                    new_native_units=len(fresh.saved),current_allocation_exclusive_science=fresh.cost,
                    current_allocation_archive_io=fresh.io,elapsed=time.monotonic()-fresh.start,continuous_shell_certified=False)
        save_json(a.state/'final.json',result);print('R876_R889_TRUE_MARKED_MATERIAL_AND_COMPLETE_PHYSICAL_STEPS',plain(result),flush=True)
    if error:raise SystemExit(1)


if __name__=='__main__':main()

"""Run the new simultaneous static material selection and its four primary cubic equations."""
import argparse
import json
from fractions import Fraction as Q
from pathlib import Path
from time import monotonic_ns
from r935_signed_octic_fifth_work_over_the_true_ground_and_its_elliptic_cubic import world
from r935_both_augmented_meridians_on_a_new_simultaneous_octic_root_box import Calibration
from r935_quartic_work_of_two_actual_regular_octic_jacobi_modes import Mixed,mixed_roots
from r935_normalized_ground_defect_and_parameter_derivatives_on_the_octic_rectangle import mids


def run(cfg,ground,operators,out):
    t0=monotonic_ns();excluded=0;cost={}
    doc=dict(identity=cfg['identity'],status='restoring both original jobs',events=[],finite_qualified=False)
    def io(fn):
        nonlocal excluded
        t=monotonic_ns()
        try:return fn()
        finally:excluded+=monotonic_ns()-t
    def paid(label,fn):
        t=monotonic_ns();io0=excluded
        try:return fn()
        finally:
            k,n=cost.get(label,(0,0));cost[label]=[k+1,n+monotonic_ns()-t-(excluded-io0)]
    def save():
        total=monotonic_ns()-t0-excluded
        doc.update(exclusive_science_ns=total,costs={**cost,'other active calculations':[1,total-sum(v[1] for v in cost.values())]})
        def write():
            p=out/'summary.tmp';p.write_text(json.dumps(doc,separators=(',',':'),allow_nan=False)+'\n');p.replace(out/'summary.json')
        io(write)
    def emit(k,v):
        doc['events'].append(dict(action=k,record=v))
        if k=='new static center':doc['binary_input']=v
        if k=='simultaneous root enclosure' and v['strict_double_meridian_root']:doc['last_certified_box']=v
        save()
        if k in ('new static center','projected joint quartic','genuine common cubic-compatible mixed first ray',
                 'genuine unique transverse mixed ray on the open q-squared strip','simultaneous root enclosure','new mixed second-order operator'):
            msg=({a:v[a] for a in ('center','gamma','newton_correction')} if k=='new static center' else
                 {a:v[a] for a in ('rectangle','contraction_rows','strict_double_meridian_root','positive_ground')}
                 if k=='simultaneous root enclosure' else v)
            io(lambda:print('SIMULTANEOUS_MERIDIANS',k,msg,flush=True))
    io(lambda:out.mkdir(exist_ok=True,parents=True));save()
    try:
        old,dep=io(lambda:[json.loads(p.read_text()) for p in (ground,operators)])
        p,o=cfg['source'],cfg['operators'];opts=cfg['analysis'];selection=cfg['selection']
        if not (old['identity']==p['identity'] and old['exclusive_science_ns']==p['fee'] and
                old['inherited_fee']==p['prior_fee'] and old['source']['metric']==p['metric'] and
                dep['identity']==o['identity'] and dep['task']=='operators' and dep['source']==p and
                dep['parameter_rectangle']==old['parameter_rectangle'] and dep['exclusive_science_ns']==o['fee'] and
                dep['all_six_odd_operators_proved'] and old['parameter_rectangle']['keeps_one_side']):
            raise ValueError('the original one-sided graph or its separate analytic norm receipt differs')
        rows={(z['harmonic'],z['stage']):z for z in dep['odd_inverse_records']}
        if len(rows)!=6 or set(rows)!={(k,8) for k in (3,5,7,9,11,13)} or rows[13,8]['border_T']!=0:
            raise ValueError('different published odd harmonics, stages, or thirteenth border')
        doc.update(source=p,operators=o,inherited_exclusive_fees=[p['fee'],o['fee']],profile_a=old['profile_a'],
                   sigma=old['sigma'],old_box=old['parameter_rectangle'],original_strip=old['selected_strip']);save()
        family=paid('restore original meridian geometry and norm receipts',lambda:world(old,cfg))
        engine=paid('original center for sharp new-box operator transfers',lambda:Calibration(family,rows,selection,emit))
        start=[mids(tuple(map(Q,old['selected_strip'][n]))) for n in ('b','d')]
        best,proof,fields=paid('new simultaneous meridian defects, derivatives, and root enclosure',lambda:engine.locate(start))
        doc.update(binary_input=best,static_proof=proof);save()
        if proof is None:
            doc['status']='directed common zero unresolved; the latest new material center is retained';return
        rect=tuple(tuple(map(Q,z)) for z in proof['rectangle'])
        plan=paid('common smaller analytic ellipses for both physical angular modes',lambda:Mixed(family,rect,opts,emit))
        q=Q(old['sigma'])
        coefs=paid('all new true even second-order inverses and the two physical cofactor projections',
                   lambda:plan.quartics(fields,q))
        roots=paid('strict sign tests and unsquared mixed-amplitude equations',lambda:mixed_roots(coefs,q,emit))
        doc.update(quartic=[[list(map(str,v)) for v in row] for row in coefs],mixed_roots=roots,
                   status='new static and mixed equations evaluated')
    except (ValueError,ArithmeticError,OverflowError) as ex:
        doc.update(status='remaining new conditions unresolved',reason=repr(ex))
        io(lambda:print('SIMULTANEOUS_MERIDIAN_STOP',repr(ex),flush=True))
    finally:
        save();io(lambda:print('SIMULTANEOUS_MERIDIAN_FINAL_FEE',doc['exclusive_science_ns'],flush=True))


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for key in ('config','ground','operators','out'):p.add_argument('--'+key,type=Path,required=True)
    a=p.parse_args();run(json.loads(a.config.read_text()),a.ground,a.operators,a.out)

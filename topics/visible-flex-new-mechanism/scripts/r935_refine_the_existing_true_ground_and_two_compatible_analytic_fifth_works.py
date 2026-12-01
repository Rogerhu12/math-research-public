"""Contract the true known quartic root, then evaluate both compatible works using the saved operator norms."""
import argparse
from fractions import Fraction as Q
from pathlib import Path
import json,time
from r935_polar_ground_interval_newton_and_cached_banach_bounds_for_all_lower_orders import contract,VerifiedPlan
from r935_cartesian_ambient_polar_stress_and_the_whole_sphere_fifth_work import reduced_work
from r935_evaluate_the_true_fifth_compatibility_works_from_the_first_three_analytic_meridian_fields import serial,enclosure


def run(cfg,source,out):
    start=time.monotonic_ns();io_ns=0
    def io(fn):
        nonlocal io_ns
        tick=time.monotonic_ns()
        try:return fn()
        finally:io_ns+=time.monotonic_ns()-tick
    io(lambda:out.mkdir(parents=True,exist_ok=True))
    doc=dict(identity=cfg['identity'],source=cfg['source'],status='reading published analytic inverse bounds',
             new_inverse_certifications=0,root_steps=[],nodes=[],fifth_sign_separated=False,continuous_qualification=False)
    def save():
        doc['exclusive_science_ns']=time.monotonic_ns()-start-io_ns
        def write():
            f=out/'summary.tmp';f.write_text(json.dumps(doc,separators=(',',':'),allow_nan=False)+'\n');f.replace(out/'summary.json')
        io(write)
    save()
    try:
        source_doc=io(lambda:json.loads(source.read_text()))
        if source_doc['exclusive_science_ns']!=cfg['source']['fee'] or len(source_doc['attempts'])!=2:
            raise ValueError('unexpected analytic receipts')
        old=source_doc['attempts'][cfg['selected_level']]
        reports={(x['k'],x['stage']):x['attempts'][-1] for x in old['inverse_attempts']}
        if len(reports)!=11 or not all(t['verified'] for t in reports.values()):
            raise ValueError('incomplete signed inverses for this ellipse schedule')
        lo,hi=map(Q,source_doc['true_ground_interval']);sig=Q(source_doc['mean']);ql,qh=map(Q,source_doc['positive_root'])
        doc.update(mean=str(sig),old_bracket=[str(lo),str(hi)],positive_root=[str(ql),str(qh)],
                   saved_ground_errors=[t['normalized_ground_error'] for t in source_doc['attempts']],
                   saved_norms=[dict(k=k,stage=i,radius=r['ellipse'],norm=r['augmented_inverse_upper']) for (k,i),r in reports.items()])
        save()
        print('PAID_GROUND_BUDGET',doc['old_bracket'],doc['saved_ground_errors'],flush=True)
        opts=dict(cfg['accuracy'],target_width=Q(cfg['accuracy']['target_width']))
        def trace(row):
            doc['root_steps'].append(row);save()
            print('CONTRACT_TRUE_GROUND',row['i'],[str(Q(row['new'][1])-Q(row['new'][0])),*row['slope']],flush=True)
        lo,hi,_=contract(lo,hi,opts,reports[3,8],trace)
        doc.update(refined_ground_bracket=[str(lo),str(hi)],status='using the narrower true root in the complete polar responses');save()
        plan=VerifiedPlan(lo,hi,opts,reports);V,A=plan.ground()
        doc['refined_ground_error']=str(Q(A.e,A.g.D));doc['ground_residual']=plan.inv[3,0].err[-1];save()
        edge=Q(-((-qh.numerator*256)//qh.denominator),256)
        # Test the two nodes nearest the actual compatible axes first.
        node_values=[edge,-edge,Q(0),edge/2,-edge/2];works=[]
        def budgets():
            return {f'{k}/{i}':v.err[-1] for (k,i),v in plan.inv.items()}
        for node in node_values:
            P=(sig+node,sig-node,Q(1));state=dict(q=str(node));doc['nodes'].append(state)
            W,j=plan.responses([V],1,P,2)
            state['through_second_order']=budgets();save()
            U,j=plan.responses([V,W],j,P,3)
            state['through_third_order']=budgets();save()
            low,high=reduced_work(plan,V,W,U,j,P)
            state['range']=[serial(low,True),serial(high,False)];works.append((node,(low,high)))
            print('NEW_REDUCED_ANALYTIC_NODE',node,state['range'],flush=True);save()
            if len(works)==2 and all(l<0<h and h-l>Q(opts['unresolved_node_width']) for _,(l,h) in works):
                doc['status']='two near-axis nodes remain too wide; individual ground and lower-order budgets retained';save();return
        values=[enclosure(works,x) for x in ((ql,qh),(-qh,-ql))]
        signs=[1 if l>0 else -1 if h<0 else 0 for l,h in values]
        doc.update(status='both actual compatible axes enclosed',actual_compatible_axes=[[serial(l,True),serial(h,False)] for l,h in values],
                   signs=signs,fifth_sign_separated=bool(signs[0] and signs[0]==signs[1]))
        print('REFINED_TRUE_FIFTH_INTERVALS',doc['actual_compatible_axes'],signs,flush=True);save()
    except (ArithmeticError,OverflowError,ValueError) as err:
        doc.update(status='partial validated computation returned',reason=repr(err));save()
        print('REFINED_TRUE_FIFTH_PARTIAL',repr(err),flush=True)
    except Exception as err:
        doc.update(status='unexpected interruption',reason=repr(err));save();raise
    finally:
        save();print('FINAL_REFINED_GROUND_FIFTH_FEE',doc['exclusive_science_ns'],flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('config','source','output'):p.add_argument('--'+k,type=Path,required=True)
    v=p.parse_args();run(json.loads(v.config.read_text()),v.source,v.output)

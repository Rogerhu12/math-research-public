"""Evaluate the compatible threefold fifth works after analytic meridian solves through degree three."""
import argparse
import json
import time
from fractions import Fraction as Q
from pathlib import Path
from r935_directed_meridian_polynomials_and_a_ground_state_comparison import Box,DEN
from r935_analytic_first_three_meridian_position_fields_at_the_exact_ground import Plan
from r935_directed_darboux_fifth_work_through_the_first_three_meridian_fields import compute


def serial(x,lower):
    # A 64-significant-bit outward dyadic. Scale dynamically for large intermediate bounds.
    if x==0:return '0'
    e=x.numerator.bit_length()-x.denominator.bit_length()-63
    step=Q(2)**e;q=x/step
    j=q.numerator//q.denominator if lower else -((-q.numerator)//q.denominator)
    return str(j*step)


def enclosure(items,box):
    bounds=Box.bounds(*box);result=Box(0)
    for x,(l,r) in items:
        basis=Box.exact(1)
        for y,_ in items:
            if y!=x:basis=basis*((bounds-y)/(x-y))
        result=result+basis*Box.bounds(l,r)
    return Q(result.a,DEN),Q(result.b,DEN)


def run(cfg,src,out):
    start=time.monotonic_ns();io_time=0
    def io(fn):
        nonlocal io_time
        t=time.monotonic_ns()
        try:return fn()
        finally:io_time+=time.monotonic_ns()-t
    io(lambda:out.mkdir(parents=True,exist_ok=True))
    doc=dict(identity=cfg['identity'],source=cfg['source'],attempts=[],status='recovering the existing exact ground and cubic curve',
             fifth_sign_separated=False,finite_material_amplitude_demonstrated=False,continuous_qualification=False)
    def save():
        doc['exclusive_science_ns']=time.monotonic_ns()-start-io_time
        def write():
            f=out/'summary.tmp';f.write_text(json.dumps(doc,separators=(',',':'),allow_nan=False)+'\n');f.replace(out/'summary.json')
        io(write)
    save()
    try:
        parent=io(lambda:json.loads(src.read_text()))
        if parent['exclusive_science_ns']!=cfg['source']['cost_ns'] or not all(v['proved'] for v in parent['spectra'].values()):
            raise ValueError('wrong published signed energy results')
        row=parent['true_parameter_choices'][cfg['mean_index']];sig=Q(row['mean']);ql,qh=map(Q,row['root_interval'])
        lo,hi=map(Q,parent['true_ground_bracket'])
        if not (0<ql<=qh<sig and Q(row['true_middle_thickness_ratio_lower'])>Q(1,10)):raise ValueError('unexpected compatible material')
        doc.update(true_ground_interval=[str(lo),str(hi)],mean=str(sig),positive_root=[str(ql),str(qh)],
                   restored_H1_gap_count=len(parent['spectra']),restored_H1_and_cubic_fee=parent['exclusive_science_ns']);save()
        for cfg0 in cfg['levels']:
            state=dict(name=cfg0['name'],inverse_attempts=[],node_works=[]);doc['attempts'].append(state);save()
            def record(row):
                state['inverse_attempts'].append(row);save()
                print('ANALYTIC_POLAR_OPERATOR',row['k'],row['stage'],[(x['N'],x['verified'],x['left_defect']) for x in row['attempts']],flush=True)
            try:
                plan=Plan(lo,hi,cfg0,record);V,A=plan.ground();state['normalized_ground_error']=str(Q(A.e,A.g.D));save()
                edge=Q(-((-qh.numerator*256)//qh.denominator),256)
                samples=[j*edge/2 for j in (-2,-1,0,1,2)];results=[]
                for node in samples:
                    l,r=compute(plan,sig,node,(V,1))
                    item=dict(q=str(node),range=[serial(l,True),serial(r,False)])
                    state['node_works'].append(item);results.append((node,(l,r)));save()
                    print('AUGMENTED_POLYNOMIAL_WORK',item,flush=True)
                # Off the compatible curve these are polynomial extensions in the chosen center gauge.
                # Only after evaluating at the published true square root do they represent true work.
                ranges=[enclosure(results,x) for x in ((ql,qh),(-qh,-ql))]
                signs=[1 if l>0 else -1 if r<0 else 0 for l,r in ranges]
                state.update(actual_compatible_axes=[[serial(l,True),serial(r,False)] for l,r in ranges],signs=signs,
                             whole_fifth_work_on_both_axes_enclosed=True)
                doc['fifth_sign_separated']=bool(signs[0] and signs[0]==signs[1]);save()
                print('TRUE_REDUCED_FIFTH_INTERVALS',state['actual_compatible_axes'],signs,flush=True)
                if doc['fifth_sign_separated']:break
            except (ArithmeticError,ValueError,OverflowError) as error:
                state['unresolved_reason']=repr(error);save()
                print('TRUE_REDUCED_FIFTH_UNRESOLVED',state['name'],repr(error),flush=True)
        doc['status']='returned the new directed meridian and fifth-work attempts';save()
        print('FINAL_DIRECTED_DARBOUX_FEE',doc['exclusive_science_ns'],flush=True)
    except Exception as error:
        doc.update(status='interrupted',exception=repr(error));save();raise


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('config','source','output'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();run(json.loads(a.config.read_text()),a.source,a.output)

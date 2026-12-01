"""Validate the cubic axis on the original octic rectangle, with the original eigenvalue enclosure retained."""
import argparse
import json
from fractions import Fraction as Q
from pathlib import Path
from numpy.linalg import LinAlgError
from time import monotonic_ns

from r935_the_actual_cubic_work_coefficients_across_the_returned_octic_rectangle import OcticPlan,cubic


def main(cfg,source,out):
    start=monotonic_ns()
    io_time=0
    costs={}
    doc=dict(identity=cfg['identity'],source=cfg['source'],attempts=[],qualified=False,
             sign_for_fifth_proved=False,continuous_qualification=False)
    def io(fn):
        nonlocal io_time
        t=monotonic_ns()
        try:return fn()
        finally:io_time+=monotonic_ns()-t
    def pay(key,fn):
        t=monotonic_ns();prior=io_time
        try:return fn()
        finally:
            row=costs.setdefault(key,[0,0])
            row[0]+=1;row[1]+=monotonic_ns()-t-(io_time-prior)
    io(lambda:out.mkdir(parents=True,exist_ok=True))
    def save():
        total=monotonic_ns()-start-io_time
        doc.update(exclusive_science_ns=total,costs={**costs,'unassigned decisions and current operation':
                                [1,total-sum(v[1] for v in costs.values())]})
        def write():
            p=out/'pending.json'
            p.write_text(json.dumps(doc,separators=(',',':'),allow_nan=False)+'\n')
            p.replace(out/'summary.json')
        io(write)
    save()
    try:
        old=io(lambda:json.loads(source.read_text()))
        ref=cfg['source']
        if (old['fixed_metric_sha256']!=ref['metric'] or old['exclusive_science_ns']!=ref['fee']
                or [v['accepted'] for v in old['branches']]!=ref['updates']):
            raise ValueError('wrong physical octic archive')
        # An exact identity of the previously completed directed rectangle is checked before its reuse.
        spectra=old[cfg['secondary_receipt_key']]
        if not isinstance(spectra,list):raise ValueError('expected the saved point and rectangle Sturm records')
        raw=spectra[1]
        if (list(map(Q,raw['b']))!=list(map(Q,cfg['b'])) or list(map(Q,raw['d']))!=list(map(Q,cfg['d']))
                or list(map(Q,raw['all_binary_parameter_spectra_between']))!=list(map(Q,cfg['secondary_interval']))
                or raw['index']!=1 or raw['frequency']!=13 or not raw['keeps_one_side']):
            raise ValueError('incorrect directed secondary receipt')
        a=Q.from_float(float(old['descriptor']['profile']['a']))
        sigma=Q(cfg['sigma'])
        b=tuple(map(Q,raw['b']));d=tuple(map(Q,raw['d']))
        doc.update(parameter_rectangle=raw,profile_a=str(a),mean=str(sigma),
                   condition='for every true zero of the primary ground in this rectangle',
                   source_fee=old['exclusive_science_ns'],status='evaluating the new octic cubic equations');save()
        for opts in cfg['levels']:
            st=dict(name=opts['name'],records=[])
            doc['attempts'].append(st)
            def record(x):
                st['records'].append(x);save()
                if 'harmonic' in x:
                    print('OCTIC_CUBIC_OPERATOR',x['harmonic'],x['stage'],x.get('size'),x['proved'],
                          x.get('left_defect',x.get('reused_full_rectangle_norm')),flush=True)
                else:
                    print('OCTIC_DIRECTED_CUBIC_COEFFICIENT',x,flush=True)
            try:
                plan=pay('octic square root/reciprocal and analytic potential',lambda:OcticPlan(a,b,d,opts,record))
                row=pay('new octic primary augmentation, even second-order fields and complete cubic works',lambda:cubic(plan,sigma))
                st.update(result=row);save()
                print('OCTIC_CUBIC_ROOT_ON_WHOLE_BOX',row,flush=True)
                if row['positive_simple_cubic_root']:
                    doc['all_primary_crossings_have_two_simple_cubic_roots']=True
                    break
                if opts.get('split_children') and all(p.ready for p in plan.inv.values()):
                    from itertools import product
                    children=[]
                    st['subrectangles']=children
                    def halves(v):
                        m=(v[0]+v[1])/2
                        return ((v[0],m),(m,v[1]))
                    for bsub,dsub in product(halves(b),halves(d)):
                        r=dict(b=list(map(str,bsub)),d=list(map(str,dsub)))
                        children.append(r);save()
                        child=pay('smaller physical parameter intervals, with saved full-box inverse bounds',
                                  lambda:OcticPlan(a,bsub,dsub,opts,record,plan))
                        r.update(result=pay('same cubic functional on a smaller parameter rectangle',
                                            lambda:cubic(child,sigma)))
                        save()
                    if all(c['result']['positive_simple_cubic_root'] for c in children):
                        ranges=[list(map(Q,c['result']['positive_q'])) for c in children]
                        st['full_positive_q']=[str(min(v[0] for v in ranges)),str(max(v[1] for v in ranges))]
                        doc['all_primary_crossings_have_two_simple_cubic_roots']=True
                        print('OCTIC_CUBIC_SUBDIVIDED_WHOLE_RECTANGLE',st['full_positive_q'],flush=True)
                        break
            except (ArithmeticError,ValueError,LinAlgError) as err:
                st['unresolved_reason']=repr(err);save()
                print('OCTIC_CUBIC_UNRESOLVED',opts['name'],repr(err),flush=True)
        doc['status']='all attempted enclosures returned';save()
    except Exception as err:
        doc.update(status='interrupted with the old receipt and all completed new operators retained',error=repr(err));save()
        raise
    finally:
        save()
        print('OCTIC_CUBIC_FINAL_FEE',doc['exclusive_science_ns'],flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    for name in ('config','source','output'):parser.add_argument('--'+name,type=Path,required=True)
    args=parser.parse_args()
    main(json.loads(args.config.read_text()),args.source,args.output)

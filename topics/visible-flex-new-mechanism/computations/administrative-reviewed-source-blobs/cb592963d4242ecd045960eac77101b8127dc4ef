"""Directed normalized ground faces, interval Newton and cubic coefficients on a retained strip of the actual octic rectangle."""
import argparse
import json
from fractions import Fraction as Q
from pathlib import Path
from time import monotonic_ns

from r935_normalized_ground_defect_and_parameter_derivatives_on_the_octic_rectangle import (
    BoxFamily, Data, interval_mul, mids, outer, ser, signed,
)
from r935_the_actual_cubic_work_coefficients_across_the_returned_octic_rectangle import cubic


def shifted(value,slope,offset):
    low,high=interval_mul(slope,offset)
    return value[0]+low,value[1]+high


def restrict(box,index,value):
    low=max(box[0],index-value[1]);high=min(box[1],index-value[0])
    if low>high:raise ArithmeticError('empty intersection around an already established root')
    return low,high


def run(cfg,src,out):
    start=monotonic_ns();io=0;costs={}
    doc=dict(identity=cfg['identity'],source=cfg['source'],strips=[],ground_evaluations=[],
             certified_primary_strips=[],qualified=False,exact_fifth_work_sign=False)
    out.mkdir(parents=True,exist_ok=True)
    def pay(name,call):
        t=monotonic_ns();before=io
        try:return call()
        finally:
            bucket=costs.setdefault(name,[0,0]);bucket[0]+=1
            bucket[1]+=monotonic_ns()-t-(io-before)
    def save():
        nonlocal io
        total=monotonic_ns()-start-io
        doc['exclusive_science_ns']=total
        doc['costs']={**costs,'other exact setup, choices and current operation':
                      [1,total-sum(x[1] for x in costs.values())]}
        t=monotonic_ns()
        try:
            tmp=out/'summary.tmp'
            tmp.write_text(json.dumps(doc,separators=(',',':'),allow_nan=False)+'\n')
            tmp.replace(out/'summary.json')
        finally:io+=monotonic_ns()-t
    save()
    try:
        t=monotonic_ns()
        try:old=json.loads(src.read_text())
        finally:io+=monotonic_ns()-t
        orig=cfg['source'];z=old['parameter_rectangle'];opts=cfg['analysis']
        b=tuple(map(Q,z['b']));d=tuple(map(Q,z['d']));a=Q(old['profile_a']);sigma=Q(old['mean'])
        if not (old['exclusive_science_ns']==orig['fee'] and old['source']['metric']==orig['metric']
                and b==tuple(map(Q,cfg['b'])) and d==tuple(map(Q,cfg['d'])) and
                sigma==Q(cfg['sigma']) and z['keeps_one_side'] and z['frequency']==13 and z['index']==1):
            raise ValueError('expected the unique previous analytic source and its signed secondary rectangle')
        track=old['attempts'][cfg['schedule']]
        records={(r['harmonic'],r['stage']):r for r in track['records']
                 if r.get('size') is not None and r.get('proved') is True}
        family=pay('new analytic coefficients and spaces using the stored five true norms',
                   lambda:BoxFamily(a,b,d,opts,records))
        doc.update(parameter_rectangle=z,profile_a=str(a),sigma=str(sigma),restored_inverse_records=list(records.values()),
                   inherited_fee=old['exclusive_science_ns'],ground_evaluations=family.paid);save()
        memo={}
        def point(x,y):
            key=x,y
            if key not in memo:
                memo[key]=pay('directed scalar ground defect at a new exact parameter point',
                              lambda:family.ground((x,x),(y,y))[0])
                save()
            return memo[key]
        def slopes(B,J,real):
            _,dv,report=pay('true two-parameter analytic derivatives and ground positivity',
                            lambda:family.ground(B,J,(0,1),real))
            save()
            return dv,report
        global_dv,global_rec=slopes(b,d,True)
        doc['full_box_gradients']={str(k):ser(v) for k,v in global_dv.items()};save()
        centers=[mids(d)]
        # Choosing a center uses nominal data. Each subsequent strip uses independent enclosures.
        if signed(global_dv[1]):
            m=mids(d);y=m-mids(point(mids(b),m))/mids(global_dv[1])
            if d[0]<y<d[1]:
                scaled=y*(1<<opts['bits'])
                centers.append(Q(round(scaled),1<<opts['bits']))
        centers.extend(d[0]+(d[1]-d[0])*Q(f) for f in opts['other_centers'])
        target=None
        for dc in dict.fromkeys(centers):
            if not d[0]<dc<d[1]:continue
            a0=point(b[0],dc);a1=point(b[1],dc)
            for bits in [0,*opts['strip_bits']]:
                J=d if bits==0 else (max(d[0],dc-Q(1,1<<bits)),min(d[1],dc+Q(1,1<<bits)))
                delta=J[0]-dc,J[1]-dc
                dv,info=global_dv,global_rec
                left=shifted(a0,dv[1],delta);right=shifted(a1,dv[1],delta)
                positive=Q(info['inf_normalized_ground_lower'])>0
                if (not positive or not signed(dv[0])) and J!=d:
                    dv,info=slopes(b,J,True)
                    left=shifted(a0,dv[1],delta);right=shifted(a1,dv[1],delta)
                    positive=Q(info['inf_normalized_ground_lower'])>0
                opposite=signed(left)*signed(right)==-1
                rec=dict(center=str(dc),d=ser(J),left=ser(left),right=ser(right),
                         positive_ground=positive,gamma_b=ser(dv[0]),opposite_faces=opposite,
                         primary_exists_for_every_d=positive and opposite,
                         unique_normalized_ground_graph=positive and opposite and bool(signed(dv[0])))
                doc['strips'].append(rec)
                if rec['primary_exists_for_every_d']:
                    doc['certified_primary_strips'].append(len(doc['strips'])-1)
                    if target is None or J[1]-J[0]<target[1][1]-target[1][0]:
                        target=(dc,J,dv,rec)
                save()
                print('NEW_OCTIC_PRIMARY_FACES',str(dc),bits,ser(left),ser(right),positive,signed(dv[0]),flush=True)
            if target is not None:break
        if target is not None:
            dc,J,dv,rec=target;B=b;delta=J[0]-dc,J[1]-dc
            contraction=[];doc['selected_strip']=dict(d=ser(J),at=str(dc),b=ser(B),contractions=contraction);save()
            for step in range(opts['newton_steps']):
                if not signed(dv[0]):break
                m=mids(B);v=shifted(point(m,dc),dv[1],delta)
                quotient=interval_mul(v,(1/dv[0][1],1/dv[0][0]))
                raw=restrict(B,m,quotient)
                Bnew=outer(raw,family.sp[0].D)
                Bnew=(max(B[0],Bnew[0]),min(B[1],Bnew[1]))
                contraction.append(dict(before=ser(B),after=ser(Bnew),value=ser(v),
                                        slope_b=ser(dv[0]),slope_d=ser(dv[1])))
                doc['selected_strip']['b']=ser(Bnew);save()
                if Bnew==B:break
                B=Bnew
                if step in (0,2):
                    dv,_=slopes(B,J,False)
            plan=pay('actual root strip and its high-precision octic polar fields',lambda:Data(family,B,J))
            work_records=[];doc['selected_strip']['work_records']=work_records
            def record(r):
                work_records.append(r);save()
            plan.record=record
            try:
                result=pay('two true cubic coefficient integrals over the proved primary strip',lambda:cubic(plan,sigma))
                doc['selected_strip']['cubic']=result
                print('NEW_OCTIC_PRIMARY_STRIP_CUBIC',ser(B),ser(J),result,flush=True)
            finally:
                doc['selected_strip']['polar_solver_error_budgets']={str(k):v.err for k,v in plan.inv.items()}
        doc['status']='all computed face/strip results returned';save()
    except Exception as e:
        doc.update(status='stopped with all completed new enclosures and exact input receipts retained',error=repr(e));save()
        raise
    finally:
        save();print('NORMALIZED_OCTIC_STRIP_EXCLUSIVE_FEE',doc['exclusive_science_ns'],flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    for key in ('config','source','output'):parser.add_argument('--'+key,type=Path,required=True)
    args=parser.parse_args();run(json.loads(args.config.read_text()),args.source,args.output)

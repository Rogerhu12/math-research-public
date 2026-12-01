"""Enclose both fifth works on the authenticated octic middle strip and on each full-graph endpoint."""
import argparse
import json
from fractions import Fraction as Q
from pathlib import Path
from time import monotonic_ns

from r935_normalized_ground_defect_and_parameter_derivatives_on_the_octic_rectangle import interval_mul,mids,outer,ser,signed
from r935_the_actual_cubic_work_coefficients_across_the_returned_octic_rectangle import cubic
from r935_signed_octic_fifth_work_over_the_true_ground_and_its_elliptic_cubic import world,certify,Fifth,evaluate
from r935_global_reach_and_diameter_of_compatible_central_octic_ellipses import whole_middle


def values(x):
    return tuple(map(Q,x))


def interpolate(samples,interval):
    result=Q(0),Q(0)
    for x,fx in samples:
        basis=Q(1),Q(1)
        for y,_ in samples:
            if x==y:continue
            v=[(a-y)/(x-y) for a in interval]
            basis=interval_mul(basis,(min(v),max(v)))
        lo,hi=interval_mul(fx,basis)
        result=result[0]+lo,result[1]+hi
    return result


def run(cfg,source,operators,out,location):
    t0=monotonic_ns();excluded=0;costs={}
    doc=dict(identity=cfg['identity'],task=location,source=cfg['source'],status='restoring the actual normalized graph',
             physical_qualification=False,attempts=[],ground_face_steps=[],field_progress=[],fifth_nodes=[])
    def io(fn):
        nonlocal excluded
        t=monotonic_ns()
        try:return fn()
        finally:excluded+=monotonic_ns()-t
    def paid(label,fn):
        t=monotonic_ns();excluded0=excluded
        try:return fn()
        finally:
            rec=costs.setdefault(label,[0,0]);rec[0]+=1;rec[1]+=monotonic_ns()-t-(excluded-excluded0)
    def save():
        total=monotonic_ns()-t0-excluded
        doc['exclusive_science_ns']=total
        doc['costs']={**costs,'other current scientific operations':[1,total-sum(v[1] for v in costs.values())]}
        def write():
            f=out/'summary.tmp';f.write_text(json.dumps(doc,separators=(',',':'),allow_nan=False)+'\n')
            f.replace(out/'summary.json')
        io(write)
    def say(*msg):io(lambda:print(*msg,flush=True))
    def restored(p):return io(lambda:json.loads(p.read_text()))
    io(lambda:out.mkdir(exist_ok=True,parents=True));save()
    try:
        old=restored(source);p=cfg['source']
        if (old['identity']!=p['identity'] or old['exclusive_science_ns']!=p['fee'] or old['inherited_fee']!=p['prior_fee']
            or old['source']['metric']!=p['metric'] or old['parameter_rectangle']['frequency']!=13
            or not old['parameter_rectangle']['keeps_one_side'] or not old['selected_strip']['cubic']['positive_simple_cubic_root']):
            raise ValueError('the exact previous ground, cubic, metric or original cost does not match')
        z=old['parameter_rectangle'];B,D=values(z['b']),values(z['d']);sigma=Q(old['sigma'])
        graph=next(x for x in old['strips'] if x['unique_normalized_ground_graph'] and x['positive_ground']
                   and x['opposite_faces'] and values(x['d'])==D)
        f=paid('restore five earlier norm rows and form the new complex ellipses',lambda:world(old,cfg))
        doc.update(parameter_rectangle=z,profile_a=str(f.a),sigma=str(sigma),original_full_graph=graph,
                   ground_face_evaluations=f.paid,inherited_inverse_records=old['restored_inverse_records'],
                   inherited_exclusive_science_ns=old['exclusive_science_ns'])
        save()
        if location=='operators':
            def emit(row):
                doc['attempts'].append(row);save()
                say('NEW_ODD_NORM',row['harmonic'],row.get('border_T'),row.get('size'),row['proved'],row.get('left_defect'))
            rows,_=paid('six new full-rectangle analytic odd operators including the bordered thirteenth',lambda:certify(f,cfg,emit))
            doc.update(odd_inverse_records=list(rows.values()),all_six_odd_operators_proved=len(rows)==6)
            return
        dep=restored(operators)
        if (dep['task']!='operators' or dep['identity']!=cfg['identity'] or dep['source']!=p or
            dep['parameter_rectangle']!=z or dep['inherited_exclusive_science_ns']!=p['fee']):
            raise ValueError('the required common-run analytic operator receipt is not for this rectangle')
        odd={(r['harmonic'],r['stage']):r for r in dep.get('attempts',[]) if r.get('proved')}
        doc.update(common_operator_fee_not_added=dep['exclusive_science_ns'],odd_inverse_records=list(odd.values()))
        if location=='central':
            block=old['selected_strip'];J=values(block['d']);B=values(block['b'])
            cr=block['cubic'];doc['cubic_source']='proved in the archived root strip, no repeated calculation'
        else:
            j=0 if location=='left' else 1
            J=(D[j],D[j]);slope=values(old['full_box_gradients']['0'])
            for it in range(cfg['face_steps']):
                if not signed(slope):break
                m=mids(B)
                v=paid('normalized ground defect at a new endpoint center',lambda:f.ground((m,m),J)[0])
                q=interval_mul(v,(1/slope[1],1/slope[0]))
                raw=(max(B[0],m-q[1]),min(B[1],m-q[0]))
                if raw[0]>raw[1]:raise ArithmeticError('a Newton box lost the certified primary root')
                u=outer(raw,f.sp[0].D);u=(max(B[0],u[0]),min(B[1],u[1]))
                doc['ground_face_steps'].append(dict(old=ser(B),new=ser(u),value=ser(v),slope=ser(slope)));save()
                if u==B:break
                B=u
                if it in (0,2):
                    nxt=paid('reduced-box b derivative of the same augmented primary equation',lambda:f.ground(B,J,(0,))[1][0])
                    slope=max(slope[0],nxt[0]),min(slope[1],nxt[1])
                    if slope[0]>slope[1]:raise ArithmeticError('inconsistent directed derivative bounds')
            cr=None
        plan=paid('octic root field for this actual parameter strip or endpoint',lambda:Fifth(f,B,J,odd))
        ground=paid('normalized threefold mode on this parameter box',plan.ground)
        plan.ground=lambda:ground
        def record(r):
            doc['field_progress'].append(r);save()
        plan.record=record
        if cr is None:
            cr=paid('two original cubic coefficient integrals at this new endpoint',lambda:cubic(plan,sigma))
            doc['cubic_source']='new genuine endpoint solve'
        doc.update(b=ser(B),d=ser(J),cubic=cr);save()
        say('NORMALIZED_FIFTH_DOMAIN',location,ser(B),ser(J),cr)
        if not cr.get('positive_simple_cubic_root'):return
        qr=values(cr['positive_q'])
        doc['middle']=paid('whole central diameter and both signed ordered normal-ball bounds',
                           lambda:whole_middle(B,J,f.a,sigma,qr,cfg['tube_budget'],cfg['diameter_tiles'],Q(cfg['tube_target'])))
        save();say('COMPATIBLE_CENTRAL_ELLIPSE',location,doc['middle'])
        if set(odd)!={(k,8) for k in (3,5,7,9,11,13)}:
            doc['fifth_status']='unresolved because the new common job did not certify every required odd norm'
            return
        denominator=1<<96
        edge=Q(-((-qr[1]*denominator)//1),denominator)
        nodes=[edge,-edge,Q(0),edge/2,-edge/2];samples=[]
        for node in nodes:
            def progress(name,pp,result=None):
                doc['field_progress'].append(dict(node=str(node),completed=name,result=result,
                    last_errors={str(k):x.err[-1] for k,x in pp.inv.items() if x.err}))
                save()
            try:
                interval,log=paid('complete Cartesian lower fields and normalized ambient fifth integral',
                                  lambda:evaluate(plan,ground[0],(sigma+node,sigma-node,Q(1)),progress))
                samples.append((node,interval))
                row=dict(q=str(node),bounds=ser(interval),details=log)
            except (ValueError,ArithmeticError) as ex:
                row=dict(q=str(node),error=repr(ex))
            doc['fifth_nodes'].append(row);save()
            say('NORMALIZED_FIFTH_POLYNOMIAL_NODE',location,str(node),row.get('bounds'),row.get('error'))
        if len(samples)!=len(nodes):
            doc['fifth_status']='some coefficient-node intervals are unresolved';return
        gamma=plan.inv[13,8].gamma;doc['secondary_border_defect']=ser(gamma)
        component={}
        for sign,iv in [('positive',qr),('negative',(-qr[1],-qr[0]))]:
            val=interpolate(samples,iv);item=dict(normalized_bounds=ser(val),sign=signed(val))
            if signed(gamma):
                actual=interval_mul(val,(1/gamma[1],1/gamma[0]))
                item.update(actual_work=ser(actual),actual_sign=signed(actual))
            component[sign]=item
        doc['reflection_axes']=component
        doc['same_nonzero_sign_both_axes']=bool(component['positive']['sign'] and component['positive']['sign']==component['negative']['sign'])
        doc['fifth_status']='independent directed enclosures returned'
        say('TWO_COMPATIBLE_NORMALIZED_FIFTH_WORKS',location,component,ser(gamma))
    except Exception as exc:
        doc.update(status='interrupted with all completed enclosures retained',error=repr(exc));raise
    finally:
        if 'error' not in doc:doc['status']='requested operations returned'
        save();say('OCTIC_FIFTH_EXCLUSIVE_NS',location,doc['exclusive_science_ns'])


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    for arg in ('config','source','output'):ap.add_argument('--'+arg,type=Path,required=True)
    ap.add_argument('--operators',type=Path);ap.add_argument('--location',choices=['operators','central','left','right'],required=True)
    v=ap.parse_args();run(json.loads(v.config.read_text()),v.source,v.operators,v.output,v.location)

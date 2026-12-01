"""Cover the earlier proven threefold ground graph between its two opposite actual fifth-work faces."""
import argparse
from fractions import Fraction as Q
import json
from pathlib import Path
from time import monotonic_ns

from r935_both_augmented_meridians_on_a_new_simultaneous_octic_root_box import Calibration
from r935_global_reach_and_diameter_of_compatible_central_octic_ellipses import whole_middle
from r935_normalized_ground_defect_and_parameter_derivatives_on_the_octic_rectangle import (
    Data,interval_mul,ser,signed)
from r935_signed_octic_fifth_work_over_the_true_ground_and_its_elliptic_cubic import world,Fifth
from r935_the_actual_cubic_work_coefficients_across_the_returned_octic_rectangle import cubic
from r935_verify_the_even_polar_responses_for_a_general_octic_meridian import certify_operator


def val(v):return tuple(map(Q,v))
def plus(a,b):return a[0]+b[0],a[1]+b[1]
def neg(a):return -a[1],-a[0]
def intersect(*a):
    t=max(v[0] for v in a),min(v[1] for v in a)
    if t[0]>t[1]:raise ArithmeticError('disjoint enclosures for the actual ground graph')
    return t


def run(cfg,docs,out,task):
    old,ops,left,right=docs;begin=monotonic_ns();excluded=0
    doc=dict(identity=cfg['identity'],task=task,pins=cfg['pins'],events=[],status='restoring')
    def io(fn):
        nonlocal excluded
        t=monotonic_ns()
        try:return fn()
        finally:excluded+=monotonic_ns()-t
    def save():
        doc['exclusive_science_ns']=monotonic_ns()-begin-excluded
        def put():
            p=out/'summary.tmp';p.write_text(json.dumps(doc,separators=(',',':'))+'\n')
            p.replace(out/'summary.json')
        io(put)
    def emit(name,row):
        doc['events'].append(dict(action=name,record=row));save()
        io(lambda:print('EARLIER_OCTIC_WHOLE_GROUND',task,name,row if name in
              ('interior cover','covered angular inverse','conclusion') else list(row),flush=True))
    io(lambda:out.mkdir(exist_ok=True,parents=True))
    try:
        for p,o in zip(cfg['pins'],docs,strict=True):
            if o['identity']!=p['identity'] or o['exclusive_science_ns']!=p['fee']:
                raise ValueError('an authenticated input or closing ledger differs')
        z=old['parameter_rectangle'];B0,D0=val(z['b']),val(z['d'])
        g=next(a for a in old['strips'] if a['unique_normalized_ground_graph'] and a['positive_ground']
               and a['opposite_faces'] and val(a['d'])==D0)
        if not g or not z['keeps_one_side'] or ops['task']!='operators' or not ops['all_six_odd_operators_proved']:
            raise ValueError('the earlier graph or common operator certificate was lost')
        rows={(r['harmonic'],r['stage']):r for r in ops['odd_inverse_records'] if r['proved']}
        sigma=Q(old['sigma']);f=world(old,cfg)
        for j,face in enumerate((left,right)):
            if (face['task']!=('left','right')[j] or val(face['d'])!=(D0[j],D0[j]) or
                face['parameter_rectangle']!=z or face['source']!=ops['source'] or ops['parameter_rectangle']!=z
                or not face['cubic']['positive_simple_cubic_root'] or signed(val(face['secondary_border_defect']))!=-1):
                raise ValueError('a face does not lie on this same continued graph')
            if any(signed(val(face['reflection_axes'][s]['actual_work']))!=(-1,1)[j]
                   for s in ('positive','negative')):raise ValueError('missing an actual opposite work sign')
        grads=old['full_box_gradients']
        if '1' not in grads or not signed(val(grads['0'])):
            _,grads,_=f.ground(B0,D0,(0,1))
            gb,gd=grads[0],grads[1]
        else:gb,gd=val(grads['0']),val(grads['1'])
        if not signed(gb):raise ArithmeticError('uncertain central graph derivative')
        slope=interval_mul(neg(gd),(1/gb[1],1/gb[0]))
        anchors=[val(o['b']) for o in (left,right)]
        def transport(ref,J,j,s):
            return plus(ref,interval_mul(s,(J[0]-D0[j],J[1]-D0[j])))
        def strip(J):
            return intersect(B0,*[transport(a,J,j,slope) for j,a in enumerate(anchors)])
        B=strip(D0)
        emit('true parameter enclosure on the full graph',dict(b=ser(B),d=ser(D0),bprime=ser(slope)))
        if task in ('even','odd'):
            ks=list(range(10,29,2)) if task=='even' else list(range(15,24,2))
            record=[];unresolved=[];opt=cfg['certificate'];r=f.sp[8]
            op=Data(f,B,D0,root_only=True).regular.shrink(r)
            for k in ks:
                for n in opt['sizes']:
                    try:row=certify_operator(k,(k*k-1)*op,n,opt['cut'],opt['max_columns'],Q(opt['margin']))[0]
                    except (ValueError,ArithmeticError,OverflowError) as e:row=dict(harmonic=k,proved=False,error=repr(e))
                    emit('covered angular inverse',row)
                    if row['proved']:record.append(k);break
                else:unresolved.append(k)
            final=dict(whole_graph_new_ordinary_inverses=record,unresolved=unresolved,radius=str(r.r))
        else:
            cal=Calibration(f,rows,cfg['certificate'],lambda _,v:None)
            _v,jac,_fields,receipt=cal.observe((B,D0),derivative=True)
            full_slope=plus(jac[1][1],interval_mul(jac[1][0],slope))
            edges=[val(o['secondary_border_defect']) for o in (left,right)]
            emit('full secondary derivative along the ground',dict(jacobian=[[ser(v) for v in row] for row in jac],
                 actual_graph_slope=ser(full_slope),secondary_bounds=[ser(v) for v in edges],receipt=receipt))
            open_=[(D0,0)];passed=[];miss=[]
            while open_:
                J,depth=open_.pop();X=strip(J)
                plan=Fifth(f,X,J,rows);plan.record=lambda v:None
                d=intersect(plan.solver(13,8).gamma,*[transport(a,J,j,full_slope) for j,a in enumerate(edges)])
                cr=cubic(plan,sigma)
                mid=None
                if signed(d) and cr.get('positive_simple_cubic_root'):
                    mid=whole_middle(X,J,f.a,sigma,val(cr['positive_q']),cfg['certificate']['tube_budget'],
                                     cfg['certificate']['diameter_tiles'],Q(cfg['certificate']['tube_target']))
                flag=signed(d)==-1 and bool(cr.get('positive_simple_cubic_root'))
                thick=bool(mid and mid['genuine_middle_one_tenth'])
                r=dict(b=ser(X),d=ser(J),gamma=ser(d),cubic=cr,middle=mid,work_continues=flag,
                       strict_initial_thickness=thick,depth=depth)
                emit('interior cover',r)
                if flag and thick:passed.append(r)
                elif depth<cfg['certificate']['max_depth']:
                    m=sum(J)/2;open_.extend([((m,J[1]),depth+1),((J[0],m),depth+1)])
                else:miss.append(r)
            leaves=passed+miss
            full=bool(leaves) and all(r['work_continues'] for r in leaves)
            final=dict(complete_cover=full,all_initially_thick=all(r['strict_initial_thickness'] for r in leaves),
                leaves=len(leaves),open_metric_or_thickness_pieces=len(miss),
                fifth_zero_on_each_principal_axis_from_its_own_opposite_faces=full)
        doc['status']='all assigned directed tests returned';doc['result']=final;emit('conclusion',final)
    finally:
        save();io(lambda:print('EARLIER_OCTIC_WHOLE_GROUND_EXCLUSIVE_NS',task,doc['exclusive_science_ns'],flush=True))


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('config','ground','operators','left','right','out'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--task',choices=('graph','even','odd'),required=True)
    a=p.parse_args();cfg=json.loads(a.config.read_text());docs=[json.loads(v.read_text()) for v in
        (a.ground,a.operators,a.left,a.right)]
    run(cfg,docs,a.out,a.task)

"""Build and independently verify every analytic physical column before whole-column TSQR.

The frozen R825 implementation consumes our paid column pointers and real test
receipts. Its Householder hierarchy and full spectrum operate on those columns.
"""
import numpy as np
from r785_actual_matched_pose_search import arrays
from r825_full_physical_householder import encoded_side,complete_model
from r825_paid_cap_and_material_carrier import token
from r854_full_scalar_and_world_response import ActualResponse


def complete_analytic(book,tag,active,station,base,cfg):
    x=station.expand(active)
    n=len(active);base_rows=base['work_rows'];count=len(base_rows)
    state=station.state(x)
    if not bool(state['regular']):return None,dict(reason='true center scalar unavailable')
    key=tag+'_actual_row_and_world_variation'
    prefix=station.tag.split('_offset_')[0]+'_response_material_'+token(x)
    op=None
    primary=[];norm=[]
    def full(d):
        v=np.zeros_like(x);v[station.active]=d
        return v
    def attempt(direction):
        nonlocal op
        if op is None:op=ActualResponse(book,prefix,station.f,state,station.offset,station.mu,cfg)
        return op.local(full(direction),'work')
    for i in range(n):
        colkey=key+f'_column_{i}'
        def column(i=i):
            d=np.zeros(n);d[i]=1.
            info=attempt(d)
            if info['rows'].shape!=base_rows.shape:raise ValueError('physical row order/size mismatch')
            gap=np.max(abs(info['rows']-base_rows))
            # Genuine baseline still comes from the unchanged read. Rotationally
            # equivalent determinant formulas can differ in their IEEE evaluation.
            scale=max(1.,np.max(abs(base_rows)))
            info.pop('rows')
            info.update(regular=np.array(np.isfinite(info['column']).all()),l2=np.linalg.norm(info['column']),
                        baseline_gap=np.array(gap),baseline_scale=np.array(scale),x=active)
            return info
        dest=colkey+'_response'
        obj=arrays(book,dest,column)
        if not bool(obj['regular']) or obj['baseline_gap']>cfg['baseline_roundoff']*obj['baseline_scale']:
            return None,dict(reason='base analytic/read physical discrepancy',column=i,
                             maximum=float(obj['baseline_gap']))
        book.once(colkey,lambda:dict(kind='accepted_column',target=dest))
        primary.append(dest);norm.append(float(obj['l2']))
    scale=1/np.maximum(norm,cfg['minimum_column_norm'])
    def predicts(d):
        return sum((v*arrays(book,k,lambda:None)['column'] for v,k in zip(d,primary,strict=True)),np.zeros(count))
    for j in range(2):
        result_key=key+f'_complete_check_result_{j}'
        if result_key in book.data:
            prev=book.data[result_key]
            if prev['passed']:continue
            return None,dict(reason='previously unpaid or failed physical linear check',direction=j,actual=prev['actual'])
        vec=np.cos((np.arange(n)+1)*(1.17+.83*j));vec/=np.linalg.norm(vec)
        d=vec*scale;d/=max(np.linalg.norm(d),1.)
        def prediction():
            obj=attempt(d);val=predicts(d);common=obj['column']
            left=common.copy();right=common.copy();m=len(obj['signed_world_left'])
            left[-m:]=obj['signed_world_left'];right[-m:]=obj['signed_world_right']
            return dict(d=d,pred=val,independent_linear=common,left=left,right=right,
                        nonsmooth=obj['world_branch'],baseline_gap=np.max(abs(obj['rows']-base_rows)))
        pred=arrays(book,key+f'_complete_check_prediction_{j}',prediction)
        additive=np.linalg.norm(pred['pred']-pred['independent_linear'])
        lim=cfg['check_atol']+cfg['check_rtol']*max(np.linalg.norm(pred['pred']),1.e-12)
        match=additive<=lim and pred['baseline_gap']<=cfg['baseline_roundoff']*max(1.,max(abs(base_rows)))
        out=[];passed=False
        if match:
            for k,eps in enumerate(cfg['check_steps']):
                signed=[encoded_side(book,station,key+f'_check_{j}_{k}_side_{sgn}',active+sgn*eps*d,'work')
                        for sgn in (-1,1)]
                if not all(bool(a['regular']) for a in signed):continue
                def verify():
                    l=(base_rows-signed[0]['rows'])/eps;r=(signed[1]['rows']-base_rows)/eps
                    center=.5*(l+r);wanted=.5*(pred['left']+pred['right'])
                    diff=float(np.linalg.norm(center-wanted));size=max(np.linalg.norm(center),np.linalg.norm(wanted),1.e-12)
                    # Split the actually active non-Frechet rows. All other
                    # rows must meet the original independent, entire-vector test.
                    m=len(pred['nonsmooth']);split=pred['nonsmooth']
                    left_gap=np.linalg.norm((l[-m:]-pred['left'][-m:])[split])
                    right_gap=np.linalg.norm((r[-m:]-pred['right'][-m:])[split])
                    bound=cfg['check_atol']+cfg['check_rtol']*size
                    return dict(eps=float(eps),difference=diff,size=float(size),left_gap=float(left_gap),
                                right_gap=float(right_gap),passed=bool(max(diff,left_gap,right_gap)<=bound))
                trial=book.once(key+f'_complete_check_{j}_{k}_error',verify)
                out.append(trial)
                if trial['passed']:passed=True;break
        book.once(result_key,lambda:dict(passed=passed,actual=out,additivity_gap=float(additive),
                      common_limit=float(lim),nonsmooth_rows=int(np.count_nonzero(pred['nonsmooth']))))
        if not passed:return None,dict(reason='actual two-sided entire-row analytic test failed',direction=j,actual=out)
    return complete_model(book,key,active,station,base,cfg,())

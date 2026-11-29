"""Use a complete, labeled R876 Jacobian and test the new R898 inequalities on both true finite worlds."""
import numpy as np

from r851_native_paid_book import aid, plain
from r862_full_closed_shape_and_independent_jacobian import both
from r862_two_real_signed_worlds_at_the_original_material_labels import relative
from r876_full_linear_corrections_and_both_physical_direction_tests import model
from r898_gram_and_curvature_rows_in_the_observed_metric import Center, independent_rows

COLUMN='r876_complete_position_metric_and_both_shell_column'
SIGNED='r876_real_signed_state_and_all_original_physical_rows'
SCORES=('eta','curvature','ordered_ball','revolved_gap','diameter','image_distance','grip')


def old_verdict(initial,actual):
    score0=np.asarray([v['summary']['score'] for v in initial])
    merit0=np.asarray([v['summary']['merit'] for v in initial])
    if not all(v['regular'] for v in actual):
        return dict(accepted=False,irregular=[j for j,v in enumerate(actual) if not v['regular']])
    score=np.asarray([v['summary']['score'] for v in actual])
    merit=np.asarray([v['summary']['merit'] for v in actual])
    limit=score0+np.maximum(5.e-12,.025*score0)
    return dict(accepted=bool(np.all(score<=limit) and np.all(merit<merit0)),
                rejected_scores=[[SCORES[k] for k in range(7) if not score[j,k]<=limit[j,k]] for j in range(2)],
                rejected_merits=[int(j) for j in range(2) if not merit[j]<merit0[j]])


def full_model(book,readers,q,active,cfg):
    key=[[r.key for r in readers],aid(q),list(active)]
    old=book.original_models.get(plain(key))
    if old is None:
        _,checks,_=model(book,readers,q,active,cfg)
    else:
        report=book.original('r876_true_model_and_all_complete_physical_trials',old['full_trial_key'])['info']
        checks=report['checks']
        if plain(checks)!=plain(old['checks']) or len(report['trials'])!=old['trials']:
            raise ValueError('different archived finite direction or trial table')
    obs=[r.observe(q) for r in readers]
    centers=[Center(r.grid.t,r.grid.phi,r.field(q),o) for r,o in zip(readers,obs,strict=True)]
    nr=[len(c.base_rows) for c in centers];split=nr[0]
    def extra(v):
        if v.shape!=(sum(nr),):raise ValueError('two original row counts differ')
        return np.r_[centers[0].column(v[:split]),centers[1].column(v[split:])]
    def extend(v):return np.concatenate((v,extra(v)))
    residual=np.concatenate([c.base_rows for c in centers]+[c.rows for c in centers])
    if old is not None:
        book.unit('r898_original_trial_rejections_and_actual_curvature_extrema',key,
            lambda:dict(physical_peaks=[c.peaks for c in centers],original_q=key[1],
                old_array_key=old['full_trial_key'],trials=[dict(ridge=t['ridge'],factor=t['factor'],q=aid(t['q']),
                actual=t['actual'],verdict=old_verdict(report['old'],t['actual'])) for t in report['trials']]))
    def required(kind,k):
        value=book.original(kind,k) if old is not None else book.calculated(kind,k)
        if value is None:raise FileNotFoundError('missing original mathematical operand '+kind)
        return value
    nc=len(active);J=np.empty((len(residual),nc))
    for j,index in enumerate(active):
        col=required(COLUMN,key+[int(index)])['column'];J[:sum(nr),j]=col
        J[sum(nr):,j]=book.unit('r898_all_six_normalized_minor_directions_on_both_grids',key+[int(index)],
                                lambda:extra(col))
    tests=[]
    for check,seed in zip(checks,cfg['check_seeds'],strict=True):
        if check['seed']!=seed:raise ValueError('different original independent direction')
        sk=key+[seed];v=required('r876_actual_direction_for_the_complete_material',sk)
        proof=required('r876_summed_column_image_and_independent_analytic_field_image',sk)
        product=J@v[active];direct=extend(proof['direct']);newproduct=product[sum(nr):]
        proof_error=float(relative(direct[sum(nr):],newproduct))
        full_error=float(relative(direct,product))
        signed=[]
        for record,step in zip(check['signed'],cfg['check_sizes'],strict=True):
            if step!=record['step']:raise ValueError('different original signed scale')
            pk=sk+[step]
            def read():
                sides=[required(SIGNED,pk+[sign]) for sign in (-1,1)]
                if not all(s['regular'] and s['branches']==[o['branch'] for o in obs] for s in sides):
                    return dict(eligible=False,reason='nonregular_or_branch_changing',prior=record)
                endpoint=[];oldpieces=[]
                for sign,side in zip((-1,1),sides,strict=True):
                    if not np.array_equal(q+sign*step*v,side['q']):raise ValueError('different real signed material point')
                    rows=[]
                    for r in readers:
                        f=r.field(side['q'])
                        rows.append(independent_rows(r.grid.t,r.grid.phi,f))
                    endpoint.append(rows)
                for j in range(2):
                    item=book.calculated('r876_both_endpoint_jet_arrays_and_complete_row_secant',pk+[j])
                    if item is None or not item.get('regular'):return dict(eligible=False,reason='original_endpoint_unverified',prior=record)
                    oldpieces.append(item['secant'])
                sec=[(p-m)/(np.longdouble(2)*np.longdouble(step)) for p,m in zip(endpoint[1],endpoint[0],strict=True)]
                n0=len(sec[0])
                errors=[float(relative(x,y)) for x,y in zip(sec,(newproduct[:n0],newproduct[n0:]),strict=True)]
                full=float(relative(np.concatenate([*oldpieces,*sec]),product))
                good=bool(record['eligible'] and max(errors+[full])<=cfg['check_tolerance'])
                return dict(eligible=good,new_rows_per_grid=errors,complete_augmented=full,
                            old_endpoint_checks=record,direction=aid(v),q=[aid(s['q']) for s in sides])
            signed.append(book.unit('r898_independent_two_sided_physical_metric_and_minor_test',pk,read))
        tests.append(dict(seed=seed,original=check,original_analytic=check['analytic'],new_analytic=proof_error,
                          complete_analytic=full_error,signed=signed,verified=bool(check['verified'] and
                          max(proof_error,full_error)<=cfg['direct_tolerance'] and any(s['eligible'] for s in signed))))
    if not all(t['verified'] for t in tests):return None,tests,old is not None
    width=max(cfg['leaf_rows'],nc+1);roots=[]
    for start in range(0,len(residual),width):
        stop=min(start+width,len(residual))
        roots.append(book.unit('r898_full_augmented_householder_leaf',key+[start,stop],
                    lambda:np.linalg.qr(np.column_stack((J[start:stop],residual[start:stop])),mode='r')))
    level=0
    while len(roots)>1:
        nxt=[]
        for i in range(0,len(roots),2):
            if i+1==len(roots):nxt.append(roots[i]);continue
            nxt.append(book.unit('r898_merge_complete_householder_factors',key+[level,i],
                                  lambda:np.linalg.qr(np.vstack(roots[i:i+2]),mode='r')))
        roots=nxt;level+=1
    def factor():
        u,s,v=np.linalg.svd(roots[0][:,:-1],full_matrices=False)
        return dict(s=s,vt=v,rhs=u.T@roots[0][:,-1],residual=float(np.linalg.norm(residual)),
                    old_columns=nc if old is not None else 0,peaks=[c.peaks for c in centers])
    return book.unit('r898_entire_curvature_and_original_physical_spectrum',key,factor),tests,old is not None


def iterate(book,readers,q,active,trust,cfg):
    initial=both(readers,q)
    if not all(x['regular'] for x in initial):return None,dict(reason='irregular_input',old=initial)
    M,checks,used=full_model(book,readers,q,active,cfg)
    report=dict(parent=aid(q),old=initial,checks=checks,original148_columns_transferred=bool(used),trials=[])
    if M is None:return None,dict(report,reason='augmented_physical_direction_not_verified')
    s=M['s']
    if not np.isfinite(s).all() or s[0]<=0:return None,dict(report,reason='zero_or_nonfinite_complete_spectrum')
    for ridge in cfg['relative_ridges']:
        direction=-M['vt'].T@(s*M['rhs']/(s*s+(ridge*s[0])**2))
        length=np.linalg.norm(direction)
        if not np.isfinite(length) or length==0:continue
        for scale in cfg['step_scales']:
            x=q.copy();x[active]+=scale*min(1.,trust/length)*direction
            if np.array_equal(x,q):continue
            physical=both(readers,x);verdict=old_verdict(initial,physical)
            report['trials'].append(dict(ridge=ridge,factor=scale,q=x.tolist(),actual=physical,**verdict))
            if verdict['accepted']:return x,dict(report,reason='both_complete_physical_states_accepted',accepted=aid(x))
    return None,dict(report,reason='all_augmented_physical_trials_exhausted')

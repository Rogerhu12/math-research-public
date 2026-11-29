"""Verify every new physical column, both actual signed checks, and factor the complete new matrix."""
import numpy as np
from r851_native_paid_book import aid,plain
from r862_locate_original_signed_field_and_clock_discrepancies import FIELD,OBS,COL,DSYNC
from r862_single_synchronized_world_tensor import at
from r862_complete_physical_observer_and_true_tail import physical_rows,Reader as OriginalReader
from r862_two_real_signed_worlds_at_the_original_material_labels import evaluate_table,relative
from r876_independent_smooth_clock_and_full_physical_secants import both_controls,physical_secant
from r876_whole_anchored_material_world import controls_digest


class OldModel:
    """A witness of the entire field equality at the original model's center."""
    def __init__(self,native,record,raw_world,q,export):
        self.native=native
        self.key=record['key']
        self.readers,self.q,self.active=self.key
        wk,off=self.readers[0][:2]
        if wk!=raw_world.key or self.q!=aid(q) or len(self.readers)!=2 or any(k[:2]!=[wk,off] for k in self.readers):
            raise ValueError('different original stage or model center')
        original=native.value('r862_actual_accepted_or_last_retained_sync_controls',[wk,off,self.q])
        if controls_digest(original)!=controls_digest(export):
            raise ValueError('full original finite functions do not equal the installed anchor')
        self.stamp=[native.identity,self.key,controls_digest(original)]
        self.field={};self.observed={}
        for key in self.readers:
            w,o,t,p,_=key
            name=plain([t,p])
            f=native.value(FIELD,[w,t,p,o,self.q])
            obs=native.value(OBS,key+[self.q])
            if obs['selected']['t_pin']!=t or obs['selected']['phi_pin']!=p or obs['branch']!=f['chart']:
                raise ValueError('different original physical observation or selectors')
            self.field[name]=dict(value=f,q=self.q,t=t,phi=p,physical_parent=self.stamp)
            self.observed[name]=obs

    def matches(self,readers,q,active):
        if self.q!=aid(q) or self.active!=list(active):return False
        for new,old in zip(readers,self.readers,strict=True):
            if new.world.ownership!=self.stamp or new.key[2:]!=old[2:]:
                return False
        return True

    def column(self,index):
        return self.native.value(COL,self.key+[int(index)])

    def sync_derivative(self,direction):
        return self.native.value(DSYNC,[self.readers[0][0],self.q,aid(direction)])


class Reader(OriginalReader):
    def observe(self,q):
        old=getattr(self.world,'old_model',None)
        if old is not None and aid(q)==old.q and self.world.ownership==old.stamp:
            pinned=next((key for key in old.readers if key[2:]==self.key[2:]),None)
            if pinned is not None:
                original=old.observed[plain(pinned[2:4])]
                # The complete old normals, curvatures, witnesses, both meshes and material
                # were properties of this entire unchanged center; only its chart label changes.
                return dict(original,branch=self.world.state(q)['branch'])
        return super().observe(q)


def actual_side(readers,q,observed):
    rows=[];branches=[]
    for reader,center in zip(readers,observed,strict=True):
        f=reader.field(q)
        b=physical_rows(reader.grid,f['physical'],f['m'],f['D'],center['selected'])[0]
        rows.append(b);branches.append(f['chart'])
    return dict(regular=True,q=q,rows=rows,branches=branches)


def measured(book,kind,key,fn):
    def keep():
        try:return fn()
        except (ArithmeticError,ValueError) as exc:return dict(regular=False,error=repr(exc))
    return book.unit(kind,key,keep)


def model(book,readers,q,active,cfg):
    w=readers[0].world;obs=[r.observe(q) for r in readers];field=[r.field(q) for r in readers]
    key=[[r.key for r in readers],aid(q),list(active)];ids=np.asarray(active,dtype=int)
    old=getattr(w,'old_model',None)
    inherit=old is not None and old.matches(readers,q,active)
    residual=np.concatenate([a['rows'] for a in obs])
    d=w.stage['design']+1
    def image(v,old_index=None):
        fresh=w.correction_derivative(q,v)
        take=inherit and old_index is not None
        prior=old.sync_derivative(v) if take else None
        record=[]
        for r,f,o in zip(readers,field,obs,strict=True):
            g=r.grid
            change=np.asarray(evaluate_table(w.t,fresh['coeff'],g),float)
            if take:
                # Remove the actual old evaluator and its actual side choice, even for a
                # column that was only an algebraic one-sided linearization of the old map.
                change-=at(w.t,prior['coeff'],g.t[:,None],g.phi[None,:])
                lm=np.zeros(len(g.t));ld=np.zeros_like(lm)
            else:
                for j in np.flatnonzero(v[:-2*d]):change+=v[j]*g.linear(w.tags[j])
                lm=g.dt@v[-2*d:-d];ld=g.dt@v[-d:]
            _,dr,_=physical_rows(g,f['physical'],f['m'],f['D'],o['selected'],
                                 (change[...,None],lm[...,None],ld[...,None]))
            record.append(dr[:,0])
        delta=np.concatenate(record)
        if take:
            previous=old.column(old_index)
            if previous.shape!=delta.shape:raise ValueError('original physical row extent changed')
            return dict(column=previous+delta,new_minus_old=delta,old_key=old.key+[int(old_index)],
                        old_direction=aid(v))
        return dict(column=delta,old_key=None)
    columns=[]
    for i in ids:
        v=np.zeros(len(q));v[i]=1
        col=book.unit('r876_complete_position_metric_and_both_shell_column',key+[int(i)],
                      lambda:image(v,int(i)))
        columns.append(col['column'])
    J=np.column_stack(columns);checks=[]
    for seed in cfg['check_seeds']:
        sk=key+[seed]
        def direction():
            if inherit:return old.native.value('r862_true_full_coordinate_check_direction',old.key+[seed])
            vv=np.zeros(len(q));r=np.random.default_rng(seed).standard_normal(len(ids))
            vv[ids]=r/np.linalg.norm(r);return vv
        v=book.unit('r876_actual_direction_for_the_complete_material',sk,direction)
        expected=book.unit('r876_summed_column_image_and_independent_analytic_field_image',sk,
                            lambda:dict(product=J@v[ids],direct=image(v)['column']))
        exact=relative(expected['product'],expected['direct'])
        results=[]
        for h in cfg['check_sizes']:
            pk=sk+[float(h)]
            sides=[]
            for sign in (-1,1):
                x=q+sign*h*v
                side=measured(book,'r876_real_signed_state_and_all_original_physical_rows',pk+[sign],
                              lambda:actual_side(readers,x,obs))
                sides.append(side)
            if not all(a['regular'] and a['branches']==[f['branch'] for f in obs] for a in sides):
                results.append(dict(step=h,eligible=False,reason='irregular_or_branch_changing_side',
                            sides=[a.get('error',a.get('branches')) for a in sides]));continue
            qm,qp=(a['q'] for a in sides)
            control=measured(book,'r876_independent_full_angular_material_clock_secant',pk,
                             lambda:both_controls(w,qm,qp,h))
            if not control['regular']:
                results.append(dict(step=h,eligible=False,reason='unverified_real_clock'));continue
            errors=[];pieces=[];failed=False
            for j,(reader,o) in enumerate(zip(readers,obs,strict=True)):
                new=measured(book,'r876_both_endpoint_jet_arrays_and_complete_row_secant',pk+[j],
                            lambda:physical_secant(reader,qm,qp,h,control,o['selected'],[s['rows'][j] for s in sides]))
                if not new['regular']:
                    failed=True;continue
                pieces.append(new['secant'])
                for endpoint in new['endpoint_comparisons']:
                    errors.extend([endpoint['row_relative'],*endpoint['physical_seven_relative'],*endpoint['metric_relative']])
            if failed:
                results.append(dict(step=h,eligible=False,reason='incomplete_independent_physical_secant'));continue
            err=relative(np.concatenate(pieces),expected['product']);emax=max(errors)
            native=relative(np.concatenate([p-m for p,m in zip(sides[1]['rows'],sides[0]['rows'],strict=True)])/(2*h),
                            expected['product'])
            results.append(dict(step=h,eligible=emax<=cfg['direct_tolerance'] and err<=cfg['check_tolerance'],
                                independent_finite_secant=err,endpoint_error=emax,native_endpoint_subtraction=native))
        checks.append(dict(seed=seed,analytic=exact,signed=results,verified=exact<=cfg['direct_tolerance'] and
                           any(a['eligible'] for a in results)))
    width=max(cfg['leaf_rows'],len(ids)+1);roots=[]
    for a in range(0,len(residual),width):
        b=min(a+width,len(residual))
        roots.append(book.unit('r876_new_complete_augmented_householder_leaf',key+[a,b],
            lambda:np.linalg.qr(np.column_stack((J[a:b],residual[a:b])),mode='r')))
    gen=0
    while len(roots)>1:
        rs=[]
        for i in range(0,len(roots),2):
            if i+1==len(roots):rs.append(roots[i]);continue
            rs.append(book.unit('r876_merge_two_complete_factor_leaves',key+[gen,i],
                                lambda:np.linalg.qr(np.vstack(roots[i:i+2]),mode='r')))
        roots=rs;gen+=1
    def spectral():
        u,s,v=np.linalg.svd(roots[0][:,:-1],full_matrices=False)
        return dict(s=s,vt=v,projected_rhs=u.T@roots[0][:,-1])
    return book.unit('r876_new_complete_checked_shape_and_material_spectrum',key,spectral),checks,inherit


from r862_full_closed_shape_and_independent_jacobian import both


def iterate(book,readers,q,active,trust,cfg):
    old=both(readers,q)
    if not all(v['regular'] for v in old):
        return None,dict(reason='irregular_input',old=old)
    M,check,inherited=model(book,readers,q,active,cfg);S=M['s']
    rec=dict(parent=aid(q),old=old,complete_columns=len(active),checks=check,
             spectrum_max=float(S[0]),spectrum_min=float(S[-1]),trials=[],original_column_corrections_used=inherited)
    if not all(z['verified'] for z in check):
        return None,dict(rec,reason='complete_real_field_differential_unverified')
    if S[0]<=0:return None,dict(rec,reason='complete_derivative_zero')
    oldscore=np.asarray([v['summary']['score'] for v in old]);oldmerit=np.asarray([v['summary']['merit'] for v in old])
    for ridge in cfg['relative_ridges']:
        d=-M['vt'].T@(S*M['projected_rhs']/(S*S+(ridge*S[0])**2))
        norm=np.linalg.norm(d)
        if not np.isfinite(norm) or norm==0:continue
        for factor in cfg['step_scales']:
            x=q.copy();x[active]+=factor*min(1.,trust/norm)*d
            if np.array_equal(x,q):continue
            obs=both(readers,x);trial=dict(ridge=ridge,factor=factor,q=x.tolist(),actual=obs,accepted=False)
            rec['trials'].append(trial)
            if not all(v['regular'] for v in obs):continue
            new=np.asarray([v['summary']['score'] for v in obs]);merit=np.asarray([v['summary']['merit'] for v in obs])
            if np.all(new<=oldscore+np.maximum(5.e-12,.025*oldscore)) and np.all(merit<oldmerit):
                trial['accepted']=True
                return x,dict(rec,reason='actual_both_closed_states_accepted',accepted=aid(x))
    return None,dict(rec,reason='all_lattice_and_physical_trials_exhausted')

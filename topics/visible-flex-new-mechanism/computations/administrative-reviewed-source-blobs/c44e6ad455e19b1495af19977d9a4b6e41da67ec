"""Continue actual returned Cartesian controls while freeing two crossed material clocks."""
from fractions import Fraction
import json
import time
import numpy as np
from scipy.linalg import solve
from r935_continue_the_calibrated_quartic_sphere_by_its_real_twofold_bending import native
from r935_nonparallel_clock_contacts_and_the_whole_initial_diameter import read, Endpoint
from r935_all_time_curvature_and_ordered_balls_for_two_material_pole_pairs import all_time
from r935_full_polynomial_metric_energy_on_both_transverse_clock_legs import all_coefficients,finite_step
from r935_two_crossed_material_clocks_and_their_actual_cartesian_position_jets import Shape,full_numerator,torus_bound
from r935_the_nonrotational_elliptic_body_and_its_exact_material_half_turn import endpoint
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration


def latitude(w,axis,sign):
    a=np.zeros((10,w.dimension));b=np.zeros_like(a)
    j=(axis+1)%3;k=(axis+2)%3
    def at(p,i,d):
        harmonic,phase=((1,0),(1,1),(0,0))[i]
        return 1+3*w.modes.index((-p,harmonic,phase))+d
    a[1,at(1,j,k)]=2*sign;a[1,at(1,k,j)]=-2*sign
    a[2,at(2,j,j)]=a[2,at(2,k,k)]=-2
    b[2]=-1.5*a[1]
    return a,b


def pick_columns(w,count,step):
    fixed={0}
    for j,(order,k,_) in enumerate(w.modes):
        if order<0 or order+k<=1:fixed.update([1+3*j+d for d in range(3)])
    fixed=np.array(sorted(fixed),int)
    # Branches can reach every archived spatial coefficient over successive sweeps.
    all_cols=np.arange(w.dimension);rot=np.roll(all_cols,-step*max(count//2,1))
    lever=fixed[np.mod(np.arange(max(1,count//2))+step*max(count//3,1),len(fixed))]
    return np.asarray(list(dict.fromkeys([0,*lever.tolist(),*rot.tolist()]))[:count],int)


def clock_config():
    return dict(axis=2,time_power=1,slope=.38,mix=0.)


def start_states(w,returned,cfg):
    candidates=[(i,s) for i,s in enumerate(returned['branches']) if 'endpoint' in s and 'held' in s]
    if not candidates:raise ValueError('the archive contains no independently measured endpoint')
    if [tuple(v) for v in returned['mode_labels']]!=w.modes:raise ValueError('spatial mode order changed')
    def observed(x):return x['held']['anchor']['material_ratio_to_observed_D']
    def debt(x):
        t=x['true_radius_finite_reads']
        return max(v['curvature_ratio'] for seq in t for v in seq)+max(0.,-min(v['ball_gap'] for seq in t for v in seq))
    complete=[v for v in candidates if v[1]['class_name']=='all coefficients from actual parent']
    if len({s['parent_index'] for _,s in complete})<2:raise ValueError('both measured original polynomial parent branches are required')
    c1=max(complete,key=lambda p:observed(p[1]))
    c2=min([v for v in complete if v[1]['parent_index']!=c1[1]['parent_index']],key=lambda p:debt(p[1]))
    def source(pair):
        i,s=pair
        p=w.powers(s['parent_index'])*int(s['parent_polynomial_multiplier'])
        x=np.zeros((5,10,w.dimension));x[:2]=[s['A'],s['B']]
        return i,s,p,x
    i,s,p,x=source(c1)
    yield 'free transverse continuation of the stronger of the two original material endpoints',i,s,p,x,dict(clock_config(),mix=cfg['free_mix']),False
    i,s,p,x=source(c2)
    old=x[:,1].copy();x[:,1]=0.
    x[0,1]=-p[1];x[0,1,0]+=cfg['witness_load']
    x[:,2]+=old-x[:,1]
    yield 'first Jacobi image moment preserved and all higher crossed numerators free',i,s,p,x,dict(clock_config(),axis=0,time_power=2,mix=cfg['moment_mix']),True
    carry=cfg.get('additional_measured_class')
    if carry:
        pool=[v for v in candidates if v[1]['class_name']==carry]
        if not pool:raise ValueError('requested additional measured geometry is missing')
        i,s,p,x=source(max(pool,key=lambda v:observed(v[1])))
        yield 'full measured broad latitude endpoint with free transverse numerator fields',i,s,p,x,clock_config(),False
    i,s,p,x=source(c1);x*=0.;p*=0.
    x[0],x[1]=latitude(w,2,1)
    a,b=w.axis[:2]
    c=min(cfg['circular_clock_slope'],.4*min(a/b,b/a))
    yield 'full crossed rotations of the actual equatorial diameter',i,s,p,x,dict(clock_config(),mix=1.,slope=c),True


def run(w,grids,returned,cfg,out,endpoint_type):
    t0=time.monotonic_ns();io=0;cost={};doc=dict(status='restored',fixed_metric_sha256=w.digest,
          physical_clock=dict(legs=['S5(1-2u)','S5(2u-1)'],physical_knots=[0,.5,1],S5_power=[0,0,0,10,-15,6]),
          source=cfg['continuation'],descriptor=w.descriptor,source_science_ns=returned['exclusive_science_ns'],
          extra_inputs=cfg['ancestors'],grids=cfg['grids'],mode_labels=w.modes,branches=[],qualification=False)
    def pay(k,fn):
        st=time.monotonic_ns()
        try:return fn()
        finally:
            a=cost.setdefault(k,[0,0]);a[0]+=1;a[1]+=time.monotonic_ns()-st
    def save():
        nonlocal io
        total=time.monotonic_ns()-t0-io
        doc.update(exclusive_science_ns=total,costs={**cost,'other candidate construction and decisions':[1,total-sum(a[1] for a in cost.values())]})
        st=time.monotonic_ns()
        try:
            tmp=out/'summary.tmp';tmp.write_text(json.dumps(doc,default=native,allow_nan=False,separators=(',',':'))+'\n')
            tmp.replace(out/'summary.json')
        finally:io+=time.monotonic_ns()-st
    def measure(p,ctl,spec,gg,times,whole=None):
        return [pay('two real physical legs, both signed orders and true material endpoints',
                      lambda g=g:read(g,times,p,ctl,spec,cfg,whole=whole)) for g in gg]
    def score(views):
        return max(v['score'] for v in views)+.2*np.mean([v['score'] for v in views])
    def brief(views):
        return dict(eta=max(s['eta'] for v in views for s in v['phases']),
                    curvature=max(s['curvature_ratio'] for v in views for s in v['phases']),
                    signed_ball=min(s['ball_gap'] for v in views for s in v['phases']),
                    sampled_material=min(v['anchor']['material_ratio_to_observed_D'] for v in views))
    save()
    try:
        for title,index,s,p,x,spec,moment in start_states(w,returned,cfg):
            record=dict(kind=title,source_index=index,source_class=s['class_name'],native_parent_index=s['parent_index'],
                        previous_accepted=s['accepted'],parent_polynomial_multiplier=int(np.any(p)),
                        first_order_fixed=moment,spec=spec,controls=x.tolist(),steps=[],accepted=0)
            first=x[:,1].copy()
            doc['branches'].append(record);save()
            v=measure(p,x,spec,grids[:2],cfg['loads']);record['initial']=brief(v);save()
            for step,(role,order) in enumerate(cfg['movements']):
                if moment and order==1:continue
                ix=pick_columns(w,cfg['moving_columns'],step)
                H=np.zeros((len(ix),len(ix)));rhs=np.zeros(len(ix))
                HG=np.zeros_like(H);rg=np.zeros_like(rhs);polys=[];ids=[];initial_energy=0.
                for grid in grids[:2]:
                    _,h,b=pay('signed physical Jacobian in one common Cartesian coefficient system',
                        lambda g=grid:read(g,cfg['loads'],p,x,spec,cfg,role,order,ix))
                    H+=h;rhs+=b
                    for c in grid[:2]:
                        gh,gr,loss,rows,labels,gauss=pay('all temporal Gram coefficients on current true material labels',
                            lambda c=c:all_coefficients(c,p,x,spec,role,order,ix,step,cfg['whole_time_labels']))
                        HG+=gh;rg+=gr;polys.extend(rows);ids.append(labels);initial_energy+=loss
                coupling=cfg['whole_time_weight']*np.trace(H)/max(np.trace(HG),1.e-15)
                H+=coupling*HG;rhs+=coupling*rg
                scales=np.maximum(np.sqrt(np.maximum(np.diag(H),0.)),.015)
                dx=solve(H/scales[:,None]/scales[None,:]+cfg['ridge']**2*np.eye(len(ix)),rhs/scales,assume_a='pos')/scales
                dx*=min(1.,cfg['trust']/max(np.max(abs(dx)),1.e-14))
                coeff=pay('true fourth-degree finite-step Gram energy on all four chart sides',lambda:finite_step(polys,dx))
                del polys,rows
                old=score(v)+cfg['whole_time_loss']*np.log1p(np.sqrt(initial_energy));best=None
                r=dict(role=role,order=order,columns=ix.tolist(),all_time_energy=initial_energy,all_time_labels=ids,
                       exact_quadrature_order_in_ideal_arithmetic=gauss,finite_step_quartic=coeff.tolist(),candidates=[])
                for factor in cfg['scales']:
                    y=x.copy();y[role,order,ix]+=factor*dx
                    try:
                        trial=measure(p,y,spec,grids[:2],cfg['loads'])
                        energy=max(0.,np.polynomial.polynomial.polyval(factor,coeff))
                        obj=score(trial)+cfg['whole_time_loss']*np.log1p(np.sqrt(energy))
                        report=dict(scale=factor,objective=obj,whole_time_energy=energy,**brief(trial))
                        if obj<old-1.e-10 and (best is None or obj<best[0]):best=obj,y,trial,report
                    except (ValueError,np.linalg.LinAlgError,ArithmeticError) as err:report=dict(scale=factor,error=repr(err))
                    r['candidates'].append(report)
                if best is not None:
                    _,x,v,r['chosen']=best
                    record.update(accepted=record['accepted']+1,controls=x.tolist())
                record['steps'].append(r);save()
            g=grids[-1];charts=g[:2];held=measure(p,x,spec,[g],cfg['held_loads'])[0]
            ends=[c.X[:,0] for c in [Shape(a,1.,p,x,spec) for a in charts]]
            reg=pay('independent two-handed material endpoint fit',lambda:registration(*ends,rounds=cfg['rounds']))
            cert=pay('whole initial image support and both handednesses from the same transverse terminal position',
                     lambda:endpoint(Endpoint(w,endpoint_type,p,x,spec),charts[0],reg,cfg))
            D=Fraction(cert['diameter_upper'])
            whole=measure(p,x,spec,[g],cfg['held_loads'],D)[0]
            full=pay('continuum of time on each independent held material in the two true legs',
                     lambda:[torus_bound(c,*full_numerator(c,p,x,spec),cfg['cuts']) for c in charts])
            witness=bool(moment and w.original['middle']['first_moment_positive']
                         and spec['time_power']==2 and np.all(x[1:,1]==0)
                         and all(Fraction(float(a))+Fraction(float(b))==0 for a,b in zip(x[0,1,1:],p[1,1:]))
                         and Fraction(float(p[1,0]))+Fraction(float(x[0,1,0]))!=0)
            ellipse_witness=bool(title.startswith('full crossed rotations') and w.axis[0]!=w.axis[1] and
                   np.array_equal(first,x[:,1]) and spec['time_power']==1 and spec['mix']==1 and spec['slope']>0)
            record.update(held=held,endpoint=cert,whole_radius_finite_reads=whole,
                    equatorial_moment_source=ellipse_witness,
                    noncongruent_near_middle_from_exact_initial_speed=witness or ellipse_witness);save()
            tau=float(np.nextafter(float(D/10),np.inf))
            geo=pay('time-cell curvature and both ordered sources of new true contacts',
                    lambda:[all_time(c,p,x,spec,tau,cfg) for c in charts])
            record.update(status='returned',time_curvature_and_ordered_contacts=geo,
                    time_bounds_on_held_materials=full,noncongruent_near_middle_from_exact_initial_speed=witness or ellipse_witness)
            save()
            print('CROSSED_CLOCK_RETURN',title,index,record['accepted'],brief([held]),float(Fraction(cert['lower_ratio'])),
                  brief([whole]),witness,doc['exclusive_science_ns'],flush=True)
        doc['status']='completed';save()
    except Exception as err:doc.update(status='interrupted',error=repr(err));save();raise

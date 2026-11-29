"""Extend the two incomplete original checks without applying an old clock at a new physical step."""
import numpy as np
from r851_native_paid_book import aid
from r862_two_real_signed_worlds_at_the_original_material_labels import relative
from r876_full_linear_corrections_and_both_physical_direction_tests import measured
from r876_independent_smooth_clock_and_full_physical_secants import both_controls
from r898_gram_and_curvature_rows_in_the_observed_metric import independent_rows
from r901_real_deep_world_features_and_both_finite_secants import physical_secant,physical_rows


def signed(book,readers,q,key,seed,step,obs,v,applied,cfg):
    base=[len(z['rows']) for z in obs];offset=sum(base)
    pk=key+[seed,step]
    def calc():
        sides=[]
        for sign in (-1,1):
            x=q+sign*step*v
            def state():
                fields=[r.field(x) for r in readers]
                rows=[physical_rows(r.grid,z['physical'],z['m'],z['D'],o['selected'])[0]
                      for r,z,o in zip(readers,fields,obs,strict=True)]
                normalized=[independent_rows(r.grid.t,r.grid.phi,z) for r,z in zip(readers,fields,strict=True)]
                return dict(regular=True,q=x,rows=rows,normalized=normalized,branches=[z['chart'] for z in fields])
            sides.append(measured(book,'r913_both_true_sides_of_the_smaller_independent_clock_test',pk+[sign],state))
        if not all(u['regular'] and u['branches']==[z['branch'] for z in obs] for u in sides):
            return dict(eligible=False,step=step,reason='regularity_or_source_branch',sides=[u.get('error',u.get('branches')) for u in sides])
        minus,plus=[u['q'] for u in sides]
        ctrl=measured(book,'r913_new_independent_entire_clock_secant_at_the_smaller_step',pk,
                      lambda:both_controls(readers[0].world,minus,plus,step))
        if not ctrl['regular']:return dict(eligible=False,step=step,reason='independent_clock',info=ctrl.get('error'))
        orig=[];ends=[]
        for j,(r,o) in enumerate(zip(readers,obs,strict=True)):
            z=measured(book,'r913_both_seven_jet_shapes_and_both_true_targets',pk+[j],
                lambda:physical_secant(r,minus,plus,step,ctrl,o['selected'],[s['rows'][j] for s in sides]))
            if not z['regular']:return dict(eligible=False,step=step,reason='seven_jet',grid=j)
            orig.append(z['secant'])
            for e in z['endpoint_comparisons']:
                ends.extend([e['row_relative'],*e['physical_seven_relative'],*e['metric_relative']])
        norm=[(p-m)/(2*np.longdouble(step)) for m,p in zip(sides[0]['normalized'],sides[1]['normalized'],strict=True)]
        n0=len(norm[0]);extra=[float(relative(x,y)) for x,y in zip(norm,
                           (applied[offset:offset+n0],applied[offset+n0:]),strict=True)]
        body=float(relative(np.concatenate(orig),applied[:offset]))
        full=float(relative(np.concatenate([*orig,*norm]),applied))
        err=max(ends)
        return dict(step=step,eligible=bool(max([body,full,*extra])<=cfg['check_tolerance'] and err<=cfg['direct_tolerance']),
                    complete_augmented_secant=full,original_physical_secant=body,normalized_rows_per_grid=extra,
                    seven_jet_and_metric_endpoint_error=err,source_minus=aid(minus),source_plus=aid(plus))
    return book.unit('r913_all_directed_endpoint_checks_at_one_actual_smaller_step',pk,calc)


def fill_checks(book,readers,q,key,J,observations,old,cfg,options):
    active=key[-1];reports=[]
    for check in old:
        seed=check['seed'];sk=key+[seed];tested=list(check['signed'])
        v=book.from901('r901_true_direction_at_current_complete_model',sk)
        proof=book.from901('r901_independent_current_world_direct_image_and_all_column_image',sk)
        if not np.allclose(J@v[active],proof['applied'],rtol=2.e-13,atol=1.e-11):
            raise ValueError('retained column order does not reconstruct the original signed direction')
        analytic=max(check[z] for z in ('analytic','direct_every_original_row','direct_normalized'))
        if not check['verified'] and analytic<=cfg['direct_tolerance']:
            for h in options['additional_check_sizes']:
                if any(row['step']==h for row in tested):continue
                test=signed(book,readers,q,key,seed,h,observations,v,proof['applied'],cfg)
                tested.append(test)
                if test['eligible']:break
        reports.append(dict(seed=seed,old=check,all_steps=tested,verified=bool(analytic<=cfg['direct_tolerance'] and
                            any(row['eligible'] for row in tested))))
    return reports

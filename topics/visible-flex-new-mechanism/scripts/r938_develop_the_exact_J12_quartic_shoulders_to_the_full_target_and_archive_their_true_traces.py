"""Develop two numerical representations of the proved full J12 quartic shoulder.

The original meridian archive supplies only the physical times. Its old shape
and fields are excluded from the new metric. The earlier J12 archive is read
only to report its previously stored curvature/diameter witnesses.
"""
import argparse
import hashlib
import json
import time
import traceback
from fractions import Fraction
from pathlib import Path

import numpy as np
import r938_evolve_the_exact_finite_J12_waist_and_develop_its_registered_position as parent


class Quartic:
    def __init__(self,tmax):
        self.T=float(tmax);self.edges=np.array([0.,1.])


class QuarticMass(parent.mass.Mass):
    def metric(self,t):
        t=float(t)
        return 1+t**4/64,t**3/16,3*t*t/16,3*t/8


def read_old(folder,source):
    path=folder/'summary.json'
    if parent.meta(path)!=dict(name='summary.json',bytes=source['summary_bytes'],sha256=source['summary_sha256']):
        raise ValueError('Wrong previously measured J12 input')
    old=json.loads(path.read_bytes());summary=[]
    for row in old['readings']:
        if row['mass_definition']['sha256']!=source['mass_sha256'][str(row['settings']['harmonic_max'])]:
            raise ValueError('Old angular design differs')
        if len(row['rings'])!=60 or row['status']!='partial':
            raise ValueError('Missing true 60-circle J12 prefix')
        rings=[row['initial_position'],*[q['physical'] for q in row['rings']]]
        bestD=0.;bestK=0.;first=None
        for i,r in enumerate(rings):
            if r['two_reflected_shoulders_sampled_diameter_lower']>bestD:
                bestD=r['two_reflected_shoulders_sampled_diameter_lower'];idD=i
            if r['maximum_true_position_principal_curvature']>bestK:
                bestK=r['maximum_true_position_principal_curvature'];idK=i
            if first is None and bestD*bestK>10:
                first=dict(index=i,t=r['t'],diameter=bestD,diameter_index=idD,curvature=bestK,
                    curvature_index=idK,product=bestD*bestK)
        summary.append(dict(harmonic_max=row['settings']['harmonic_max'],first_failed_sampled_thickness_necessary=first,
                       last_physical=rings[-1],last_available_mass_definition=row['mass_definition'],
                       last_available_physical=row['registered_position_definition_reading']))
    return summary


def main():
    ap=argparse.ArgumentParser()
    for k in ('config','parents','out'):ap.add_argument('--'+k,type=Path,required=True)
    ar=ap.parse_args();cfg=json.loads(ar.config.read_bytes());out=ar.out;out.mkdir(exist_ok=True,parents=True)
    tic=time.perf_counter_ns();doc=dict(status='entered',readings=[],new_metric=dict(p='1+t^4/64',domain='[0,T_end]'),
        old_PDE=0,old_waist_solves=0,true_J12_quartic_mathematical_domain='0 <= t <= 327/1000',
        numerical_position_readings_are_interval_certificates=False,closed_surface_proved=False)
    def save():
        doc['science_ns']=time.perf_counter_ns()-tic
        p=out/'summary.tmp';p.write_text(json.dumps(doc,allow_nan=False)+'\n');p.replace(out/'summary.json')
    save()
    try:
        if cfg['fixed_metric']!={'degree':4,'quartic_coefficient':'1/64','constant':'1'}:
            raise ValueError('Changed J12 quartic material')
        _,native,_=parent.mass.original_parent(ar.parents/'0',cfg)
        if native[-1]>=float(Fraction(327,1000)) or len(native)!=75:raise ValueError('Target outside the proved material shoulder')
        doc['previous_J12_shape_only']=read_old(ar.parents/'1',cfg['parents'][1])
        ident=hashlib.sha256(json.dumps(cfg['fixed_metric'],sort_keys=True,separators=(',',':')).encode()).hexdigest()
        doc['metric_definition_sha256']=ident;save();hist=[]
        for opt in cfg['readings']:
            rec=dict(settings=opt,rings=[]);doc['readings'].append(rec);save()
            model=QuarticMass(opt['harmonic_max']//2,Quartic(native[-1]))
            try:
                hist.append(parent.run_level(model,opt,native,np.array([1.,0.,0.,0.,1/64]),ident,out,rec,save))
                rec['status']='completed genuine quartic end ring'
            except Exception as exc:
                hist.append(None);rec.update(status='partial',error=repr(exc),traceback=traceback.format_exc())
            if rec['rings']:
                complete=[rec['initial_position'],*[r['physical'] for r in rec['rings']]]
                rec['max_whole_sampled_Gram']=max(r['maximum_true_relative_Gram'] for r in complete)
                rec['max_whole_sampled_curvature']=max(r['maximum_true_position_principal_curvature'] for r in complete)
                rec['max_sampled_diameter_lower']=max(r['two_reflected_shoulders_sampled_diameter_lower'] for r in complete)
                print('J12_QUARTIC_FULL_PHYSICAL_RING',rec['settings'],rec['rings'][-1],rec.get('error'),flush=True)
            save()
        if any(a is None for a in hist):raise ArithmeticError('At least one numerical quartic development was incomplete')
        doc['same_material_sixjet_refinement']=parent.common_labels(*hist)
        # The main archive already contains the one full half-period and its
        # symmetry. Save the final true-material physical traces separately
        # for consumption by a cap without repeating this Cauchy solve.
        for j,(labels,jets) in enumerate(hist):
            path=out/f'quartic-J12-registered-outlet-{j}.npz'
            np.savez_compressed(path,material_t=native[-1],original_u=labels[-1],six=jets[-1],
                mass_angle=np.arange(len(labels[-1]))*np.pi/len(labels[-1]),
                fixed_p_coefficients=np.array([1.,0.,0.,0.,1/64]),waist_half_height=.01,
                convention=np.array('upper half-period; X,X_t,X_u,X_tt,X_tu,X_uu; radial derivatives hold u fixed; other half by z half-turn'))
            doc['readings'][j]['terminal_registered_sixjet']=parent.meta(path)
        doc['status']='completed both same-metric J12 quartic position developments';save()
    except Exception as exc:
        doc.update(status='partial',error=repr(exc),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()

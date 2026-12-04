"""Fit a new radial metric, with an initial physical rolling test independent of any metric search."""
import argparse
import hashlib
import json
from pathlib import Path
import time
import traceback
import numpy as np
from flint import ctx
import r938_choose_a_new_rational_material_radius_from_the_two_actual_closed_spindle_meridians_and_their_frames as selector


def main():
    ap=argparse.ArgumentParser()
    for name in ('config','parent','out'):ap.add_argument('--'+name,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());args.out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();res=dict(status='entered',old_LP_repeated=0,old_free_bridge_reads=0,meridian_displacements_resolved=0)
    def save():
        res['inner_ns']=time.perf_counter_ns()-start
        f=args.out/'writing.tmp';f.write_text(json.dumps(res,allow_nan=False)+'\n');f.replace(args.out/'summary.json')
    save()
    try:
        paths=[]
        for item in cfg['files']:
            p=args.parent/item['name']
            with p.open('rb') as fd:
                if p.stat().st_size!=item['bytes'] or hashlib.file_digest(fd,'sha256').hexdigest()!=item['sha256']:raise ArithmeticError('A paid fixed-mirror input changed')
            paths.append(p)
        earlier=json.loads(paths[1].read_bytes());opts=cfg['operator'];ctx.prec=opts['precision']
        if not earlier['dynamic']['physical_exclusion'] or earlier['source_field']['sha256']!=cfg['files'][0]['sha256']:raise ValueError('The original radius and its paid exclusion differ')
        with np.load(paths[0],allow_pickle=False) as f:orig={k:f[k].copy() for k in f.files}
        g,D,*par=selector.fixed_geometry(orig,opts['work_depth'])
        B=(10/D).upper();res['old_directed_witness_details']=selector.old_witness(g,par,opts['work_depth'],opts['original_witness'],B)
        H=selector.ar(selector.poly.fraction(orig['height']))
        res['physical_hard_sets']=[selector.hard_balls(g,H,rad) for rad in (D/10,selector.ar(1)/4)]
        res['diameter_lower']=str(D);save()
        if res['physical_hard_sets'][0]['proved']:
            res['status']='retained_physical_mirrors_excluded_independently_of_radius';save();return
        a,search=selector.solve_profile(orig,g,par,opts['working_B'],opts);res['new_radius_search']=search;save()
        if a is None:res['status']='no_radius_in_the_working_linear_chamber';save();return
        knots,b,c,w,old=par;ref,cert=selector.rationalize(knots,b,c,w,old,a,opts['final_B']);res['exact_radius']=cert
        if ref==old:raise ArithmeticError('The excluded radius was returned as a new mathematical object')
        output={**orig,'rational_radius_definition':np.array(json.dumps(ref)),'coefficients':orig['coefficients'].copy()}
        n=len(knots);output['coefficients'][:n]=[float(selector.F(x)) for x in ref['a']]
        if not np.array_equal(output['coefficients'][n:],orig['coefficients'][n:]):raise ArithmeticError('A physical mirror or height moved')
        name=args.out/'new-material-radius-on-the-same-closed-spindle-mirrors.npz'
        np.savez_compressed(name,**output)
        res['new_material_field']=dict(name=name.name,bytes=name.stat().st_size,sha256=hashlib.sha256(name.read_bytes()).hexdigest())
        res['old_material']=cfg['files'][0];res['status']='new_rational_metric_frozen';save()
        held,D2,*hp=selector.fixed_geometry(orig,opts['held_depth'])
        budgets=[('quarter_unit',selector.ar(selector.F(str(opts['final_B'])))),('actual_diameter',(10/max(D,D2)).upper())]
        for key,budget in budgets:
            res[key]=selector.verify(held,hp,ref,opts['held_depth'],budget);save()
        res['status']='new_rational_profile_read'
        res['scope']='This changes the complete middle metric once. Every physical mirror turn, its original unit-speed arclength and the pole height remain fixed. Certified whole-cell tests and point exclusions on the new radius concern matching compatibility. A two-dimensional bridge is still required.'
        save()
    except Exception as e:
        res.update(status='failed',error=repr(e),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()

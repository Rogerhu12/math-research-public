"""Bound both spatial derivatives of the true log-Hermite resealing map."""
import argparse
import json
from pathlib import Path

import numpy as np
from flint import arb, ctx

import r939_enclose_the_two_genuine_initial_spindle_support_axes_by_their_exact_short_meridian_primitive_and_the_stored_positive_quadrature as axes
import r939_enclose_the_complete_signed_center_curvature_of_the_initial_wide_bridge_in_a_normalized_planar_section_frame as f

I=f.I

def derivative_enclosures(left, right, span):
    bounds=[]
    for axis in range(2):
        lo=[I(-t,t) for t in left[axis]]
        hi=right[axis]
        b0,b1,b2=lo;c0,c1,c2=hi
        control=[b0,b0+b1/5,b0+2*b1/5+b2/20,
                 c0-2*c1/5+c2/20,c0-c1/5,c0]
        row=[]
        for k in range(3):
            row.append(max(float(v.absup()) for v in control))
            control=[(len(control)-1)*(b-a)/span for a,b in zip(control,control[1:])]
        bounds.append(row)
    return bounds

def evaluate(args):
    ctx.prec=256
    prior=json.loads((args.input/'resumed'/'summary.json').read_bytes())
    lower=prior['initial_width_transfer']['endpoint_defect_component_bounds'][0]
    base=f.donor.yaw.outer.before.Archive(args.input/'enlarged_return')
    family=base.summary['families'][2];par=family['parameters']
    frame=next(k for k in family['frames'] if k['time']==0.)
    curve=base.member(frame['mirror_curve'])
    zs=curve['z'];span=f.wrap(f.q(zs[-1])-f.q(zs[0]))
    cap=f.donor.yaw.receiver.Uniform(1.10,.69,par['H0'],.83,rolling=float(par['r']))
    right=[]
    for axis in range(2):
        vals=axes.values(cap,zs[-1],axis)
        new=[f.ar.arbI(a) for a in vals[:3]]
        c=I(curve['c'][:,-1,axis]);original=[];ds=f.wrap(f.q(zs[-1])-f.q(zs[-2]))
        for j in range(3):
            original.append(c[-1]);c=(len(c.l)-1)*(c[1:]-c[:-1])/ds
        h,p,k=new;ho,po,ko=original
        ratio=h/ho
        ln=I(f.ar.arbI(arb(float(ratio.l)).log()).l,f.ar.arbI(arb(float(ratio.h)).log()).h)
        right.append([ln,span*(p/h-po/ho),span.sq()*(k/h-(p/h).sq()-ko/ho+(po/ho).sq())])
    coeff=derivative_enclosures(lower,right,span)
    mag,slope,curv=[arb(float(x)) for x in np.max(coeff,axis=0)]
    if not mag<arb('.0015'):raise ArithmeticError('The time-zero resealing uses a nonidentity saturation')
    scale=mag.exp();R=arb('1.18954280254')
    eta=(scale-1)+R*scale*slope
    L=2*scale*slope+R*scale*(curv+slope*slope)
    B=(1+eta)*arb(500)/299+L
    B=B/(1-eta)**2
    r_bound=1/B-arb('.30')
    D=2*(scale*R+arb('.30'));width=arb('.433037')*scale+arb('.30')
    req=arb('.29794')
    confirmed=bool(eta<1 and D/10<req and r_bound>req)
    doc=dict(status='certified_positive_transfer_margin' if confirmed else 'upper_bound_does_not_close',
             new_center_is_height_preserving_diagonal_scaling=True,old_metric_transferred=False,
             upper_log_jet_intervals=[[[float(y.l),float(y.h)] for y in row] for row in right],
             maximum_physical_log_jet_by_axis=coeff,sigma_error_upper=float(f.ar.arbI(eta).h),
             ambient_second_form_error_upper=float(f.ar.arbI(L).h),
             old_one_sided_center_bound='500/299',new_center_curvature_magnitude_upper=float(f.ar.arbI(B).h),
             inferred_outer_radius_lower_on_transported_rectangles=float(f.ar.arbI(r_bound).l),
             new_initial_diameter_upper=float(f.ar.arbI(D).h),new_weak_free_halfwidth_upper=float(f.ar.arbI(width).h),
             claimed_outer_radius='.29794',old_covered_parameter_fraction=prior['levels'][-1]['certified_parameter_area_fraction'],
             left_reference_source='two exactly pinned native inverse endpoint jets of run 47531784025',
             coverage_scope='local center curvature at transported C(Z,xi) of already certified boxes only')
    (args.out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    for key in ('config','input','out'):parser.add_argument('--'+key,type=Path,required=True)
    args=parser.parse_args();args.out.mkdir(exist_ok=True);evaluate(args)

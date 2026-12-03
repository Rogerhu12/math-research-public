"""Certify registration errors at the existing final J12 collar, without another transform.

The genuine normalized angle x is the free variable. Its measurable error
in original arclength is paid directly with a local physical derivative
of the nominal shape. The already released three physical polynomials are
kept unmodified.
"""
import argparse
import hashlib
import json
import math
import time
import traceback
from fractions import Fraction as Q
from pathlib import Path

import numpy as np
from flint import arb, ctx
import r938_register_a_rigorous_J12_rim_by_angular_transport_from_one_mirror_meridian as rim


def metadata(path):
    return dict(name=path.name,bytes=path.stat().st_size,sha256=hashlib.sha256(path.read_bytes()).hexdigest())


def finite(x):
    if not x.is_finite():raise ArithmeticError('Nonfinite local enclosure')
    return x


def upper(x):return finite(x).upper()


def receipt_upper(row):
    return rim.ap(Q(int(row['numerator']))*Q(10)**int(row['power_of_ten'])).upper()


def load(folder,entry):
    path=folder/'summary.json'
    if metadata(path)!=dict(name=path.name,bytes=entry['summary_bytes'],sha256=entry['summary_sha256']):
        raise ValueError('Wrong mass continuation receipt')
    doc=json.loads(path.read_bytes())
    if doc['certified_new_cells']!=96 or len(doc['designs'])!=2:
        raise ValueError('Different continuation coverage')
    signed=[doc['designs'][-1]['file'],doc['directed_new_table'],doc['registered_Fourier_file']]
    if [q['name'] for q in signed]!=entry['member_names'] or signed[-1]!=entry['released_fourier']:
        raise ValueError('Different final mass or physical polynomial')
    paths=[]
    for member in signed:
        path=folder/member['name']
        if metadata(path)!=member:raise ValueError('Changed '+path.name)
        paths.append(path)
    with np.load(paths[0],allow_pickle=False) as f:
        end=Q(str(f['absolute_t_rational'][-1]))
        field=f['field_time_jet'][-1,0]
        if (f['field_time_jet'].shape!=(97,3,2,257) or
            not np.array_equal(f['mode'],2*np.arange(257)) or
            not np.array_equal(f['metric_controls'],[1,0,0,0,1/64])):
            raise ValueError('Changed final fine mass representation')
    with paths[1].open() as f:
        rows=0
        for line in f:last=json.loads(line);rows+=1
    if rows!=96 or last['number']!=95 or Q(last['right'])!=end or 'upper' not in last:
        raise ValueError('Different endpoint directed comparison')
    with np.load(paths[2],allow_pickle=False) as f:
        if (Q(str(f['exact_t']))!=end or f['re_one_sided_coefficients'].shape!=(3,1025)
            or not np.array_equal(f['j'],np.arange(1025)) or list(f['qorder'])!=['l','m','n']):
            raise ValueError('Different original-arclength release')
    return doc,field,end,last


def inspect(config,folder,out,doc,save):
    parent,field,end,row=load(folder,config['parent'])
    data=row['upper'];V=receipt_upper(data['V']);d=receipt_upper(data['logmass'])
    du0=receipt_upper(data['du']);floor=arb(float(row['C_lower']))
    lat=rim.Latitude(field,end,2)
    Cmax=lat.mag[0][0]
    if (np.any(field[0].imag) or np.any(field[1].real) or field[1,0]!=0 or
        not (lat.J>0 and floor>V and end==Q(5882007452315891,18014398509481984)+Q.from_float(.028))):
        raise ValueError('Material normalization or true comparison changed')
    p,q,pp=lat.p,lat.q,lat.pp
    k=q*p*p
    # The archived whole nominal-versus-released polynomial comparison
    # is independent of how the genuine and nominal angles get registered.
    release=[]
    old=[]
    for ell,one in enumerate(parent['three_trace_error']):
        if one['quantity']!=('l','m','n')[ell]:raise ValueError('Unexpected field ordering')
        release.append(sum((receipt_upper(one[key]) for key in
            ('coefficient_error_including_rounding','interpolation_alias','omitted_nominal_contour')),arb(0)))
        old.append(receipt_upper(one['true_uniform_original_label_error']))
    count=config['quarter_cells']
    if count<512:raise ValueError('Not enough distinct local angle cells')
    delta=arb.pi()/(4*count)
    A=upper(d.exp()*V/lat.J);D=upper(d.expm1())
    global_inverse=upper(lat.J*du0/floor)
    c2=upper(2*lat.mag[0][2]);z2=upper(2*lat.mag[1][2]/k)
    maxima=[arb(0)]*3;arg=[None]*3
    term=[[arb(0)]*3 for _ in range(2)]
    path=out/'localized-fixed-material-endpoint-cells.jsonl'
    with path.open('w') as fp:
        for i in range(count):
            x=(2*i+1)*delta
            cc,yy,u=lat.point(x,arb(1),1)
            z,zu=yy[0]/k,yy[1]/k
            def enclosure(v,vx,M,h):
                return finite(v+rim.sym(upper(h*abs(vx)+M*h*h/2)))
            # For all true x in the unextended cell, use the *two*
            # exact symmetry axes, with U=0 or pi/2 on both fields.
            unom=finite(u+rim.sym(upper(delta*Cmax/lat.J)))
            left=upper(A*(x+delta)+D*abs(unom))
            right=upper(A*(arb.pi()/2-x+delta)+D*abs(arb.pi()/2-unom))
            du=du0.min(left).min(right).upper()
            C=enclosure(cc[0],cc[1],c2,delta)
            Z=enclosure(z,zu,z2,delta)
            if not C.lower()>V:raise ArithmeticError('No positive local reciprocal at cell '+str(i))
            c=C.lower();w=upper(abs(Z)/c).max(arb(1))
            # Since |delta C|+|delta Z| <= V, the dual coefficient norm
            # is the maximum of the two partial derivatives, not their sum.
            fixed=[upper(V/(p*c*(c-V))),upper(q*V*w/(c-V)),upper(pp*V*(1+w*w))]
            # For n, true |Z/C|<=1; the same quotient along the segment
            # stays between its two endpoint ratios by positive C.
            h=delta+global_inverse.min(upper(lat.J*du/floor))
            cb=enclosure(cc[0],cc[1],c2,h);zb=enclosure(z,zu,z2,h)
            cx=finite(cc[1]+rim.sym(upper(c2*h)))
            zx=finite(zu+rim.sym(upper(z2*h)))
            if not cb>0:raise ArithmeticError('No positive local inverse on enlarged material cell '+str(i))
            den=cb**3
            derivative=[upper(abs(lat.J*cx/(p*den))),
                        upper(abs(lat.J*q*(zx*cb-zb*cx)/den)),
                        upper(abs(lat.J*pp*(2*zb*zx*cb-(cb**2+zb**2)*cx)/den))]
            registration=[upper(du*g) for g in derivative]
            joint=[upper(a+b) for a,b in zip(fixed,registration,strict=True)]
            for n,err in enumerate(joint):
                if err>maxima[n]:maxima[n]=err;arg[n]=i
                term[0][n]=term[0][n].max(fixed[n]);term[1][n]=term[1][n].max(registration[n])
            fp.write(json.dumps(dict(i=i,du_upper=rim.up(du),local_comparison_upper=[rim.up(z) for z in joint]),
                                allow_nan=False)+'\n')
            if (i+1)%512==0:
                doc['certified_quarter_cells']=i+1
                doc['running_joint_error']=[rim.enc(v) for v in maxima];save();fp.flush()
    fresh=[upper(x+y) for x,y in zip(maxima,release,strict=True)]
    best=[upper(x.min(y)) for x,y in zip(fresh,old,strict=True)]
    doc.update(status='completed same-definition whole original-material certificate',
        source_mass_shape=list(field.shape),target_t=str(end),original_fourier_release=config['parent']['released_fourier'],
        certified_quarter_cells=count,endpoint_table=metadata(path),worst_cells=arg,
        old_uniform_error=[rim.enc(v) for v in old],joint_mass_and_label_error=[rim.enc(v) for v in maxima],
        separately_maximized_fixed_mass_and_label=[[rim.enc(v) for v in arr] for arr in term],
        nominal_to_published_upper=[rim.enc(v) for v in release],
        new_uniform_error=[rim.enc(v) for v in fresh],intersection_uniform_error=[rim.enc(v) for v in best],
        inherited_V= rim.enc(V),inherited_logmass=rim.enc(d),inherited_global_du=rim.enc(du0))
    print('LOCALIZED_TRUE_J12_OUTLET',doc['intersection_uniform_error'],doc['worst_cells'],flush=True);save()


def main():
    pa=argparse.ArgumentParser()
    for name in ('config','parent','out'):pa.add_argument('--'+name,type=Path,required=True)
    a=pa.parse_args();cfg=json.loads(a.config.read_bytes());ctx.prec=cfg['bits']
    a.out.mkdir(parents=True,exist_ok=True);start=time.perf_counter_ns()
    doc=dict(status='entered',old_cauchy_steps=0,old_directed_residual_cells=0,Fourier_transforms=0,
             re_solved_inverse_labels=0,old_frame_reads=0,certified_quarter_cells=0)
    def save():
        doc['science_ns']=time.perf_counter_ns()-start
        path=a.out/'summary.tmp';path.write_text(json.dumps(doc,allow_nan=False)+'\n');path.replace(a.out/'summary.json')
    save()
    try:inspect(cfg,a.parent,a.out,doc,save)
    except Exception as exc:doc.update(status='partial',error=repr(exc),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()

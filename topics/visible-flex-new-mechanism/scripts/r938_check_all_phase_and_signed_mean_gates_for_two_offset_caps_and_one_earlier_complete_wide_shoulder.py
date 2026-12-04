"""Recover both paid reference metrics, construct positive support sections and measure the joined world in its original marks."""
import argparse
import hashlib
import json
import time
import traceback
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from scipy.interpolate import BPoly
from flint import ctx
import r938_build_an_entire_wide_support_from_positive_horizontal_curvature_controls_and_the_original_donor_jets as green
import r938_build_two_ended_horizontal_slope_primitives_and_pay_both_full_angular_support_moments as slopes
import r938_mix_a_closed_vertical_slope_primitive_with_the_positive_wide_world_and_measure_the_actual_gradient_path_curvature as fit
import r938_enclose_the_canonical_twice_integrated_wide_support_by_all_its_exact_cubic_bernstein_controls as bound
import r938_read_the_positive_wide_material_register_by_a_fixed_bracket_in_each_true_horizontal_section as label
import r938_enclose_every_horizontal_curvature_of_the_two_stored_wide_support_control_nets as enclosure
import r938_join_two_real_horizontal_wide_donor_sections_by_one_nonconvex_support_and_compare_every_measured_spatial_bend as first
port=first.port
prev=first.prev

import r938_reconstruct_the_earlier_wide_shoulder_and_shifted_cap_sections_with_a_directed_positive_sharp_angular_spectrum as edge
ref=prev.before.ref

def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());o=cfg['shifted'];out=args.out;out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='reading the earlier complete shoulder',ring=o['ring'],old_shape_programs=0,old_slope_roots=0,caps=[])
    def read(k):
        pin=cfg['native'][k];f=args.input/'native'/pin['name'];v=f.read_bytes()
        if len(v)!=pin['bytes'] or hashlib.sha256(v).hexdigest()!=pin['sha256']:raise ValueError('Input identity changed')
        if f.suffix=='.json':return json.loads(v)
        with np.load(f,allow_pickle=False) as c:return {x:c[x] for x in c.files}
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start;(out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    def archive(name,**fields):
        f=out/name;np.savez_compressed(f,**fields);v=f.read_bytes()
        return dict(name=name,bytes=len(v),sha256=hashlib.sha256(v).hexdigest())
    save()
    try:
        ctx.prec=152;n=read('samples');definition=read('definition');ring=o['ring'];t0=n['t'][ring];u=2*np.pi*np.arange(o['pilot'])/o['pilot']
        source=port.whole_native(n,*o['native_interval']);z0=float(source(np.full_like(u,t0),u)[0,:,2].max()+o['collar'])
        ls=port.Section(source,source.arc[0],source.arc[-1],z0,o['pilot'])
        left=edge.Edge(ls,o['source_angles'],o['degree'],o['audit'],.371)
        doc.update(native_station=float(t0),lower=left.info,lower_pilot=ls.pilot,left_section=archive('earlier-wide-hard-lower-section.npz',z0=z0,lower=left.C,t0=t0));save()
        for j,(cap,shift) in enumerate(o['pairs']):
            row=dict(cap=cap,shift=shift,trials=[]);doc['caps'].append(row);save()
            try:
                capfn=port.cap_source(cap);S,H,theta,h,axis,_=cap
                z1=float(capfn(np.ones_like(u),u)[0,:,2].min()-o['collar'])
                rs=port.Section(capfn,1-S*.32,1+S*.21,z1,o['pilot'])
                right=edge.Edge(rs,o['source_angles'],o['degree'],o['audit'],.683)
                row.update(upper=right.info,upper_pilot=rs.pilot,right_section=archive(f'earlier-wide-translated-upper-{j}.npz',z1=z1,upper=right.C,cap=cap,shift=shift));save()
                for M in o['phase_cells']:
                    try:raw,den,cov=ref.phase.geom_envelope(n,cap,ring,1/512,1.,M);break
                    except ValueError as e:
                        row.setdefault('phase_subdivisions',[]).append(str(e));save()
                else:raise ArithmeticError('The hard-angle cover did not resolve')
                a=ref.phase.a;shift_bound=(a(Q(float(shift[0])))**2+a(Q(float(shift[1])))**2).sqrt()
                pad=int(np.ceil(float((den*shift_bound).upper())))+1
                raw=[int(v)+pad for v in raw];row.update(envelope=cov,shift_charge=pad/den,
                    phase_file=archive(f'earlier-wide-registered-phase-{j}.npz',upper=np.array(raw),scale=den,cap=cap,shift=shift))
                selected=None
                for L in o['lengths']:
                    test=dict(L=L);row['trials'].append(test)
                    try:
                        profile,st,design=ref.design(definition['controls'],t0,cap,L)
                        test.update(mean_excludes=design['actual_signed_mean']['strict'],objective=design['objective'])
                        if test['mean_excludes']:continue
                        tab=ref.phase.cells(profile,st,5,Q(1,5));ok,gap,_=ref.phase.certificate(tab,Q(0),Q(1042,100))
                        test.update(full_K=ok,K_margin=gap)
                        if not ok:continue
                        ok,gap,ix=ref.lower_by_phase(tab,profile.bounds[1][1][0],M,raw,den,49)
                        test.update(full_phase=ok,phase_margin=gap,phase_offset=ix)
                        if ok:
                            selected=dict(length=L,knots=profile.x,metric=st)
                            row.update(L=L,design=design,metric=archive(f'earlier-wide-fixed-rotational-clock-{j}.npz',cap=cap,shift=shift,**selected));break
                    except (ArithmeticError,ValueError) as e:test['issue']=str(e)
                    finally:save()
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:row.update(issue=repr(e),trace=traceback.format_exc());save()
        doc.update(status='complete',scope='Each new upper cap has its own world translation. Every support direction pays the full translation norm in the all-angle necessary budget. The cap Fourier coefficients stored here are centered, and their exact first Fourier mode is to be translated in the physical bridge.');save()
    except BaseException as e:
        doc.update(status='partial',error=repr(e),trace=traceback.format_exc());save();raise
if __name__=='__main__':main()

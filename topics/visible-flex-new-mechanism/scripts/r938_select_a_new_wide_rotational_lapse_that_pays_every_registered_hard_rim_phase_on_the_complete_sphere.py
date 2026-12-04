"""Choose a different rotational reference on the two actual wide hard rims before another full physical step."""
import argparse,hashlib,json,time,traceback
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from flint import arb,ctx
import r938_compare_every_shift_of_the_two_registered_wide_rims_with_a_globally_calibrated_new_radial_lapse as phase
from r938_choose_the_inverse_radial_lapse_and_material_radius_under_two_separate_full_bernstein_gauss_cones import form
gate=phase.gate

def spectral_error(profile,state,field,rise,gamma):
    t=field['t'];alpha,p=profile.read(t,state);g=np.array([float(phase.window(Q(float(v)),profile.x,rise).mid()) for v in t])
    lapse=1+float(gamma)*g;alpha=alpha/lapse**2
    E,F,G=form(field['material'])
    A=E*alpha[:,None];C=G/p[:,None]**2;D=F*np.sqrt(alpha)[:,None]/p[:,None]
    center=(A+C)/2;gap=np.hypot((A-C)/2,D);z=np.maximum(abs(center+gap-1),abs(center-gap-1))
    return dict(relative=float(np.max(z)),rms=float(np.sqrt(np.mean(z*z))),sampled_material_lapse_range=[float(lapse.min()),float(lapse.max())])

def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());o=cfg['phase'];out=args.out;out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();r=dict(status='reading the selected hard pair',prior_distance_pairs_repeated=0,prior_Schur_LPs=0,physical_shapes_repeated=0)
    def save():
        r['inner_ns']=time.perf_counter_ns()-start;(out/'summary.json').write_text(json.dumps(r,allow_nan=False)+'\n')
    def get(slot,key):
        pin=cfg[slot][key];p=args.input/slot/pin['name'];b=p.read_bytes()
        if len(b)!=pin['bytes'] or hashlib.sha256(b).hexdigest()!=pin['sha256']:raise ValueError('The archived input changed')
        if p.suffix=='.json':return json.loads(b)
        with np.load(p,allow_pickle=False) as d:return {k:d[k] for k in d.files}
    save()
    try:
        ctx.prec=144;n=get('native','samples');d=get('native','definition');v=get('turn','controls')
        fields=[get('principal',k) for k in ('field0','field1')];prior=get('reach','summary')
        cap=list(map(float,v['cap']));ring=int(v['cut']);knots=v['knots'];state=v['metric'];lo,hi=map(float,knots[[0,-1]])
        if not (ring==50 and prior['old_boundary']['strict_failure'] and not prior['selected_changed'] and
                np.array_equal(fields[0]['metric'],state) and np.array_equal(fields[1]['metric'],state) and
                hashlib.sha256(state.tobytes()).hexdigest()==prior['original_metric_hash']):
            raise ValueError('The previous hard obstruction or physical state changed')
        L=cap[-1];edges=gate.base.build.Edges(d['controls'],Q(float(n['t'][ring]))-Q(float(L))*Q(lo),L,cap[0],cap[2])
        profile=gate.base.build.Profiles(edges,knots,o['K']);cert=profile.certify(state)
        if not cert['passed']:raise ValueError('Old cap and shoulder curvature certificate failed')
        M=o['angle_cells'];bounds,scale,info=phase.geom_envelope(n,cap,ring,lo,hi,M)
        r.update(status='fitting the new globally calibrated lapse',geometry=info,
            hard_angular_upper=[x/scale for x in bounds],families=[],prior_witness=prior['old_boundary']['best'])
        save();candidates=[]
        for i,j in o['rise_fractions']:
            rise=Q(i,j);table=phase.cells(profile,state,o['depth'],rise)
            right=profile.bounds[1][1][0]
            lines,br=phase.calibration(table,right,M,bounds,scale,o['calibrations'])
            required=gate.a(Q(o['clearance_numerator'],o['clearance_denominator']))
            best=None
            for m in range(1,o['max_increment']+1):
                gamma=Q(m,o['increment_denominator'])
                gap,idx=phase.phase_margin(lines,gamma)
                if gap>required:
                    ok,margin,length=phase.certificate(table,gamma,Q(float(o['K'])))
                    ex=[spectral_error(profile,state,f,rise,gamma) for f in fields]
                    if ok:
                        best=dict(gamma=str(gamma),rise=str(rise),phase_gap_lower=str(gap),
                                  weakest_offset_cell=idx,radius_of_complementary_plane=br,
                                  K_margin=margin,annular_length=length,material=ex)
                        candidates.append((max(z['relative'] for z in ex),float(gamma),rise,gamma,best));break
            r['families'].append(dict(rise=str(rise),selected=best,radial_cells=len(table)));save()
        if candidates:
            _,_,rise,gamma,win=min(candidates,key=lambda v:v[:2])
            r['selected']=win;dst=out/'new-positive-wide-lapse-paying-full-hard-rim-phase.npz'
            np.savez_compressed(dst,base_metric=state,knots=knots,cap=cap,ring=ring,gamma=[gamma.numerator,gamma.denominator],
                    rise=[rise.numerator,rise.denominator],lock=[1,128],physical_controls=fields[0]['c'])
            b=dst.read_bytes();r['file']=dict(name=dst.name,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
        r.update(status='complete',scope='The calibrated lower distance is on the closed reference sphere. The hard-rim upper bound covers the full indicated chord and tangent-plane turn test in all supporting directions, including all labels between stations for the finite Fourier donor. This selects a genuinely different metric. It does not establish a reach bound or spatial realization. The coordinates and both independently archived fields remain fixed for the reported measured spectra.')
        save()
    except BaseException as ex:r.update(status='partial',error=repr(ex),trace=traceback.format_exc());save();raise
if __name__=='__main__':main()

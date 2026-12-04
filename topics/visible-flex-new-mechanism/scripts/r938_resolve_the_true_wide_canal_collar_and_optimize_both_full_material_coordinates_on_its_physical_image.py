"""Resolve the original-normal collars at their actual scales, then fit two full harmonic coordinates on one chosen world."""
import argparse
import hashlib
import json
from pathlib import Path
import time
import numpy as np
import r938_solve_for_one_spatial_support_between_the_two_wide_gauss_rims_in_homogeneous_longitude_coordinates as S
import r938_keep_the_two_registered_support_rims_by_a_continuous_angular_maximum_and_invert_the_actual_spatial_height as circles
import r938_construct_the_full_wide_annulus_from_its_vertical_or_horizontal_spatial_support_and_check_the_actual_offset_tube as geom
import r938_measure_the_continuous_rolling_rim_maxima_and_restore_both_real_transverse_jets_on_the_wide_sphere as original
import r938_restore_the_actual_two_transverse_jets_on_a_thick_wide_support_using_a_positive_boundary_register_and_two_moments as first
import r938_restore_the_actual_normal_acceleration_of_each_wide_hard_circle_and_vary_its_supported_spatial_sections as crown
import r938_recover_the_two_tangential_material_accelerations_without_moving_the_normal_corrected_wide_support as second
import r938_measure_the_real_canal_collar_and_the_two_operating_radii_from_the_supported_wide_rim_directions as probe
import r938_calculate_two_positive_harmonic_material_coordinates_on_the_complete_normal_corrected_wide_annulus as H

def clock(field):
    X,T,U,A,M,D=field['six']
    av=lambda a:np.mean(a,axis=1)
    dot=lambda a,b:(a*b).sum(axis=-1)
    E=av(dot(T,T));G=av(dot(U,U));Ep=2*av(dot(T,A));Gp=2*av(dot(U,M))
    Gpp=2*av(dot(M,M)-dot(D,A))
    K=-(2*E*G*Gpp-E*Gp**2-Ep*G*Gp)/(4*E**2*G**2)
    return dict(range_K=[float(min(K)),float(max(K))],maximum_at_fraction=float(field['fraction'][np.argmax(abs(K))]),
        meridian_length=float(np.trapezoid(np.sqrt(E),field['fraction']))),dict(A=E,G=G,dA=Ep,dG=Gp,ddG=Gpp,K=K)
def cloud(field):
    f=field['six'].reshape(6,-1,3)
    return f[0],geom.unit(np.cross(f[2],f[1]))

def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());o=cfg['operator'];out=args.out;out.mkdir(exist_ok=True);start=time.perf_counter_ns()
    doc=dict(status='entered',physical_widths=[],labels=[],counts=dict(new_physical_widths=0,new_radial_energy_fits=0,new_angular_energy_fits=0),old_ellipse_and_normal_amplitudes_repeated=0,old_DN_integrals_repeated=0)
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start;geom.write_json(out/'summary.json',doc)
    def read(group,key):
        ref=cfg[group][key];p=args.input/group/ref['name'];b=p.read_bytes()
        if len(b)!=ref['bytes'] or hashlib.sha256(b).hexdigest()!=ref['sha256']:raise ValueError('Wrong archived member '+str(ref))
        if p.suffix=='.json':return json.loads(b)
        with np.load(p,allow_pickle=False) as ar:return {k:ar[k] for k in ar.files}
    def file(name,values):
        p=out/name;np.savez_compressed(p,**values);b=p.read_bytes()
        return dict(name=name,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
    save()
    try:
        D=read('port','selected');old=read('physical','summary');seed=read('physical','field');seed_controls=read('physical','controls')
        selection=next(v for v in old['selected'] if v['name']=='sections-0')
        rec=next(v for v in old['worlds'] if v['name']=='sections-0')
        if selection['material_fields'][1]['file']!=cfg['physical']['field'] or rec['controls_file']!=cfg['physical']['controls'] or old['hard_end_archive']!=cfg['port']['selected']:raise ValueError('Returned wide world, controls and registration changed')
        L=o['material_length'];r=old['auxiliary_radius'];dh=old['height']-float(D['height']);D['height']=np.array(old['height'])
        D['rim'][1,0,0,2]+=dh;D['disk_nodes'][:,0,0,2]+=dh
        if not np.array_equal(D['rim'],seed_controls['rim']) or np.any(seed_controls['normal_coefficients']):raise ValueError('Saved physical branch is not the unshifted repaired support')
        ends=D['rim'];hard=geom.cloud(D,o['hard_angles']);raw_recipe=dict(**old['seed_recipe'],section_width=o['section_width'])
        base=type('Base',(),dict(r=r,rims=[S.Rim(co,r,o['boundary_angles']) for co in ends]))()
        rings=[circles.Circle(co,r,o['circle_nodes'],o['stationary_grid']) for co in ends]
        frozen=seed['fraction'],seed['reference_A'],seed['reference_G']
        candidates=[];doc.update(status='resolving physical collars',parent=cfg['physical']['field'],height=float(D['height']),source_r=r)
        for j,rr in enumerate(o['new_core_fractions']):
            op=dict(o,canal_core_fraction=rr);raw=crown.Crown(base,ends,rings,op,raw_recipe)
            levels=np.unique(np.r_[np.array(o['core_levels'])*rr,o['return_levels']])
            report,rows,X,N=probe.stations(raw,ends,o['canal_angles'],levels)
            measured,field=geom.read(raw,None,hard,o['held'][0],True,frozen);mid,nmid=cloud(field)
            radii=[float(D['height'])/5,o['design_reach'],r]
            balls=probe.test_contacts(np.r_[X,mid],np.r_[N,nmid],hard,radii)
            peak=max(w['maximum_curvature'] for w in report if w['retained'])
            dx=max(w['maximum_origin_radius'] for w in report if w['retained'])
            item=dict(core_fraction=rr,material_grid=measured,canal_peak=peak,canal_radius=dx,contacts=balls,
                physical_levels=report,controls=raw.info,point_file=file('wide-physical-canal-'+str(j)+'.npz',dict(rows=rows,X=X,N=N)))
            doc['physical_widths'].append(item);doc['counts']['new_physical_widths']+=1;save()
            margin=min(1/o['design_reach']-max(peak,measured['maximum_abs_principal']),5*o['design_reach']-max(dx,measured['maximum_origin_radius']))
            pen=max(g['penetration'] for g in balls[1]['ordered']);candidates.append((margin-pen*10,raw,item))
        _,raw,selected=max(candidates,key=lambda q:q[0]);doc.update(status='harmonic coordinates',chosen_core_fraction=selected['core_fraction'])
        aligned=first.Registered(raw,ends,L,o['register_angles'])
        body=second.SecondCoordinates(aligned,ends,L,o['second_angles']);doc['original_coordinate_certificate']=body.info;save()
        hard_six=original.test_chart(body,ends,L,o['independent_hard_angles']);doc['material_boundary_before']=hard_six
        doc['physical_selected_controls']=file('wide-thin-physical-and-hard-coordinate-controls.npz',dict(rim=ends,width=raw.corner[0].w,
            core=selected['core_fraction'],first_knots=aligned.speed[0].t,first_speed=np.stack([w.c for w in aligned.speed]),first_twist=np.stack([w.c for w in aligned.twist]),first_width=aligned.angle_width,
            second_knots=body.radial[0].t,second_speed=np.stack([w.c for w in body.radial]),second_twist=np.stack([w.c for w in body.angular]),second_width=body.width))
        def check(model,name):
            info=dict(name=name,held=[],boundary=original.test_chart(model,ends,L,o['independent_hard_angles']));doc['labels'].append(info);save()
            for j,lay in enumerate(o['held']):
                vals,fields=geom.read(model,None,hard,lay,True,frozen);diag,clock_values=clock(fields);vals['ring_metric_differential']=diag
                vals['file']=file('wide-harmonic-material-'+name+'-'+str(j)+'.npz',dict(**fields,**clock_values));info['held'].append(vals);save()
            if hasattr(model,'error'):info['independent_inverse_residual']=model.error
            save()
        check(body,'new-width')
        knots=o['harmonic_knots'];cf=o['harmonic']
        def data(obj):return H.samples(obj,knots,cf['radial_quadrature'],cf['angles'],cf['turn'])
        radius=H.Coordinate(knots,cf['radial_modes'],False);doc['radial_fit']=H.fit(radius,data(body),cf)
        doc['counts']['new_radial_energy_fits']+=1;doc['radial_controls']=file('wide-registered-harmonic-radius.npz',dict(c=radius.c,t=radius.knots,m=radius.modes));save()
        partial=H.Map(body,radius,None);check(partial,'positive-harmonic-radius')
        ang=H.Coordinate(knots,cf['angular_modes'],True);doc['angular_fit']=H.fit(ang,data(partial),cf)
        doc['counts']['new_angular_energy_fits']+=1;doc['both_controls']=file('wide-two-registered-harmonic-material-fields.npz',dict(radius=radius.c,angle=ang.c,spline_knots=radius.knots,
            radial_modes=radius.modes,angular_modes=ang.modes,core=selected['core_fraction']));save()
        final=H.Map(body,radius,ang);check(final,'two-positive-harmonic-coordinates')
        doc.update(status='complete',scope='The positive coordinate derivative claims use exact binary spline coefficients, Bernstein control polygons and Arb trigonometric enclosures on the full circle. All spatial curvature, ball, thin-collar and Gram measurements are finite and include only the selected hard pieces. The displayed ring clock is defined by the true ring averages; its present derivatives and curvature are numerical evaluations. A high intrinsic curvature or a large metric defect is recorded for that clock. No global isometry, full shoulder joining or reach certification follows from these sampled measurements.')
        save()
    except BaseException as err:doc['status']='failure';doc['error']=repr(err);save();raise
if __name__=='__main__':main()

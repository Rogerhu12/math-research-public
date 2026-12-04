"""Recover the returned physical seed and change its rims and interior using the registered harmonic response."""
import argparse
import hashlib
import json
from pathlib import Path
import time
import numpy as np
import r938_solve_for_one_spatial_support_between_the_two_wide_gauss_rims_in_homogeneous_longitude_coordinates as S
import r938_construct_the_full_wide_annulus_from_its_vertical_or_horizontal_spatial_support_and_check_the_actual_offset_tube as geom
import r938_keep_the_two_registered_support_rims_by_a_continuous_angular_maximum_and_invert_the_actual_spatial_height as circles
import r938_restore_the_actual_two_transverse_jets_on_a_thick_wide_support_using_a_positive_boundary_register_and_two_moments as first
import r938_measure_the_continuous_rolling_rim_maxima_and_restore_both_real_transverse_jets_on_the_wide_sphere as paid
import r938_restore_the_actual_normal_acceleration_of_each_wide_hard_circle_and_vary_its_supported_spatial_sections as crown
import r938_recover_the_two_tangential_material_accelerations_without_moving_the_normal_corrected_wide_support as second
import r938_compute_the_registered_dirichlet_response_and_its_normal_shape_derivative_on_one_complete_wide_annulus as dn

def main():
    ap=argparse.ArgumentParser()
    for k in ('input','out','config'):ap.add_argument('--'+k,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());o=cfg['operator'];out=args.out;out.mkdir(exist_ok=True);start=time.perf_counter_ns()
    doc=dict(status='entered',worlds=[],selected=[],counts=dict(new_ellipse_worlds=0,new_sensitivity_amplitudes=0,new_DN_matrices=0,new_coordinate_recoveries=0),old_support_LP=0,old_two_widths_and_eight_worlds_repeated=0)
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start;geom.write_json(out/'summary.json',doc)
    def read(group,key):
        pin=cfg[group][key];p=args.input/group/pin['name'];b=p.read_bytes()
        if len(b)!=pin['bytes'] or hashlib.sha256(b).hexdigest()!=pin['sha256']:raise ValueError('Changed paid member')
        if p.suffix=='.json':return json.loads(b)
        with np.load(p,allow_pickle=False) as f:return {n:f[n] for n in f.files}
    def file(name,fields):
        p=out/name;np.savez_compressed(p,**fields);data=p.read_bytes()
        return dict(name=name,bytes=len(data),sha256=hashlib.sha256(data).hexdigest())
    save()
    try:
        D=read('port','selected');old=read('circle','summary');seed=read('circle','field')
        sel=old['actual'][1];original=sel['fields'][2]
        if original['chart']!='registered_height' or original['held'][1]['file']!=cfg['circle']['field'] or old['both_hard_rims']!=cfg['port']['selected']:raise ValueError('Mismatched returned physical rim and seed')
        if not (np.isfinite(seed['six']).all() and seed['six'].shape[0]==6):raise ValueError('Broken paid world archive')
        L=o['material_length'];r=old['r'];dh=old['height']-float(D['height']);D['height']=np.array(old['height'])
        D['rim'][1,0,0,2]+=dh;D['disk_nodes'][:,0,0,2]+=dh
        ends=D['rim'];hard=geom.cloud(D,o['hard_angles'])
        base=type('Base',(),dict(r=r,rims=[S.Rim(co,r,o['boundary_angles']) for co in ends]))()
        rings=[circles.Circle(co,r,o['circle_nodes'],o['stationary_grid']) for co in ends]
        frozen=(seed['fraction'],seed['reference_A'],seed['reference_G'])
        doc.update(status='working',parent_field=cfg['circle']['field'],seed_recipe=sel['recipe'],height=old['height'],auxiliary_radius=r,
          design_reach=o['design_reach'],finite_seed_values=original['held'][1],hard_end_archive=cfg['port']['selected'])
        keep=[];save()
        def score(meas,resp):
            pen=max(v['penetration'] for v in meas['ordered_balls_annulus_sampled_disk_lower_rim_and_mirrors'])
            excess=max(0.,meas['maximum_abs_principal']*o['design_reach']-1,pen/o['design_reach'],
                       meas['maximum_origin_radius']/(5*o['design_reach'])-1)
            return [float(excess),float(resp['maximum_finite_epsilon'])]
        def work(model,name,extra):
            rec=dict(name=name,controls=model.info,step=extra,status='reading');doc['worlds'].append(rec);save()
            d,data=dn.response(model,*o['dn_work']);doc['counts']['new_DN_matrices']+=1
            rec['dn_work']=d;rec['response_file']=file('wide-normal-response-'+name+'.npz',data);save()
            g,field=geom.read(model,None,hard,o['held'][0],True,frozen);rec['geometry_work']=g
            rec['score']=score(g,d);rec['status']='measured'
            rec['controls_file']=file('wide-normal-controls-'+name+'.npz',dict(rim=ends,sections=np.array(model.sections),
                normal_coefficients=np.zeros((len(model.windows),len(model.modes))) if model.normal_coefficients is None else model.normal_coefficients,
                windows=np.array(model.windows),modes=np.array(model.modes),width=np.array(o['canal_width']),core=np.array(o['canal_core_fraction'])))
            save();return rec,data
        for idx,sections in enumerate(o['sections']):
            model=crown.Crown(base,ends,rings,o,dict(**sel['recipe'],sections=sections,section_width=o['section_width']))
            if idx and not model.sections:
                doc['worlds'].append(dict(name='sections-'+str(idx),status='no_admissible_ellipse'));save();continue
            rec,data=work(model,'sections-'+str(idx),dict(input_sections=sections))
            if idx:doc['counts']['new_ellipse_worlds']+=1
            keep.append((model,rec,data));save()
        quality=lambda v:v[1]['score'][1]+o['geometry_weight']*v[1]['score'][0]
        start_model,start_rec,data=min(keep,key=quality)
        direction,deriv=crown.normal_direction(start_model,data,o['regularity'])
        doc['direction']=dict(parent=start_rec['name'],predicted_log_ratio_change_per_unit_amplitude=deriv,
            controls=file('wide-new-harmonic-response-direction.npz',dict(direction=direction,windows=np.array(start_model.windows),modes=np.array(start_model.modes))))
        save()
        import copy
        for k,amplitude in enumerate(o['amplitudes']):
            model=copy.copy(start_model);model.stats={};model.normal_coefficients=amplitude*direction
            rec,data=work(model,'normal-'+str(k),dict(parent=start_rec['name'],amplitude=amplitude))
            doc['counts']['new_sensitivity_amplitudes']+=1;keep.append((model,rec,data));save()
        # Preserve both the geometry-first branch and the joint branch if they differ.
        winners=[]
        for row in [min(keep,key=quality),min(keep,key=lambda v:v[1]['score']),keep[0]]:
            if row[1]['name'] not in [a[1]['name'] for a in winners]:winners.append(row)
        for raw,rec,_ in winners:
            name=rec['name'];record=dict(name=name,stages=[]);doc['selected'].append(record);save()
            rr,array=dn.response(raw,*o['dn_independent']);doc['counts']['new_DN_matrices']+=1
            record['independent_DN']=rr;record['independent_response_file']=file('wide-independent-response-'+name+'.npz',array);save()
            g,field=geom.read(raw,None,hard,o['held'][1],True,frozen)
            record['raw_independent_geometry']=g;record['raw_independent_file']=file('wide-independent-world-'+name+'.npz',field);save()
            try:
                aligned=first.Registered(raw,ends,L,o['register_angles'])
                full=second.SecondCoordinates(aligned,ends,L,o['second_angles'])
                record['coordinate_derivative_bounds']=full.info;doc['counts']['new_coordinate_recoveries']+=1
                for title,model in [('first',aligned),('second',full)]:
                    a=paid.test_chart(model,ends,L,o['independent_hard_angles']);record['stages'].append(dict(chart=title,six=a));save()
                record['coefficients']=file('wide-second-coordinate-data-'+name+'.npz',dict(
                    first_knots=aligned.speed[0].t,first_speed=np.stack([a.c for a in aligned.speed]),first_twist=np.stack([a.c for a in aligned.twist]),
                    first_angular_width=aligned.angle_width,second_knots=full.radial[0].t,second_speed=np.stack([a.c for a in full.radial]),
                    second_angle=np.stack([a.c for a in full.angular]),second_width=np.array(full.width)))
                diag=[]
                for lev,layout in enumerate(o['held']):
                    m,part=geom.read(full,None,hard,layout,True,frozen)
                    f=file('wide-material-six-'+name+'-'+str(lev)+'.npz',part);diag.append(dict(pose=m,file=f));record['material_fields']=diag;save()
                record['independent_material_width_samples']=[paid.add_thin_spans(full,w,w*.05,o['thin_angles']) for w in full.width];save()
            except (ValueError,np.linalg.LinAlgError) as err:record['parameter_error']=repr(err);save()
        doc.update(status='complete',scope='The ellipse clearance, shape extrema, finite point pairs, Galerkin integrals and seam residuals are measured on the recorded meshes. The primal and dual continuum principles are exact, but these numerical quadratures are not certified enclosures. The comparison material clock is sampled; common rotational isometry, exact original shoulder attachment, global reach and the required refinement remain open.')
        save()
    except BaseException as err:doc['status']='failure';doc['error']=repr(err);save();raise
if __name__=='__main__':main()

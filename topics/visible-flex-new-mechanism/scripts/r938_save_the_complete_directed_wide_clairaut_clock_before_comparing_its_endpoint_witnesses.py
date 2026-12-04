"""First nonzero Clairaut tests on the frozen wide integral radius and its two physical hard rims."""
import argparse
from fractions import Fraction as Q
import hashlib
import json
from pathlib import Path
import time
import traceback
import numpy as np
from flint import arb,ctx
import r938_bracket_wide_through_rays_by_monotone_endpoints_and_keep_an_explicit_route_for_every_offset as radial
import r938_charge_the_full_spatial_frames_and_the_two_endpoint_tangents_of_a_tilted_wide_geodesic as compare


def identity(path):
    return dict(name=path.name,bytes=path.stat().st_size,sha256=hashlib.sha256(path.read_bytes()).hexdigest())


def main():
    parser=argparse.ArgumentParser()
    for k in ('input','config','out'):parser.add_argument('--'+k,type=Path,required=True)
    a=parser.parse_args();cfg=json.loads(a.config.read_bytes());op=cfg['operator']
    a.out.mkdir(exist_ok=True);start=time.perf_counter_ns();ctx.prec=op['precision']
    out=dict(status='enter',levels=[],old_meridian_rays=0,old_axis_fits=0,world_shape_solves=0,material_label_fits=0)
    def save():
        out['inner_ns']=time.perf_counter_ns()-start;temp=a.out/'progress.tmp'
        temp.write_text(json.dumps(out,allow_nan=False)+'\n');temp.replace(a.out/'summary.json')
    def read(group,k):
        pin=cfg[group][k];f=a.input/group/pin['name']
        if identity(f)!=pin:raise ValueError('Different saved object '+group+'/'+k)
        if f.suffix=='.json':return json.loads(f.read_bytes())
        with np.load(f,allow_pickle=False) as data:return {name:data[name] for name in data.files}
    try:
        save();partial=read('previous','summary')
        if (partial['status']!='partial' or len(partial['levels'])!=1 or
            partial['levels'][0]['cells_requested']!=384 or
            any(r['status']=='root enclosed' for r in partial['levels'][0]['rows']) or
            partial['source']['chart']!=cfg['chart']):raise ValueError('Different directed coarse return')
        middle=read('middle','summary')
        if (middle['status']!='partial' or len(middle['levels'])!=1 or middle['levels'][0]['cells_requested']!=1536
            or middle['levels'][0]['rows']!=[{'index_shift':1,'status':'root enclosed'}] or
            'list' not in middle['error']):raise ValueError('Different intermediate length calculation')
        out['old_intermediate_level']=dict(object=cfg['middle']['summary'],profile=middle['levels'][0]['profile'],one_root_status_only=True)
        out['old_coarse_level']=dict(object=cfg['previous']['summary'],profile=partial['levels'][0]['profile'],
                                     inspected_offsets=len(partial['levels'][0]['rows']),directed_rays=0)
        z=read('chart','definition');field=read('reference','field')
        H=read('hard','field');parent=read('chart','summary')
        if (parent['source']['state']!=cfg['reference']['field'] or parent['source']['radius_input']!=cfg['hard']['field']
            or parent['finite_coordinate_definition']!=cfg['chart']['definition']):raise ValueError('Different original bridge')
        for x,y in [('meridians','controls'),('source_knots','knots'),('W','W'),('Q','Q'),('gate','gate')]:
            if not np.array_equal(z[x],field[y]):raise ValueError('Changed integral radius '+x)
        if float(z['length'])!=float(field['length']):raise ValueError('Changed meridian length')
        hard=np.stack((H['hard_left'],H['hard_right_rotated']))
        n=hard.shape[2];jj=np.array([0,n//4])
        shifts=z['meridians'][:,-1,1]-hard[1,0,jj,2];dh=float(np.mean(shifts))
        if np.ptp(shifts)>3e-8:raise ValueError('The two old physical axes give different disk translations')
        hard[1,0,:,2]+=dh
        alt=float(cfg['nominal_height'])+float(json.loads(str(H['certificate']))['height_shift'])+dh
        if abs(alt-float(parent['source']['pole_height']))>2e-13 or alt<float(Q(op['pole_lower'])):
            raise ValueError('The inherited two-pole diameter lower bound is not available')
        B=radial.ar(Q(5)/Q(op['pole_lower']));ports=[compare.Endpoints(z[k],n) for k in ('original_left','original_right')]
        for a0 in ports:
            if (np.any(a0.spec[:,:,[0,2]].imag!=0) or np.any(a0.spec[:,:,1].real!=0)):
                raise ValueError('Reflection does not identify the positive and negative angular shifts')
        measured=[[float(np.linalg.norm(row-raw[i],axis=1).max()) for i,row in enumerate(po.seams)]
                  for po,raw in zip(ports,hard,strict=True)]
        offsets=sorted({1,*[p*n//op['shift_denominator'] for p in op['shift_numerators']]})
        if min(offsets)<=0 or max(offsets)>n//2:raise ValueError('All tested displacements must be positive and at most half a turn')
        out.update(source={key:cfg[key] for key in ('reference','chart','hard')},new_profile_activations=[cfg['sign_scale'],cfg['negative_curvature_blend']],
            actual_pole_height=alt,conditional_pole_lower=op['pole_lower'],necessary_B_upper=str(Q(5)/Q(op['pole_lower'])),
            opposite_shifts_by_vertical_reflection=True,actual_boundary_count=n,offsets=offsets,
            maximum_finite_primary_X_Xs_Xu_difference_from_raw=measured,
            reference_definition='The saved dyadic planar controls use their separate true normalized arclengths. The stored common L and left p,v fix the physical initial-value problem; W,Q and both physical turn gates determine p_ss on the whole unit interval.');save()
        for depth,count in op['resolutions']:
            profile=radial.Profile(z,field,cfg['sign_scale'],cfg['negative_curvature_blend'],depth,count)
            path=a.out/('directed-physical-wide-clock-%d.npz'%count)
            np.savez_compressed(path,widths=np.asarray([radial.bounds(v) for v in profile.w]),
                radius=np.asarray([radial.bounds(v) for v in profile.rows]),gauss=np.asarray([radial.bounds(v) for v in profile.k]),
                end_radius=np.asarray([radial.bounds(v) for v in (profile.p0,profile.p1)]),
                end_velocity=np.asarray([radial.bounds(v) for v in (profile.v0,profile.v1)]))
            zone=compare.positive_run(profile)
            signs=(-1,1) if zone[0]<zone[1] else (0,)
            cert=dict(curve_depth=depth,cells_requested=count,profile=profile.summary(),definite_cells=zone,
                      definite_normalized_limits=[float(profile.dm[:j].sum()/float(profile.L.mid())) for j in zone],
                      rows=[],signs=list(signs),directed_cell_archive=identity(path))
            out['levels'].append(cert);save()
            ps=[profile.p0,profile.p1];ps_mid=[float(x.mid()) for x in ps]
            for shift in offsets:
                shot=profile.shoot(shift,n)
                row=dict(index_shift=shift,**{k:v for k,v in shot.items() if k not in ('c','length_ball')});cert['rows'].append(row);save()
                raw=np.roll(ports[1].X,-shift,axis=0)-ports[0].X;j=int(np.argmax(np.linalg.norm(raw,axis=1)))
                x=ports[0].frame(j)[0];y=ports[1].frame((j+shift)%n)[0];chord=radial.old.norm(compare.sub(y,x))
                if not hasattr(profile,'through_paths'):
                    profile.through_paths=[]
                    for ratio in (0.,.16,.34,.5,.65,.77,.85,.91,.95,.975):
                        fixed=radial.ar(radial.rational(profile.cap()*ratio))
                        delta=profile.angle(fixed);time_bound=profile.traverse(fixed,fixed)
                        profile.through_paths.append((fixed,delta,time_bound))
                    cert['fixed_route_integrals']=[dict(c=radial.bounds(v),advance=radial.bounds(t),length=radial.bounds(tl)) for v,t,tl in profile.through_paths];save()
                angle=2*arb.pi()*shift/n
                costs=[q+profile.p1*abs(angle-r) for v,r,q in profile.through_paths]
                pick=int(np.argmin([radial.bounds(q)[1] for q in costs]))
                route=dict(length=radial.bounds(costs[pick]),constant=cert['fixed_route_integrals'][pick]['c'],
                           advance=cert['fixed_route_integrals'][pick]['advance'])
                upper=radial.ar(radial.rational(route['length'][1]))
                row['admissible_path']=dict(index=j,route=route,chord=radial.bounds(chord),
                    chord_minus_stretched_path_lower_bound=radial.bounds(chord-radial.ar(Q(1000001,1000000)).sqrt()*upper)[0])
                save()
                if shot['status']!='root enclosed':continue
                c,length=shot.pop('c'),shot.pop('length_ball');row.update(shot);row['frames']=[]
                for sign in signs:
                    try:ref=compare.reference(profile,c,B,zone,sign,op['primitive_subdivisions'])
                    except ArithmeticError as exc:
                        row['frames'].append(dict(sign=sign,unresolved=str(exc)));save();continue
                    joint,t,u,D=compare.approximate_pair(ports,float(c.mid()),ps_mid,shift,ref,float(B.mid()),float(length.mid()))
                    joint['directed_excess']=compare.joint_at(ports,joint['index'],shift,c,ps,ref,joint['ray'])
                    row['frames'].append(dict(sign=sign,witness=joint,noise_budget=radial.bounds(ref[-1]),
                        reference_angle=radial.bounds(ref[-2]),standard_deviation=radial.bounds(ref[2])))
                c_mid=float(c.mid())
                t=ports[0].approximate(c_mid,ps_mid[0])[:,:,1]
                u=np.roll(ports[1].approximate(c_mid,ps_mid[1]),-shift,axis=0)[:,:,1]
                D=np.roll(ports[1].X,-shift,axis=0)-ports[0].X
                turn=compare.turn_candidates(t,u,D,float(B.mid()),float(length.mid()))
                turn['directed_excess']=compare.turn_at(ports,turn['index'],shift,c,ps,B,length,turn['ray'],turn['fraction'])
                j=int(np.argmax(np.linalg.norm(D,axis=1)))
                x=ports[0].frame(j)[0];y=ports[1].frame((j+shift)%n)[0]
                chord=radial.old.norm(compare.sub(y,x))
                row.update(endpoint_turn=turn,euclidean_chord=dict(index=j,chord=radial.bounds(chord),
                    relative_band_excess=radial.bounds(chord-radial.ar(Q(1000001,1000000)).sqrt()*length)))
                save()
            done=[q for q in cert['rows'] if q['status']=='root enclosed']
            cert['largest_admissible_path_chord_excess_lower_bound']=max(r['admissible_path']['chord_minus_stretched_path_lower_bound'] for r in cert['rows'])
            if not done:
                cert['strongest']=dict(rooted_offsets=0);save();continue
            def strongest(items):
                return max(items,key=lambda v:v['interval'][0]) if items else dict(status='unresolved')
            cert['strongest']=dict(
                chord_at_one_ppm=strongest([dict(shift=v['index_shift'],index=v['euclidean_chord']['index'],interval=v['euclidean_chord']['relative_band_excess']) for v in done]),
                true_exact_geodesic_turn=strongest([dict(shift=v['index_shift'],index=v['endpoint_turn']['index'],interval=v['endpoint_turn']['directed_excess']) for v in done]),
                joint_by_common_shape_sign=[strongest([dict(sign=s,shift=v['index_shift'],index=m['witness']['index'],interval=m['witness']['directed_excess'])
                    for v in done for m in v['frames'] if m['sign']==s and 'witness' in m]) for s in signs])
            save()
        out.update(status='complete',scope='The normalized finite hard frames use the stored mirror-projected Fourier coefficients. A positive lower residual excludes exact realization with these interface directions and this profile under the stated thickness and pole assumptions. For the joint test both common signs on the one certified connected positive interval must be excluded. The chord and explicit through-plus-rim path tests apply directly to the one-part-per-million relative metric band. Failure to bracket a through root is inconclusive.  Passing these selected tests is insufficient for all compatible immersions. Error between the finite registered hard data and the original smooth donors remains separate.');save()
    except Exception as exc:
        out.update(status='partial',error=repr(exc),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()

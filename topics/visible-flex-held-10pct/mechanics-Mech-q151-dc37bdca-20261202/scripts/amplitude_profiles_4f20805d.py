"""Interpret measured amplitude and cycle samples without creating new equilibria."""
import argparse
from collections import defaultdict
import hashlib
import json
import math
from pathlib import Path


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def brief(r):
    keys=('degree','C_mm','C_over_C0','total_J','membrane_J','bending_J','mid_abs','surface_abs',
          'rms_distance_B_mm','amplitude_reaction_N','radial_stiffness_N_per_mm','hessian_min',
          'negative_modes','projected_gradient','stationary','torque_Nm','boundary_active')
    return {k:r.get(k) for k in keys}


def fixed(rows,phase_barrier,root_records=()):
    points=sorted(rows,key=lambda r:r['C_mm'],reverse=True)
    full,zero=points[0],points[-1]
    forces=[r['amplitude_reaction_N'] for r in points]
    ftol=max(1e-8,1e-7*max(map(abs,forces)))
    sign=lambda f: 1 if f>ftol else -1 if f< -ftol else 0
    extrema=[]
    for high,low in zip(points,points[1:]):
        a,b=sign(high['amplitude_reaction_N']),sign(low['amplitude_reaction_N'])
        if a*b<0:
            extrema.append(dict(kind='radial_minimum' if a>0 else 'radial_maximum',
                                fraction_bracket=[low['C_over_C0'],high['C_over_C0']],
                                energy_bracket_samples_J=[low['total_J'],high['total_J']],
                                reaction_bracket_N=[low['amplitude_reaction_N'],high['amplitude_reaction_N']]))
    increments=[b['total_J']-a['total_J'] for a,b in zip(points,points[1:])]
    etol=max(1e-13,1e-11*max(r['total_J'] for r in points))
    up=any(v>etol for v in increments);down=any(v< -etol for v in increments)
    category=('mixed' if up and down else 'increasing' if up else 'decreasing' if down else 'constant')
    peak=max(points,key=lambda r:r['total_J'])
    valley=full
    climb=(0.,full,full)
    for r in points:
        if r['total_J']<valley['total_J']:
            valley=r
        rise=r['total_J']-valley['total_J']
        if rise>climb[0]:
            climb=(rise,valley,r)
    fixed_stable=(zero.get('hessian_min') is not None and zero['hessian_min']>1.e-7
                  and zero.get('stationary'))
    r0,k0=zero['amplitude_reaction_N'],zero.get('radial_stiffness_N_per_mm')
    zero_state='unresolved'
    if zero.get('stationary') and (sign(r0)<0 or zero.get('negative_modes')):
        zero_state='admissible_descent'
    elif fixed_stable:
        if sign(r0)>0 or (sign(r0)==0 and k0 is not None and k0>1.e-7):
            zero_state='one_sided_local_minimum_at_sampled_tolerance'
        elif sign(r0)==0 and k0 is not None and k0< -1e-7:
            zero_state='radial_descent'
    full_state='unresolved'
    rf,kf=full['amplitude_reaction_N'],full.get('radial_stiffness_N_per_mm')
    if full.get('stationary'):
        if full.get('negative_modes'):
            full_state='transverse_descent'
        elif sign(rf)>0:
            full_state='decreasing_C_is_descent'
        elif sign(rf)<0:
            full_state='increasing_C_is_descent'
        elif full.get('hessian_min') is not None and full['hessian_min']>1.e-7 and kf is not None:
            if kf>1.e-7:
                full_state='local_minimum_at_sampled_tolerance'
            elif kf< -1.e-7:
                full_state='radial_descent'
    verified=[]
    for root in root_records:
        if (root['distinct_seed_agreement'] and root['section_positive']
                and root['radial_stiffness_sign_matches_sweep']
                and root['absolute_force_fraction_of_bracket']<=.01 and root['state']['stationary']):
            verified.append(root)
    verified.sort(key=lambda rr:rr['fraction'],reverse=True)
    root_barriers=[]
    # A descend-in-C activation barrier begins at an interior radial minimum
    # or at the natural full state and finishes at the next lower-C radial maximum.
    for i,root in enumerate(verified):
        if root['kind']!='maximum':
            continue
        if i and verified[i-1]['kind']=='minimum':
            origin=verified[i-1]['state']
        elif i==0 and full_state=='local_minimum_at_sampled_tolerance':
            origin=full
        else:
            continue
        separated_by_unresolved=any(root['fraction']<rr['fraction']<origin['C_over_C0']
                                    and rr not in verified for rr in root_records)
        if separated_by_unresolved:
            continue
        saddle=root['state']
        height=saddle['total_J']-origin['total_J']
        root_barriers.append(dict(from_fraction=origin['C_over_C0'],to_fraction=saddle['C_over_C0'],
                                  height_J=height,over_phase_bending=height/phase_barrier,
                                  from_state=brief(origin),saddle_state=brief(saddle)))
    excess=max(0.,peak['total_J']-full['total_J'])
    return dict(count=len(points),all_stationary=all(r['stationary'] for r in points),
                decreasing_C_energy_order=category,full=brief(full),zero=brief(zero),
                full_with_free_amplitude=full_state,zero_on_prescribed_ray=zero_state,force_sign_tolerance_N=ftol,
                resolved_radial_extrema=[dict(kind=r['kind'],state=brief(r['state'])) for r in verified],
                checked_interior_activation_barriers=root_barriers,
                sign_change_brackets=extrema,above_full_J=excess,
                above_full_fraction=peak['C_over_C0'],above_full_over_phase_bending=excess/phase_barrier,
                largest_uphill_J=climb[0],uphill_from_fraction=climb[1]['C_over_C0'],
                uphill_to_fraction=climb[2]['C_over_C0'],uphill_over_phase_bending=climb[0]/phase_barrier,
                max_projected_gradient=max(r['projected_gradient'] for r in points),
                unchecked_hessians=sum(r.get('hessian_min') is None for r in points))


def origin_audit(groups):
    out=[]
    histories=sorted({b for a,b in groups})
    for branch in histories:
        ends={deg:min(points,key=lambda r:abs(r['C_mm'])) for (deg,b),points in groups.items() if b==branch}
        if len(ends)<2:
            continue
        angles=sorted(ends)
        rays={a:(math.cos(math.radians(2*a)),math.sin(math.radians(2*a))) for a in angles}
        pair=max(((a,b) for i,a in enumerate(angles) for b in angles[i+1:]),
                 key=lambda q:abs(math.sin(math.radians(2*(q[1]-q[0])))))
        a,b=pair
        ax,ay=rays[a]
        bx,by=rays[b]
        det=ax*by-ay*bx
        if abs(det)<1e-6:
            continue
        fa,fb=(ends[d]['amplitude_reaction_N'] for d in pair)
        gx,gy=(fa*by-ay*fb)/det,(ax*fb-fa*bx)/det
        diffs={f'{d:g}':ends[d]['amplitude_reaction_N']-gx*rays[d][0]-gy*rays[d][1] for d in angles}
        records=list(ends.values())
        out.append(dict(branch=branch,angle_pair_deg=pair,dU_dqx_N=gx,dU_dqy_N=gy,
            unconstrained_amplitude_force_norm_N=math.hypot(gx,gy),
            predicted_ray_error_N=diffs,max_predicted_force_error_N=max(map(abs,diffs.values())),
            observed_origin_energy_spread_J=max(r['total_J'] for r in records)-min(r['total_J'] for r in records),
            min_RMS_distance_B_mm=min(r['rms_distance_B_mm'] for r in records),
            max_RMS_distance_B_mm=max(r['rms_distance_B_mm'] for r in records),
            interpretation='On a common fixed-origin section, g dot (cos(2 alpha),sin(2 alpha)) is the one-sided radial derivative. A nonzero g gives first-order descent when both material harmonic coordinates are released.'))
    return out


def cycle(rows):
    branches=defaultdict(list)
    for r in rows:
        branches[r['branch']].append(r)
    branches={k:sorted(v,key=lambda r:r['index']) for k,v in branches.items()}
    f,r=branches['forward'],branches['return']
    fw={round(p['degree'],8):p for p in f};rv={round(p['degree'],8):p for p in r}
    common=sorted(set(fw)&set(rv))
    if len(common)!=len(fw) or len(common)!=len(rv):
        raise ValueError('phase histories have different sampling')
    def biggest(k):
        a=max(common,key=lambda deg:abs(fw[deg][k]-rv[deg][k]))
        return dict(degree=a,abs_difference=abs(fw[a][k]-rv[a][k]),forward=fw[a][k],reverse=rv[a][k])
    work=0.;segments=[]
    for branch,points in branches.items():
        work+=sum(.5*(a['torque_Nm']+b['torque_Nm'])*math.radians(b['degree']-a['degree'])
                  for a,b in zip(points,points[1:]))
        for a,b in zip(points,points[1:]):
            if abs(a['C_over_C0']-b['C_over_C0'])>.12:
                segments.append(dict(branch=branch,from_degree=a['degree'],to_degree=b['degree'],
                    from_fraction=a['C_over_C0'],to_fraction=b['C_over_C0'],
                    energy_change_J=b['total_J']-a['total_J']))
    return dict(counts={k:len(v) for k,v in branches.items()},all_stationary=all(x['stationary'] for x in rows),
                max_paired_C_fraction=biggest('C_over_C0'),max_paired_energy_J=biggest('total_J'),
                max_paired_torque_Nm=biggest('torque_Nm'),sampled_net_external_work_J=work,
                endpoint_energy_change_J=r[-1]['total_J']-f[0]['total_J'],
                endpoint_C_fraction_change=r[-1]['C_over_C0']-f[0]['C_over_C0'],
                candidate_rapid_intervals=segments,rapid_threshold_fraction_per_step=.12,
                zero_amplitude_samples={k:[r['degree'] for r in rows if abs(r['C_mm'])<1.e-7] for k,rows in branches.items()},
                max_projected_gradient=max(x['projected_gradient'] for x in rows))


def verify_same_path_model(a,c):
    for field in ('size','h_mm','scale','nr','nt','K','M','raw_angles_deg'):
        if field not in a or field not in c or a[field]!=c[field]:
            raise ValueError(f'inconsistent or unrecorded case/discretization: {field}')


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--amplitude',type=Path,required=True)
    p.add_argument('--cycle',type=Path,required=True)
    p.add_argument('--phase-reference',type=Path,required=True)
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--extrema',type=Path,help='optional resolved reaction roots from amplitude_extrema_4f20805d.py')
    args=p.parse_args()
    a,c,ref=[json.loads(v.read_text()) for v in (args.amplitude,args.cycle,args.phase_reference)]
    if a['kind']!='amplitude' or c['kind']!='cycle':
        raise ValueError('a fixed-amplitude receipt and an orientation-cycle receipt are required')
    verify_same_path_model(a,c)
    den=ref['models']['q151']['bending_max_J']*(a['h_mm']/.6)**3
    groups=defaultdict(list)
    for r in a['states']:
        groups[r['degree'],r['branch']].append(r)
    complete=all(len(points)==a['intervals']+1 for points in groups.values())
    if not complete or a.get('status','complete_solver_grid')!='complete_solver_grid' or c.get('status','complete_solver_grid')!='complete_solver_grid':
        raise ValueError('the sampled profile needs a complete solver grid')
    roots={}
    sources={'amplitude':sha(args.amplitude),'cycle':sha(args.cycle),
             'phase_reference':sha(args.phase_reference),'reader':sha(Path(__file__))}
    if args.extrema:
        refined=json.loads(args.extrema.read_text())
        if refined['amplitude_source_sha256']!=sources['amplitude']:
            raise ValueError('extrema and amplitude receipt hashes differ')
        roots={(g['degree'],g['branch']):g['roots'] for g in refined['groups']}
        sources['extrema']=sha(args.extrema)
    profiles=[dict(degree=deg,branch=br,**fixed(rows,den,roots.get((deg,br),[])))
              for (deg,br),rows in sorted(groups.items())]
    envelopes=[]
    for degree in sorted({a for a,b in groups}):
        at_fraction=defaultdict(list)
        for (angle,branch),points in groups.items():
            if angle==degree:
                for point in points:
                    at_fraction[round(point['C_over_C0'],8)].append(point)
        trace=[]
        for frac,points in sorted(at_fraction.items(),reverse=True):
            stationary=[p for p in points if p['stationary'] and not p.get('negative_modes')]
            if stationary:
                pick=min(stationary,key=lambda p:p['total_J'])
                trace.append(dict(fraction=frac,observed_branch=pick['branch'],state=brief(pick),
                                  compared_stable_or_unchecked=len(stationary),
                                  history_spread_J=max(p['total_J'] for p in stationary)-pick['total_J']))
        envelopes.append(dict(degree=degree,samples=trace))
    result=dict(schema='q151-measured-profile-summary-v1',size=a['size'],h_mm=a['h_mm'],
                mesh=[a[k] for k in ('nr','nt','K','M')],C0_mm=a['C0_mm'],
                raw_angles_deg=list(a['raw_angles_deg']),
                intervals=a['intervals'],angle_step_deg=c['step_deg'],
                phase_bending_barrier_J=den,profiles=profiles,phase_cycle=cycle(c['states']),
                lowest_observed_sections=envelopes,common_origin_reaction_audit=origin_audit(groups),
                source_sha256=sources,
                scope='Each history is interpreted separately. The envelope selects the lowest observed stationary section with no detected negative mode and does not certify a global minimum. Sampled uphill climbs and loop work require step and mesh refinement.')
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')


if __name__=='__main__':
    main()

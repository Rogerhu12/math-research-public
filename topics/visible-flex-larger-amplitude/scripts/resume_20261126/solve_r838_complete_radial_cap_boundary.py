#!/usr/bin/env python3
"""Run 78. Complete R809 cap-to-cap and angular boundary problem with independent radial Darboux transport."""
import argparse
import os
from pathlib import Path
import numpy as np
from r838_moving_clock_and_material_axis import Clock,marks,B
from r838_whole_signed_radial_darboux import Grid
from r838_slanted_six_endpoint_and_physical_field import Closed,image_measures
from r838_global_frequency_and_joint_shooting import Space,Problem,peak,norms
from r810_preloaded_central_and_full_sewing import guide_at
from r810_full_annulus_diagnostics import geometry
from r808_whole_sphere_geometry_and_meshes import write,mesh
from r825_oriented_inside_outside_ball_constraints import all_charts,R
from solve_r813_two_cap_codazzi_global_stress import words_file,mid,strong

MODES=('standard-forward','standard-reverse','enriched-forward','enriched-reverse')
NAMES=('gauss','angular','radial_each_subband','standard_fourier','standard_radial_frequency',
    'enriched_extra_fourier','enriched_extra_radial','cap_Cauchy_angular','cap_Cauchy_radial_steps',
    'nonlinear_GN_rounds','nonlinear_subspace_directions','phase_intervals')
LEVELS=((14,64,10,3,6,2,2,9,8,6,8,6),(22,104,17,5,9,3,3,13,12,9,12,12),(32,152,26,8,12,4,4,17,16,13,16,24))

def report(t,z,rays,ck,pr):
    c=t.mid;idx=[np.argmin(abs(t.w-sg*B)) for sg in (-1,1)]
    center={'comparison':[c.report() for c in pr.clocks],'common_middle_angular_position_error':norms(z['angular_p'][:,c]),
        'common_middle_angular_frame_error':peak(np.linalg.norm(z['angular_R'][:,c],axis=(-1,-2))),
        'both_center_boundary_angular_position_errors':[norms(z['angular_p'][:,i]) for i in idx],
        'center_max_absolute_gauss':peak(z['gauss'][:,idx[0]:idx[1]+1])}
    strong_c=strong(t,z['II']);I=z['II'];l,m,n=np.moveaxis(I,-1,0);a=(l+n)/2;d=np.hypot((l-n)/2,m)
    stress={'max_absolute_gauss':peak(z['gauss']),'strong_codazzi_increment_max':strong_c,
        'max_raw_principal_abs':peak(abs(a)+d),'positive_K_wrong_sign':peak(np.where(t.K>0,np.maximum(0,-np.sign(t.I[...,0]+t.I[...,2])*a),0.)),
        'positive_K_sites':int(np.sum(t.K>0)),'negative_K_sites':int(np.sum(t.K<0)),
        'real_cap_Cauchy':[v.report() for v in pr.ck],'cap_Cauchy_form_mismatch':[peak(v) for v in ck]}
    transfer={'marked_rays':rays,'period_rotation':peak(np.linalg.norm(z['period_R'],axis=(-1,-2))),
        'period_translation':norms(z['period_p']),'angular_position':norms(z['angular_p']),
        'angular_rotation':peak(np.linalg.norm(z['angular_R'],axis=(-1,-2))),
        'lower_upper_raw_end_position':[norms(z['edges'][:,i,0]) for i in range(2)],
        'lower_upper_raw_end_frame':[norms(z['edges'][:,i,1:3]) for i in range(2)],
        'lower_upper_raw_end_second_jet':[norms(z['edges'][:,i,3:]) for i in range(2)]}
    return center,stress,transfer

def run(mode,out):
    if os.environ.get('GITHUB_ACTIONS')!='true' or os.environ.get('GITHUB_REPOSITORY','').lower()!='rogerhu12/math-research-public':
        raise RuntimeError('science executes on the public topic Actions')
    out.mkdir(parents=True,exist_ok=True);previous=None;oldspace=None
    for lev,par in enumerate(LEVELS):
        o,ns,nw,f,n,ef,en,na,nv,rounds,dirs,N=par
        if mode.startswith('enriched'):f+=ef;n+=en
        t=Grid(o,ns,nw,na,nv);t1=Grid(o,2*ns,2*nw,2*na-1,2*nv)
        space=Space(t,f,n);space1=Space(t1,f,n);states={};histories={}
        order=list(range(N+1)) if mode.endswith('forward') else [0,*range(N,0,-1)]
        for step,i in enumerate(order):
            phase=.9*i/N;g=guide_at(phase,o,True);cl=[Clock(g,k) for k in (0,1)]
            pr=Problem(t,space,g,cl);x=space.prolong(oldspace,mid(previous,i))
            if step:
                alt=states[order[step-1]];r=pr.cost(x);a=pr.cost(alt)
                if a@a<r@r:x=alt.copy()
            rng=np.random.default_rng(780013+lev*6563+71*i+29*MODES.index(mode))
            states[i],hist=pr.fit(x,rounds,dirs,rng);histories[i]={'iterations':len(hist),'last':hist[-1],
                'history':write(out/f'raw-history-{lev}-{i}.json',hist),'word':words_file(out/f'full-form-{lev}-{i}.f64',states[i])}
            print('R838 actual full radial and two-cap solve',mode,lev,i,phase,hist[-1],flush=True)
            del pr
        rows={k:[] for k in ('center','stress','transfer','stage','meshes')}
        for h in range(2*N+1):
            phase=.9*h/(2*N);g=guide_at(phase,o,True);cl=[Clock(g,k) for k in (0,1)];x=mid(states,h)
            sets=[{'phase':phase} for _ in range(3)]
            for label,tg,sp in [('native',t,space),('doubled',t1,space1)]:
                p=Problem(tg,sp,g,cl);z,rays,ck=p.eval(x);data=report(tg,z,rays,ck,p)
                for i in range(3):sets[i][label]=data[i]
                details={'material_s':tg.s,'signed_w':tg.w,'period_R':z['period_R'],'period_p':z['period_p'],
                    'both_end_six_jet_gap_vectors':z['edges'],'raw_marked_material_trajectories':[[r.s,r.w,r.speed] for r in p.rays],
                    'actual_collar_covariant_forms':[v.values for v in p.ck]}
                sets[2][label]['full_raw']=write(out/f'raw-spatial-{lev}-{h}-{label}.json',details)
                field=Closed(g,tg,z,p.G);sets[2][label]['sewing_position_first_second']=field.correction
                if label=='doubled':
                    stage=geometry(field.field,g,True,lev,o,out/f'raw-13-chart-{lev}-{h}.json')
                    stage['readme_reach']=all_charts(field.field,lev,o,True);stage['whole_image']=image_measures(field.field,lev,o,phase)
                    met=stage['metrics'];rea=stage['readme_reach'];met['max_readme_ball_overlap']=rea['max_opposite_ball_overlap']
                    met['max_readme_tangent_ball_intrusion']=rea['max_tangent_ball_intrusion']
                    met['max_readme_principal_excess']=max(0.,met['max_principal_abs']-1/R)
                    met['max_readme_intrinsic_chord_arc_deficit']=rea['intrinsic_chord_arc']['max_deficit']
                    rows['stage'].append(stage)
                    if h in (0,N//2,N,3*N//2,2*N):
                        rows['meshes'].append(mesh(field.field,phase,lev,o,out/f'whole-{lev}-{h}.obj'))
                del details,field,z,p
            sets[1]['solve']=histories[h//2] if h%2==0 else None
            for k,v in zip(('center','stress','transfer'),sets):rows[k].append(v)
            print('R838 complete closed replay',mode,lev,h,phase,stage['metrics']['max_relative_gram'],
                sets[2]['doubled']['lower_upper_raw_end_position'],flush=True)
        meta={'run':os.environ['GITHUB_RUN_ID'],'attempt':os.environ['GITHUB_RUN_ATTEMPT'],'source_commit':os.environ['R838_SOURCE_COMMIT'],
            'rules_read_commit':os.environ['R838_RULES_COMMIT'],'level':lev,'branch':mode,'fixed_metric':'actual R809 g* including mixed components',
            'fixed_phase_range':[0,.9],'swing':.56,'actual_shape_frequencies':[f,n],'grids':[[len(t.s),len(t.w)],[len(t1.s),len(t1.w)]],
            'parameter_names':NAMES,'parameters':par,'solve_order':order,'necessary_radius':.1799,'target_radius':.1821,'stronger_pair_test_radius':.1971,
            'phase_replays':2*N+1,'total_physical_drawings':5,'slanted_rays_order':['top-negative','top-positive','bottom-negative','bottom-positive']}
        for k,body in rows.items():
            ident=write(out/f'{k}-{lev}.json',{**meta,'kind':k,'rows':body});print('R838 source raw identity',mode,lev,k,ident,flush=True)
        previous=states;oldspace=space

if __name__=='__main__':
    pa=argparse.ArgumentParser(description=__doc__);pa.add_argument('--mode',choices=MODES,required=True)
    pa.add_argument('--folder',required=True,type=Path);a=pa.parse_args();run(a.mode,a.folder)

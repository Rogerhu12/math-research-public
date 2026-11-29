#!/usr/bin/env python3
"""Run 81. One closed new R846 atlas, both active cap profiles, exact formed shoulders, and all remaining sectors."""
import argparse
import os
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from r846_two_compressing_caps_and_closed_waist import bind_reference,guide_at,moments,S
bind_reference()
import r846_flat_plateau_and_true_material_sphere as material
from r846_full_active_domain_and_cap_transfers import Grid
from r846_signed_gauss_and_radius_control import Space
from r846_common_physical_sphere_and_joint_fit import Problem
from r810_full_annulus_diagnostics import geometry
from r810_preloaded_central_and_full_sewing import initial_jets
from r808_four_quarters_cauchy_full_metric import grids,native
from r808_whole_sphere_geometry_and_meshes import write,mesh,metric_values
from r825_oriented_inside_outside_ball_constraints import all_charts,R
from solve_r813_two_cap_codazzi_global_stress import words_file,mid,strong

MODES=('standard-forward','standard-reverse','enriched-forward','enriched-reverse')
NAMES=('gauss','angular','radial_each_subband','base_Fourier','base_radial_Chebyshev','enriched_extra_Fourier',
    'enriched_extra_radial','each_cap_angular','each_cap_radial_steps','joint_GN_rounds','joint_subspace_directions','phase_intervals')
LEVELS=((14,64,10,3,6,2,2,7,8,6,8,6),(22,104,17,5,9,3,3,9,12,9,12,12),(32,152,26,8,12,4,4,13,16,13,16,24))

def peak(x):return float(np.max(abs(x))) if np.size(x) else 0.
def norms(x):return peak(np.linalg.norm(x,axis=-1))
def images(sf,g,lev):
    P=[];Q=[];grip=0.;held_count=0;lobe=0.;known=0.;nknown=0
    for ch,s,u in grids(lev,g.order,True,True):
        for i in range(0,len(s),256):
            a=s[i:i+256];b=u[i:i+256];f=sf.field(ch,a,b);q=initial_jets(ch,a,b,g.order,False)
            P.append(f[:,0]);Q.append(q[:,0]);x=q[:,0,0]
            high=x>=1.92;low=x<=-1.92
            if np.any(high):lobe=max(lobe,norms(f[high,0]-q[high,0]))
            if np.any(low):lobe=max(lobe,norms(f[low,0]-(q[low,0]@g.Q.T+g.d)))
            if ch=='disk+':
                ix=(a>=1.42)&(a<=2.70)&(abs(b)<.04)
                if np.any(ix):grip=max(grip,norms(f[ix,0]-q[ix,0]));held_count+=int(np.sum(ix))
            if ch.startswith('roll') or ch=='center':
                # A true flat section stays on its own material Cartesian x for every radial label.
                from r742_tilted_disk_two_jets import J
                (ax,_),_=material.section(J(a),g.order);ix=abs(ax.v)<=.02
                if np.any(ix):
                    gg=metric_values(f[ix],q[ix])[0];known=max(known,peak(gg));nknown+=len(gg)
    p=np.concatenate(P);q=np.concatenate(Q);fw=cKDTree(q).query(p)[0];rv=cKDTree(p).query(q)[0]
    mark=sf.field('disk+',np.array([-2.70]),np.array([0.]))[0,0]
    return {'point_count':len(p),'phase_to_initial_discrete_Hausdorff':peak(fw),'initial_to_phase_discrete_Hausdorff':peak(rv),
        'max_material_displacement':norms(p-q),'grip_samples':held_count,'grip_max_displacement':grip,'full_lobe_pose_error':lobe,
        'paid_plateau_samples':nknown,'paid_plateau_max_relative_gram':known,'left_corridor_support_minus_whole_initial_maxY':float(mark[1]-g.Y0)}

def inspect(t,z,sf,cc,pr):
    g=pr.g;I=z['II'];l,m,n=np.moveaxis(I,-1,0);p=(l+n)/2;d=np.hypot((l-n)/2,m);active=~t.known
    mididx=t.mid;J0=abs(t.w)<=material.B
    e=z['edges'];forms=[]
    for (a,b),(_,r) in zip(cc,pr.ck):
        forms.append({**r,'raw_form_gap':peak(a),'sewn_physical_form_gap':peak(b)})
    cent={'cap_amplitude':g.A,'cap_plateau_half_gap':g.J,'cap_longitudinal_offset':g.axial_offset,
        'clock_shift':g.dclock,'clock_horizontal_error':float(moments(S,g.dclock,t.o)[0]-g.J),
        'true_two_caps_closure':norms(g.profiles[1].ends[0,1,0]*g.m+g.profiles[1].ends[0,1,1]*g.n-
            (g.Q@np.array([-1.18,g.Y0,0.])+g.d)[:2]),
        'central_angular_position':norms(z['angular_p'][:,J0]),'central_angular_frame':peak(np.linalg.norm(z['angular_R'][:,J0],axis=(-1,-2))),
        'cap_min_projected_graph_speeds':[g.profiles[sg].minimum_graph_derivative for sg in (-1,1)]}
    cap_poses=[]
    for sg in (-1,1):
        vals,tan,acc=g.profiles[sg].values(np.array([2.36]));v=vals[0];u=tan[0];du=acc[0]
        pos=np.r_[v[0]*g.m+v[1]*g.n,0.];tx=-np.r_[u[0]*g.m+u[1]*g.n,0.]
        ref=g.Q@np.array([-1.18,sg*g.Y0,0.])+g.d
        rr=np.column_stack((tx,np.cross(np.array([0.,0.,1.]),tx),[0.,0.,1.]))
        cap_poses.append({'sign':sg,'position':norms(pos-ref),'rotation':peak(np.linalg.norm(rr-g.Q)),
            'second_jet':float(np.linalg.norm(du))})
    cent['both_actual_outer_cap_poses']=cap_poses
    stress={'active_sites':int(np.sum(active)),'exactly_prescribed_sites':int(np.sum(t.known)),
        'actual_gauss_max':peak(z['gauss']),'unsolved_sites_raw_gauss':peak(z['gauss'][active]),
        'initial_analytic_vs_spatial_gauss':peak(t.K-t.Kjet),'strong_codazzi_increment_max':strong(t,I),
        'raw_max_principal':peak(abs(p)+d),'cap_cauchy':forms,'negative_K_sites':int(np.sum(t.K<0)),
        'positive_K_sites':int(np.sum(t.K>0)),'zero_K_sites':int(np.sum(t.K==0))}
    tr={'period_rotation':peak(np.linalg.norm(z['period_R'],axis=(-1,-2))),'period_translation':norms(z['period_p']),
        'angular_position':norms(z['angular_p']),'angular_rotation':peak(np.linalg.norm(z['angular_R'],axis=(-1,-2))),
        'lower_upper_raw_end_position':[norms(e[:,j,0]) for j in range(2)],
        'lower_upper_raw_end_frame':[norms(e[:,j,1:3]) for j in range(2)],
        'lower_upper_raw_end_second_jet':[norms(e[:,j,3:]) for j in range(2)],
        'marked_12x2_end_positions':np.linalg.norm(e[t.marked,:,0],axis=-1),
        'marked_12x2_end_frames':np.linalg.norm(e[t.marked,:,1:3],axis=(-1,-2)),
        'marked_12x2_end_second':np.linalg.norm(e[t.marked,:,3:],axis=(-1,-2)),
        'sewing_position_first_second':sf.correction}
    return cent,stress,tr

def run(mode,out):
    if os.environ.get('GITHUB_ACTIONS')!='true' or os.environ.get('GITHUB_REPOSITORY','').lower()!='rogerhu12/math-research-public':
        raise RuntimeError('science executes on public project Actions')
    out.mkdir(parents=True,exist_ok=True);previous=None;oldspace=None
    for lev,params in enumerate(LEVELS):
        o,ns,nw,f,n,af,an,na,nv,rounds,dirs,N=params
        if mode.startswith('enriched'):f+=af;n+=an
        tn=Grid(o,ns,nw,na,nv);td=Grid(o,2*ns,2*nw,2*na-1,2*nv);sp=Space(tn,f,n);sd=Space(td,f,n)
        order=list(range(N+1)) if mode.endswith('forward') else [0,*range(N,0,-1)]
        states={};solvers={}
        for step,i in enumerate(order):
            phase=.9*i/N;g=guide_at(phase,o);p=Problem(tn,sp,g);x=sp.prolong(oldspace,mid(previous,i))
            if step:
                v=states[order[step-1]];r=p.cost(x);a=p.cost(v)
                if a@a<r@r:x=v.copy()
            states[i],hist=p.fit(x,rounds,dirs,np.random.default_rng(810017+6121*lev+107*i+31*MODES.index(mode)))
            solvers[i]={'num_rounds':len(hist),'last':hist[-1],'history':write(out/f'raw-search-{lev}-{i}.json',hist),
                'word':words_file(out/f'raw-state-{lev}-{i}.f64',states[i])}
            print('R846 nonlinear complete angular solve',mode,lev,i,phase,hist[-1],flush=True);del p
        rows={k:[] for k in ('center','stress','transfer','stage','meshes')}
        for h in range(2*N+1):
            phase=.9*h/(2*N);g=guide_at(phase,o);x=mid(states,h);outset=[{'phase':phase} for _ in range(3)]
            for label,t,space in [('native',tn,sp),('doubled',td,sd)]:
                p=Problem(t,space,g);z,sf,F,cc=p.evaluate(x);data=inspect(t,z,sf,cc,p)
                for i in range(3):outset[i][label]=data[i]
                details={'material_s':t.s,'signed_w':t.w,'period_rotation_matrices_minus_I':z['period_R'],
                    'period_translations':z['period_p'],'all_material_end_six_spatial_jets':z['edges'],
                    'cap_cauchy_material_stations':t.stations,'solved_covariant_cap_forms':[v for v,r in p.ck]}
                outset[2][label]['spatial_detail']=write(out/f'raw-spatial-{lev}-{h}-{label}.json',details)
                if label=='doubled':
                    st=geometry(sf.field,g,False,lev,o,out/f'raw-charts-{lev}-{h}.json')
                    rr=all_charts(sf.field,lev,o,False);st['readme_reach']=rr;st['whole_image']=images(sf,g,lev);met=st['metrics']
                    met['max_readme_ball_overlap']=rr['max_opposite_ball_overlap'];met['max_readme_tangent_ball_intrusion']=rr['max_tangent_ball_intrusion']
                    met['max_readme_principal_excess']=max(0,met['max_principal_abs']-1/R)
                    met['max_readme_intrinsic_chord_arc_deficit']=rr['intrinsic_chord_arc']['max_deficit']
                    rows['stage'].append(st)
                    if h in (0,N//2,N,3*N//2,2*N):rows['meshes'].append(mesh(sf.field,phase,lev,o,out/f'whole-{lev}-{h}.obj'))
                del details,p,z,sf,F,cc
            outset[1]['solver']=solvers[h//2] if h%2==0 else None
            for k,v in zip(('center','stress','transfer'),outset):rows[k].append(v)
            print('R846 complete real sphere replay',mode,lev,h,phase,met['max_relative_gram'],outset[2]['doubled']['lower_upper_raw_end_position'],flush=True)
        meta={'branch':mode,'run':os.environ['GITHUB_RUN_ID'],'attempt':os.environ['GITHUB_RUN_ATTEMPT'],'source_commit':os.environ['R846_SOURCE_COMMIT'],
            'rules_read_commit':os.environ['R846_RULES_COMMIT'],'level':lev,'parameter_names':NAMES,'parameters':params,
            'fixed_metric':'R846 original full reference sphere with .025 horizontal plateau and .13 transition',
            'swing':.56,'phase_range':[0.,.9],'target_normal_radius':R,'secondary_pair_radius':.1971,
            'actual_Fourier_Chebyshev':[f,n],'solve_order':order,'replayed_phases':2*N+1,
            'native_doubled_grid':[[len(tn.s),len(tn.w)],[len(td.s),len(td.w)]],
            'marked_order':'x=-1.14,-.8375,-.3125,.3125,.8375,1.14, each top then bottom, each lower then upper cap'}
        for k,v in rows.items():
            ident=write(out/f'{k}-{lev}.json',{**meta,'kind':k,'rows':v});print('R846 source raw identity',mode,lev,k,ident,flush=True)
        previous=states;oldspace=sp

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--mode',choices=MODES,required=True)
    p.add_argument('--folder',required=True,type=Path);a=p.parse_args();run(a.mode,a.folder)

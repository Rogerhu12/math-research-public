#!/usr/bin/env python3
"""Run 73. True two-cap waist placement, finite-width variable-axis central shoots and simultaneous nonlinear shoulder transport."""
import argparse
import os
from pathlib import Path
import numpy as np
from r808_whole_sphere_geometry_and_meshes import write,mesh
from r810_preloaded_central_and_full_sewing import guide_at
from r810_full_annulus_diagnostics import geometry
from solve_r813_two_cap_codazzi_global_stress import words_file,mid,strong
from r815_separate_two_boundary_stress_spaces import Shoulder,SideSearch
from r815_real_shoulder_transfers_and_closed_sphere import SideTransfer,SideSurface,Entire,side_moments,physical_report
from r815_joint_two_shoulder_gauss_and_reach import PairSpace,initial_load,seed,cone
from solve_r815_macroscopic_middle_and_two_shoulders import central_summary
from r825_true_four_shoulder_waist_and_spatial_two_jets import Trace
from r825_oriented_inside_outside_ball_constraints import all_charts,R
from r822_bounded_multiaxis_frame_and_waist import Grid
from r822_true_width_middle_and_terminal_correction import Boundary
from r822_true_cap_chord_rays_and_central_pose_shoot import Rays
from r822_joint_multiaxis_and_two_shoulder_solver import Joint,prolong_center

MODES=('plain-metric','plain-tube','prebent-metric','prebent-tube')
LEVELS=((14,100,8,65,44,8,3,6,64,10,6,4,10,6),(22,192,14,100,72,13,5,9,104,17,9,6,16,12),(32,352,22,145,104,20,8,12,152,26,13,8,22,24))
NAMES=('gauss','central_cells','central_controls_per_word','central_pose_max_nfev','weak_angular','weak_shoulder',
       'stress_fourier','stress_chebyshev','transfer_angular','transfer_shoulder','joint_gn_rounds','central_search_dirs',
       'stress_search_dirs','phase_intervals')

def central_field(ob,t,rays):
    C=rays.caps(ob.g)
    return {**central_summary(ob,t),'raw_rays':rays.report(ob,C,True),'sewn_rays':rays.report(ob,C,False)}

def run(mode,out):
    if os.environ.get('GITHUB_ACTIONS')!='true' or os.environ.get('GITHUB_REPOSITORY','').lower()!='rogerhu12/math-research-public':
        raise RuntimeError('science executes in the public topic repository Actions')
    out.mkdir(parents=True,exist_ok=True);pre=mode.startswith('prebent');tube=mode.endswith('tube')
    pc=ps=oldspace=oldgrid=None
    for lev,p in enumerate(LEVELS):
        o,cells,n,shoot_budget,ns,nw,f,nr,nt,nu,rounds,dirs_c,dirs_s,N=p
        bands=[Shoulder(o,ns,nw,pre,sg) for sg in (-1,1)];space=PairSpace([SideSearch(b,f,nr) for b in bands])
        tn=[SideTransfer(b,nt,nu) for b in bands];td=[SideTransfer(b,2*nt,2*nu) for b in bands]
        gc=Grid(o,cells,n,pre);gd=Grid(o,2*cells,n,pre);rays=Rays(gc,nt);raysd=Rays(gd,2*nt,True)
        g0=guide_at(0.,o,pre);wc0=np.zeros(2*n);ob0=Boundary(g0,gc,wc0);od0=Boundary(g0,gd,wc0)
        init=initial_load(bands,ob0);initd=initial_load(bands,od0);centers={};stresses={};solvers={}
        meta={'run':os.environ['GITHUB_RUN_ID'],'attempt':os.environ['GITHUB_RUN_ATTEMPT'],
            'source_commit':os.environ['R822_SOURCE_COMMIT'],'rules_read_commit':os.environ['R822_RULES_COMMIT'],
            'branch':mode,'level':lev,'parameters':p,'parameter_names':NAMES,'fixed_metric':'R809-prebent' if pre else 'R808-plain',
            'fixed_swing_angle':.56,'upper_waist_height':'R825 true finite meridian .70+a*S','readme_ball_test_radius':R,'strengthened_tube_radius':.1971,'fixed_central_outer_anchor':2.9999,'raw_half_width_bound':.241,
            'raw_shape_abs_eta_prime_bound':3.85,'raw_shape_principal_bound':1/.1971,
            'central_shoot_ray_counts':[len(rays.s),len(raysd.s)],'meridian_angle_offsets':[rays.off,raysd.off],
            'per_sign_stress_quadrature_grid':[[len(b.x),len(b.y)] for b in bands],
            'doubled_per_sign_transfer_grid':[[len(t.s),len(t.w)] for t in td]}
        for i in range(N+1):
            phase=.9*i/N;g=guide_at(phase,o,pre);joint=Joint(g,gc,rays,bands,space,tn,init,tube)
            wc=prolong_center(mid(pc,i),oldgrid,gc);ws=space.prolong(mid(ps,i),oldspace)
            if i:
                candidates=(wc,centers[i-1]);cost=[]
                for v in candidates:
                    z=rays.center_rows(Boundary(g,gc,v),joint.cap,v);cost.append(float(z@z))
                wc=candidates[int(np.argmin(cost))]
            wc,shot=rays.shoot(g,gc,wc,shoot_budget)
            if i:
                sv,cz=joint.changed_center(wc);opts=(ws,stresses[i-1]);cost=[]
                for v in opts:
                    yy=sv.base+space.lifted(v);obs=sv.observe(yy);sv.update_pairs(obs[2]);z=joint.physical_price(sv,yy,v,cz,obs);cost.append(float(z@z))
                ws=opts[int(np.argmin(cost))]
                del sv,obs
            centers[i],stresses[i],hist=joint.fit(wc,ws,rounds,dirs_c,dirs_s,731171*lev+109*i+53)
            solvers[i]={'central_word':words_file(out/f'central-{lev}-{i}.f64',centers[i]),
                'shoulder_word':words_file(out/f'shoulders-{lev}-{i}.f64',stresses[i]),
                'central_pose_solve':shot,'joint_rounds':len(hist),'last_joint_step':hist[-1] if hist else None,
                'history':write(out/f'search-history-{lev}-{i}.json',hist)}
            print('R822 physical two-axis and two-shoulder phase',lev,mode,i,phase,solvers[i],flush=True)
        rows={k:[] for k in ('center','stress','transfer','stage','meshes')}
        for h in range(2*N+1):
            phase=.9*h/(2*N);g=guide_at(phase,o,pre);wc=mid(centers,h);word=mid(stresses,h)
            ob=ob0 if h==0 else Boundary(g,gc,wc);od=od0 if h==0 else Boundary(g,gd,wc)
            base,info,H,lp,cent=seed(bands,ob,init);bd,infoD,HD,lpD,centD=seed(bands,od,initd)
            delta=space.lifted(word);yn=base+delta;yd=bd+delta;k0=bands[0].sig0.size
            rows['center'].append({'phase':phase,'native':central_field(ob,tn[0],rays),'doubled':central_field(od,td[0],raysd),
                'native_two_central_fluxes':cent,'doubled_two_central_fluxes':centD})
            tr={'phase':phase,'native':{},'doubled':{}};stress={'phase':phase,'cap_H':HD,'central':centD,'lips':lpD,
                'solver':solvers[h//2] if h%2==0 else None};raw={};surfaces=[];native_surf=[];total=centD+lpD
            for i,name in enumerate(('lower','upper')):
                take=slice(None,k0) if i==0 else slice(k0,None);b=bands[i];t=td[i]
                fn=tn[i].prepare(ob);fd=t.prepare(od);zn=tn[i].evaluate(yn[take],fn);z=t.evaluate(yd[take],fd);zs=t.evaluate(bd[take],fd)
                tr['native'][name],rn=physical_report(tn[i],zn);tr['doubled'][name],rd=physical_report(t,z)
                raw[name]={'native':rn,'doubled':rd,'angular_rays':t.s,'both_edges_six_jet':np.linalg.norm(z['cap_gap'],axis=-1)}
                native_surf.append(SideSurface(tn[i],zn,fn));sf=SideSurface(t,z,fd);surfaces.append(sf);tr['doubled'][name]['sewing_position_correction']=sf.closing_adjustment
                h4=side_moments(t,z['II']);total=total+h4[[0,2]];br,tx,rad=cone(z['II'],t.initII,t.K)
                stress[name]={**b.report(yd[take],infoD[i],initd[0][i]),'measured_four_shears':h4,
                    'measured_four_seed_shears':side_moments(t,zs['II']),'strong_codazzi_increment_max':strong(t,z['II']),
                    'positive_branch_cone_violation':float(np.max(br)),'finite_radius_trace_cone_violation':float(np.max(tx)),
                    'finite_radius_deviator_cone_violation':float(np.max(rad))}
            stress['measured_two_total_shears']=total;stress['max_abs_total_minus_cap_H']=float(np.max(abs(total-HD)));rows['stress'].append(stress)
            tr['native_waist']=Trace(g,pre,tn).measures(ob,(None,native_surf),True)
            tr['doubled_waist']=Trace(g,pre,td).measures(od,(None,surfaces),True)
            tr['raw']=write(out/f'transfer-detail-{lev}-{h}.json',raw);rows['transfer'].append(tr)
            full=Entire(od,surfaces);stage=geometry(full.field,g,pre,lev,o,out/f'whole-field-{lev}-{h}.json');stage['readme_reach']=all_charts(full.field,lev,o,pre)
            stage['metrics']['max_readme_ball_overlap']=stage['readme_reach']['max_opposite_ball_overlap']
            stage['metrics']['max_readme_tangent_ball_intrusion']=stage['readme_reach']['max_tangent_ball_intrusion']
            stage['metrics']['max_readme_principal_excess']=max(0.,stage['metrics']['max_principal_abs']-1/R)
            stage['metrics']['max_readme_intrinsic_chord_arc_deficit']=stage['readme_reach']['intrinsic_chord_arc']['max_deficit']
            rows['stage'].append(stage)
            if h in (0,N//2,N,3*N//2,2*N):rows['meshes'].append(mesh(full.field,phase,lev,o,out/f'whole-{lev}-{h}.obj'))
            print('R822 complete closed replay',lev,mode,h,phase,stage['metrics']['max_relative_gram'],
                  tr['doubled']['lower']['max_absolute_gauss'],tr['doubled']['upper']['max_absolute_gauss'],flush=True)
        for kind,body in rows.items():
            print('R822 original report',mode,lev,kind,write(out/f'{kind}-{lev}.json',{**meta,'kind':kind,'rows':body}),flush=True)
        pc=centers;ps=stresses;oldgrid=gc;oldspace=space

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--mode',choices=MODES,required=True);p.add_argument('--folder',type=Path,required=True)
    a=p.parse_args();run(a.mode,a.folder)

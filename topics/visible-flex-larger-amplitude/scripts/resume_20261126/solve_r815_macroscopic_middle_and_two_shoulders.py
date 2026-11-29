#!/usr/bin/env python3
"""Run 72. Fixed macroscopic cap/central poses and joint genuine nonlinear Gauss solves on the two shoulders."""
import argparse
import os
from pathlib import Path
import numpy as np
from r808_whole_sphere_geometry_and_meshes import metric_values,write,mesh
from r810_preloaded_central_and_full_sewing import initial_jets,guide_at
from r810_full_annulus_diagnostics import geometry
from solve_r813_two_cap_codazzi_global_stress import words_file,mid,strong
import r813_signed_band_metric_and_material_frames as geo
from r815_separate_two_boundary_stress_spaces import Boundary,Shoulder,SideSearch,center_moments
from r815_real_shoulder_transfers_and_closed_sphere import SideTransfer,SideSurface,Entire,side_moments,physical_report
from r815_joint_two_shoulder_gauss_and_reach import Solver,PairSpace,initial_load,seed,cone

MODES=('plain-metric','plain-tube','prebent-metric','prebent-tube')
LEVELS=((14,100,44,8,3,6,64,10,6,10,6),(22,192,72,13,5,9,104,17,9,16,12),(32,352,104,20,8,12,152,26,13,22,24))
NAMES=('gauss','central_arc_cells','weak_angular','weak_shoulder','angular_stress_fourier','shoulder_stress_chebyshev',
       'native_angular','native_shoulder','joint_gn_rounds','joint_subspace_directions','phase_intervals')

def central_summary(ob,t):
    q,v=np.meshgrid(np.unique(np.r_[t.s,np.linspace(0,t.P,len(t.s)+1)[:-1]]),np.linspace(-.24,.24,len(t.w)),indexing='ij')
    q=q.ravel();v=v.ravel();G=[];K=[];A=[];mx=0.
    for i in range(0,len(q),384):
        sl=slice(i,i+384);F=ob.mid.field(q[sl],v[sl]);ref=initial_jets('center',q[sl],v[sl],ob.o,ob.pre)
        g,k,a,ok,M=metric_values(F,ref);G.append(np.max(g));K.append(np.max(k));A.append(np.min(a))
        b=geo.second(F);mx=max(mx,float(np.max(abs(b[...,0]*b[...,2]-b[...,1]**2))))
    return {**ob.mid.half.stats,'actual_max_relative_gram':float(max(G)),'actual_max_abs_principal':float(max(K)),
        'actual_min_relative_area':float(min(A)),'actual_max_abs_gauss':mx}

def run(mode,out):
    if os.environ.get('GITHUB_ACTIONS')!='true' or os.environ.get('GITHUB_REPOSITORY','').lower()!='rogerhu12/math-research-public':
        raise RuntimeError('science executes in the public topic repository Actions')
    out.mkdir(parents=True,exist_ok=True);pre=mode.startswith('prebent');tube=mode.endswith('tube')
    parent=old=None
    for lev,p in enumerate(LEVELS):
        o,cells,ns,nw,f,nr,nt,nu,rounds,dirs,N=p
        bands=[Shoulder(o,ns,nw,pre,sg) for sg in (-1,1)];space=PairSpace([SideSearch(b,f,nr) for b in bands])
        tn=[SideTransfer(b,nt,nu) for b in bands];td=[SideTransfer(b,2*nt,2*nu) for b in bands]
        g0=guide_at(0.,o,pre);ob0=Boundary(g0,cells,pre);dense0=Boundary(g0,2*cells,pre)
        init=initial_load(bands,ob0);initd=initial_load(bands,dense0);states={};solvers={};hint=None
        meta={'run':os.environ['GITHUB_RUN_ID'],'attempt':os.environ['GITHUB_RUN_ATTEMPT'],
            'source_commit':os.environ['R815_SOURCE_COMMIT'],'rules_read_commit':os.environ['R815_RULES_COMMIT'],
            'branch':mode,'level':lev,'parameters':p,'parameter_names':NAMES,'fixed_metric':'R809-prebent' if pre else 'R808-plain',
            'fixed_swing_angle':.56,'fixed_central_outer_anchor':2.9999,'per_sign_stress_quadrature_grid':[[len(b.x),len(b.y)] for b in bands],
            'doubled_per_sign_transfer_grid':[[len(t.s),len(t.w)] for t in td]}
        for i in range(N+1):
            phase=.9*i/N;g=guide_at(phase,o,pre);ob=ob0 if i==0 else Boundary(g,cells,pre,hint);hint=ob.mid.half.angle
            solver=Solver(bands,space,tn,ob,init,tube);x=space.prolong(mid(parent,i),old)
            if i:
                candidates=(x,states[i-1]);cost=[]
                for v in candidates:
                    y=solver.base+space.lifted(v);obs=solver.observe(y);solver.update_pairs(obs[2]);z=solver.price(y,v,obs);cost.append(z@z)
                x=candidates[int(np.argmin(cost))]
            states[i],hist=solver.fit(x,rounds,dirs,721117*lev+107*i+47)
            solvers[i]={'word':words_file(out/f'shoulders-{lev}-{i}.f64',states[i]),'joint_rounds':len(hist),
                'last_joint_step':hist[-1] if hist else None,'history':write(out/f'search-history-{lev}-{i}.json',hist)}
            print('R815 two-shoulder nonlinear phase',lev,mode,i,phase,ob.mid.half.stats,solvers[i],flush=True)
        rows={k:[] for k in ('center','stress','transfer','stage','meshes')};hint=hintd=None
        for h in range(2*N+1):
            phase=.9*h/(2*N);g=guide_at(phase,o,pre)
            ob=ob0 if h==0 else Boundary(g,cells,pre,hint);od=dense0 if h==0 else Boundary(g,2*cells,pre,hintd)
            hint=ob.mid.half.angle;hintd=od.mid.half.angle;word=mid(states,h)
            base,info,H,lp,cent=seed(bands,ob,init);bd,infoD,HD,lpD,centD=seed(bands,od,initd)
            delta=space.lifted(word);yn=base+delta;yd=bd+delta;k0=bands[0].sig0.size
            rows['center'].append({'phase':phase,'native':central_summary(ob,tn[0]),'doubled':central_summary(od,td[0]),
                'native_two_central_fluxes':cent,'doubled_two_central_fluxes':centD})
            tr={'phase':phase,'native':{},'doubled':{}};stress={'phase':phase,'cap_H':HD,'central':centD,'lips':lpD,
                'solver':solvers[h//2] if h%2==0 else None};raw={};surfaces=[];total=centD+lpD
            for i,name in enumerate(('lower','upper')):
                take=slice(None,k0) if i==0 else slice(k0,None);b=bands[i];t=td[i]
                fn=tn[i].prepare(ob);fd=t.prepare(od);zn=tn[i].evaluate(yn[take],fn);z=t.evaluate(yd[take],fd);zs=t.evaluate(bd[take],fd)
                tr['native'][name],rn=physical_report(tn[i],zn);tr['doubled'][name],rd=physical_report(t,z)
                raw[name]={'native':rn,'doubled':rd,'angular_rays':t.s,'both_edges_six_jet':np.linalg.norm(z['cap_gap'],axis=-1)}
                sf=SideSurface(t,z,fd);surfaces.append(sf);tr['doubled'][name]['sewing_position_correction']=sf.closing_adjustment
                h4=side_moments(t,z['II']);total=total+h4[[0,2]];br,tx,rad=cone(z['II'],t.initII,t.K)
                stress[name]={**b.report(yd[take],infoD[i],initd[0][i]),'measured_four_shears':h4,
                    'measured_four_seed_shears':side_moments(t,zs['II']),'strong_codazzi_increment_max':strong(t,z['II']),
                    'positive_branch_cone_violation':float(np.max(br)),'finite_radius_trace_cone_violation':float(np.max(tx)),
                    'finite_radius_deviator_cone_violation':float(np.max(rad))}
            stress['measured_two_total_shears']=total;stress['max_abs_total_minus_cap_H']=float(np.max(abs(total-HD)));rows['stress'].append(stress)
            tr['raw']=write(out/f'transfer-detail-{lev}-{h}.json',raw);rows['transfer'].append(tr)
            full=Entire(od,surfaces);stage=geometry(full.field,g,pre,lev,o,out/f'whole-field-{lev}-{h}.json');rows['stage'].append(stage)
            if h in (0,N//2,N,3*N//2,2*N):rows['meshes'].append(mesh(full.field,phase,lev,o,out/f'whole-{lev}-{h}.obj'))
            print('R815 complete closed replay',lev,mode,h,phase,stage['metrics']['max_relative_gram'],
                  tr['doubled']['lower']['max_absolute_gauss'],tr['doubled']['upper']['max_absolute_gauss'],flush=True)
        for kind,body in rows.items():
            print('R815 original report',mode,lev,kind,write(out/f'{kind}-{lev}.json',{**meta,'kind':kind,'rows':body}),flush=True)
        parent=states;old=space

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--mode',choices=MODES,required=True);p.add_argument('--folder',type=Path,required=True)
    a=p.parse_args();run(a.mode,a.folder)

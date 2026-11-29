#!/usr/bin/env python3
"""Run 70. Both caps, all central and shoulder material, two periodic frame products and eight shear moments."""
import argparse
from hashlib import sha256
import os
from pathlib import Path
import numpy as np
from r808_four_quarters_cauchy_full_metric import native
from r808_whole_sphere_geometry_and_meshes import write,mesh
from r810_preloaded_central_and_full_sewing import guide_at
from r810_full_annulus_diagnostics import geometry
import r813_signed_band_metric_and_material_frames as geo
from r813_global_stress_and_eight_shear_constraints import Band,Search
from r813_signed_gauss_weingarten_transfer import Transfer,summary,periodic_derivative
from r813_c2_sewn_sphere_from_stress import Surface
from r813_joint_gauss_tractions_periods_and_tube import Solver,measured

MODES=('plain-metric','plain-tube','prebent-metric','prebent-tube')
LEVELS=((14,44,6,3,6,64,8,6,10,6),(22,72,10,5,8,104,14,9,15,12),(32,104,16,8,12,152,22,13,20,24))
NAMES=('gauss','weak_angular_elements','weak_each_of_three_axial_elements','angular_stress_fourier',
       'axial_stress_chebyshev','native_transfer_angular','native_each_of_three_axial','joint_gn_rounds','joint_subspace_directions','phase_intervals')

def words_file(path,c):
    body=np.asarray(c,dtype='<f8').tobytes();path.write_bytes(body)
    return {'bytes':len(body),'sha256':sha256(body).hexdigest()}

def mid(rows,i):
    if rows is None:return None
    return rows[i//2] if i%2==0 else (rows[i//2]+rows[i//2+1])/2

def strong(t,II):
    delta=geo.coordinate(II-t.initII,t.a,t.b,t.c);L,M,N=np.moveaxis(delta,-1,0)
    ds=periodic_derivative(t.s,delta,t.P);dw=np.gradient(delta,t.w,axis=1,edge_order=2)
    tan=t.F[...,1:3,:];sec=t.F[...,3:,:];G=tan@tan.swapaxes(-1,-2)
    C=sec@tan.swapaxes(-1,-2)@np.linalg.inv(G);ss,sw,ww=np.moveaxis(C,-2,0)
    f=dw[...,0]-ds[...,1]-sw[...,0]*L-sw[...,1]*M+ss[...,0]*M+ss[...,1]*N
    h=dw[...,1]-ds[...,2]-ww[...,0]*L-ww[...,1]*M+sw[...,0]*M+sw[...,1]*N
    return float(np.max(abs(f))),float(np.max(abs(h)))

def run(mode,out):
    if os.environ.get('GITHUB_ACTIONS')!='true' or os.environ.get('GITHUB_REPOSITORY','').lower()!='rogerhu12/math-research-public':
        raise RuntimeError('science executes in this public repository Actions')
    out.mkdir(parents=True,exist_ok=True);pre=mode.startswith('prebent');tube=mode.endswith('tube')
    parent=oldspace=None
    for lev,params in enumerate(LEVELS):
        o,ns,nw,f,nr,nt,nu,rounds,dirs,N=params
        band=Band(o,ns,nw,pre);space=Search(band,f,nr);t0=Transfer(band,nt,nu);t1=Transfer(band,2*nt,2*nu)
        states={};solvers={};meta={'run':os.environ['GITHUB_RUN_ID'],'attempt':os.environ['GITHUB_RUN_ATTEMPT'],
            'source_commit':os.environ['R813_SOURCE_COMMIT'],'rules_read_commit':os.environ['R813_RULES_COMMIT'],
            'branch':mode,'level':lev,'parameters':params,'parameter_names':NAMES,'fixed_metric':'R809-prebent' if pre else 'R808-plain',
            'swing_angle':.56,'width_angular_nodes':len(band.sn)-1,'width_axial_nodes':len(band.wn),
            'stress_quadrature_grid':[len(band.x),len(band.y)],'doubled_transfer_grid':[len(t1.s),len(t1.w)]}
        for i in range(N+1):
            phase=.9*i/N;g=guide_at(phase,o,pre);solver=Solver(band,space,t0,g,tube);guess=space.prolong(mid(parent,i),oldspace)
            if i:
                candidates=(guess,states[i-1]);cost=[]
                for v in candidates:
                    y=solver.base+space.lifted(v);obs=solver.observe(y);solver.update_pairs(obs[2]);r=solver.price(y,v,obs);cost.append(r@r)
                guess=candidates[int(np.argmin(cost))]
            word,hist=solver.fit(guess,rounds,dirs,701111*lev+149*i+37);states[i]=word
            solvers[i]={'word':words_file(out/f'stress-words-{lev}-{i}.f64',word),'joint_rounds':len(hist),
                'last_step':hist[-1] if hist else None,'history':write(out/f'joint-history-{lev}-{i}.json',hist)}
            print('R813 joint material node',lev,mode,i,phase,solvers[i],flush=True)
        rows={k:[] for k in ('stress','transfer','geometry','stage','meshes')}
        for h in range(2*N+1):
            phase=.9*h/(2*N);g=guide_at(phase,o,pre);word=mid(states,h);base,info=band.seed(g);y=base+space.lifted(word)
            diag=band.report(y,info);native_field=t0.prepare(g);dense_field=t1.prepare(g)
            zn=t0.evaluate(y,native_field);zd=t1.evaluate(y,dense_field);sf=Surface(g,t1,zd,dense_field)
            actual=measured(t1,zd['II'],g);delta=t1.evaluate(base,dense_field);seed_measured=measured(t1,delta['II'],g)
            diag.update({'phase':phase,'measured_eight_full_shears':actual,'measured_eight_seed_full_shears':seed_measured,
                'max_abs_full_shear_minus_cap_H':float(np.max(abs(actual[[0,4]]-info['cap_H']))),
                'strong_codazzi_increment_max':strong(t1,zd['II']),'solver':solvers[h//2] if h%2==0 else None})
            rows['stress'].append(diag)
            sn,rn=summary(t0,zn);sd,rd=summary(t1,zd)
            rows['transfer'].append({'phase':phase,'native':sn,'doubled':sd,'physical_sewing_max_position_correction':sf.closing_adjustment,
                'raw':write(out/f'periods-{lev}-{h}.json',{'native':rn,'doubled':rd,'actual_angular_rays':t1.s,
                'actual_lower_upper_six_jet_errors':np.linalg.norm(zd['cap_gap'],axis=-1)})})
            def guidefield(ch,s,w):return g.field(native(ch),s,w)
            rows['geometry'].append(geometry(guidefield,g,pre,lev,o,out/f'guide-detail-{lev}-{h}.json'))
            observed=geometry(sf.field,g,pre,lev,o,out/f'whole-detail-{lev}-{h}.json');rows['stage'].append(observed)
            if h in (0,N//2,N,3*N//2,2*N):rows['meshes'].append(mesh(sf.field,phase,lev,o,out/f'whole-{lev}-{h}.obj'))
            print('R813 whole-phase transfer',mode,lev,h,phase,sd['max_absolute_gauss'],sd['upper_position'],
                  observed['metrics']['max_relative_gram'],flush=True)
        for kind,body in rows.items():
            print('R813 original report',mode,lev,kind,write(out/f'{kind}-{lev}.json',{**meta,'kind':kind,'rows':body}),flush=True)
        parent=states;oldspace=space

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--mode',choices=MODES,required=True);p.add_argument('--folder',type=Path,required=True)
    a=p.parse_args();run(a.mode,a.folder)

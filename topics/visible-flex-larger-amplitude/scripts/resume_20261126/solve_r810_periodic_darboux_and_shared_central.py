#!/usr/bin/env python3
"""Run 68. Joint complete quarter-periodic Darboux transfer, central poses, and physical sphere."""
import argparse
from hashlib import sha256
import os
from pathlib import Path
import numpy as np
from r808_balanced_two_caps_and_whole_graph import material
from r808_four_quarters_cauchy_full_metric import Basis,field,native
from r808_whole_sphere_geometry_and_meshes import mesh,write
from r810_preloaded_central_and_full_sewing import Arc,Sphere,guide_at
from r810_joint_full_quarter_fit import Problem
from r810_full_annulus_diagnostics import complete_transfer,endpoint,geometry,summary

MODES=('plain-metric','plain-tube','prebent-metric','prebent-tube')
LEVELS=((14,96,8,65,18,7,3,3,7,4,4,6,6),
        (22,184,12,100,28,11,5,5,9,7,6,9,12),
        (32,320,18,145,44,17,8,8,12,10,8,13,24))
PARAMETER_NAMES=('gauss','central_cells','central_controls','central_pose_max_nfev',
                 'angular_tiles','meridian_intervals','height_controls','physical_fourier',
                 'physical_radial','joint_rounds','central_search_directions','physical_search_directions','phase_intervals')

def words_file(path,values):
    data=np.asarray(values,dtype='<f8').tobytes();path.write_bytes(data)
    return {'bytes':len(data),'sha256':sha256(data).hexdigest()}

def prolong_arc(previous,word,new):
    if word is None:return np.zeros(2*new.ctrl.n)
    fraction=np.linspace(0.,1.,5*new.ctrl.n+1)
    values=previous.ctrl.b(fraction*previous.r[-1])@word.reshape(2,-1).T
    return np.linalg.lstsq(new.ctrl.b(fraction*new.r[-1]),values,rcond=1e-13)[0].T.ravel()

def temporal(states,i,component):
    if states is None:return None
    a=states[i//2][component]
    return a if i%2==0 else (a+states[i//2+1][component])/2

def pose_cost(a,g,x):
    _,_,Q,d=a.targets(g);R,p=a.integrate(x)
    return np.linalg.norm(R[-1]-Q)+np.linalg.norm(p[-1]-d)

def run(mode,out):
    if os.environ.get('GITHUB_ACTIONS')!='true' or os.environ.get('GITHUB_REPOSITORY','').lower()!='rogerhu12/math-research-public':
        raise RuntimeError('scientific stages execute in this public repository Actions')
    out.mkdir(parents=True,exist_ok=True)
    pre=mode.startswith('prebent');tube=mode.endswith('tube');parent=prev_arcs=prev_basis=None
    for lev,params in enumerate(LEVELS):
        o,cells,n,shots,nt,nu,nh,f,nr,rounds,ndir,pdir,N=params
        arcs=[Arc(i,o,cells,n,pre) for i in range(2)];check=[Arc(i,o,2*cells,n,pre) for i in range(2)]
        basis=Basis(o,f,nr,False);states={};solvers={}
        dense=int(np.ceil(4*material.quarter(o)/.030))
        meta={'run':os.environ['GITHUB_RUN_ID'],'attempt':os.environ['GITHUB_RUN_ATTEMPT'],
            'source_commit':os.environ['R810_SOURCE_COMMIT'],'rules_read_commit':os.environ['R810_RULES_COMMIT'],
            'branch':mode,'level':lev,'parameters':params,'parameter_names':PARAMETER_NAMES,'swing_angle':.56,
            'fixed_metric':'R809-prebent' if pre else 'R808-plain','full_reach_cover_tiles_each_sign':dense,
            'full_reach_cover_halfwidth':.55*4*material.quarter(o)/dense,
            'height_prolongation':'warm previous phase on each native cover; changed cover starts from height v.F of the prolonged physical controls'}
        for i in range(N+1):
            t=.9*i/N;g=guide_at(t,o,pre);prior=temporal(parent,i,0);words=[];pose=[]
            for j,a in enumerate(arcs):
                seed=prolong_arc(None if prev_arcs is None else prev_arcs[j],None if prior is None else prior[j],a)
                if i and pose_cost(a,g,states[i-1][0][j])<pose_cost(a,g,seed):seed=states[i-1][0][j]
                word,stat=a.shoot(g,seed,shots,5e-4 if tube else 5e-6);words.append(word);pose.append(stat)
            coef=basis.prolong(temporal(parent,i,1),prev_basis)
            if i and parent is None:coef=states[i-1][1]
            height=states[i-1][2] if i else np.zeros((2,nt,nh))
            problem=Problem(g,arcs,basis,nt,nu,nh,tube,pre)
            x=problem.pack(words,coef,height);x,hist=problem.fit(x,rounds,ndir,pdir,681037*lev+103*i+19)
            words,coef,height=problem.split(x);states[i]=(words,coef,height)
            raw=write(out/f'joint-history-{lev}-{i}.json',{'phase':t,'central_pose_shots':pose,'joint_rounds':hist})
            solvers[i]={'central_pose_shots':pose,'joint_steps':len(hist),'last_joint_step':hist[-1] if hist else None,'history':raw,
                'center_words':words_file(out/f'center-{lev}-{i}.f64',words),'physical_words':words_file(out/f'vector-{lev}-{i}.f64',coef),
                'height_words':words_file(out/f'heights-{lev}-{i}.f64',height)}
            print('R810 full joint phase',mode,lev,i,t,solvers[i],flush=True)
            del problem
        bodies={key:[] for key in ('endpoints','transfer','geometry','stage','meshes')}
        for h in range(2*N+1):
            t=.9*h/(2*N);g=guide_at(t,o,pre)
            words,coef,height=[temporal(states,h,i) for i in range(3)]
            sphere=Sphere(g,check,words)
            def actual(ch,a,b):return field(sphere,basis,coef,ch,a,b)
            def family(ch,a,b):return g.field(native(ch),a,b)
            ends=endpoint(sphere,check,words);ends['central_integration_cells']=2*cells
            ends['solver']=solvers[h//2] if h%2==0 else None
            bodies['endpoints'].append(ends)
            own=complete_transfer(actual,nt,2*nu,height,o,pre)
            fine=complete_transfer(actual,dense,max(2*nu,14),np.zeros((2,dense,1)),o,pre)
            bodies['transfer'].append({'phase':t,'native':summary(own),'full_reach_cover':summary(fine),
                'raw':write(out/f'annuli-{lev}-{h}.json',{'phase':t,'native':own,'full_reach_cover':fine})})
            bodies['geometry'].append(geometry(family,g,pre,lev,o,out/f'guide-detail-{lev}-{h}.json'))
            observed=geometry(actual,g,pre,lev,o,out/f'field-detail-{lev}-{h}.json')
            observed['joint_history']=solvers[h//2]['history'] if h%2==0 else None
            bodies['stage'].append(observed)
            if h in (0,N//2,N,3*N//2,2*N):bodies['meshes'].append(mesh(actual,t,lev,o,out/f'whole-{lev}-{h}.obj'))
            print('R810 periodic full field replay',mode,lev,h,t,observed['metrics']['max_relative_gram'],
                  bodies['transfer'][-1]['full_reach_cover']['max_destination_position'],flush=True)
        for tag,body in bodies.items():
            print('R810 original report',mode,lev,tag,write(out/f'{tag}-{lev}.json',{**meta,'kind':tag,'rows':body}),flush=True)
        parent=states;prev_arcs=arcs;prev_basis=basis

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--mode',choices=MODES,required=True);parser.add_argument('--folder',type=Path,required=True)
    args=parser.parse_args();run(args.mode,args.folder)

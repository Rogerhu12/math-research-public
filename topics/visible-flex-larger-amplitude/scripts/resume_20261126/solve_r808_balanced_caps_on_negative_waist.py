#!/usr/bin/env python3
"""Run 65 macroscopic analytic caps, two central pose shots, and complete free negative shoulders."""
import argparse
from hashlib import sha256
import os
from pathlib import Path
import numpy as np
from r808_balanced_two_caps_and_whole_graph import Guide,material
from r808_central_rectifying_frame_and_pose import Arc,Sphere
from r808_four_quarters_cauchy_full_metric import Basis,solve,field
from r808_whole_sphere_geometry_and_meshes import audit,mesh,write

LEVELS=((14,96,8,65,3,7,20,25,6),(22,184,12,100,5,9,32,45,12),(32,320,18,145,8,12,48,70,24))
MODES=('retained-metric','retained-tube','joint-metric','joint-tube')

def blob_words(path,word):
    body=np.asarray(word,dtype='<f8').tobytes();path.write_bytes(body)
    return {'bytes':len(body),'sha256':sha256(body).hexdigest()}

def prolong_center(old,x,new):
    if x is None:return np.zeros(2*new.ctrl.n)
    s=np.linspace(0.,1.,5*new.ctrl.n+1);d=old.ctrl.b(s*(old.b-old.a))@x.reshape(2,-1).T
    return np.linalg.lstsq(new.ctrl.b(s*(new.b-new.a)),d,rcond=1e-13)[0].T.ravel()

def parent_word(rows,i):
    if rows is None:return None
    return rows[i//2] if i%2==0 else .5*(rows[i//2]+rows[i//2+1])

def main(mode,out):
    if os.environ.get('GITHUB_REPOSITORY','').lower()!='rogerhu12/math-research-public' or os.environ.get('GITHUB_ACTIONS')!='true':
        raise RuntimeError('scientific stages execute in this public repository Actions')
    out.mkdir(parents=True,exist_ok=True);tube=mode.endswith('tube');joint=mode.startswith('joint')
    prev_center=prev_coef=prev_arcs=prev_basis=None
    for level,params in enumerate(LEVELS):
        o,count,n,shoot_it,f,nr,budget,krylov,N=params
        arcs=[Arc(i,o,count,n) for i in range(2)];check=[Arc(i,o,2*count,n) for i in range(2)]
        basis=Basis(o,f,nr,joint);nodes=np.linspace(0,.9,N+1);cent={};co={};history={};histc={}
        meta={'run':os.environ['GITHUB_RUN_ID'],'attempt':os.environ['GITHUB_RUN_ATTEMPT'],
            'source_commit':os.environ['R808_SOURCE_COMMIT'],'rules_read_commit':os.environ['R808_RULES_COMMIT'],
            'branch':mode,'level':level,'parameters':params,'fixed_swing_angle':.56}
        for i,t in enumerate(nodes):
            guide=Guide(t,o);cent[i]=[];history[i]=[]
            for j,arc in enumerate(arcs):
                previous=parent_word(None if prev_center is None else {k:y[j] for k,y in prev_center.items()},i)
                guess=prolong_center(None if prev_arcs is None else prev_arcs[j],previous,arc)
                if i:
                    R0,d0,R1,dg=arc.targets(guide)
                    def price(x):
                        R,d=arc.integrate(x);return np.linalg.norm(R[-1]-R1)+np.linalg.norm(d[-1]-dg)
                    if price(cent[i-1][j])<price(guess):guess=cent[i-1][j]
                x,stat=arc.shoot(guide,guess,shoot_it,5e-6 if not tube else 5e-4)
                cent[i].append(x);history[i].append({'stats':stat,'raw':blob_words(out/f'center-{level}-{i}-{j}.f64',x)})
            sphere=Sphere(guide,arcs,cent[i]);guess=basis.prolong(parent_word(prev_coef,i),prev_basis)
            if prev_coef is None and i:guess=co[i-1]
            co[i],stat=solve(sphere,basis,level,o,guess,tube,budget,krylov)
            histc[i]={'stats':stat,'raw':blob_words(out/f'full-{level}-{i}.f64',co[i])}
            print('R808 physical node',level,mode,float(t),history[i],histc[i],flush=True)
        caprows=[];shootrows=[];grows=[];rows=[];meshes=[]
        for h in range(2*N+1):
            i=h//2;t=float(.9*h/(2*N));guide=Guide(t,o)
            words=cent[i] if h%2==0 else [(a+b)/2 for a,b in zip(cent[i],cent[i+1])]
            full=co[i] if h%2==0 else (co[i]+co[i+1])/2
            closed=Sphere(guide,check,words);low=Sphere(guide,arcs,words)
            caprows.append({'phase':t,'swing_amplitude':guide.A,'common_rotation':guide.Q,'common_translation':guide.d,
                'both_terminal_pose_errors':guide.closure,'all_phase_analytic_cap_radius':.201,'all_phase_corresponding_meridian_excess_upper':2*guide.Y0-2*(material.B+material.T)})
            shootrows.append({'phase':t,'solver':history[i] if h%2==0 else None,
                'nominal':[[q.defect,q.svd,q.minimum_D] for q in low.strips], 'doubled_integration_cells':[[q.defect,q.svd,q.minimum_D] for q in closed.strips]})
            def analytic(ch,a,u):
                from r808_four_quarters_cauchy_full_metric import native
                return guide.field(native(ch),a,u)
            def actual(ch,a,u):return field(closed,basis,full,ch,a,u)
            grows.append(audit(analytic,guide,level,o,out,f'guide-{level}-{h}'))
            stage=audit(actual,guide,level,o,out,f'stage-{level}-{h}');stage['solver']=histc[i] if h%2==0 else None;rows.append(stage)
            if h in (0,N//2,N,3*N//2,2*N):meshes.append(mesh(actual,t,level,o,out/f'mesh-{level}-{h}.obj'))
            print('R808 physical phase audit',level,mode,h,t,stage['metrics']['max_relative_gram'],stage['pairs']['violations'],flush=True)
        for tag,body in [('caps',caprows),('shoot',shootrows),('guide',grows),('stage',rows),('meshes',meshes)]:
            print('R808 complete independent stage',tag,write(out/f'{tag}-{level}.json',{**meta,'kind':tag,'rows':body}),flush=True)
        prev_center,prev_coef,prev_arcs,prev_basis=cent,co,arcs,basis

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--mode',choices=MODES,required=True);p.add_argument('--folder',type=Path,required=True)
    a=p.parse_args();main(a.mode,a.folder)

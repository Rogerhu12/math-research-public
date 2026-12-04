"""Restore the finite two-axis choices and evaluate new whole physical positions."""
import hashlib
import json
import sys
import time
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline

from r938_extend_the_saved_southern_mirror_curves_by_their_arclength_and_both_complete_physical_rim_jets import MeridianExtension
from r938_release_the_size_and_terminal_turn_of_the_flat_rolled_southern_polar_receiver import ReleasedReceiver
from r938_measure_whole_spheres_after_the_true_curvature_diameter_and_normal_ball_tests_on_both_released_polar_meridians import sparse,with_hard,cross_chords,clean,sc,mag,actual,frozen,layout,PER

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def main():
    cfg=json.loads(Path(sys.argv[1]).read_bytes());out=Path(sys.argv[2]);started=time.perf_counter_ns()
    saved=Path('axis-summary.json');donor=Path('restored-fine.npz')
    assert sha(saved)==cfg['saved_summary_sha256'] and sha(donor)==cfg['fine_sha256']
    archive=json.loads(saved.read_bytes());z=np.load(donor);X=z['X'];u=z['u'];T,E,N=[z['F'][:,:,j] for j in range(3)]
    P=float(z['P']);v=float(z['v']);r=cfg['radius']
    left=(X,T,P*E,-sc(z['n'],N),v*E-P*sc(z['m'],N),-P*v*T-P**2*sc(z['ell'],N))
    nx=z['cloud_X'].reshape(-1,3);nn=z['cloud_N'].reshape(-1,3);nx,nn=sparse(nx,nn/mag(nn)[:,None],1250)
    edge=PER*np.arange(cfg['rim_angles'])/cfg['rim_angles']
    workt=np.unique(np.r_[np.linspace(0,1,39),.0017,.0041,.0105,.024,.052,.086,.916,.954,.977,.991,.9972])
    workphi=layout(116,1.)
    rec=dict(fixed_previous_layouts=archive['rows'].__len__(),previous_angles_researched=0,
             receipt_only_attempts=[dict(layout=x['layout'],mirror_B=x['mirror_B'],attempts=x['attempts']) for x in archive['worlds']],trials=[],held=[])
    print('SAVED_ATTEMPTS_ONLY',json.dumps(rec['receipt_only_attempts']),flush=True)
    def save():
        rec['elapsed_ns']=time.perf_counter_ns()-started;q=out/'summary.tmp'
        q.write_text(json.dumps(rec,indent=2,default=clean)+'\n');q.replace(out/'summary.json')
    save()
    candidates=[]
    for index in cfg['layout_indices']:
        settings=archive['rows'][index];cap=ReleasedReceiver(settings['cut'],settings['bend'],settings['pole'],settings['quarter_axis']*np.pi/2,start=settings['flat_cut'])
        choice=next((a for a in settings['axis'] if a['B']==cfg['B'] and 'common_target' in a),None)
        if choice is None:raise ValueError('Stored layout has no specified common mirror target')
        L=choice['common_target'];ctrl=choice['controls'];right=cap.jet(cap.cut,edge)
        for a,b,power in cfg['interpolation']:
            attempt=dict(layout=index,cut=cap.cut,pole=cap.pole,bend=cap.bend,angle=cap.az,widths=[a,b],power=power,L=L)
            rec['trials'].append(attempt)
            try:
                obj=MeridianExtension(left,right,cfg['B'],ctrl,cfg['degree'],L,(a,b),samples=cfg['axis_nodes'],angular_power=power)
                m,data=actual(obj,workt,workphi,L)
                attempt.update(working=m,axes=obj.diagnostics['axis'])
                score=m['max_curvature']+3*m['gram']+100*max(0.,.018-m['min_world_area'])
                candidates.append((score,index,obj,choice,cap,right,attempt))
                print('OPEN_ARC_WORLD',json.dumps(attempt,default=clean),flush=True)
            except (ArithmeticError,ValueError) as exc:
                attempt['error']=str(exc);print('OPEN_ARC_ERROR',index,attempt['widths'],power,repr(exc),flush=True)
            save()
    used=set()
    for score,index,obj,choice,cap,right,attempt in sorted(candidates,key=lambda z:z[0]):
        if index in used:continue
        used.add(index);L=choice['common_target']
        cx,cn=cap.cloud();cx,cn=sparse(cx,cn,1900);hard=(np.vstack((nx,cx)),np.vstack((nn,cn)))
        # Both holdouts reuse one angular registration and one frozen radial pair.
        ft=np.unique(np.r_[np.linspace(0,1,81),.0021,.0063,.013,.978,.991,.9979])
        _,fr=actual(obj,ft,layout(200,0.),L)
        spl=[CubicSpline(ft,np.log(fr[k])) for k in ('P','lapse')]
        h=dict(layout=index,widths=attempt['widths'],angular_power=attempt['power'],L=L,
               end_six=[obj.end_error(left,0),obj.end_error(right,1)],actual=[])
        rec['held'].append(h);save()
        name='registered-smyth-arclength-'+str(index)
        fields=dict(frozen_t=ft,frozen_P=fr['P'],frozen_lapse=fr['lapse'],widths=attempt['widths'],power=attempt['power'],
           southern=[cap.cut,cap.bend,cap.pole,cap.az,cap.start],L=L,controls=choice['controls'])
        for j,a in enumerate(obj.ax):fields['x'+str(j)]=a.x;fields['c'+str(j)]=a.c
        np.savez_compressed(out/(name+'-definition.npz'),**fields)
        for nr,nu,shift in cfg['held']:
            t=np.unique(np.r_[0.,1.,(np.arange(nr)+shift)/nr,.0009,.003,.006,.013,.027,.05,.074,.91,.956,.985,.995,.999])
            # Include each handoff of the first- and second-derivative traces.
            t=np.unique(np.r_[t,obj.widths,1-np.array(obj.widths)])
            m,data=actual(obj,t,layout(nu,1.+shift),L)
            m['frozen_gram']=frozen(data,spl);m['signed_world']=with_hard(data,hard,r)
            m['quarter_excess']=cross_chords(data,r,cap,X,u)
            h['actual'].append(m);save()
            np.savez_compressed(out/(name+'-held-'+str(nu)+'.npz'),**data)
        print('OPEN_ARC_HELD',json.dumps(h,default=clean),flush=True)
        if len(used)>=cfg['max_held']:break
    rec['complete']=True;save()
    print('OPEN_ARC_TOTAL',json.dumps(dict(trials=len(rec['trials']),positions=len(candidates),held=len(used),elapsed_ns=rec['elapsed_ns'])),flush=True)
if __name__=='__main__':main()

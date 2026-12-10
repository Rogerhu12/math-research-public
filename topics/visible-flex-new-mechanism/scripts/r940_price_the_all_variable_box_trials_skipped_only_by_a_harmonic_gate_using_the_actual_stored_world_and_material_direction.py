"""Price actual full-box increments from the stored integer direction without refitting it."""
import inspect,json
from pathlib import Path
from shutil import copyfile

import numpy as np
from flint import arb
import full_marked_character_box_direction as old
import seventh_physical_marked_area_mode as seven
import coupled_full_character_spectra as modes
from selected_full_box_parent import PARENT,ZIP
from directed_energy_pairs import integrate,distance


def recover(p):
    src=inspect.getsource(old.fit.main)
    key='    pre=np.unique('
    if src.count(key)!=1:raise ArithmeticError('changed fitted world restoration')
    code=src[:src.index(key)]+'    return locals()'
    env=old.fit.__dict__.copy()
    exec(compile(code,'restore-before-physical-box-search','exec'),env)
    return env['main']([seven.TAG+str(j).zfill(4) for j in range(1,9)],continue_frozen=True)


def main():
    f=old.fit;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    got=json.loads((p/'bound_complete_physical_parent.json').read_text());prior=json.loads((p/old.FINAL).read_text())
    rec=json.loads((p/'returned_full_box_receipt.json').read_text())
    if got['run']!=PARENT or got['sha256']!=ZIP or prior['selected'] is not None or rec['chosen'] is not None:
        raise ArithmeticError('different retained full-box world')
    z=recover(p);K=z['K'];g=z['g'];ts=z['ts'];q=z['qheld'];A=z['A'];ref=z['ref'];proj=z['proj']
    with np.load(p/'returned_full_box_directions.npz') as bank:raw={k:bank[k] for k in bank.files}
    if (prior['source']!=f.digest(K) or rec['previous_world_sha']!=f.digest(K) or str(raw['previous_sha'])!=f.digest(K)
            or ref.sha!=prior['target'] or not np.array_equal(q,raw['held_material'])):
        raise ArithmeticError('different integer parent or fixed metric')
    worksites=raw['work_material']
    g['area_quadrature_weights']=f.quadrature_weights(worksites,f.points((21,25),.37));g['q']=worksites
    g['Hinv']=np.linalg.inv(np.linalg.cholesky(ref.at(worksites)))
    spots=z['f']['actual_hotspots'];geo=f.unique_rows(np.vstack((g['BG'].x,f.points((45,53),.591),spots[:,1:3])))
    g['BG']=f.Basis(geo,*f.SH,2)
    wide=dict(g,BG=f.Basis(f.unique_rows(np.vstack((geo,f.points((61,67),.749)))),*f.SH,2),q=q,Hinv=z['Lwide'])
    nodes=raw['nodes'];dx=raw['direction'];gt=raw['geometry_time'];test=raw['held_time'];Ksha=f.digest(K)
    knots=prior['marked_knots'];wave_clock=np.unique(np.r_[gt[::3],ts[knots],0.,1.])
    base_wave=modes.world_values(K,ts,g,wave_clock,ref,(39,45))
    weights=np.load(p/'feasible_jet_entire_world_step_with_coefficient_supports_outside_the_actual_tight_focal_and_two_foot_neighborhoods.npz')['weights']
    base=rec['base']['peak'];chosen=None;best=base;selected_data=None;endpoint=None
    for j,u in enumerate(rec['trials']):
        if 'held' in u or u['forecast']['peak']>=base-1e-7:continue
        gain=u['gain'];C=f.ticks(ts,nodes,dx[:,:f.ND],gain);M=f.material_ticks(ts,nodes,dx[:,f.ND:],gain)
        Y=proj.world(K,C);layers=z['layers']+[M];held=f.stats(Y,ts,g,layers,test,q,A,z['Lwide'])[0]
        u['held']=held
        if held['peak']>=base-1e-7:continue
        u['harmonic_area_mode']=modes.world_values(Y,ts,g,wave_clock,ref,(39,45))
        end=f.preserved(Y,g['source'],g['f'],g['c'],g['ix'],g['chart'],g['maps']['centers'][[0,-1]],weights,z['proof'])
        dd=float(arb(end['initial_physical_diameter']).upper())
        marks=[float(arb(v['lower']).lower()) for v in end['signed']]
        w=dict(wide);w['material_map']=lambda xy,t:f.material(xy,t,f.context_at(g,ts,t,layers))
        actual=f.price(Y,ts,gt,w,())[0];geo_peak=float(actual[:,2:4].max()*dd/g['D'])
        u.update(geometry=geo_peak,diameter=dd,signed=marks,image=end['image_motion'])
        if geo_peak<1 and min(marks)>.3 and arb(end['image_motion'])>0 and held['peak']<best:
            chosen=j;best=held['peak'];endpoint=end;selected_data=(C,M,actual,Y)
    result=dict(prior,parent=PARENT,direction_input_parent=prior['parent'],selected=chosen,
        baseline_characters=base_wave,restored_direction=True)
    rec.update(chosen=chosen,endpoint=endpoint,full_box_character_baseline=base_wave)
    if chosen is not None:
        C,M,geo,Y=selected_data
        raw.update(selected_ticks=C,material_ticks=M,selected_geometry=geo,world_sha=f.digest(Y))
        matrices,counts=integrate([Y[k] for k in knots],o)
        result.update(final_world=f.digest(Y),final_trial_integrals=[list(map(str,m)) for m in matrices],
            final_pair_ratios=[list(map(str,distance(m,matrices[0]))) for m in matrices[1:]],final_counts=counts,
            actual_trial=rec['trials'][chosen])
    f.report(o,seven.RECEIPT,rec);np.savez_compressed(o/seven.RAW,**raw)
    if chosen is not None:
        for filename,suffix in ((seven.RECEIPT,'_receipt.json'),(seven.RAW,'_directions.npz')):copyfile(o/filename,o/(seven.TAG+'0009'+suffix))
    f.report(o,old.FINAL,result)
    print('previously untested full-box physical increments',[(v['gain'],v.get('held'),v.get('geometry'),v.get('signed'),v.get('image')) for v in rec['trials']],flush=True)
    print('seventh physical mode and period continuation',result,flush=True)


if __name__=='__main__':main()

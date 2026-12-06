"""Compose the actual middle shape corrections after the full seventeen-time material movie, and transfer the adjacent refined time surfaces."""
from pathlib import Path
import json
import sys
import time
import numpy as np
import r940_join_the_genuine_seventeen_time_positive_material_motion_to_all_six_actual_interior_spindle_maps_and_locate_the_new_middle_focal_peak as joined

import r940_orient_each_real_material_layout_at_its_own_waist_before_using_both_ordered_ball_maxima_to_repair_the_exposed_middle_spindle as signs

physical=joined.changed.family
core=joined.core
read=joined.read


class Movie(physical.Movie):
    def __init__(self,cfg,src):
        self.parent=joined.registered(physical.original.endpoint.parent_definition(cfg),src)
        self.ts=self.parent.ts;self.initial=self.parent.initial;self.clearance=self.parent.clearance
        self.middle=float(self.ts[3]);self.a=float((self.ts[2]+self.ts[3])/2);self.b=float((self.ts[3]+self.ts[4])/2)
        if not self.a<self.middle<self.b or self.middle!=cfg['exposed_middle_time']:
            raise ArithmeticError('Incorrect true material time of the spatial repair')
        self.groups=[physical.original.base.previous.coefficients(src,[None,n],False)[8] for n in cfg['exposed_middle_groups']]
        if not self.groups or max(float(bound) for fs,co,bound in self.groups)>=.49:
            raise ArithmeticError('Missing complete globally invertible field')
        self.cache=None


def registered(cfg,src):return Movie(cfg,src)


def main(cfg,src,out):
    tic=time.perf_counter();events=[]
    def emit(ev,**kw):
        row=dict(event=ev,seconds=time.perf_counter()-tic,**kw);events.append(row)
        (out/'summary.json').write_text(json.dumps(events,allow_nan=False))
        print('REGISTERED_ORIENTED_MIDDLE_FULL_SPINDLE',json.dumps(row,allow_nan=False),flush=True)
    pc=json.loads((Path(__file__).resolve().parents[1]/cfg['physical_config']).read_text())
    M=registered(pc,src)
    main_groups=M.active(M.middle)
    if len(main_groups)!=len(M.groups) or any(not np.all(g==1) for f,c,g in main_groups):
        raise ArithmeticError('The new exact hard-cap clearance suppresses a selected central field')
    anchor=[read(src/f'joined-material-and-physical-interior-spindle-world-{k}.npz') for k in (0,1)]
    anchor.extend(read(src/f'complete-interior-contact-world-{k}.npz') for k in range(3))
    corrected=[signs.outward(d) for d in anchor];refs=[read(src/f'accepted-joint-reference-{k+2}.npz') for k in (0,1)]
    hard=read(src/'intermediate-moving-hard-cap-and-waist.npz')
    B,area,kmax=joined.phys.measures([g for g,_ in corrected],refs,hard,1.)
    emit('independent_other_time_outward_audit',grids=[v for _,v in corrected],time=float(M.b),
         corrected_orders=B.tolist(),areas=area.tolist(),curvature=kmax)
    for k in (0,1):
        d=read(src/f'current-exposed-middle-world-{k}.npz')
        ids=np.unique(np.r_[np.linspace(0,len(d['x'])-1,21,dtype=int),np.argsort(abs(d['K']).max(axis=1))[-13:]])
        W=joined.changed.evaluated(M,M.middle,d['x'][ids],d['u'][ids]);error=float(np.max(abs(W-d['W'][:,ids])/(1+abs(W))))
        if error>2.e-7:raise ArithmeticError(('The saved absolute material two-jets disagree',k,error))
        q=read(src/f'complete-thirty-three-time-spindle-common-tensor-layout-{k}.npz')
        tensors=q['all_material_tensors'].copy();ts=q['times']
        if ts[12]!=M.middle or ts[10]!=M.a or ts[14]!=M.b:raise ArithmeticError('Spatial and refined temporal intervals differ')
        tensors[:,12]=d['G'];changed=[]
        for j,t in enumerate(ts):
            groups=M.active(float(t))
            if j not in (11,12,13):
                if groups:raise ArithmeticError('An out-of-support time is affected')
                continue
            if j==12:continue
            old=read(src/f'new-middle-of-thirty-three-spindle-times-{j//2}-{k}.npz')
            if float(old['time'])!=t or not np.array_equal(old['G'],q['all_material_tensors'][:,j]):
                raise ArithmeticError('The retained adjacent time is from a different world')
            now=joined.transform_record(old,groups);tensors[:,j]=now['G']
            np.savez_compressed(out/f'new-completely-transferred-middle-shape-time-{j}-{k}.npz',**now)
            changed.append(dict(index=j,time=float(t),curvature=float(abs(now['K']).max())))
        now=dict(x=q['x'],u=q['u'],times=ts,all_material_tensors=tensors,**joined.phys.spatial.reference.common_metric(tensors,cfg['mu']))
        np.savez_compressed(out/f'thirty-three-time-common-tensors-after-exposed-middle-spindle-repair-{k}.npz',**now)
        proof=joined.changed.dual.certificate(now,count=4)
        (out/f'exact-balanced-rays-after-the-physical-middle-repair-{k}.json').write_text(json.dumps(proof))
        emit('actual_complete_movie',layout=k,audited_material_points=len(ids),whole_two_jet_error=error,
             physical_groups=len(M.groups),global_D_bounds=[float(bound) for f,c,bound in M.groups],adjacent_times=changed,
             old_common_error=float(q['actual_error'].max()),new_common_error=float(now['actual_error'].max()),
             exact_finite_bounds=[proof['best_finite_lower_display'],proof['upper_display']])


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))

"""Restore independently corrected focal, area and signed-contact regions on each complete moving spindle."""
import json
from pathlib import Path
import time
import sys
from fractions import Fraction
import numpy as np
import r940_recover_the_entire_moving_spindle_after_the_signed_curvature_corrections_on_the_two_contact_passing_middle_frames as previous
import r940_correct_the_lower_focal_bands_and_the_actual_closed_area_on_three_spindle_frames_with_flattened_quadratics_and_independent_low_curvature_displacements as changed
core=changed.core
RetainedParent=previous.RetainedParent

class Movie(previous.Movie):
    def __init__(self,cfg,src,parent=None):
        self.parent=parent if parent is not None else previous.Movie(cfg,src)
        self.initial=self.parent.initial;self.ts=self.parent.ts;self._cache=None;self.stages=[]
        for name in cfg['three_joint_anchor_fields']['files']:
            with np.load(Path(src)/name) as rec:
                j=int(rec['index'])
                if self.ts[j]!=float(rec['time']):raise ValueError("A saved physical correction changed its anchor")
                fields=[]
                for kind,center,n,v,r,rz,s in zip(rec['kinds'],rec['center'],rec['normal'],rec['tangent'],rec['radius'],rec['vertical_radius'],rec['source']):
                    if str(kind)=='chord':f=changed.chord.PairQuadratic(center,n,v,r,s)
                    elif str(kind) in ('area','focal'):f=changed.Carrier(center,n,v,r,str(kind),rz)
                    else:raise ValueError("Unknown physical support type")
                    fields.append(f)
                coefficients=rec['coeff']
                lower=1-changed.maximum_active_gradient(fields,coefficients,changed.overlap_graph(fields))
                if lower<=0 or str(lower)!=str(rec['lower']):raise ArithmeticError("The complete overlap derivative certificate changed")
                owner=rec['owner'];groups=[]
                for i in np.unique(owner):
                    ids=np.flatnonzero(owner==i);f=fields[ids[0]]
                    if i!=len(groups) or any(v.r!=f.r or not np.array_equal(v.C,f.C) or not np.array_equal(v.e,f.e) for v in (fields[k] for k in ids)):
                        raise ArithmeticError("The recorded physical center group changed")
                    groups.append((f.C,f.r,f.e,f.v))
                self.stages.append((j,fields,owner,coefficients,groups))


def main(cfg,src,out):
    start=time.perf_counter();cases=cfg['three_joint_anchor_fields']['audit']
    cloud={}
    for case in cases:
        h=core.area.read(src,case['hard']);cloud[case['time']]=(h['X'],h['N'])
    parent=RetainedParent(cfg['shared_read']['times'],cloud);movie=Movie(cfg,src,parent)
    record=[]
    for case in cases:
        t=case['time'];j=case['index'];stages=[s for s in movie.stages if s[0]==j];active=movie.weights(t)
        if len(stages)!=len(active) or any(not np.array_equal(s[3],a[2]) for s,a in zip(stages,active)):
            raise ArithmeticError("A retained frame failed to preserve a stored positive-speed correction")
        for k,(base_name,moved_name) in enumerate(zip(case['base'],case['final'])):
            d=core.area.read(src,base_name);f=core.area.read(src,moved_name)
            if not all(np.array_equal(d[key],f[key]) for key in ('x','u','reference_G')):
                raise ArithmeticError("A physical source lost its registered material labels")
            # Saved root material layouts use its cross-product sign. The accepted physical file may use the parent outward sign.
            if np.median(np.einsum('nd,nd->n',d['N'],f['N']))<0:d['N']=-d['N']
            ids=list(np.linspace(0,len(d['x'])-1,23).astype(int))
            ids+=list(abs(f['K']).max(axis=1).argsort()[-3:])
            ids.append(np.linalg.norm(f['W'][0]-d['W'][0],axis=1).argmax())
            for _,_,_,_,groups in stages:
                ids.extend(np.sum((d['W'][0]-C)**2,axis=1).argmin() for C,_,_,_ in groups)
            ids=np.unique(ids);parent.seed=d,ids
            F=movie.eval(t,d['x'][ids],d['u'][ids],True)
            errors=[float(np.max(abs(x-y))) for x,y in ((core.pack(F),f['W'][:,ids]),(F['N'],f['N'][ids]),(F['K'],f['K'][ids]))]
            if max(errors)>2e-8:raise ArithmeticError((j,k,errors))
            record.append(dict(index=j,layout=k,count=len(ids),error=errors))
    summary=dict(seconds=time.perf_counter()-start,audit=record,full_parent_evaluations=0)
    (out/'summary.json').write_text(json.dumps(summary,allow_nan=False));print('REGISTERED_THREE_PHYSICAL_ANCHORS',json.dumps(summary,allow_nan=False),flush=True)
    if 'area_root_inputs' in cfg:
        import r940_solve_a_positive_vertical_speed_for_the_closed_area_of_each_actual_spindle_and_check_its_full_material_and_rolling_ball_responses as roots
        dest=out/'axial-area-equations';dest.mkdir(exist_ok=True)
        roots.main(cfg['area_root_inputs'],src,dest)

if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))

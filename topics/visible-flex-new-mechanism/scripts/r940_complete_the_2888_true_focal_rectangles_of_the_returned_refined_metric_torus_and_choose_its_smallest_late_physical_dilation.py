"""Continue the saved refined-metric torus at its only two outstanding rolling intervals."""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json
import numpy as np
from flint import arb,ctx
import restored_refined_shape_driver as driver
import local_two_slab_geometry as repair
from spatial_patch_blend import law
from actual_two_new_physical_tori import RUN,ZIP,REPORT,PARAMETERS,NEWRUN,NEWZIP,NEWREPORT,NEWPAR

OUT='actual_refined_metric_torus_after_directed_completion_of_its_2888_late_focal_rectangles.json'
PAR='complete_late_ramp_refined_metric_torus_and_its_actual_static_log_metric.npz'
OLD_RUN=48997276046
OLD_ZIP='590ccdbe17c6e4444b5de1f8bd38c907d69ce30b47e385ad017b35b258e71299'
INDEX=2
PREFIX='coupled-material-scale-2'
COUNTS={430:1516,431:1372}

def rebuild(p):
    original=json.loads((p/driver.OUT).read_text())
    if not original['finished'] or original['selected'] is not None or len(original['trials'])!=9:
        raise ValueError('different saved refined-metric search')
    if (original['source'],original['archive'],original['patch'],original['patch_archive'])!=(RUN,ZIP,NEWRUN,NEWZIP):
        raise ValueError('different physical donors')
    row=original['trials'][INDEX];tube=row['tube'];curvature=row['target_curvature'];ep=row['endpoint']
    if tube['inherited'] or set(tube['certified_slabs'])!=set(range(435))-{430,431} or tube['remaining_box_counts']!=[2888,0]:
        raise ValueError('different original complete rolling ledger')
    if not ep['valid'] or curvature['remaining'] or not arb(curvature['mass'][0])>4*arb.pi():
        raise ValueError('the original static tensor or the two endpoint marks were not certified')
    tab=np.loadtxt(p/(PREFIX+'-continuous-new-full-step-slab-counts.txt'),dtype=np.int64,ndmin=2)
    addr=np.loadtxt(p/(PREFIX+'-remaining-full-step-focal.txt'),dtype=np.int64,ndmin=2)
    if tab.shape!=(435,13) or set(tab[:,0])!=set(range(435)) or np.any(tab[:,-1]) or {int(t[0]):int(t[5]) for t in tab if t[5]}!=COUNTS:
        raise ValueError('wrong saved ordered-ball or focal counts')
    if addr.shape!=(2888,4) or len(set(map(tuple,addr)))!=len(addr) or {int(k):int((addr[:,0]==k).sum()) for k in np.unique(addr[:,0])}!=COUNTS:
        raise ValueError('wrong old focal addresses')
    K,meta=repair.control(p,PARAMETERS);P,info=repair.control(p,NEWPAR)
    if any(not np.array_equal(v,info[k]) for k,v in meta.items()):raise ValueError('different saved donor metrics or clock')
    for r in [json.loads((p/REPORT).read_text()),json.loads((p/NEWREPORT).read_text())]:
        if not r['finished'] or r['selected']!=0 or r['trials'][0]['tube']['remaining_box_counts']!=[0,0]:raise ValueError('different selected Cartesian bodies')
    f,fd=driver.metric.refine(meta['log_metric'],int(meta['log_metric_denominator']))
    U=law.Basis(law.grid(law.SH,0),*f.shape,0).b[0];hh=np.asarray(row['hs'],np.int64);x=np.asarray(row['physical_clock'],float)
    if any(float(q)*(1<<24)!=int(float(q)*(1<<24)) for q in x):raise ValueError('original clock is not dyadic')
    Y=driver.move(K,P-K,U,hh/fd,x)
    old=f+hh.reshape(f.shape);meta['log_metric']=old;meta['log_metric_denominator']=fd
    d=int(meta['spatial_denominator']);law.DEN=d;law.parent.cover.DEN=d;law.parent.certified.DEN=d
    actual=law.parent.certified.diameter(Y[0]);raw=json.loads((p/law.parent.OUT).read_text())
    if actual!=F(*ep['D_rational']) or actual!=F(129292423,50000000) or law.endpoints(Y,raw,actual)!=ep:
        raise ValueError('the stored physical endpoint and its directed witnesses were not reproduced')
    return Y,meta,addr,row,curvature

def main():
    ctx.prec=194;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    law.parent.certified.prepare();repair.compile_local()
    Y,meta,addr,row,curvature=rebuild(p)
    rec=dict(finished=False,parent=OLD_RUN,archive=OLD_ZIP,source_row=INDEX,old_focal_by_interval=COUNTS,
             unchanged_rolling_intervals=433,endpoints=row['endpoint'],original_refined_metric=curvature,selected=None,
             raw_control_sha256=repair.hashcontrol(Y),log_control_sha256=hashlib.sha256(meta['log_metric'].tobytes()).hexdigest())
    def save():(o/OUT).write_text(json.dumps(rec))
    save()
    units=repair.checkcap(Y,meta,row,addr,rec,save)
    if units is not None:
        rec['first_complete_core_gain']=[repair.DEN+units,repair.DEN]
        chosen=repair.spectrum(Y,meta,units,rec)
        rec['selected_core_gain']=[repair.DEN+chosen,repair.DEN];rec['selected']=INDEX;rec['all_435_intervals_closed']=True
        np.savez_compressed(o/PAR,controls=Y,gain_numerator=repair.DEN+chosen,gain_denominator=repair.DEN,
            scale_ramp=np.array([429,430,432,433]),world_sha256=repair.hashcontrol(Y),source_row=INDEX,**meta)
        print('closed refined metric torus, both scale choices, actual full-grid spectrum, endpoints',rec['first_complete_core_gain'],rec['selected_core_gain'],rec['spectral'],rec['endpoints'],flush=True)
    rec['finished']=True;save()
if __name__=='__main__':main()

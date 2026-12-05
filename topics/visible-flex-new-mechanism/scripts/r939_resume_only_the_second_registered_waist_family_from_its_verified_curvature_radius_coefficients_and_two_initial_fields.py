"""Continue the second selected full field using its saved coefficients, with no repetition of the waist search or the first family."""
import argparse
import json
import hashlib
import time
from fractions import Fraction as Q
from pathlib import Path
import numpy as np

import r939_compare_all_registered_curves_and_both_rolling_signs_of_the_entire_spindle_after_actually_changing_the_common_metric_waist_shape as saved
from r939_extend_equal_perimeter_waist_curves_to_a_complete_closed_spindle_by_their_actual_material_arcs_and_a_height_dependent_planar_deformation import Curve

def run(a,c):
    tic=time.perf_counter()
    doc=json.loads((a.input/'waist_partial'/'summary.json').read_bytes())
    rec=doc['complete_families'][1];assert len(doc['complete_families'][0]['layouts'])==2 and not rec['layouts']
    row=next(z for z in doc['retained'] if z['template']==rec['template'] and z['phase']==rec['phase'])
    v=saved.v;raw=v.yaw.receiver.op.prior.before.read(a.input/'native',c['native']['samples'])
    wide=v.yaw.receiver.old.ports.world.Wide(raw,2)
    out=dict(status='resuming',template=row['template'],phase=row['phase'],layouts=[],original_summary_sha=c['waist_partial']['summary']['sha256'])
    def flush():
        out['seconds']=time.perf_counter()-tic
        (a.out/'summary.json').write_text(json.dumps(out,allow_nan=False)+'\n')
    for j,name in enumerate(('work','held')):
        with np.load(a.input/'whole_return'/c['whole_return'][name]['name']) as ar:W=ar['W']
        p=W.reshape(6,-1,3);d=p[1:3].transpose(1,0,2);g0=d@d.transpose(0,2,1)
        m=Curve(wide,np.array(row['weights'])/2**28,Q(row['phase']),(12,19)[j])
        mask=np.abs(p[0,:,2])<.00999;trace=[];out['layouts'].append(trace);flush()
        for t in (.25,.5,.75,1.):
            P=m.apply(W,t,.018,.82);z=saved.read(P,g0,.29628,mask)
            if t==1.:
                f=a.out/f'new-complete-terminal-layout-{j}.npz';np.savez_compressed(f,W=P)
                z['file']={'name':f.name,'bytes':f.stat().st_size,'sha256':hashlib.sha256(f.read_bytes()).hexdigest()}
            trace.append(dict(tau=t,**z));flush()
    out['status']='complete';flush()

if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('input','out','config'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();a.out.mkdir(exist_ok=True);run(a,json.loads(a.config.read_bytes()))

"""Finish the all-phase bound from its already certified waist interval."""
from fractions import Fraction as F
import hashlib
import json
import sys
import time
from pathlib import Path

import numpy as np
import r938_bound_every_material_yaw_on_the_true_waist_the_full_negative_shoulder_and_the_two_registered_polar_disks as original

def exact_shoulder(waist):
    def up(x):
        return float(np.nextafter(float(x), np.inf))
    qv = [F(4,1000), F(237,1000), F(46,100)]
    cuts = [F(0), F(5,1000), F(175,10000), F(24,100)]
    pmax=F(823,1000)
    weights=list(zip(qv,cuts[:-1],cuts[1:]))
    v=sum(pmax*k*k*(b-a) for k,a,b in weights)
    delta=sum(pmax*k*k*((cuts[-1]-a)**2-(cuts[-1]-b)**2)/2 for k,a,b in weights)
    C=F(1081,100)
    assert C*C*(1/F(994,100)**2-v*v)>1
    correction=2*C*delta
    return dict(max_v=up(v),max_p_minus_waist=up(delta),bound_radial_principal_over_pdd=up(C),
                two_meridian_pad=up(correction),exact_shoulder_all_phase_upper=up(F.from_float(waist)+correction))

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    tmp,out=map(Path,sys.argv[2:4]);start=time.perf_counter_ns();report={}
    def source(key):
        it=cfg['input_objects'][key];p=tmp/it['name']
        with p.open('rb') as stream:
            assert p.stat().st_size==it['bytes'] and hashlib.file_digest(stream,'sha256').hexdigest()==it['sha256']
        return p
    def save(key,value):
        report[key]=value;report['inner_ns']=time.perf_counter_ns()-start
        t=out/'next.json';t.write_text(json.dumps(report,allow_nan=False)+'\n');t.replace(out/'summary.json')
        print('REGISTERED_FULL_PHASE_RESULT',key,json.dumps(value,allow_nan=False),flush=True)
    waist=json.loads(source('waist_receipt').read_text())['true_waist']
    assert waist['panels']==32768 and waist['material_count']==4096
    save('recovered_true_waist',waist)
    sh=exact_shoulder(waist['waist_upper']);save('true_shoulder',sh)
    with np.load(source('shoulder'),allow_pickle=False) as data:
        vals,err=original.archived_shape(data['s'],data['material_labels'],data['six_at_labels'][:,0])
        save('archived_shoulder',dict(radial_count=len(vals),phase_pair_upper=vals.max(),
              waist_grid_upper=vals[0],at_s=float(data['s'][vals.argmax()]),roundoff=err))
    for key in ['disk0','disk1']:
        rec=original.disk(source(key))
        m=max(rec['disk_conditional_upper'],rec['connector_conditional_upper'],sh['exact_shoulder_all_phase_upper'])
        D=F.from_float(float(rec['diameter_lower_at_exact_stored_positions']))
        gap=F(3,10)*D-F.from_float(float(m))
        rec.update(whole_conditional_upper=m,delta_strict_lower=float(np.nextafter(float(gap/F(26,10)),-np.inf)),
                   margin_at_delta_zero=float(np.nextafter(float(gap),-np.inf)))
        save(key,rec)
    save('status','complete')

if __name__=='__main__':
    main()

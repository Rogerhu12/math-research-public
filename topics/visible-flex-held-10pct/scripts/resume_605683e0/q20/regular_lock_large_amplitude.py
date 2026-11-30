"""Freeze a true high-amplitude regular-pole meridian and retain every complete shoulder, cap and actual metric audit."""
import argparse,json,math,sys
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from regular_large_phase import profile,SOFT
from regular_cap_darboux import METRIC,digest,write
sys.path.insert(0,str(SOFT))
import solve
import regular_joint
from regular_joint import solve_step

def install_parent_disk(parent):
    response=json.loads((parent/'response.json').read_text())
    physical=parent/'physical.npz';disk=parent/'cap-field.npz'
    if digest(disk)!=response['cap_field_sha256'] or digest(physical)!=json.loads((parent/'summary.json').read_text())['quintic_sha256']:
        raise ValueError('Different archived regular disk or physical end')
    with np.load(disk) as d,np.load(physical) as p:
        if d['cut'].item()!=digest(physical) or d['metric'].item()!=METRIC or max(abs(p['H']-d['H'][1:1+len(p['H'])]))>5e-14:
            raise ValueError('Archived nonlinear cap differs from its actual physical terminal height')
    class WarmDisk(regular_joint.RegularCapDN):
        def __init__(self,*args,**kwargs):
            super().__init__(*args,**kwargs);self.initialize(disk)
            print('WHOLE-DISK-WARM',digest(disk),self.b.shape,self.H[1],flush=True)
    return WarmDisk

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for k in ('source','seed','out'):ap.add_argument('--'+k,type=Path,required=True)
    a=ap.parse_args();w=a.out;w.mkdir();src=a.seed
    meta=json.loads((src/'summary.json').read_text())
    assert meta['solver_success'] and not meta['fixed'] and meta['cap_metric_sha256']==METRIC and meta['modes']==14
    assert meta['axis_support_gap']>.30 and .1500<=meta['requested_q']<.16
    assert digest(src/'state.npz')==meta['raw_sha256'] and digest(src/'physical.npz')==meta['quintic_sha256']
    base_disk=regular_joint.RegularCapDN;rows=[]
    for level,deg,nrad,tol in ((14,48,24,2e-7),(16,48,24,1.5e-7),(18,56,28,1e-7),(20,64,32,8e-8)):
        dest=w/f'frozen-{level:03d}'
        o=SimpleNamespace(source=a.source,out=dest,freeze=a.seed,restart=src,
            modes=level,cap_modes=deg,radial=nrad,tol=tol,max_nodes=2200)
        regular_joint.RegularCapDN=base_disk
        regular_joint.RegularCapDN=install_parent_disk(src)
        try:solve_step(o)
        except (RuntimeError,ValueError,FloatingPointError,np.linalg.LinAlgError) as err:
            print('TRUE-FROZEN-FAILURE',repr(err),flush=True);dest.mkdir(exist_ok=True);write(dest/'failure.json',dict(source=digest(src/'state.npz'),exception=repr(err)))
            break
        ret=json.loads((dest/'summary.json').read_text());disk=json.loads((dest/'response.json').read_text())
        assert ret['fixed'] and ret['peak']==meta['peak'] and ret['cap_metric_sha256']==METRIC and ret['solver_success']
        profile(a.source,dest,w/f'complete-metric-{level:03d}.json')
        out=dict(M=level,cap_modes=deg,radial=nrad,source=ret['raw_sha256'],physical=ret['quintic_sha256'],
            full_cap=disk['cap_field_sha256'],primary=ret['actual_primary'],G=ret['axis_support_gap'],beta=ret['peak'],
            sampled_shoulder=ret['audit']['metric_l1'],cap_darboux=disk['full_darboux_grid_max'],
            first=disk['all_represented_first_gap'],second=disk['all_represented_second_gap'])
        rows.append(out);write(w/'fixed-history.json',rows);print('GENUINE-FIXED-Q',json.dumps(out),flush=True)
        src=dest
    write(w/'scope.json',dict(original_design_q=meta['requested_q'],beta=meta['peak'],source=meta['raw_sha256'],
        complete_fields=len(rows),scope='Same R295 physical g, turn caps, peak and original nonlinear disk at all accepted stages. The exact polar flattening and whole-surface metric certificates require this same returned field.'))
if __name__=='__main__':main()

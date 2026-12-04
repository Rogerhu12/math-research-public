"""Read both full hard rims on three stored changed meridian pairs with zero new shape fits."""
import argparse
import hashlib
import json
import time
import traceback
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
import r938_reconstruct_the_physical_length_and_gauss_signs_of_a_returned_wide_mirror_pair_without_refitting as integration


def file(folder,pin):
    p=folder/pin['name']
    with p.open('rb') as f:
        if p.stat().st_size!=pin['bytes'] or hashlib.file_digest(f,'sha256').hexdigest()!=pin['sha256']:
            raise ValueError('Hash mismatch for '+str(p))
    return p


def plain(x):
    if isinstance(x,dict):return {k:plain(v) for k,v in x.items()}
    if isinstance(x,(list,tuple)):return [plain(v) for v in x]
    if isinstance(x,np.ndarray):return plain(x.tolist())
    if isinstance(x,np.generic):return x.item()
    return x


def main():
    ap=argparse.ArgumentParser()
    for name in ('config','input','out'):ap.add_argument('--'+name,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());out=args.out;out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='entered',cases=[],new_shape_fits=0,new_radius_fits=0,
                                         new_normal_ball_searches=0,old_quarter_frame_searches=0)
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start
        temp=out/'summary.tmp';temp.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');temp.replace(out/'summary.json')
    save()
    try:
        model=cfg['method'];later=args.input/'moved'
        old=json.loads(file(later,cfg['moved']['summary']).read_bytes())
        if old['selected_seed']!=3 or old['status']!='completed':raise ValueError('Unexpected moved-mirror parent')
        with np.load(file(args.input/'hard',cfg['hard']['field']),allow_pickle=False) as z:
            cert=json.loads(str(z['certificate']));E=np.array([float(Q(x)) for x in cert['radius_jets']])
            left=z['hard_left'][:3].copy();right=z['hard_right_rotated'][:3].copy()
        if left.shape!=right.shape or left.shape[-1]!=3:raise ValueError('Material end charts differ')
        oldshift=cert['height_shift'];u=2*np.pi*np.arange(left.shape[1])/left.shape[1]
        if len(u)%4:raise ValueError('Expected two transverse axes on the registered material rim')
        for tag,arc in enumerate(cfg['moved']['states']):
            if tag==0:ref=next(s for s in old['new_seeds'] if s['index']==3);key='diagnostics'
            elif tag==1:ref=next(s for s in old['steps'] if s['seed']==3 and s['stage']==0);key='actual'
            else:ref=old['layers'][-1];key='actual'
            if arc!=ref['file']:raise ValueError('Source candidate identity changed')
            B=float(ref[key]['B'])
            with np.load(file(later,arc),allow_pickle=False) as z:
                ctrl=z['controls'].copy();rad=z['z'].copy();L=float(z['length'])
                pars=z['parameters'].copy();native_p=z['profile'].copy();sig=z['ray_sign'].copy()
            if ctrl.shape!=(2,9,2) or not np.array_equal(sig,[-1,-1]):raise ValueError('Unregistered mirror curve')
            di=4*(ctrl.shape[1]-6);dh=pars[di]
            last=right.copy();last[0,:,2]+=dh-oldshift
            data=dict(source=arc,original_diameter_lower=10/B,polar_height=1.41+dh,length=L,measured=[])
            doc['cases'].append(data);save()
            for panels,order,depth,gauss in model['layers']:
                trial=integration.Frozen(ctrl,rad,L,E,panels,order,depth)
                result=trial.test(left,last,u,B,gauss)
                check=trial.evaluate(L*np.arange(len(native_p))/(len(native_p)-1))[0]
                data['measured'].append(dict(panels=panels,order=order,sign_depth=depth,gauss_order=gauss,
                    angular_labels=len(u),sign_partition=trial.sign_boxes,physical_panels=len(trial.breaks)-1,
                    endpoint_p_and_v_error=[trial.p[-1]-E[3],trial.v[-1]-E[4]],
                    arclength_inverse_error=trial.max_inverse_error,maximum_native_radius_replay=np.max(abs(check-native_p[:,0])),
                    returned=result))
                save()
        doc.update(status='complete',scope='The two meridian endpoints are the stored finite hard-rim frames in the same original angular labels. Angular Gram-Schmidt and radial quadratures are measured explicitly. Signs of the curvature-numerator Bernstein polynomials and radius multiplier are isolated in their own exact dyadic parameters; mapping those tiny boxes to physical arc and the subsequent phase and moments are numerical. In incompatible positive-curvature chambers the meridian axis bound is relaxed to its unconditional value. A pass of this retained-end test supplies no surface between the rims or proof of thickness.')
        save()
    except Exception as err:
        doc.update(status='partial',exception=repr(err),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()

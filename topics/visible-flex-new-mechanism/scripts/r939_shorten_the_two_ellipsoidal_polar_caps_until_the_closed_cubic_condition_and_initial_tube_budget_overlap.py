"""Seek a thick closed resonant metric by shortening the real positive axial caps."""
import json
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
import r939_shoot_the_forced_second_variation_from_both_real_poles_and_change_the_ellipsoidal_caps_to_cancel_the_fixed_metric_cubic as f

def run(cfg,out):
    out.mkdir(exist_ok=True,parents=True);history=[];roots=[];cache={}
    def save():(out/'continuation.json').write_text(json.dumps(dict(history=history,roots=roots),indent=2)+'\n')
    def one(tau,lam,order):
        key=(float(tau),float(lam),order)
        if key in cache:return cache[key]
        o=f.select(key[0],key[1],cfg['width'])
        val,p,st,fields=f.numerical(o,order);D,K=f.geometry(o)
        name='completed-forced-fields-'+str(len(cache))+'.npz';np.savez_compressed(out/name,**fields)
        v=dict(tau=tau,aspect=lam,seam=o.x,cap_radius=o.S,cap_halfheight=o.H,tip=o.top,order=order,cubic=val,
               pieces=p,mode2=o.mismatch(2),mode4=o.mismatch(4),mode6=o.mismatch(6),mode8=o.mismatch(8),
               finite_D=D,finite_K=K,margin=1/K-D/10,fields=name)
        cache[key]=v;history.append(v);save();print('COMPLETE_CHANGED_INITIAL_SPHERE',json.dumps(v),flush=True)
        return v
    for lam,lo,hi in cfg['brackets']:
        l=one(lo,lam,cfg['order']);h=one(hi,lam,cfg['order'])
        if l['cubic']*h['cubic']>=0:continue
        tau=brentq(lambda a:one(float(a),lam,cfg['order'])['cubic'],lo,hi,xtol=3.e-12)
        v=one(float(tau),lam,cfg['held']);roots.append(v);save()
        print('BOTH_CONDITIONS_ON_ONE_FROZEN_SPHERE',json.dumps(v),flush=True)
if __name__=='__main__':run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))

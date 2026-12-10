"""Project new neighbour fields with the original W and a second evaluation of its pressure coupling."""
import argparse,json,tempfile
from pathlib import Path as P
from zipfile import ZipFile
import H080_free_neighbours_original_3023_projection_on_saved_5_3_4f20805d as base
from types import SimpleNamespace
import numpy as np
io=base.io
need=io.require

def run(p,folder):
    seed=io.doc(p['prior'])
    prior=io.doc(seed['plan'])
    need(seed['complete'] and io.signed(prior['entry'])==P(base.__file__).resolve(),'Wrong preceding force test')
    old=next(v for v in seed['neighbours'] if v['degree']==p['degree'])['states'][0]
    reader=io.module(prior['reader'])
    arc=io.doc(p['recovery'])['archive']
    def local(binding,unused):
        q=binding['archive'];f=folder/(str(q['archive_id'])+'.zip')
        need(f.stat().st_size==q['archive_bytes'] and io.digest(f)==q['archive_sha256'],'Wrong archive')
        return f
    storage=SimpleNamespace(archive_to=local)
    W0=base.basis(prior['basis'],folder,storage,reader.raw)
    record=dict(previous=old['step'],archive=arc['archive_id'],run=arc['run_id'],states=[])
    with ZipFile(local(dict(archive=arc),folder)) as z:
        b=reader.Archive(z)
        frame,Q=reader.coordinates(b)
        parts=frame['coordinate_parts']
        B,C,known=(b.checked('coordinates/',parts[key]) for key in ('pressure_B','pressure_C','original_known24'))
        need(frame['degree']==p['degree'] and reader.raw(W0)==seed['W0'],'Basis or angle changed')
        with tempfile.TemporaryDirectory() as t:
            W,logs=base.join(W0,B,C,known,reader.raw,P(t))
        need(W is not None,'Unmatched W')
        ptr=b.doc('search/current.json')
        state=ptr['sha256']
        for j in range(ptr['index'],old['step'],-1):
            path='search/states/'+state+'.npz'
            r=b.npz(path)
            m=json.loads(r['metadata'].item())
            x,d,gs,gc,gd,t,v=[r[k] for k in ('x','d','gs','gc','gd','physical','travel')]
            obs=m['observed']
            raw=reader.raw
            need(raw(x)==obs['x_sha256'] and raw(d)==obs['d_sha256'] and raw(gs)==obs['shell_gradient']
                 and raw(gc)==obs['contact_gradient'] and raw(gs+gc)==raw(t)==obs['physical_total']
                 and raw(gd+d)==raw(v)==obs['travel_total'] and m['index']==j and b.read[path][2]==state
                 and frame['operator']==obs['operator_identity'],'Changed physical gradient')
            g=np.r_[W.T@t,v]
            opt=np.r_[Q.T@t,v]
            a=W0.T@t[:2967]
            check=np.r_[a,B.T@t[2979:3015]-C.T@a,known.T@t,v]
            peak=lambda x:float(np.max(np.abs(x)))
            need(peak(check-g)<1e-10 and abs(peak(opt)-obs['optimizer_projected_inf'])<1e-9*max(1.,peak(opt)),'Force mismatch')
            ix=[0,2961,2997,3009,3015,3021,3023]
            rec=dict(step=j,peak=peak(g),optimizer=peak(opt),imax=int(np.argmax(abs(g))),groups=[peak(g[i:k]) for i,k in zip(ix,ix[1:])],
                crosscheck=peak(check-g),stationary=bool(peak(g)<=2e-5 and obs['proper_pose'] and obs['constraint_residual']<1e-7),
                values={k:obs[k] for k in ('membrane_J','bending_J','contact_J','finger_J','total_potential_J','drive_torque_Nm','finger_N','amplitude_ratio')})
            record['states'].append(rec)
            state=m['parent']
        need(state==old['state'][2],'Ancestry mismatch')
    return record

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--plan',type=P,required=True)
    ap.add_argument('--archives',type=P,required=True)
    args=ap.parse_args()
    print(json.dumps(run(json.loads(args.plan.read_bytes()),args.archives),indent=2,allow_nan=False))

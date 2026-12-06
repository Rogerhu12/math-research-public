"""Locate the first inherited physical stage of each newly measured between-sample curvature peak."""
from contextlib import ExitStack
from pathlib import Path
from unittest.mock import patch
import json,sys,time
import numpy as np
import r940_recover_the_whole_positive_speed_spindle_with_two_area_constrained_spline_speeds_at_the_corrected_middle_material_times as whole
import r939_move_one_actual_bounded_spindle_for_the_whole_time_interval_and_screen_both_hard_rims_before_selecting_the_cap_lift as motion


def tensor(F):
    T=F.get('T',F.get('frame'));N=F['N'];acc=F['acc']
    G=T@T.transpose(0,2,1);L=np.linalg.inv(np.linalg.cholesky(G))
    II=-np.einsum('ni,nabi->nab',N,acc)
    K=np.linalg.eigvalsh(L@II@L.transpose(0,2,1))
    return np.stack((F['X'],T[:,0],T[:,1],acc[:,0,0],acc[:,0,1],acc[:,1,1])),K


def main(cfg,src,out):
    start=time.perf_counter()
    parent=json.loads((Path(__file__).resolve().parents[1]/cfg['parent_path']).read_bytes());M=whole.Movie(parent,src)
    chain=[];seen=set();a=M
    while id(a) not in seen:
        seen.add(id(a));chain.append(a)
        if not hasattr(a,'parent'):break
        a=a.parent
    cases=[]
    for j,member in cfg['arcs'].items():
        ix=int(j);t=M.ts[ix]
        with np.load(src/member) as saved:
            maximum=np.argmax(abs(saved['K']).max(axis=1))
            ids=np.unique(np.r_[maximum,np.linspace(0,len(saved['v'])-1,59,dtype=int)])
            uv=saved['coordinate'][ids];sampleW=saved['W'][:,ids];pk=list(ids).index(maximum)
        records=[];pending=[]
        def remember(label,Y,x,u):
            W,K=tensor(Y);idx=int(np.argmax(abs(K).max(axis=1)));n=len(records)
            records.append(dict(stage=label,k=K[pk].tolist(),largest=float(abs(K).max()),arc_sample=int(ids[idx]),
                  true_x=float(x[pk]),true_u=float(u[pk]),world=W[0,pk].tolist()))
            pending.append(dict(W=W,K=K,x=np.asarray(x).copy(),u=np.asarray(u).copy(),N=Y['N'].copy()))
        orig=motion.stack_read;foot={}
        def source_read(world,x,u,chunk):
            Y=orig(world,x,u,chunk)
            if len(x)!=len(uv):raise ArithmeticError("An unrelated original spindle source was requested")
            foot['x']=np.asarray(x).copy();foot['u']=np.asarray(u).copy()
            remember('actual_original_position_before_time_deformation',Y,x,u);return Y
        with ExitStack() as stack:
            stack.enter_context(patch.object(motion,'stack_read',source_read))
            for dep,obj in enumerate(chain):
                if not hasattr(obj,'eval') or getattr(obj,'motion',None) and not hasattr(obj,'stage'):continue
                real=obj.eval;name=type(obj).__module__+'.'+type(obj).__name__
                if not (hasattr(obj,'parent') or hasattr(obj,'stage')):continue
                def traced(t0,x,u,second=True,_eval=real,_name=name):
                    Y=_eval(t0,x,u,True)
                    if len(x)==len(uv):
                        remember(_name,Y,x,u)
                    if not second:Y={k:v for k,v in Y.items() if k!='acc'}
                    return Y
                stack.enter_context(patch.object(obj,'eval',traced))
            result=M.eval(t,uv[:,0],uv[:,1],True)
        W,K=tensor(result)
        if np.max(abs(W-sampleW))>5e-8:raise ArithmeticError(("Replayed final material arc differs",ix,np.max(abs(W-sampleW))))
        x,b=foot['x'],foot['u']
        Z=M.eval(0.,x,b,True);Q=M.eval(0.,uv[:,0],uv[:,1],True)
        initial_original=tensor(Z)[1];initial_registered=tensor(Q)[1]
        np.savez_compressed(out/f'actual-new-arc-complete-stage-traces-{ix}.npz',names=[r['stage'] for r in records],
                          W=[r['W'] for r in pending],K=[r['K'] for r in pending],N=[r['N'] for r in pending],
                          x=[r['x'] for r in pending],u=[r['u'] for r in pending],final_indices=ids,initial_at_original=tensor(Z)[0],initial_at_registered=tensor(Q)[0])
        entry=dict(index=ix,peak_position=int(pk),records=records,initial_at_original=initial_original[pk].tolist(),
                   initial_at_registered=initial_registered[pk].tolist(),saved_field_error=float(np.max(abs(W-sampleW))))
        cases.append(entry)
        print('REGISTERED_PHYSICAL_STAGE_CURVATURE',json.dumps(dict(index=ix,matched_final_error=entry['saved_field_error'],initial_at_original=entry['initial_at_original'],
                 initial_at_registered=entry['initial_at_registered'],path=[(r['stage'].replace('r939_','').replace('r940_',''),r['k']) for r in records])),flush=True)
    (out/'summary.json').write_text(json.dumps(dict(seconds=time.perf_counter()-start,cases=cases),allow_nan=False))


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_bytes()),Path(sys.argv[2]),Path(sys.argv[3]))

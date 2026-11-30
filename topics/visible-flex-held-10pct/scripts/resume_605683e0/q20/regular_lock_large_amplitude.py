"""Freeze a true high-amplitude regular-pole meridian and retain every complete shoulder, cap and actual metric audit."""
import argparse,json,math,sys
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from regular_large_phase import profile,SOFT
from regular_cap_darboux import METRIC,digest,write
sys.path.insert(0,str(SOFT))
import solve
from regular_joint import solve_step

def literal_physical_warm(cls,port,obj,prior):
    meta=json.loads((prior/'summary.json').read_text())
    raw=prior/'state.npz'
    if not (meta['solver_success'] and digest(raw)==meta['raw_sha256'] and
            meta['config_sha256']==port['parameters']['full_config_sha256']):
        raise ValueError("Unverified complete parent geometry")
    m=meta['modes']
    assert obj.fixed and obj.M>=m and obj.q==meta['requested_q'] and obj.cfg['delta']==meta['peak']
    old=solve.model(cls,port,meta['requested_q'],m,meta['fixed'],meta['reference_peak'],meta['turn_caps'])
    with np.load(raw,allow_pickle=False) as z:
        x,yy,prev,sc=z['x'],z['y'],z['p'],z['pscale']
    par=np.zeros(obj.M);par[0]=math.log(meta['actual_primary']/obj.seed_support_amplitude)
    if np.array_equal(sc[:m-1],obj.pscale[:m-1]):
        par[1:m]=prev[1:m]
    else:
        par[1:m]=prev[1:m]*sc[:m-1]/obj.pscale[:m-1]
    oldf=old.flow(prev[0]);nf=obj.flow(par[0])
    os=old.chart(x,prev[0])[0];ns=obj.chart(x,par[0])[0]
    delta=float(np.max(abs(ns-os)))
    e0=oldf.geo(os,16)['e'];e1=nf.geo(ns,16)['e']
    angle=float(np.max(abs(e0-e1)))
    if delta>5e-15 or angle>5e-15 or nf.cfg['delta']!=oldf.cfg['delta']:
        raise ValueError(f"Different fixed physical mesh: arclength {delta}, material angle {angle}")
    # Both objects use the very same material angle and q, so zero-extension
    # of each native Fourier component is the exact physical representation.
    y=np.zeros((obj.n,len(x)));y[:m+1]=yy[:m+1]
    y[obj.M+1:obj.M+m+1]=yy[m+1:2*m+1];y[obj.iz:obj.iz+m]=yy[2*m+1:]
    assert (obj.M!=m or np.array_equal(y,yy)) and np.isfinite(y).all()
    print('LITERAL-FROZEN',json.dumps(dict(nodes=len(x),source_M=m,target_M=obj.M,
        arclength=delta,material_angle=angle,peak=nf.cfg['delta'],source=digest(raw))),flush=True)
    return x,y,par

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for k in ('source','seed','out'):ap.add_argument('--'+k,type=Path,required=True)
    a=ap.parse_args();w=a.out;w.mkdir();src=a.seed
    meta=json.loads((src/'summary.json').read_text())
    assert meta['solver_success'] and not meta['fixed'] and meta['cap_metric_sha256']==METRIC and meta['modes']==14
    assert meta['axis_support_gap']>.30 and .1500<=meta['requested_q']<.16
    assert digest(src/'state.npz')==meta['raw_sha256'] and digest(src/'physical.npz')==meta['quintic_sha256']
    solve.warm=literal_physical_warm;rows=[]
    for level,deg,nrad,tol in ((14,48,24,2e-7),(16,48,24,1.5e-7),(18,56,28,1e-7),(20,64,32,8e-8)):
        dest=w/f'frozen-{level:03d}'
        o=SimpleNamespace(source=a.source,out=dest,freeze=a.seed,restart=src,
            modes=level,cap_modes=deg,radial=nrad,tol=tol,max_nodes=2200)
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

"""Freeze a true high-amplitude regular-pole meridian and retain every complete shoulder, cap and actual metric audit."""
import argparse,json,sys
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from scipy.interpolate import CubicHermiteSpline
from scipy.optimize import brentq
from regular_large_phase import profile,SOFT
from regular_cap_darboux import METRIC,digest,write
sys.path.insert(0,str(SOFT))
import solve
from regular_joint import solve_step

def physical_break_mesh():
    original=solve.warm
    def remesh(cls,port,obj,prior):
        x,y,p=original(cls,port,obj,prior)
        flow=obj.flow(p[0]);breaks=np.unique(flow.actual_turns.breaks)
        def mapped(v):
            return float(obj.chart(np.array([v]),p[0])[0][0])
        extra=[]
        for v in breaks:
            if v<=0 or v>=flow.end:continue
            u=brentq(lambda t:mapped(t)-v,0.,1.,xtol=5e-15,rtol=1e-15)
            extra.append(u)
        keep=np.ones(len(x),dtype=bool)
        for u in extra:keep&=abs(x-u)>1e-12
        xx=np.unique(np.r_[x[keep],extra]);assert xx[0]==x[0] and xx[-1]==x[-1]
        curve=CubicHermiteSpline(x,y,np.asarray(obj.fun(x,y,p),float),axis=1)
        print('PHYSICAL-BREAKS',json.dumps(dict(original_nodes=len(x),initial_nodes=len(xx),new_fixed_chart_breaks=extra)),flush=True)
        return xx,curve(xx),p
    solve.warm=remesh

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for k in ('source','seed','out'):ap.add_argument('--'+k,type=Path,required=True)
    a=ap.parse_args();w=a.out;w.mkdir();src=a.seed
    meta=json.loads((src/'summary.json').read_text())
    assert meta['solver_success'] and not meta['fixed'] and meta['cap_metric_sha256']==METRIC and meta['modes']==14
    assert meta['axis_support_gap']>.30 and .1500<=meta['requested_q']<.16
    assert digest(src/'state.npz')==meta['raw_sha256'] and digest(src/'physical.npz')==meta['quintic_sha256']
    physical_break_mesh();rows=[]
    for level,deg,nrad,tol in ((14,48,24,2e-7),(16,48,24,1.5e-7),(18,56,28,1e-7),(20,64,32,8e-8)):
        dest=w/f'frozen-{level:03d}'
        o=SimpleNamespace(source=a.source,out=dest,freeze=a.seed,restart=src,
            modes=level,cap_modes=deg,radial=nrad,tol=tol,max_nodes=2200)
        try:solve_step(o)
        except (RuntimeError,ValueError,FloatingPointError,np.linalg.LinAlgError) as err:
            dest.mkdir(exist_ok=True);write(dest/'failure.json',dict(source=digest(src/'state.npz'),exception=repr(err)))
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

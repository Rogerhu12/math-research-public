"""Keep the fixed q120 meridian and collar and measure existing or newly refined full shoulder-plus-pole fields."""
import argparse,json,os,sys
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from regular_cap_darboux import METRIC,digest,write
from regular_cap_join import boundary
from regular_cap_hermite import run as collar

def native_import():
    scripts=Path(__file__).resolve().parents[2]
    sys.path.insert(0,str(scripts/'geometry_605683e0_cone/soft_turns'))
    from audit import read_field,jets
    from regular_joint import solve_step
    return read_field,jets,solve_step

def fixed(meta):
    if not (meta['fixed'] and meta['solver_success'] and meta['peak']==.5570314246834096 and meta['requested_q']==.12):
        raise ValueError('Different meridian, target design, or failed shoulder')
    if meta['cap_metric_sha256']!=METRIC or meta['terminal_kind']!='actual-nonlinear-regular-polar-disk':
        raise ValueError('Missing genuine nonlinear boundary')
def compare(src,j,out):
    meta=json.loads((j/'summary.json').read_text());fixed(meta);read_field,jets,_=native_import()
    _,obj,f,sol=read_field(src,j);M=obj.M;N=4096;end=np.array([sol.x[-1]])
    s=np.unique(np.r_[np.linspace(0,sol.x[-1],241),sol.x,(sol.x[:-1]+sol.x[1:])/2])
    hh=f.height_integral(sol,s,max(384,32*M),6)[-1:]
    X,Xs,Xt,Xss,Xst,Xtt=[v[0] for v in jets(obj,f,sol,end,hh,N,f.basis(N))]
    _,ap,app=f.profile(end);Xr=Xs/ap[0]
    assert abs(app[0])<1e-14 and abs(ap[0]+1/np.sqrt(1+.06395095586840946**2))<1e-14
    actual=dict(theta=2*np.pi*np.arange(N)/N,X=X,Xr=Xr,Xt=Xt,Xrr=(Xss-Xr*app[0])/ap[0]**2,Xrt=Xst/ap[0],Xtt=Xtt)
    response=json.loads((j/'response.json').read_text());cf=j/'cap-field.npz'
    assert digest(cf)==response['cap_field_sha256'] and digest(j/'physical.npz')==meta['quintic_sha256']
    with np.load(cf) as z:
        b=z['b'];H=z['H'];assert z['metric'].item()==METRIC and z['cut'].item()==meta['quintic_sha256']
    hi=-2*np.fft.rfft(X[:,2])/N
    assert np.max(abs(hi[2:2*M+1:2].real-H[1:M+1]))<4e-13
    cap=boundary(b,H,513,N);row,strip=collar(.032,129,1024,cap,actual,b,H,save=True)
    out.mkdir(exist_ok=True,parents=True)
    np.savez_compressed(out/'physical-cut.npz',**actual);np.savez_compressed(out/'cap-rim.npz',**cap)
    np.savez_compressed(out/'actual-patched-strip.npz',**strip)
    result=dict(metric_sha256=METRIC,meridian_peak=meta['peak'],requested_q=meta['requested_q'],actual_primary=meta['actual_primary'],
        nodes=meta['nodes'],modes=M,cap_modes=b.shape[0]-1,cap_radial=b.shape[1],rms=meta['rms'],
        prefix_metric=meta['audit']['metric_l1'],full_cap_Darboux=response['full_darboux_grid_max'],
        original_projected_first_gap=response['all_represented_first_gap'],original_projected_second_gap=response['all_represented_second_gap'],
        field_sha256=meta['raw_sha256'],cap_field_sha256=digest(cf),fixed_width_collar=row,
        corrected_strip_sha256=digest(out/'actual-patched-strip.npz'),cut_sha256=digest(out/'physical-cut.npz'))
    write(out/'fixed-refinement.json',result);print(json.dumps(result),flush=True)
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--source',type=Path,required=True);p.add_argument('--packet',type=Path,required=True);p.add_argument('--out',type=Path,required=True)
    p.add_argument('--refine',type=int,choices=(14,16));p.add_argument('--freeze',type=Path)
    a=p.parse_args()
    if a.refine:
        _,_,solve_step=native_import();f=a.freeze or a.packet;fixed(json.loads((f/'summary.json').read_text()))
        level=a.refine;args=SimpleNamespace(source=a.source,out=a.out,freeze=f,restart=a.packet,modes=level,
            cap_modes=48 if level==14 else 64,radial=24 if level==14 else 32,tol=1e-7 if level==14 else 4e-8,max_nodes=4800)
        solve_step(args);fixed(json.loads((a.out/'summary.json').read_text()))
    else:compare(a.source,a.packet,a.out)
if __name__=='__main__':main()

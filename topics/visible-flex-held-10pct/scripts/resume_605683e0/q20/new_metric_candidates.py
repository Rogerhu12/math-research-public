"""Screen complete low-curvature metrics with no valley edits against a previously measured physical ring."""
import argparse
import base64
import gzip
import hashlib
import json
from pathlib import Path
import subprocess
import sys

import numpy as np
from new_metric_dn import CONFIG, HERE, digest, install_physical, write
from new_metric_cut import true_cut
from background import derive

def direction(directory,port):
    H=np.asarray(port['H'][:24]);m=np.arange(2,49,2)
    d=json.loads((directory/'graph/linear-port.json').read_text())
    g=directory/'graph/graph.json.gz';meridian=directory/'graph/geometry.json'
    assert d['graph_sha256']==digest(g) and d['geometry_sha256']==digest(meridian)
    with gzip.open(g) as f:q=json.load(f)
    unpack=lambda x:np.stack([np.frombuffer(base64.b64decode(v),dtype='<f8') for v in q[x]])
    graph,gains=unpack('graphs'),unpack('gains')
    mu,ri,wi,ro,wo,ratio,raw,piece=np.asarray(json.loads(meridian.read_bytes())).T
    u=np.empty((1153,24));u[0]=H/ro[0]**4
    for n in range(1152):u[n+1]=u[n]/gains[n]
    z=u*graph
    def coeff(r,w,y,pi):
        return np.sqrt(12)*mu[:,None]*pi/(r[:,None]**4*w[:,None]**2)-w[:,None]*m*m*r[:,None]**3*y
    ends=[coeff(ri,wi,u[1:],z[1:]),coeff(ro,wo,u[:-1],z[:-1]*ratio[:,None])]
    assert all(np.isfinite(c).all() for c in ends)
    # Even frequencies imply mirror symmetry about both endpoints of [0,pi/2].
    N=4096;ang=np.pi/2*np.arange(N//4+1)/(N//4);co=np.cos(m[:,None]*ang)
    low=1e300;sample=1e300;worst=None;cell_bounds=np.full(8,np.inf)
    for side,C in enumerate(ends):
        step=64
        for start in range(0,1152,step):
            v=C[start:start+step]@co
            val=v.min(axis=1);ix=v.argmin(axis=1)
            slack=(abs(C[start:start+step])@(m*m))*(np.pi/N)**2/2
            for i in range(len(val)):
                n=start+i;j=int(raw[n]);lb=val[i]-slack[i];low=min(low,lb);cell_bounds[j]=min(cell_bounds[j],lb)
                if val[i]<sample:
                    sample=val[i];wcontrib=C[n]*co[:,ix[i]]
                    worst=dict(stage=n,side=['inner','outer'][side],raw_cell=j,raw_piece=int(piece[n]),
                        radius=float((ri,ro)[side][n]),angle=float(ang[ix[i]]),per_mode=wcontrib.tolist())
    first=np.asarray(d['D'])*H
    src_der=np.asarray(port['Hr'][:24]);gap=first-src_der
    result=dict(cfg_sha256=d['config_sha256'],graph_sha256=d['graph_sha256'],geometry_sha256=d['geometry_sha256'],
        finite_arithmetic='binary64, plus the analytic interpolation remainder for the computed cosine coefficients',
        full_angular_lower_estimate=low,observed_min=sample,worst=worst,per_cell_lower_estimates=cell_bounds.tolist(),
        nominal_guard_crossing=-.99/sample,linear_cut_Hr=first.tolist(),actual_prefix_Hr=src_der.tolist(),
        maximum_slope_gap=float(abs(gap).max()),D=d['D'],physical_stats=d['physical_stats'],cut_sha256=port['cartesian_sha256'])
    write(directory/'direction.json',result);print(json.dumps(result),flush=True)
    return result


def interval(source,config,work):
    from fractions import Fraction as Q
    d=work/'true-integrals';d.mkdir(exist_ok=True);derive(d)
    subprocess.run(['node','--no-use-std-math-pow',d/'dump-cone.mjs',source,config,d/'constants.json'],check=True)
    src=d/'cone-integrals.py';s=src.read_text()
    def rep(old,new):
        nonlocal s
        assert s.count(old)==1
        s=s.replace(old,new)
    rep("cfg['curvatureBound'] == 8","cfg['curvatureBound'] == 2.65")
    rep('chi*abs(w*dz)/(8*E*iv.sqrt(E))',"chi*abs(w*dz)/(q(cfg['curvatureBound'])*E*iv.sqrt(E))")
    rep('Arest = TV/8+radial_rest',"Arest = TV/q(cfg['curvatureBound'])+radial_rest")
    rep('rows = []','outer_need=mp.mpf(0)\nrows = []')
    rep('            vals = [A,B,w*A,w*B]',"""            if n==0 and j==8 and upper(abs(dz))>0:
                # j8 x>=.5 is exactly constant; before .5 the free warp is positive.
                assert lower(chi)>0 and lower(B)>0
                need=(1-chi)*abs(w*dz)/(q(cfg['curvatureBound'])*E*iv.sqrt(E)*B)
                outer_need=max(outer_need,upper(need))
            vals = [A,B,w*A,w*B]""")
    rep('a.out.write_text(json.dumps(result,indent=2)',"""result['outer_lambda_required_upper']=math.nextafter(float(outer_need),math.inf)
a.out.write_text(json.dumps(result,indent=2)""")
    src.write_text(s)
    subprocess.run([sys.executable,src,'--input',d/'constants.json','--out',d/'integrals.json','--cells','16','--panels','128'],check=True)
    result=json.loads((d/'integrals.json').read_text());alpha=Q(result['positive_exact_normalization']['lower_exact'])
    assert alpha>0 and alpha>Q.from_float(result['outer_lambda_required_upper'])
    # The source and deep continuation have the same delta0, eta and exponent as R131.
    # R131's uncapped protected derivative majorant uses a radial lower bound 1/25.
    par=json.loads(config.read_text());a0=Q.from_float(par['rCut'])-Q.from_float(par['width'])
    assert a0>Q(1,25)
    W160=Q(256)*Q(2)**(-280);H160=Q(17)+Q(7,5)*160
    deep=Q(7,2)*Q(15,8)*W160*H160/(Q(1,25)*Q(2)**(-240)/5000)+7*W160/Q(1,25)
    assert deep<Q('.04603') and Q(17,20)*Q(1212,1205)<1
    out=dict(config_sha256=digest(config),normalization=result['positive_exact_normalization'],
             background_height=result['exact_background_height'],all_cells_slope_upper=result['all_cells_slope_upper'],
             outer_lambda_required_upper=result['outer_lambda_required_upper'],deep_curvature_upper='.04603',
             meridional_absolute_curvature_bound='binary64(2.65)',parallel_absolute_curvature_bound='binary64(2.65)',
             scope='Exact-integral rotational background, extended by its flat cap and unchanged conical outer slope. Actual nonzero tail curvature remains separate.')
    write(d/'certificate.json',out);print(json.dumps(out),flush=True)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('source-topic','work','port'):p.add_argument('--'+name,type=Path,required=True)
    p.add_argument('--original',action='store_true');p.add_argument('--cuff',type=float,choices=(.05,.08));a=p.parse_args()
    source=a.source_topic.resolve();work=a.work.resolve();work.mkdir(parents=True,exist_ok=True);port=true_cut(a.port.resolve())
    if a.original:direction(work,port);return
    assert a.cuff in (.05,.08)
    physical=install_physical(source,work)
    for pulse in (.13,.08,.05,.03):
        cfg=json.loads(CONFIG.read_text());cfg.update(width=cfg['rCut']-a.cuff,valleyControls=[0]*160,
            warpWeightLevels=[[1]*5],pulseCaps=[[pulse,.008]])
        trial=work/('pulse-'+str(pulse));trial.mkdir(exist_ok=True);conf=trial/'design.json';write(conf,cfg)
        cmd=['node','--no-use-std-math-pow','--expose-gc','--max-old-space-size=192','--max-semi-space-size=4',
             HERE/'new_metric_graph.mjs',source,conf,trial/'graph',physical,'fresh-low-curvature']
        with (trial/'run.log').open('w') as log:
            out=subprocess.run(cmd,stdout=log,stderr=subprocess.STDOUT)
        if out.returncode:
            detail=(trial/'run.log').read_text()[-1800:];print(json.dumps(dict(cuff=a.cuff,pulse=pulse,native_error=detail)),flush=True)
            if 'curvature redistribution exceeds width' not in detail:raise RuntimeError(detail)
            continue
        result=direction(trial,port)
        try:interval(source,conf,trial)
        except (subprocess.CalledProcessError,AssertionError) as exc:
            write(trial/'interval-failure.json',dict(reason=repr(exc),scope='No continuous background certificate asserted.'))
            print('Continuous integral budget remains open on this finite graph.',flush=True)
        write(work/'selected.json',dict(cuff=a.cuff,pulse=pulse,config_sha256=digest(conf),result=result,
            interval_certified=(trial/'true-integrals/certificate.json').exists()))
        return
    raise ValueError('No positive original radial normalization at any listed pulse')


if __name__=='__main__':main()

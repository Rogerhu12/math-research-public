"""Evaluate the original five-point collocation residual on already computed shoulder Newton fields."""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.integrate import _bvp

import reach10_m3_native_dn as dn
from reach10_m3_soft_shoulder import BASE, G, SCRIPTS, make_model, options, physical_profile


def measure(model, checkpoint, source, tolerance):
    receipt=dn.read(dn.unique(checkpoint,'return.json'))
    row=receipt['complete_original_step']
    state=dn.unique(checkpoint,row['file'])
    if receipt['scientific_source']!=source or dn.hashfile(state)!=row['sha256']:
        raise ValueError('Different original full Newton field or physical continuation')
    with np.load(state,allow_pickle=False) as a:
        x,y,p,scale=(a[k].copy() for k in ('x','y','p','pscale'))
    model.initial(p)
    if y.shape!=(73,len(x)) or len(p)!=24 or not np.array_equal(scale,model.pscale):
        raise ValueError('Different original 73-state or 24-control encoding')
    def fun(xx,yy,pp):
        return np.concatenate([model.fun(xx[i:i+16],yy[:,i:i+16],pp) for i in range(0,len(xx),16)],axis=1)
    h=np.diff(x);mid=x[:-1]+.5*h
    col,ym,f,fm=_bvp.collocation_fun(fun,y,p,x,h)
    rm=1.5*col/h
    sol=_bvp.create_spline(y,f,x,h)
    rms=_bvp.estimate_rms_residuals(fun,sol,x,h,p,rm.copy(),fm)
    offset=.5*h*np.sqrt(3/7)
    def point(t):
        v=fun(t,sol(t),p)
        return ((sol(t,1)-v)/(1+abs(v)))**2
    comp=.5*(32/45*(rm/(1+abs(fm)))**2+49/90*(point(mid+offset)+point(mid-offset)))
    if not np.allclose(np.sqrt(comp.sum(axis=0)),rms,rtol=1e-10,atol=1e-16):
        raise ValueError('The independently separated components differ from the original SciPy return')
    edges=np.unique(np.r_[0,model.chart_breaks,1])
    physical=model.chart(mid,p[0])[0];worst=[]
    for i in np.argsort(rms)[-10:][::-1]:
        mode=int(np.argmax(comp[:,i]));j=int(np.argmin(abs(mid[i]-edges)))
        worst.append(dict(i=int(i),interval=x[i:i+2].tolist(),s=float(physical[i]),rms=float(rms[i]),
                          largest_state=mode,largest_component_share=float(comp[mode,i]/rms[i]**2),
                          closest_original_chart_edge=float(edges[j]),distance_in_cell_widths=float(abs(mid[i]-edges[j])/h[i])))
    add1=(rms>tolerance)&(rms<100*tolerance);add2=rms>=100*tolerance
    return dict(field=row['sha256'],nodes=len(x),p0=float(p[0]),rms_max=float(rms.max()),
                insert_one=int(add1.sum()),insert_two=int(add2.sum()),next_nodes=len(x)+int(add1.sum()+2*add2.sum()),
                worst=worst,largest_total_components=np.argsort(comp.sum(axis=1))[-6:][::-1].tolist())


def main(a):
    root=dn.unique(a.joint,'run.json').parent;prior=dn.read(root/'run.json')
    init=dn.unique(a.initial,'return.json');one=dn.read(init)
    source=one['source'];profile=init.parent/BASE.name;cfg=dn.read(profile)
    if (prior['raw_return']['sha256']!='7cc6e08ad0c560ab023264de49885d6be66b64911b46b84408d30de7f172fe3d' or
            source['outward_length_ratio']!='65/64' or source['G']!=G or cfg!=physical_profile(1040)
            or source['profile_sha256']!=dn.hashfile(profile)):
        raise ValueError('Expected the area-preserving 65/64 outward shoulder and its actual complete predecessor')
    files={'source-topic':a.physics/'multistage-source',
           'short-bridge':a.physics/'runtime-source/bundle/topics/visible-flex-larger-amplitude/computations/root_short_bridge.py',
           'profile':root/BASE.name,'chart':root/'resonant-reference-chart.json','port':root/'regular-port.json',
           'core-module':SCRIPTS/'resume_f9f458c8_gauge/material_support_factory.py','core-config':root/'core.json'}
    old=make_model(options(files,prior));cut=dn.read(files['port'])
    cut['cut']=dict(cut['cut'],_prefix_bridge=cfg['prefix_bridge']);cut['_sha256']=dn.hashfile(files['port'])
    model=type(old)(cfg,cut,prior['gauge_q'],prior['modes'],prior['angular'],False,prior['warp_reference'])
    model.bcweights=old.bcweights.copy()
    tol=prior['gates']['tol'];rows=[]
    for cp in a.checkpoint:
        result=measure(model,cp,source,tol);rows.append(result)
        print(json.dumps(dict(event='original_mesh_error',**{k:v for k,v in result.items() if k!='worst'},worst=result['worst'][:3])),flush=True)
    a.out.mkdir();dn.dump(a.out/'original-mesh-errors.json',dict(source=source,tolerance=tol,rows=rows))


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('joint','initial','physics','out'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--checkpoint',nargs='+',type=Path,required=True)
    main(p.parse_args())

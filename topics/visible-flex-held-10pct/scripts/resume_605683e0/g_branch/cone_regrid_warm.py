"""Generate the actual Cartesian R130 warm state directly on its three-way-refined material mesh."""
import inspect
import json
from pathlib import Path

import numpy as np
from scipy.integrate import _bvp as bvp

from resume import digest,once


def install():
    import recut_prefix
    code=inspect.getsource(recut_prefix.warm)
    marker='    ss,_ = obj.chart(x,par[0])'
    code=once(code,marker,"""    from scipy.integrate._bvp import modify_mesh
    parent_x=x
    x=modify_mesh(parent_x,np.array([],dtype=int),np.arange(len(parent_x)-1))
"""+marker)
    env=dict(recut_prefix.__dict__)
    exec(compile(code,recut_prefix.__file__+':three-way-mesh','exec'),env)
    recut_prefix.warm=env['warm']


def preflight(obj,x,y,p,out):
    h=np.diff(x);f=obj.flow(p[0]);minima=[]
    def fun(xx,yy,pp):
        pieces=[];bounds=[]
        for i in range(0,len(xx),16):
            k=slice(i,i+16);ss,_=obj.chart(xx[k],pp[0])
            bounds.append(float(np.min(f.frame(ss,obj.q*yy[:,k])['margin'])))
            pieces.append(obj.fun(xx[k],yy[:,k],pp))
        minima.append(min(bounds))
        return np.concatenate(pieces,axis=1)
    cr,_,fv,fm=bvp.collocation_fun(fun,y,p,x,h)
    spline=bvp.create_spline(y,fv,x,h)
    rms=bvp.estimate_rms_residuals(fun,spline,x,h,p,1.5*cr/h,fm)
    if len(minima)!=4 or min(minima)<=0 or not np.isfinite(rms).all():
        raise ValueError('Incomplete original node, Lobatto and two Gauss domain checks')
    dest=Path(out);file=dest/'direct-warm-full.npz'
    np.savez_compressed(file,x=x,y=y,p=p,rms=rms)
    result=dict(event='actual_refined_cartesian_initializer',nodes=len(x),states=y.shape[0],parameters=len(p),
        margins=dict(zip(['nodes','Lobatto_midpoints','positive_Gauss','negative_Gauss'],minima)),
        original_max_rms=float(max(rms)),source='direct physical warm evaluated independently at every new node',
        file=file.name,sha256=digest(file))
    (dest/'direct-warm-report.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result),flush=True)

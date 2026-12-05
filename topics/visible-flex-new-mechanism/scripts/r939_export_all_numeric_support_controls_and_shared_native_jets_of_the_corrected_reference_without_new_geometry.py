"""Export support arrays from a previously constructed shared spindle. No physical evaluation is performed."""
import json
import inspect
from pathlib import Path
import numpy as np


def dump(obj,out):
    w=obj.support;inner=w.inner;release=w.support.__self__;shoulder=obj.shoulder
    arrays={};meta={}
    def values(prefix,thing,names):
        for key in names:
            v=getattr(thing,key,None)
            if isinstance(v,(str,int,float,bool,np.generic)):
                meta[prefix+key]=v.item() if isinstance(v,np.generic) else v
            elif isinstance(v,(list,tuple,np.ndarray)):
                try:a=np.asarray(v)
                except (TypeError,ValueError):
                    meta[prefix+key+"_type"]=type(v).__name__
                    continue
                if a.dtype.kind in "fiub":arrays[prefix+key]=a
            elif v is not None:meta[prefix+key+"_type"]=type(v).__name__
    values("native_",shoulder,("grid","rad","first","nodes"))
    values("normalized_",inner,("weights","knots","width","rk","stops","nseg","d","fade","raw_breaks"))
    values("meridian_base_",inner.base,("raw_breaks","smooth","width","knots","z","stops","nseg","extra"))
    values("domain_",w.p,("lo","hi","lower_material","reserve","r","left","right"))
    values("release_",release,("weights",))
    meta["released_options"]=release.op
    arrays["area_shape_coeff"]=np.asarray(w.delta)
    for j,pr in enumerate(inner.profiles):
        pre=f"profile_{j}_";meta[pre+"type"]=type(pr).__name__;values(pre,pr,tuple(vars(pr)))
    for j,frozen in enumerate(inner.freeze):
        pre=f"normalized_frozen_{j}_";meta[pre+"type"]=type(frozen).__name__;values(pre,frozen,("axes","height","ok_size","rhomin"))
        poly=frozen.poly;values(pre+"poly_",poly,("grid","nodes","x","c","period","axes","y"))
    for j,arm in enumerate(release.arms):
        pre=f"released_arm_{j}_";values(pre,arm,("d","fade","width"))
        f=arm.freeze[0];values(pre,f,("axes","height","ok_size","rhomin"));values(pre+"poly_",f.poly,("grid","nodes","x","c"))
    for label,thing in (("world",w),("normalized",inner),("released",release),("meridian",inner.base)):
        classes=type(thing).__mro__
        meta[label+"_mro"]=[c.__module__+"."+c.__name__ for c in classes]
        for key in ("delta","weights","support","components","columns"):
            owner=next((c for c in classes if key in vars(c)),None)
            if owner is not None:
                meta[label+"_"+key+"_owner"]=owner.__module__+"."+owner.__name__
                definition=vars(owner)[key]
                if key=="delta" and isinstance(definition,property):
                    for method in ("fget","fset"):
                        part=getattr(definition,method)
                        if part:meta[label+"_delta_"+method+"_source"]=inspect.getsource(part)
        for key in ("weights","knots","rk","ac","extra","means","breaks"):
            values(label+"_",thing,(key,))
    J=shoulder.nodes[0]
    parity=[np.asarray(J[:,:,0,2]),np.asarray(J[:,:,1,:2]),np.asarray(J[:,:,2,2])]
    meta["waist_forbidden_component_nonzero_counts_by_all_angular_orders"]=[int(np.count_nonzero(a)) for a in parity]
    meta["angular_donor_periods"]={k:[float(v[0]),float(v[-1])] for k,v in arrays.items() if k.endswith("grid") and v.ndim==1}
    meta["actual_classes"]={k:type(a).__name__ for k,a in (("w",w),("inner",inner),("release",release),("meridian",inner.base),
                                                          ("radial_donor",w.p.raw.left),("polar_donor",w.p.raw.right))}
    out=Path(out);np.savez_compressed(out/"shared-initial-complete-support-targets-and-native-nodal-jets.npz",**arrays)
    (out/"shared-initial-complete-support-targets-and-native-nodal-jets.json").write_text(json.dumps(meta,indent=2,default=lambda v:v.tolist() if isinstance(v,np.ndarray) else v.item()))
    return {k:meta[k] for k in ("actual_classes","waist_forbidden_component_nonzero_counts_by_all_angular_orders","angular_donor_periods")}

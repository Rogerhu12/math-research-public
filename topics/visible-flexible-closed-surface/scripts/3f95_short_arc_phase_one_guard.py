#!/usr/bin/env python3
"""Identify sampled immutable endpoint failures and retain the best genuine restoration witness."""
import numpy as np


def physical_values(band,geo,fields,t,u):
    class Trace:
        shape=(len(t),len(u))
        def jets(self,x,keys):
            return [fields[k] for k in keys]
    # Isolate a degenerate true area before forming unit normals or directions.
    area=np.linalg.norm(np.cross(fields[1,0],fields[0,1]),axis=-1)
    if not np.isfinite(area).all() or (area<=0).any():
        return {"negative_area":(-area,-geo.LIMITS["area"])}
    xyz,_,_,_,dirs=band.arrays(Trace(),None,np.ones((len(t),2)))
    return {name:(v,bound) for name,v,bound,_ in geo.geometry_rows(xyz,dirs,geo.LIMITS)}


def witness(name,value,bound,t,u,grid):
    excess=(value-bound)/max(abs(bound),1e-15)
    if not np.isfinite(excess).all():
        i,j=np.argwhere(~np.isfinite(excess))[0]
        return dict(criterion=name,grid=grid,t=float(t[i]),u=float(u[j]),signed_value=None,
                    signed_bound=float(bound),relative_violation=None,nonfinite=True)
    i,j=np.unravel_index(np.argmax(excess),value.shape)
    return dict(criterion=name,grid=grid,t=float(t[i]),u=float(u[j]),signed_value=float(value[i,j]),
                signed_bound=float(bound),relative_violation=float(max(0.,excess[i,j])))


def rank(row):
    return np.inf if row.get("nonfinite") else row["relative_violation"]


def worst_field(band,geo,models,x):
    rows=[]
    for label,m in zip(("training","common"),models):
        keys=geo.KEYS
        f={k:y.reshape(*m.shape,3) for k,y in zip(keys,m.jets(x,keys))}
        for name,(v,bound) in physical_values(band,geo,f,m.t,m.u).items():
            rows.append(witness(name,v,bound,m.t,m.u,label))
    return max(rows,key=rank)


def immutable(stage,d,band,geo):
    """Require the derivatives to vanish in the actual trial basis before excluding a stage."""
    failures=[];discrepancy=0.;keys=geo.KEYS
    for label,m in zip(("training","common"),(stage.train,stage.common)):
        ids=np.flatnonzero((m.t==0)|(m.t==1))
        if len(ids)!=2 or not np.array_equal(m.t[ids],[0.,1.]):
            raise ValueError("Both literal port circles are required for a restoration stage")
        for key in keys:
            if np.any(m.factors[key][0][ids]!=0.):
                # A caller using a movable endpoint now has a different model.
                return None
        t,u=m.t[ids],m.u
        left=stage.ports.left(u)
        right=stage.ports.right(d[0],d[1],d[2],u)
        direct={k:np.stack((left[k],right[k])) for k in keys}
        applied={k:m.base[k].reshape(*m.shape,3)[ids] for k in keys}
        diff=max(float(np.linalg.norm(direct[k]-applied[k],axis=-1).max()) for k in keys)
        discrepancy=max(discrepancy,diff)
        if not np.isfinite(diff) or diff>2e-9:
            raise ArithmeticError(("The actual physical port and the clamped Hermite endpoint disagree",label,diff))
        a=physical_values(band,geo,direct,t,u);b=physical_values(band,geo,applied,t,u)
        for name in a.keys()&b.keys():
            v,limit=a[name];w,other=b[name]
            if limit!=other:raise ArithmeticError("Endpoint and actual trial geometry limits differ")
            # Reject only when both actual PVA and the field's immutable
            # numerical endpoint fail the existing gate at the same point.
            combo=np.minimum(v,w)
            bad=(combo>limit)|(~np.isfinite(v)&~np.isfinite(w))
            if not np.any(bad):continue
            v0=np.where(bad,combo,limit)
            r=witness(name,v0,limit,t,u,label)
            i=int(np.argmin(abs(t-r["t"])));j=int(np.argmin(abs(u-r["u"])))
            r.update(direct_value=float(v[i,j]) if np.isfinite(v[i,j]) else None,
                     field_value=float(w[i,j]) if np.isfinite(w[i,j]) else None)
            failures.append(r)
    if not failures:return None
    return dict(worst=max(failures,key=rank),sampled_failures=failures,
                endpoint_six_jet_difference=discrepancy)


def self_test(band,geo):
    from types import SimpleNamespace
    u=np.array([0.,.002,.007]);t=np.array([0.,1.]);d=(1.,1.,0.,.25)
    def local(radius,height):
        z=np.zeros((3,3,len(u),3));phi=u/radius
        co,si=np.cos(phi),np.sin(phi)
        z[0,0]=np.column_stack((1-radius+radius*co,radius*si,np.full(len(u),height)))
        z[1,0,:,2]=1
        z[0,1]=np.column_stack((-si,co,np.zeros(len(u))))
        z[0,2]=np.column_stack((-co/radius,-si/radius,np.zeros(len(u))))
        return z
    def fixture(radius):
        l,r=local(radius,.2),local(radius,.45)
        port=SimpleNamespace(left=lambda angles:l,right=lambda end,scale,height,angles:r)
        source={k:np.stack((l[k],r[k])).reshape(-1,3) for k in geo.KEYS}
        m=SimpleNamespace(t=t,u=u,shape=(2,len(u)),base=source,
             factors={k:(np.zeros((2,1)),None) for k in geo.KEYS},
             jets=lambda x,keys:[source[k] for k in keys])
        return SimpleNamespace(train=m,common=m,ports=port)
    ok=fixture(.5)
    if immutable(ok,d,band,geo) is not None:raise AssertionError("Feasible physical ports were rejected")
    bad=fixture(.10);at=immutable(bad,d,band,geo)
    if at is None or at["worst"]["criterion"] not in ("abs_k0","abs_k1") or abs(at["worst"]["signed_value"]-10)>1e-11:
        raise AssertionError(("A genuine unmovable cylinder curvature was lost",at))
    site=worst_field(band,geo,(bad.train,bad.common),None)
    if abs(site["signed_value"]-10)>1e-11:raise AssertionError(site)
    bad.train.factors[2,0][0][0,0]=1.
    if immutable(bad,d,band,geo) is not None:raise AssertionError("Wrongly excluded a movable endpoint")
    return dict(feasible_accepted=True,failed_signed_curvature=at["worst"]["signed_value"],
                true_failed_site=site,movable_endpoint_remains_available=True)


if __name__=="__main__":
    import importlib.util
    import json
    from pathlib import Path
    def load(name):
        path=Path(__file__).resolve().parent/(name+".py")
        spec=importlib.util.spec_from_file_location(name,path)
        value=importlib.util.module_from_spec(spec);spec.loader.exec_module(value)
        return value
    print(json.dumps(self_test(load("3f95_short_banded_bridge"),load("3f95_short_geometry_projection")),
                     allow_nan=False))

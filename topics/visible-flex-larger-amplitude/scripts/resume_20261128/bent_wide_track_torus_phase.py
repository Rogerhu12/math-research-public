"""R803 whole torus, initial metric frozen at t=0, three independent continuations."""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import sys
import time
import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"resume_20261126"))
import bent_wide_track_torus_fields as fld
import bent_wide_track_torus_system as sysfit
import r803_wide_dent_closed_track_torus as ref


def digest(data):return hashlib.sha256(data).hexdigest()


def arrhash(x):
    return digest(np.ascontiguousarray(x,dtype='<f8').tobytes())


def write(path,obj):
    raw=(json.dumps(obj,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
    path.parent.mkdir(parents=True,exist_ok=True)
    tmp=path.with_suffix('.part')
    tmp.write_bytes(raw)
    os.replace(tmp,path)
    return dict(path=path.name,bytes=len(raw),sha256=digest(raw))


def canon(obj):
    return digest(json.dumps(obj,sort_keys=True,separators=(',',':')).encode())


def lift(old,oldspec,new):
    oldkeys=fld.keys(oldspec['s_modes'],oldspec['v_modes'])
    keys=fld.keys(new['s_modes'],new['v_modes'])
    index={k:i for i,k in enumerate(keys)}
    result=np.zeros((len(old),len(keys),3))
    for j,k in enumerate(oldkeys):result[:,index[k]]=old[:,j]
    return result


def interp(times,z,t):
    if t<=times[0]:return z[0]
    if t>=times[-1]:return z[-1]
    i=np.searchsorted(times,t,side='right')-1
    a=(t-times[i])/(times[i+1]-times[i])
    return (1-a)*z[i]+a*z[i+1]


def folded_seed(ns,nv,seed,amp,family):
    keys=fld.keys(ns,nv)
    rng=np.random.default_rng(seed)
    z=np.array([rng.normal(size=3)*amp/(1+m+k)**2 for m,k,_,_ in keys])
    if family=='mirror':
        for i,(_,_,odd,_) in enumerate(keys):
            z[i]*=np.array([1-odd,odd,1-odd])
    return z


def evaluate(times,z,family,spec):
    n,m=spec['verify'];s,v=sysfit.grid(n,m,.719)
    stamps=np.linspace(0,np.pi/2,spec['time_verify'])
    maxima={};per=[]
    for t in stamps:
        x=interp(times,z,t)
        res=sysfit.metrics(s,v,float(t),x,family,spec)
        per.append([float(t),res['gram'][0],res['curvature'][0],res['area'][0],
                    res['min_world_x'],res['length_root_max'],res['inverse_root_max'],
                    res['inverse_panel_min']])
        for k,val in res.items():
            if not isinstance(val,list):continue
            if k not in maxima or (val[0]<maxima[k][0] if k in
                     ('area','meridian_curvature_numerator') else val[0]>maxima[k][0]):
                maxima[k]=val
    return maxima,per


def main():
    p=argparse.ArgumentParser()
    for opt in ('params','geometry-source','export-source','out'):p.add_argument('--'+opt,required=True)
    args=p.parse_args()
    out=Path(args.out);out.mkdir(parents=True,exist_ok=True)
    prm=json.loads(Path(args.params).read_text())
    exspec=importlib.util.spec_from_file_location('torus_surface_export',args.export_source)
    ex=importlib.util.module_from_spec(exspec);exspec.loader.exec_module(ex)
    import closed_body_mesh_terminal as mesh
    import closed_body_mesh_geometry as geom
    import r740_rolled_disk_seed as integration
    paths=[Path(__file__),Path(fld.__file__),Path(sysfit.__file__),Path(args.params),
           Path(args.geometry_source),Path(args.export_source),Path(mesh.__file__),
           Path(geom.__file__),Path(integration.__file__)]
    if Path(args.geometry_source).resolve()!=Path(ref.__file__).resolve():
        raise ValueError('geometry-source does not name the imported complete R803 field')
    ids={f.name:dict(bytes=len(f.read_bytes()),sha256=digest(f.read_bytes())) for f in paths}
    source=canon(ids)
    summary={'mechanism':prm['mechanism'],'sources':ids,'frozen_target_sha256':canon(
             [ids[Path(args.geometry_source).name],ids[integration.__name__+'.py'],24,
              fld.PER,'R803 true initial complete metric independent of design and stage']),
             'stages':[],'terminals':{},'numerics':prm['numerics']}
    def save():write(out/'summary.json',summary)
    def notify(obj):print(json.dumps(obj,sort_keys=True,separators=(',',':'),allow_nan=False),flush=True)
    save()
    best={};last={};families=prm['families']
    schedule=[(family,j,0) for family in families for j in range(3)]
    schedule+=[(family,None,level) for level in (1,2,3) for family in families]
    for i,(family,choice,level) in enumerate(schedule):
        start=time.time()
        if level==0:
            design=prm['starts'][choice]
            parent=None
        else:
            parent=best[family] if level==1 else last[family]
            design=parent['design']
        spec=prm['levels'][level]
        ns,nv=spec['s_modes'],spec['v_modes']
        times=np.linspace(0,np.pi/2,spec['intervals']+1)
        z=np.zeros((len(times),len(fld.keys(ns,nv)),3))
        if parent is not None:
            extended=lift(parent['z'],parent['spec'],spec)
            z=np.stack([interp(parent['times'],extended,t) for t in times])
        else:
            seed=folded_seed(ns,nv,design['seed'],design['amplitude'],family)
            z+=np.sin(times)[:,None,None]**2*seed[None,:,:]
        z[0]=0.
        history=[];summ=[]
        phase_index=0
        try:
            for kk,t in enumerate(times[1:],1):
                phase_index=kk
                def progress(raw):
                    notify(dict(stage=i,level=level,design=design['name'],family=family,knot=kk,**raw))
                new,hist=sysfit.train(z[kk],float(t),family,spec,design['weights'],
                                      spec['iterations_per_block'],progress)
                z[kk]=new
                history.append(dict(knot=kk,blocks=hist))
            mx,per=evaluate(times,z,family,spec)
            score=(mx['gram'][0]+.18*max(0.,sysfit.RADIUS*mx['curvature'][0]-1.)+
                   1.5*max(0.,.65-mx['area'][0]))
            status='complete'
            error=None
        except (ValueError,FloatingPointError,ArithmeticError) as exc:
            # Preserve this attempted point, including the last successful knot.
            # Sibling starts continue independently and the terminal must name
            # the actually available field and all failed measurements.
            error={'class':type(exc).__name__,'message':str(exc),'at_knot':phase_index}
            status='numerical_failure';score=1.e10
            mx={};per=[]
        ident={'source_set':source,'target':summary['frozen_target_sha256'],'family':family,
               'design':design,'spec':spec,'point_words':arrhash(z),'times_words':arrhash(times)}
        point=canon(ident)
        npz=out/('stage-%02d-field.npz'%i)
        np.savez(npz,coefficients=z,phase_knots=times)
        report=dict(stage=i,family=family,design=design['name'],level=level,status=status,
            error=error,score=score,closed_point_sha256=point,point_shape=list(z.shape),
            point_sha256=arrhash(z),field_npz_bytes=npz.stat().st_size,
            field_npz_sha256=digest(npz.read_bytes()),phase_knots=times.tolist(),
            elapsed_seconds=time.time()-start,history=history,extrema=mx,
            phase_rows=per,phase_columns=['t','max_relative_Gram','max_abs_principal_K',
            'min_relative_area','min_world_X','max_length_root','max_inverse_root','min_panel_margin'],
            identity=ident,parent=None if parent is None else parent['point'])
        report_id=write(out/('stage-%02d-return.json'%i),report)
        summary['stages'].append({k:report[k] for k in ('stage','family','design','level','status',
                'error','score','closed_point_sha256','point_sha256','point_shape','extrema','parent')})
        summary['stages'][-1]['report']=report_id
        save();notify(summary['stages'][-1])
        cur=dict(z=z,times=times,spec=spec,design=design,point=point,score=score)
        if level==0 and (family not in best or score<best[family]['score']):best[family]=cur
        last[family]=cur
    def initial(s,v):
        s,v=np.broadcast_arrays(s,v)
        unique,ix=np.unique(s.ravel(),return_inverse=True)
        f=fld.frames(unique,0.)[ix]
        tr=np.column_stack((f[:,3],f[:,4],np.zeros(len(f))))
        no=np.column_stack((f[:,4],-f[:,3],np.zeros(len(f))))
        ez=np.array([0.,0.,1.]);co=np.cos(v.ravel())[:,None];si=np.sin(v.ravel())[:,None]
        radial=co*no+si*ez;k=f[:,5,None];ks=f[:,6,None]
        mul=1+ref.A*k*co
        curve=np.column_stack((f[:,1],f[:,2],np.zeros(len(f))))
        return np.stack((curve+ref.A*radial,mul*tr,ref.A*(-si*no+co*ez),
               ref.A*ks*co*tr-mul*k*no,-ref.A*k*si*tr,-ref.A*radial),axis=1).reshape(s.shape+(6,3))
    mesh_times=np.linspace(0,np.pi/2,7)
    stamps=np.unique(np.r_[np.linspace(0,np.pi/2,65),mesh_times])
    for family in families:
        cur=last[family];spec=cur['spec']
        sub=out if family==families[0] else out/family
        sub.mkdir(exist_ok=True)
        def f(s,v,t):
            if t==0.:return initial(s,v)
            return fld.eval_jet(s,v,t,interp(cur['times'],cur['z'],t),family,
                spec['s_modes'],spec['v_modes'],spec['panels'],spec['quad'])
        extra=[.0,.248,fld.PER-.248]
        for t in (0.,np.pi/4,np.pi/2):
            extra.extend(ref.table(t,24)[1][:-1,2].tolist())
        result=ex.export_final(sub,cur['point'],stamps,fld.PER,2*np.pi,f,
                   target_evaluator=initial,mesh_times=mesh_times,profile_extra=extra,
                   section_extra=[0.,np.pi/2,np.pi-.10,np.pi,np.pi+.10,3*np.pi/2],
                   orientation=1,progress=lambda d:notify({'terminal':family,'measurement':d}))
        meta=write(sub/'closed-geometry-index.json',result)
        summary['terminals'][family]=dict(index=meta,point=cur['point'],
                              finite_extrema=result.get('finite_extrema'),phases=len(stamps),
                              returned=result.get('completed_phases'),errors=result.get('errors'))
        save()
    summary['finished']=True
    save();notify({'finished':True,'elapsed_stages':len(schedule),'terminal_families':list(families)})


if __name__=='__main__':main()

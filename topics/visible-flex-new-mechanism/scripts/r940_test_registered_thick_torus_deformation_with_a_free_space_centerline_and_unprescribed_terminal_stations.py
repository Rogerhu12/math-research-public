"""Jointly change physical centerlines, cross sections, canonical shifts and both endpoint bodies."""
import importlib.util
import json
import sys
from pathlib import Path

import numpy as np
from scipy.spatial.distance import cdist

cfg=json.loads(Path(sys.argv[1]).read_text())
out=Path(sys.argv[2])
out.mkdir(parents=True,exist_ok=True)
spec=importlib.util.spec_from_file_location("harmonic",cfg['harmonic_source'])
H=importlib.util.module_from_spec(spec);spec.loader.exec_module(H)
old_physical=H.physical
nr=H.MODES
# cos/sin u,2u,3u alter the core in three moving frame directions.
# The transverse cosine/sine modes change the off-plane direction of cross sections.
core_modes=[(k,c,ax) for k in [1,2,3] for c in [False,True] for ax in [0,1,2]]
twist_modes=[(k,c) for k in [1,2] for c in [False,True]]
ng=nr+len(core_modes)+len(twist_modes)
width=ng+2

def physical(p,z,b=0.,pre=None):
    x,xu,xv=old_physical(p,z[:nr],0.,pre)
    if len(z)>nr:
        u,v=p[...,0],p[...,1]
        er=np.stack([np.cos(u),np.sin(u),0*u],axis=-1)
        et=np.stack([-np.sin(u),np.cos(u),0*u],axis=-1)
        ez=np.broadcast_to(H.EZ,er.shape)
        frames=[er,et,ez]; derivatives=[et,-er,0*ez]
        for amp,(k,sine,ax) in zip(z[nr:nr+len(core_modes)],core_modes):
            if amp==0: continue
            h=np.sin(k*u) if sine else np.cos(k*u)
            hu=k*np.cos(k*u) if sine else -k*np.sin(k*u)
            x+=amp*h[...,None]*frames[ax]
            xu+=amp*(hu[...,None]*frames[ax]+h[...,None]*derivatives[ax])
        for amp,(k,sine) in zip(z[nr+len(core_modes):],twist_modes):
            if amp==0: continue
            h=np.sin(k*u) if sine else np.cos(k*u)
            hu=k*np.cos(k*u) if sine else -k*np.sin(k*u)
            f=amp*np.sin(v)*h
            x+=f[...,None]*et
            xu+=amp*(np.sin(v)*hu)[...,None]*et-f[...,None]*er
            xv+=amp*(np.cos(v)*h)[...,None]*et
    if b:
        e=np.array([.6,.48,.64])
        d=1-2*b*np.sum(x*e,axis=-1)+b*b*np.sum(x*x,axis=-1)
        y=(x-b*np.sum(x*x,axis=-1)[...,None]*e)/d[...,None]
        def deriv(v):
            dot=np.sum(x*v,axis=-1)
            return (v-2*b*dot[...,None]*e-y*(-2*b*np.sum(v*e,axis=-1)+2*b*b*dot)[...,None])/d[...,None]
        return y,deriv(xu),deriv(xv)
    return x,xu,xv
H.physical=physical


def regularity(row,t,n,strict=False):
    z=row[:ng];p=H.grid(n)
    x,xu,xv=physical(p,z,.018*t)
    scale=(H.AREA/H.area(z,.018*t,36))**.5
    x,xu,xv=scale*x,scale*xu,scale*xv
    cross=np.cross(xu,xv)
    dn=np.linalg.norm(cross,axis=-1)
    N=cross/dn[...,None]
    g=H.symmetric(H.gram(xu,xv))
    b=H.symmetric(np.stack([np.sum(N*H.spectral(xu,0),axis=-1),np.sum(N*H.spectral(xu,1),axis=-1),
                            np.sum(N*H.spectral(xv,1),axis=-1)],axis=-1))
    Li=np.linalg.inv(np.linalg.cholesky(g))
    k=np.linalg.eigvalsh(Li@b@np.swapaxes(Li,-1,-2))
    est=2*np.linalg.norm(x-x.mean(axis=(0,1)),axis=-1).max()
    result=dict(max_curvature=abs(k).max(),enclosing_diameter=est,min_area_density=dn.min(),
                volume=np.mean(np.sum(x*cross,axis=-1))*H.TAU**2/3)
    if strict:
        a=x.reshape(-1,3);normal=N.reshape(-1,3);r=cfg['normal_radius']
        result['sample_diameter']=cdist(a,a).max()
        result['ball_gap']=(cdist(a+r*normal,a-r*normal)-2*r).min()
    load=np.r_[5*np.maximum(abs(k)-3.04,0).ravel()/n,4*np.maximum(.26-dn,0).ravel()/n,
               3*max(0,est-3.07) if t==0 else 0]
    return result,load


def observe(mesh,row,t,eta,anchor):
    mark=mesh.solve(row[:ng])
    z=row[:ng]; beta=t*np.array(cfg['initial_harmonic_translation'])+t*row[ng:]
    p=mark.invert(eta+beta)
    q=mark.invert(anchor+beta)
    x,xu,xv=physical(p,z,.018*t)
    sc=(H.AREA/H.area(z,.018*t,40))**.5
    J=np.linalg.inv(np.eye(2)+mark.sample(p,True))
    g=np.swapaxes(J,-1,-2)@H.symmetric(H.gram(xu,xv))@J*sc**2
    dens=np.sqrt(np.linalg.det(g))
    c=mark.cap
    geom,pen=regularity(row,t,cfg['work_geometry'])
    return dict(log=np.log(dens),metric=g,X=x*sc,capacity=c,mark=physical(q,z,.018*t)[0]*sc,
                geom=geom,pen=pen,preimage=p,shift=beta)

def features(v):
    c=v['capacity']
    return np.r_[v['log'].ravel()/np.sqrt(v['log'].size),1.6*np.log(c[0,0]/c[1,1]),3.2*c[0,1]]


def chord(v):
    return np.linalg.norm(v['mark'][0]-v['mark'][1])


def residual(obs,z):
    arr=[features(v) for v in obs]
    mean=np.mean(arr,axis=0)
    D=obs[0]['geom']['enclosing_diameter']
    gap=(chord(obs[-1])-chord(obs[0]))/2
    return np.r_[np.concatenate([v-mean for v in arr]),np.concatenate([v['pen'] for v in obs]),
                 6*max(0,.305*D-gap),.018*z.ravel(),.025*np.diff(z,axis=0).ravel()]


def search():
    mesh=H.Mesh(cfg['work_harmonic'])
    eta=H.grid(cfg['work_material'],.183)
    times=np.array(cfg['fit_times'])
    z=np.zeros((len(times),width))
    # These physical geometries have no prescribed recipient points or nested terminal mirror.
    z[:,0]=.011*(1-.7*times)
    z[:,4]=.005*(1+.4*times)
    for i,t in enumerate(times):
        z[i,nr+core_modes.index((2,True,2))]=.034*(1+.3*t)
        z[i,nr+core_modes.index((3,False,2))]=.016*(1-.5*t)
        z[i,nr+core_modes.index((2,False,0))]=-.021*(1-t)
        z[i,nr+len(core_modes)+2]=.014*(1+.3*t)
    anchor=np.array([[0.,np.pi],[np.pi,np.pi]])
    weights=np.r_[np.full(nr,.014),np.full(len(core_modes),.032),np.full(len(twist_modes),.015),[.3,.3]]
    history=[]
    def observations(mesh,z,eta):
        return [observe(mesh,row,t,eta,anchor) for row,t in zip(z,times)]
    for j in range(cfg['iterations']+1):
        obs=observations(mesh,z,eta); rr=residual(obs,z)
        summary=dict(iteration=j,objective=rr@rr/2,initial_chord=chord(obs[0]),terminal_chord=chord(obs[-1]),
                     marker_lower=(chord(obs[-1])-chord(obs[0]))/2,
                     sampled_metric=max(abs(H.relative(v['metric'],obs[0]['metric'])).max() for v in obs),
                     sampled_curvature=max(v['geom']['max_curvature'] for v in obs))
        history.append(summary);print(summary,flush=True)
        H.output(out/'free-core-history.json',history)
        np.save(out/'free-core-physical-coefficients.npy',z)
        if j==cfg['iterations']:break
        cols=[]
        for i,(row,t) in enumerate(zip(z,times)):
            for k in range(width):
                if i==0 and k>=ng:
                    cols.append(np.zeros_like(rr));continue
                h=3e-5*weights[k];y=row.copy();y[k]+=h
                probes=obs.copy();probes[i]=observe(mesh,y,t,eta,anchor)
                zz=z.copy();zz[i,k]+=h
                cols.append((residual(probes,zz)-rr)*weights[k]/h)
        J=np.stack(cols,axis=1)
        dz=-np.linalg.solve(J.T@J+cfg['damping']*np.eye(J.shape[1]),J.T@rr).reshape(z.shape)
        dz=dz*weights/max(1,np.max(abs(dz)))
        accepted=False
        for step in [1,.5,.25,.125,.0625,.03125,.015625,.0078125]:
            yy=z+step*dz
            try:
                values=observations(mesh,yy,eta);er=residual(values,yy)
                if er@er>=rr@rr:continue
                guards=[regularity(v,t,cfg['guard_geometry'],True)[0] for v,t in zip(yy,times)]
            except (ValueError,np.linalg.LinAlgError):continue
            if max(g['max_curvature'] for g in guards) >= 1/cfg['normal_radius']:continue
            if min(g['ball_gap'] for g in guards)<-1e-8:continue
            if guards[0]['enclosing_diameter']>10*cfg['normal_radius']:continue
            z=yy;accepted=True;history[-1]['step']=step;break
        if not accepted:break
    held=[];allX=[];allG=[];allPre=[];allMarks=[];allC=[]
    mesh=H.Mesh(cfg['held_harmonic']);eta=H.grid(cfg['held_material'],.13)
    for t in np.linspace(0,1,9):
        row=np.array([np.interp(t,times,z[:,j]) for j in range(width)])
        f=observe(mesh,row,t,eta,anchor)
        if t==0:ref=f
        g=regularity(row,t,cfg['held_geometry'],True)[0]
        held.append(dict(t=t,**g,peak_metric=abs(H.relative(f['metric'],ref['metric'])).max(),
                         density_ratio_min=np.exp(f['log']-ref['log']).min(),
                         density_ratio_max=np.exp(f['log']-ref['log']).max(),mark_chord=chord(f),
                         period_matrix=f['capacity'].tolist(),harmonic_translation=f['shift'].tolist()))
        allX.append(f['X']);allG.append(f['metric']);allPre.append(f['preimage']);allMarks.append(f['mark']);allC.append(f['capacity'])
    report=dict(physical_parameters=ng,fit_time_count=len(times),peak_metric=max(h['peak_metric'] for h in held),
                maximum_curvature=max(h['max_curvature'] for h in held),minimum_ball_gap=min(h['ball_gap'] for h in held),
                initial_diameter_bound=held[0]['enclosing_diameter'],terminal_diameter_sample=held[-1]['sample_diameter'],
                material_lower=(held[-1]['mark_chord']-held[0]['mark_chord'])/2,
                volume_difference=held[-1]['volume']-held[0]['volume'])
    H.output(out/'unprescribed-terminal-stations-and-independently-measured-shapes.json',dict(summary=report,held=held))
    np.savez_compressed(out/'complete-intrinsic-and-extrinsic-nine-time-fields.npz',material=eta,world=allX,metric=allG,
                        preimages=allPre,marks=allMarks,capacity=allC,shape_controls=z)
    print('final nine-time physical tests',report,flush=True)


search()

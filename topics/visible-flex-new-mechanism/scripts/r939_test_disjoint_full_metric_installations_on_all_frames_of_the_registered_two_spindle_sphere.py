"""Install complete tangent metrics on a moving, thick two-cap sphere and test the resulting actual positions."""
import json
import sys
from pathlib import Path

import numpy as np
import r939_select_and_move_true_spatial_tangent_frames_against_a_single_fixed_metric_on_the_entire_two_cap_sphere as mod
import r939_recover_a_single_tensor_and_both_true_material_derivatives_from_all_nine_world_two_jets as target


def material_data(movie,ts,layout):
    s,u=movie.grid(layout)
    ss,aa=np.broadcast_arrays(s[:,None],u)
    j=np.stack([movie.jets(t,s,u).reshape(6,-1,3) for t in ts])
    return ss.ravel(),aa.ravel(),j


def maximum_bending(j):
    out=0.
    for q in j:
        n=np.cross(q[2],q[1]);n/=np.linalg.norm(n,axis=1)[:,None]
        z=np.einsum('nd,knd->nk',n,q[3:])
        II=z[:,[[0,1],[1,2]]]
        inv=np.linalg.inv(np.linalg.cholesky(mod.metrics(q[None])[0]))
        out=max(out,float(abs(np.linalg.eigvalsh(inv@II@inv.swapaxes(-1,-2))).max()))
    return out


def derivative_test():
    # Verify both partial derivatives in two regular material coordinates against the same explicit smooth nine worlds.
    def field(x,y):
        J=[]
        for t in np.linspace(0,1,9):
            vectors=[[x+t*y*y,y+.09*t*x*x,t*x*y+.04*x*x],
                     [1.,.18*t*x,t*y+.08*x],[2*t*y,1.,t*x],
                     [0.,.18*t,.08],[0.,0.,t],[2*t,0.,0.]]
            J.append(vectors)
        return target.tensor_and_gradient(np.array(J),normalize=True)
    x,y=.22,-.31;g,d=field(x,y);h=3e-6
    dx=(field(x+h,y)[0]-field(x-h,y)[0])/(2*h)
    dy=(field(x,y+h)[0]-field(x,y-h)[0])/(2*h)
    error=float(abs(np.stack([dx,dy],axis=-1)-d).max())
    if error>2e-6:raise ValueError(('full tensor derivative check',error))
    return error


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    M=mod.native.NativeMovie('previous',cfg)
    ts=np.linspace(0,1,9);F=mod.Family(M,ts,cfg['differential_limit'],cfg['hessian_limit'])
    result=dict(derivative_check=derivative_test(),sets=[],stages=[],held=[]);attempted=[]
    def save():
        data={};spec=[]
        for i,L in enumerate(F.layers):
            spec.append({'width':L['reach'],'sites':len(L['sites'])})
            for key in ['sites','G','coef']:data['layer%d_%s'%(i,key)]=L[key]
        result['layers']=spec
        (out/'summary.json').write_text(json.dumps(result,indent=2)+'\n')
        np.savez_compressed(out/'recover.npz',**data,original_times=ts)
    save()
    datasets=[material_data(M,ts,layout) for layout in cfg['fit_layouts']]
    fields=[d[2] for d in datasets];targets=[mod.reference(j) for j in fields]
    basek=[maximum_bending(j) for j in fields]
    for d,g,k in zip(datasets,targets,basek):
        m=mod.read(d[2],g)[0]
        cap=abs(d[0])>mod.native.b.POLE-.69*M.S
        cg=mod.metrics(d[2][:,:,cap])
        rad=mod.native.b.shape(d[0][cap])[1]
        cg=cg/np.stack([np.ones_like(rad),rad],axis=-1)[...,None]
        cg=cg/np.stack([np.ones_like(rad),rad],axis=-1)[...,None,:]
        result['sets'].append(dict(sites=len(d[0]),metric=m,k=k,cap_error=float(abs(cg-np.eye(2)).max())))
    result['initial_guards']=basek;save()
    print('AFFINE_NATIVE_BASE',json.dumps(result['sets']),flush=True)
    for stage,item in enumerate(cfg['proposals']):
        ix=stage%len(fields);s,u,_=datasets[ix]
        ids=mod.pick(fields[ix],targets[ix],s,u,M,ts,item['count'],item['separation'],attempted)
        if not len(ids):
            result['stages'].append(dict(stage=stage,no_new_sites=True));save();continue
        L=F.make(fields[ix],targets[ix],s,u,ids,item['radius'])
        attempted.extend(L['sites'].tolist())
        coef,lp=mod.fit_layer(F,L,fields,targets,ts)
        before=[mod.read(j,g)[0] for j,g in zip(fields,targets)]
        oldg=max(q['max'] for q in before);best=sum(q['top']+.35*q['rms'] for q in before)
        prevks=[maximum_bending(j) for j in fields]
        # Each trial is a physically different finite amplitude. If rejected, the next stage selects different sites.
        steps=[[F.apply(L,t,j[i],coef)-j[i] for i,t in enumerate(ts)] for j in fields]
        steps=[np.stack(x) for x in steps]
        improvements=[];accepted=0.
        for a in [1.,.58,.26,.10,.035]:
            candidate=[j+a*d for j,d in zip(fields,steps)]
            measured=[mod.read(j,g)[0] for j,g in zip(candidate,targets)]
            ks=[maximum_bending(j) for j in candidate];score=sum(q['top']+.35*q['rms'] for q in measured)
            admissible=(max(q['max'] for q in measured)<=oldg+1e-7 and
                        all(k<=max(1.37,ko+.004) for k,ko in zip(ks,prevks)))
            improvements.append(dict(a=a,g=[q['max'] for q in measured],top=[q['top'] for q in measured],
                                     k=ks,admissible=bool(admissible)))
            if admissible and score<best-1e-9:
                best=score;accepted=a
        L['coef']=accepted*coef
        # The radius is re-evaluated from the true centers and both original pole positions at all times.
        station=[]
        for t in ts:
            C,w,A,ex,lim=F.site_frame(L,t)
            acts=np.einsum('ik,ikcd->icd',L['coef'],A)
            delta=abs(np.linalg.eigvalsh(acts)).max(axis=1)
            station.append([float(w.min()),float(w.max()),float(ex.max()),float(delta.max()),
                            float(np.max(8.5*delta/np.maximum(w,1e-99)))])
        if accepted:
            fields=[j+accepted*d for j,d in zip(fields,steps)];F.layers.append(L)
        entry=dict(stage=stage,source=ix,sites=L['sites'].tolist(),lp=lp,before=before,
                   trials=improvements,accepted=accepted,budgets=station)
        result['stages'].append(entry);save();print('AFFINE_NATIVE_STAGE',stage,json.dumps(entry),flush=True)
    for iz,layout in enumerate(cfg['held_layouts']):
        ht=np.linspace(0,1,17);s,u,j=material_data(M,ht,layout)
        g=mod.reference(j[::2])
        original=mod.read(j,g)[0]
        for L in F.layers:j=np.stack([F.apply(L,t,j[i]) for i,t in enumerate(ht)])
        metric=mod.read(j,g)[0]
        poles=[M.poles(t) for t in ht];geometry=mod.geometry(j,poles)
        cap=abs(s)>mod.native.b.POLE-.7*M.S
        baseline=mod.metrics(j[:, :, cap])
        r=mod.native.b.shape(s[cap])[1];sc=np.stack([np.ones_like(r),r],axis=-1)
        caperr=float(abs(baseline/sc[...,None]/sc[...,None,:]-np.eye(2)).max())
        # Every layer records a continuous recipe (sites, target tensor, cap radius, and coefficients).
        np.savez_compressed(out/('held-%d.npz'%iz),s=s,u=u,one_reference=g,times=ht,
                            positions=j[:,0],tensors=mod.metrics(j),poles=[p[0] for p in poles])
        entry=dict(sites=len(s),parent=original,metric=metric,geometry=geometry,cap_error=caperr)
        result['held'].append(entry);save();print('AFFINE_NATIVE_HELD',iz,json.dumps(entry),flush=True)


if __name__=='__main__':
    main()

"""Use actual material extrema and their tangent directions to put finite spatial freedom throughout the free spindle sleeve."""
import json
import sys
from pathlib import Path

import numpy as np

import r939_lift_all_spatial_and_temporal_spindle_coefficients_into_one_gram_cone_and_recover_the_actual_three_dimensional_fixed_metric_field as lift

wide,repair,Jet=lift.wide,lift.repair,lift.wide.Jet


def angle_distance(a,b):
    return abs((a-b+np.pi)%(2*np.pi)-np.pi)


def locate(worlds,edge,cfg):
    pools={p:[] for p in ('metric','bend','ball')};hard={p:0. for p in pools}
    for k,z in enumerate(worlds):
        for it,t in enumerate(z['times']):
            if t==0:continue
            f=repair.frame(z,it,cfg)
            def add(mode,value,i,axis):
                if i>=len(z['s']):return
                s=float(z['s'][i]);u=float(z['u'][i])
                if abs(s)>=edge:
                    hard[mode]=max(hard[mode],float(value));return
                pools[mode].append((float(value),k,it,int(i),s,u,float(t),np.asarray(axis).tolist()))
            for mode,field,ray in [('metric','rate','ray'),('bend','K','V')]:
                a=f[field];indices=np.argsort(abs(a).ravel())[-cfg['basis_candidates']:]
                for index in indices:
                    i,j=divmod(int(index),2)
                    v=f[ray][i,:,j]
                    covector=(z['G'][i] if mode=='metric' else f['I'][i])@v
                    add(mode,abs(a[i,j]),i,covector)
            for i in np.argsort(f['gap'])[-cfg['basis_candidates']:]:
                j=f['opp'][i]
                if i!=j and f['gap'][i]>0:
                    add('ball',f['gap'][i],i,[0,0]);add('ball',f['gap'][i],j,[0,0])
    out=[]
    for mode,rows in pools.items():
        chosen=[]
        for size,k,it,i,s,u,t,axis in sorted(rows,key=lambda v:-v[0]):
            if any(abs(s-m['s'])<cfg['separate_s'] and angle_distance(u,m['u'])<cfg['separate_u']
                   and abs(t-m['t'])<cfg['separate_t'] for m in chosen):continue
            chosen.append(dict(mode=mode,source=[k,it,i],s=s,u=u,t=t,axis=axis,value=size,
                              rw=cfg['material_radial'][mode],uw=cfg['material_angular'][mode],tw=cfg['material_time'][mode]))
            if len(chosen)>=cfg['material_modes'][mode]:break
        out.extend(chosen)
    return out,hard


def fields(z,it,coords,edge):
    s,u,t=z['s'],z['u'],z['times'][it]
    B=np.zeros((6,len(s),len(coords.marks)))
    if t==0:return B
    for j,m in enumerate(coords.marks):
        tc=(t-m['t'])/m['tw']
        if abs(tc)>=1:continue
        side=1. if m['s']>=0 else -1.
        rw=m['rw'];uw=m['uw']
        outwidth=min(rw,edge-abs(m['s']))
        if outwidth<=0:raise ValueError('center is outside the actual free domain')
        dx=s-m['s'];du=(u-m['u']+np.pi)%(2*np.pi)-np.pi
        ids=np.flatnonzero((side*dx<outwidth)&(side*dx>-rw)&(abs(du)<uw)&(abs(s)<edge))
        if not len(ids):continue
        x=Jet(dx[ids],1.,0.);y=Jet(du[ids],0.,1.)
        collar=wide.smooth_cut(side*x,0.,outwidth)*wide.smooth_cut(-side*x,0.,rw)
        angular=wide.smooth_cut(1-y.cos(),0.,1-np.cos(uw))
        # Both one-sided radial factors and the angular plateau have zero first
        # and second derivatives at the center. The prescribed physical ray
        # thus has a genuine first or second jet there even near the hard collar.
        bump=collar*angular
        if m['mode']!='ball':
            a,b=m['axis'];denom=max(1.e-10,np.hypot(a*rw,b*np.sin(uw)))
            linear=(a*x+b*y.sin())/denom
            bump=bump*(linear if m['mode']=='metric' else .5*linear*linear)
        ramp=min(1.,t/.15)
        B[:,ids,j]=bump.a*((1-tc*tc)**4*ramp**3*(10+ramp*(-15+6*ramp)))
    return B


def sensitivity(worlds,coords,edge,cfg):
    report=[]
    for k,z in enumerate(worlds):
        highest={};blind={m:0. for m in ('metric','bend')}
        for it,t in enumerate(z['times']):
            if t==0:continue
            f=repair.frame(z,it,cfg);B=fields(z,it,coords,edge)
            for mode,field,ray in [('metric','rate','ray'),('bend','K','V')]:
                ids,j=np.unravel_index(np.argsort(abs(f[field]).ravel())[-cfg['basis_candidates']:],f[field].shape)
                v=f[ray][ids,:,j];a,b=v.T
                db=B[1,ids]*a[:,None]+B[2,ids]*b[:,None]
                P=f['P'][ids];pv=(P@v[:,:,None])[:,:,0]
                K=f['K'][ids,j]
                if mode=='metric':row=2*db[:,:,None]*pv[:,None,:]
                else:
                    Y=f['Y']
                    acc=Y[3,ids]*a[:,None]**2+2*Y[4,ids]*(a*b)[:,None]+Y[5,ids]*b[:,None]**2
                    tang=np.linalg.solve(f['I'][ids],wide.space.tr(P)@acc[:,:,None])[:,:,0]
                    d2=B[3,ids]*a[:,None]**2+2*B[4,ids]*(a*b)[:,None]+B[5,ids]*b[:,None]**2
                    d2-=B[1,ids]*tang[:,0,None]+B[2,ids]*tang[:,1,None]
                    row=d2[:,:,None]*f['N'][ids,None,:]-2*K[:,None,None]*db[:,:,None]*pv[:,None,:]
                # Every 3-vector coefficient has the same Euclidean trust ball.
                sensitivity=np.linalg.norm(row,axis=2).sum(axis=1)
                strength=abs(f[field][ids,j]);weak=sensitivity<cfg['near_zero_jet']
                if weak.any():blind[mode]=max(blind[mode],float(strength[weak].max()))
                p=np.argmax(strength)
                if mode not in highest or strength[p]>highest[mode]['value']:
                    highest[mode]=dict(value=float(strength[p]),time=float(t),material=[float(z['s'][ids[p]]),float(z['u'][ids[p]])],
                        gain_per_unit=float(sensitivity[p]),distance_to_active_edge=float(edge-abs(z['s'][ids[p]])))
        report.append(dict(layout=k,highest=highest,largest_without_a_measured_jet=blind))
    return report


def run(cfg,out):
    worlds=[wide.space.des.arrays(cfg['targeted_template'].format(i=i)) for i in range(5)]
    for z in worlds:z['whiten']=wide.space.des.whiten(z['jets'][0])
    donor=wide.offsets.Donors(cfg)
    edge=donor.cap.pole-donor.cap.S*(donor.verified+.0004)
    def stats(a):return [wide.geometry(z,cfg) for z in a]
    def val(a):return max(p['e'] for p in a)+cfg['lift_kweight']*max(p['k'] for p in a)+cfg['lift_bweight']*max(p['ball'] for p in a)
    rep=dict(parent=cfg['targeted_parent'],edge=float(edge),before=stats(worlds),steps=[])
    def save():(out/'summary.json').write_text(json.dumps(rep,indent=2,default=lambda x:x.item())+'\n')
    save()
    for stage in range(cfg['targeted_stages']):
        marks,blocked=locate(worlds,edge,cfg);coords=lift.Coordinates(marks)
        cover=sensitivity(worlds,coords,edge,cfg)
        rec=dict(stage=stage,marks=marks,outside=blocked,coverage=cover,models=[]);rep['steps'].append(rec);save()
        print('SPINDLE_MATERIAL_COVER',stage,json.dumps(dict(marks=len(marks),outside=blocked,measured=cover)),flush=True)
        W,V,curves,balls,counts=lift.arrays(worlds,cfg,coords,cfg['lift_training'],edge,basis_evaluator=fields)
        rec['counts']=counts;save()
        solutions=lift.model(coords,W,V,curves,balls,cfg,out,stage)
        before=stats(worlds);best=val(before);winner=None
        for C,result in solutions:
            result['trials']=[];rec['models'].append(result);save()
            for a in cfg['targeted_scales']:
                candidate=[lift.trial(z,coords,edge,C,a,basis_evaluator=fields) for z in worlds]
                g=stats(candidate);result['trials'].append(dict(amp=a,geometry=g));save()
                if (max(p['e'] for p in g)<=max(p['e'] for p in before)+cfg['targeted_metric_rise']
                    and max(p['ball'] for p in g)<=max(p['ball'] for p in before)+cfg['targeted_ball_rise']
                    and max(p['k'] for p in g)<max(p['k'] for p in before)
                    and val(g)<best-1.e-7):
                    best=val(g);winner=(a,C,result['index'])
        if winner is None:break
        a,C,index=winner;worlds=[lift.trial(z,coords,edge,C,a,basis_evaluator=fields) for z in worlds]
        rec['accepted']=[a,index]
        for i,z in enumerate(worlds):np.savez_compressed(out/f'targeted-accepted-{stage}-{i}.npz',
            **{key:z[key] for key in ('s','u','times','jets','G','poles','pole_normals')})
        save();print('SPINDLE_MATERIAL_ACCEPT',stage,a,index,json.dumps(stats(worlds)),flush=True)
    rep['final']=stats(worlds);save()
    for i,z in enumerate(worlds):np.savez_compressed(out/f'targeted-spindle-{i}.npz',
        **{key:z[key] for key in ('s','u','times','jets','G','poles','pole_normals')})
    print('SPINDLE_MATERIAL_FINAL',json.dumps(rep['final']),flush=True)


if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))

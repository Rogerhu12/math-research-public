"""Read the actual B11 multikeyframe return and fit one position field from two noncommuting rates at real times."""
import argparse,json
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from r940b_the_eleven_update_source_and_spatio_temporal_cartesian_fields_on_the_full_sphere import actual,Fields,Samples,ID
from r940b_compensated_full_sphere_motion_on_refinable_quadratic_time_keyframes import Atlas,carried
from r940b_leave_the_stationary_physical_metric_along_a_full_time_quadratic_spatial_path import phase_zero_diameter,geometry,label
from r940b_rigid_free_cartesian_modes_and_quadratic_acceleration_on_the_physical_B11_metric import sites
from r940b_true_phase_material_correspondence_and_rolling_on_the_B11_sphere import spectra
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration
from r940b_true_material_polar_frames_and_noncommuting_time_dependent_Cartesian_projection import (
    Project,parent,invariants,orientation,logframe,exponential)
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import SCIENCE,measured,listify


@measured('B11_two_material_derivatives_of_both_anchor_rotations_checked_on_the_original_second_jets')
def signed_rotation(model):
    a=model.a;ix=np.unique(np.linspace(0,len(a.Y)-1,29,dtype=int));y0=a.Y[ix]
    y1=(a.Y+a.delta(model.nodes[-1]))[ix]
    R,dR=orientation(invariants(y0),y1);w,dw=logframe(R,dR)
    scale=.68;Q,dQ=exponential((w,dw),scale);err=0.;h=8.e-7
    for i in range(2):
        transforms=[]
        for sign in (-1,1):
            pair=[]
            for y in (y0,y1):
                z=y.copy();z[:,1]+=sign*h*y[:,3+i];z[:,2]+=sign*h*y[:,4+i];pair.append(z)
            Z,dZ=orientation(invariants(pair[0]),pair[1]);transforms.append(exponential(logframe(Z,dZ),scale)[0])
        diff=(transforms[1]-transforms[0])/(2*h)-dQ[:,i]
        err=max(err,float(np.max(abs(diff))/max(np.max(abs(dQ[:,i])),.001)))
    return err


@measured('B11_true_position_and_complete_two_jets_in_a_frame_projection_candidate')
def assess(a,cs,times,D,carry=(),full=True):
    g=a.g;y=a.Y;ids=sites(g,650) if full else np.unique(np.linspace(0,len(y)-1,330,dtype=int))
    obs=dict(eta=0.,curvature=0.,ball=None,lower=0.,sampled_upper=0.,phases=[],D=D)
    if not np.array_equal(cs[0],np.zeros_like(cs[0])):raise ValueError('phase zero moved')
    for t,q in zip(times,cs,strict=True):
        z=y+a.delta(q);E,K,_,_,N=spectra(z,a.h)
        en=np.max(abs(E),axis=1);kn=.1*D*np.max(abs(K),axis=1)
        im=int(np.argmax(en));ik=int(np.argmax(kn))
        c=dict(t=t,eta=en[im],curvature=kn[ik],metric_site=label(g,int(a.ids[im])),curvature_site=label(g,int(a.ids[ik])))
        obs['eta']=max(obs['eta'],c['eta']);obs['curvature']=max(obs['curvature'],c['curvature'])
        if full:
            worst,pairs=geometry(g,z,D);c['partners']=pairs
            for name,i,j,s in carry:
                h=z[j,0]-z[i,0];de=float(2*s*.1*D*(N[i]*g.orientation[i])@h-h@h)
                pairs.append(dict(kind=name,sign=s,source=label(g,i),target=label(g,j),defect=de))
            bd=max(o['defect'] for o in pairs)
            obs['ball']=bd if obs['ball'] is None else max(bd,obs['ball'])
        if t and (full or t in (.25,.5,.75,1.)):
            r=registration(y[ids,0],z[ids,0],18 if full else 10)
            c['lower']=r['lower'];c['upper']=r['finite_upper']
            obs['lower']=max(obs['lower'],r['lower']);obs['sampled_upper']=max(obs['sampled_upper'],r['finite_upper'])
        obs['phases'].append(c)
    return obs


def small(o):
    z={k:v for k,v in o.items() if k!='phases'};ps=o['phases']
    z['curvature_peak']=max(ps,key=lambda v:v['curvature'])['curvature_site']
    z['metric_peak']=max(ps,key=lambda v:v['eta'])['metric_site'];return z


def score(o,r):
    return o['eta']/max(r['eta'],.0001)-.62*o['lower']/max(r['lower'],.0001)


def ok(o):return (np.isfinite([o['eta'],o['lower'],o['curvature'],o['sampled_upper'],o['ball']]).all() and
                   o['curvature']<=1 and o['ball']<=3e-8)


def main(donor,src,out):
    out.mkdir(parents=True,exist_ok=True);arrays={}
    st=dict(complete=False,material=ID,parent_run=46511613293,new_updates=0,pure_map_updates=0,
        exact_metric_verified=False,continuous_reach_verified=False,strict_noncongruence_verified=False,
        continuous_time_Gram_established=False)
    def save():
        st['science']=SCIENCE;st['exclusive_scientific_ns']=sum(v['exclusive_ns'] for v in SCIENCE.values())
        f=out/'summary.tmp';f.write_text(json.dumps(st,default=listify,allow_nan=False,separators=(',',':'))+'\n');f.replace(out/'summary.json')
        f=out/'projection.tmp.npz';np.savez_compressed(f,**arrays);f.replace(out/'positions-at-all-times.npz')
    try:
        path=next(src.rglob('keyframes.npz'));old=json.loads(path.with_name('summary.json').read_text())
        if not old['complete'] or old['parent_run']!=46506474077 or old['fixed_metric']!=ID:raise ValueError('wrong multikeyframe source')
        with np.load(path,allow_pickle=False) as z:f={k:z[k] for k in z.files}
        nodes=f['nodes'];acc=f['quadratic'];st['retained_parent_updates']=old['new_space_accepts']
        w,_=actual(donor);sp=Fields();a=Samples(w,sp,59,104,.681);carry=carried(a,old['original_material_partners'])
        st['original_material_partners']=old['original_material_partners']
        b=Samples(w,sp,69,136,.391)
        D=max(float(f['scale']),old['separate_136_angle_D'],phase_zero_diameter(a),phase_zero_diameter(b))
        iset=sites(a,980)
        for z in old['rounds'][-1]['before']['phases']:
            k,t,p=z['curvature_site'];dist=np.where(a.names==k,abs(a.material[:,0]-t)+abs(np.angle(np.exp(1j*(a.material[:,1]-p)))),np.inf)
            iset=np.r_[iset,int(np.argmin(dist))]
        def locate(grid,row):
            k,t,p=row
            d=np.where(grid.names==k,abs(grid.material[:,0]-t)+abs(np.angle(np.exp(1j*(grid.material[:,1]-p)))),np.inf)
            i=int(np.argmin(d))
            if d[i]>1e-10:raise ValueError('lost a registered parent physical site')
            return i
        iset=np.unique(np.r_[iset,locate(a,old['final_104']['peak']['material']),
                               [i for _,i,_,_ in carry],[j for _,_,j,_ in carry]])
        kept=[old['new_angle_read']['peak']['material']]
        for p in old['new_angle_read']['phases']:
            kept.append(p['curvature_site'])
            for v in p['all_orders'] if 'all_orders' in p else p.get('orders',[]):
                kept.extend((v['source'],v['target']))
        ii=np.unique([locate(b,k) for k in kept])
        fit=Atlas(a,f,iset);aux=Atlas(b,f,ii)
        for field in ('Y','h','L'):setattr(fit,field,np.concatenate([getattr(fit,field),getattr(aux,field)]))
        fit.B=[np.vstack([x,y]) for x,y in zip(fit.B,aux.B,strict=True)]
        fit.g=SimpleNamespace(names=np.r_[a.names[iset],b.names[ii]],material=np.vstack((a.material[iset],b.material[ii])))
        fit.ids=np.arange(len(fit.Y))
        real=[Atlas(a,f,np.arange(a.n)),Atlas(b,f,np.arange(b.n))]
        proj=Project(fit,nodes,acc);st['sampled_phase_zero_D']=D;st['signed_rotation_error']=signed_rotation(proj)
        if not np.isfinite(st['signed_rotation_error']) or st['signed_rotation_error']>5e-4:raise ArithmeticError('physical frame spatial derivatives unresolved')
        # Store the actual coefficient system, so that the full time curve is recoverable between output times.
        arrays.update(reference_nodes=nodes,reference_quadratic=acc,fit_indices=iset,retained_136_indices=ii,
                      ambient_centres=f['ambient_centres'],ambient_widths=f['ambient_widths'],coordinate_origin=f['coordinate_origin'],
                      scale=f['scale'],w=proj.w[0],dw=proj.w[1],z=proj.z[0],dz=proj.z[1],frame_axes=proj.axes)
        times=np.linspace(0,1,9);orig=[parent(nodes,acc,float(t)) for t in times]
        start=assess(fit,orig,times,D,full=False);st['coarse_before']=small(start)
        tests=[]
        for gain in (.8,1.3,2.5,6.):
            for u,v in ((0.,0.),(.015,-.022),(-.04,.03),(.10,-.08)):
                for ell,mix in ((.004,.55),(.024,1.)):
                    tests.append((gain,u,v,ell,mix))
        rank=[];st['proposals']=[];save()
        for p in tests:
            try:
                states=proj.path(times,p);cs,diag=zip(*states,strict=True)
                o=assess(fit,cs,times,D,full=False);st['proposals'].append(dict(param=p,summary=small(o),at_times=diag))
                if np.isfinite([o['eta'],o['curvature'],o['lower']]).all() and o['curvature']<=1.04:rank.append((p,o))
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:st['proposals'].append(dict(param=p,error=str(e)))
        save();selected=[]
        for limit in (max(.002,start['eta']*1.1),.03,.12,.25):
            band=[x for x in rank if x[1]['eta']<=limit]
            if band:
                for p,o in (max(band,key=lambda z:z[1]['lower']),min(band,key=lambda z:score(z[1],start))):
                    if p not in selected:selected.append(p)
        summary={};st['real_trials']=[];winner=None
        tt=[np.linspace(0,1,15),np.linspace(0,1,19)]
        base=[assess(at,[parent(nodes,acc,float(t)) for t in tset],tset,D,carry if k==0 else ())
              for k,(at,tset) in enumerate(zip(real,tt,strict=True))]
        st['parent_same_time_measurements']=list(map(small,base))
        for p in selected:
            row=dict(param=p,real=[]);st['real_trials'].append(row);passes=True
            for k,(at,tset,c0) in enumerate(zip(real,tt,base,strict=True)):
                samples=proj.path(tset,p);co,diag=zip(*samples,strict=True)
                o=assess(at,co,tset,D,carry if k==0 else ());row['real'].append(o)
                if not ok(o):passes=False
                else:
                    good=((o['eta']<.99*c0['eta'] and o['lower']>.99*c0['lower']) or
                          (o['eta']<=1.025*c0['eta'] and o['lower']>1.04*c0['lower']))
                    passes=passes and good
            if all(ok(q) for q in row['real']):
                bound=max(q['eta'] for q in row['real']);amp=min(q['lower'] for q in row['real'])
                for lim in (.03,.12,.25):
                    if bound<=lim and (str(lim) not in summary or amp>summary[str(lim)]['min_lower']):
                        summary[str(lim)]=dict(parameters=p,worst_metric=bound,min_lower=amp)
                sl=max(score(q,c0) for q,c0 in zip(row['real'],base,strict=True))
                if passes and (winner is None or sl<winner[0]):winner=(sl,p,row)
            save()
        st['finite_tradeoffs']=summary
        if winner:
            _,p,row=winner;st['new_updates']=1;st['accepted']=dict(parameters=p,real=[small(o) for o in row['real']]);arrays['parameters']=p
        st['complete']=True
    except Exception as exc:st['error']=type(exc).__name__+': '+str(exc);raise
    finally:
        save();print(json.dumps({k:st.get(k) for k in ('complete','error','parent_run','retained_parent_updates','new_updates','accepted',
            'signed_rotation_error','parent_same_time_measurements','finite_tradeoffs','exclusive_scientific_ns')},default=listify,allow_nan=False,separators=(',',':')),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('donor',type=Path);p.add_argument('source',type=Path);p.add_argument('output',type=Path)
    a=p.parse_args();main(a.donor,a.source,a.output)

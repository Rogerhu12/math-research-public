"""Replace both polar openings by longer pieces of their true common spherical metric and measure the new induced-reference worlds."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.spatial import ConvexHull,distance

import r939_carry_two_substantially_different_spindle_curvatures_across_the_whole_middle_and_refit_the_true_surface_at_fixed_metric as caps
import r939_integrate_the_full_three_dimensional_weak_darboux_matrix_and_move_the_spindle_with_its_actual_metric_and_curvature as weak

offsets,space,lie,hd=caps.offsets,weak.space,weak.lie,weak.hd
Jet=offsets.Jet
center=np.array([2433437,-159725,-75724],dtype=float)/1048576


def smooth_cut(x,lo,hi):
    t=np.clip((x.a[0]-lo)/(hi-lo),0.,1.)
    return x.chain(1-t**3*(10+t*(-15+6*t)),-30*t*t*(1-t)**2/(hi-lo),
                   -60*t*(1-t)*(1-2*t)/(hi-lo)**2)


def difference(q,shape):
    a=q.copy()
    a[0]-=shape
    return a


def native_data(donors,coefs,t,i,theta,u,radial,targets,positions):
    side=2*i-1
    alpha,beta=offsets.time_vector(t,coefs)[i,0]
    alpha,beta=Jet(alpha),Jet(beta)
    (h,R)=donors.parameters(t)[i]
    H=h+t*t*(3-2*t)*(targets[i]-h)
    angle=Jet(side*u-donors.cap.phase[i],0.,side)
    v=offsets.tilt((radial.sin()*angle.cos(),radial.sin()*angle.sin(),radial.cos()),alpha,beta)
    p0=offsets.tilt((Jet(0.),Jet(0.),Jet(1.)),alpha,beta)
    val,_=offsets.spindle(donors.cap.S,H,v)
    origin,_=offsets.spindle(donors.cap.S,H,p0)
    val[0]-=origin[0]
    val=val@R.T
    val[0]+=positions[i]
    return val


def extension(donors,coefs,t,i,theta,u,cut,targets,positions):
    side=2*i-1;S=donors.cap.S
    radial=Jet(theta,-side/S,0.)
    def value(rad,idx):
        return native_data(donors,coefs,t,i,theta[idx],u[idx],rad,targets,positions)
    # An outward quadratic extension of three genuine donor traces remains regular as a coordinate formula.
    # The actual protected cap only uses unsaturated native donors.
    step=.045
    allsites=np.arange(len(theta))
    vals=[value(Jet(np.zeros(len(theta))+cut-j*step),allsites) for j in range(3)]
    delta=radial-cut
    tangent=(3*vals[0]-4*vals[1]+vals[2])/(2*step)
    second=(vals[0]-2*vals[1]+vals[2])/step**2
    ext=vals[0]+caps.polar.multiply(delta.a,tangent)+.5*caps.polar.multiply((delta*delta).a,second)
    idx=np.flatnonzero(theta<cut+.07)
    if len(idx):
        truth=value(Jet(theta[idx],-side/S,0.),idx)
        gate=caps.polar.radial_gate(theta[idx],side,S,cut,cut+.07)
        ext[:,idx]+=caps.polar.multiply(gate,truth-ext[:,idx])
    return ext


def diameter(points):
    hull=ConvexHull(points).vertices
    return float(distance.pdist(points[hull]).max())


def geometry(z,cfg):
    v=hd.short(space.aggregate([z],cfg)[0])
    v['D0_sample']=diameter(np.vstack([z['jets'][0,0],z['poles'][0]]))
    v['D1_sample']=diameter(np.vstack([z['jets'][-1,0],z['poles'][-1]]))
    v['end_pole_chord']=float(np.linalg.norm(z['poles'][-1,1]-z['poles'][-1,0]))
    return v


def resection(z,donors,coefs,pair,targets,cfg):
    cuts,widths=pair
    s=z['s'];u=z['u'];jets=z['jets'].copy();new_positions=np.zeros(len(s))
    weights=[];old_error=0.;cap_error=0.;certified_extent=[]
    for i in range(2):
        side=2*i-1;theta=(donors.cap.pole-side*s)/donors.cap.S
        ids=np.flatnonzero(theta<cuts[i]+widths[i]);angles=theta[ids];az=u[ids]
        initial=extension(donors,coefs,0.,i,angles,az,cuts[i],targets,z['poles'][0])
        relative=difference(initial,center)
        norm2=Jet(np.zeros(len(angles)))
        for j in range(3):
            component=Jet.array(relative[:,:,j]);norm2=norm2+component*component
        safe=smooth_cut(norm2,cfg['initial_ball_flat']**2,cfg['initial_ball_stop']**2)
        left=Jet.array(caps.polar.radial_gate(angles,side,donors.cap.S,cuts[i],cuts[i]+widths[i]))
        gate=left*safe
        dots=angles<cuts[i]
        old_sites=angles<donors.verified
        changed=dots&(angles>donors.flat)&(safe.a[0]>=1-1e-14)
        weights.append(dict(new_full_sites=int(changed.sum()),changed_region_total=int((dots&(angles>donors.flat)).sum()),
                            min_safe_on_new_cap=float(safe.a[0,dots].min()),
                            max_target_initial_radius=float(np.sqrt(norm2.a[0,dots].max()))))
        # This pole-distance triangle estimate is an extra, conservative sufficient check for the entire circle.
        certified_extent.append(float((cfg['initial_ball_flat']-np.linalg.norm(z['poles'][0,i]-center))/donors.cap.S))
        for it,t in enumerate(z['times']):
            donor=initial if it==0 else extension(donors,coefs,t,i,angles,az,cuts[i],targets,z['poles'][it])
            Y=z['jets'][it][:,ids];old_error=max(old_error,float(abs(donor[:,old_sites]-Y[:,old_sites]).max()))
            jets[it][:,ids]=Y+caps.polar.multiply(gate.a,donor-Y)
            if it==0:new_positions[ids]=np.linalg.norm(jets[0,0,ids]-Y[0],axis=1)
            full=dots&(safe.a[0]>=1-1.e-14)
            Q=space.lib.cap.tangent(jets[it][:,ids[full]])
            q=space.tr(Q)@Q
            expect=np.zeros_like(q);expect[:,0,0]=1.;expect[:,1,1]=(donors.cap.S*np.sin(angles[full]))**2
            cap_error=max(cap_error,float(np.max(abs(q-expect))))
    if old_error>3.e-8:raise ArithmeticError(f'original protected caps do not match the native extension: {old_error}')
    if cap_error>1.e-8:raise ArithmeticError(f'new protected spherical tensor does not match: {cap_error}')
    Q0=space.lib.cap.tangent(jets[0]);G=space.tr(Q0)@Q0
    Z={**z,'jets':jets,'G':G,'whiten':space.des.whiten(jets[0])}
    return Z,dict(old_hard_recovery=old_error,cap_metric_error=cap_error,initial_displacement=float(new_positions.max()),
                  full_cap_sites=weights,triangle_extent=certified_extent)


def run(cfg,out):
    donors=offsets.Donors(cfg);targets=cfg['h_targets'][0]
    with np.load('before/offset-world-1/new-spindle-0.npz') as data:coefs=data['coef'].copy()
    base=[space.des.arrays(cfg['physical_file_template'].format(i=i)) for i in range(5)]
    rep=dict(parent=cfg['expanded_parent'],original_radial_cut=donors.verified,candidates=[],steps=[])
    def save():(out/'summary.json').write_text(json.dumps(rep,indent=2,default=lambda v:v.item())+'\n')
    save();best=np.inf;worlds=None;winner=None
    def score(st):return max(v['e']+.35*v['k']+3.0*v['ball'] for v in st)
    for j,pair in enumerate(cfg['cap_openings']):
        bounds=[]
        flat=donors.flat
        for i in range(2):
            donors.flat=pair[0][i];bounds.append(caps.cap_bound(donors,coefs,targets)[i])
        donors.flat=flat
        zz=[];diag=[];st=[]
        for z in base:
            w,record=resection(z,donors,coefs,pair,targets,cfg)
            zz.append(w);diag.append(record);st.append(geometry(w,cfg))
        item=dict(cuts=pair[0],sleeves=pair[1],bounds=bounds,diagnostics=diag,geometry=st)
        rep['candidates'].append(item);save()
        value=score(st)
        if all(b['passes'] for b in bounds) and value<best:
            best=value;worlds=zz;winner=j
        print('EXPANDED_SPINDLE_CANDIDATE',json.dumps(dict(index=j,cap_bounds=[b['curvature_upper_read'] for b in bounds],
            cap_recovery=max(v['old_hard_recovery'] for v in diag),cap_metric=max(v['cap_metric_error'] for v in diag),
            first=diag[0],e=max(v['e'] for v in st),k=max(v['k'] for v in st),ball=max(v['ball'] for v in st))),flush=True)
    if worlds is None:raise ValueError('no expanded candidate passed even the protected-disk focal bound')
    rep['selected']=winner
    cuts=cfg['cap_openings'][winner][0]
    for iz,z in enumerate(worlds):
        inward=donors.cap.pole-donors.cap.S*max(cuts)-.01
        knots=space.lib.knots(dict(deform_end=inward,deform_cells=cfg['expanded_cells']))
        z['basis']=space.lib.material_basis(z['s'],z['u'],knots,cfg['expanded_angles'],lie.orders)
        hd.setup(z);z['quad']=weak.integration_weights(z);z['weak_tests']=list(weak.tests(z,cfg))
        np.savez_compressed(out/f'expanded-start-{iz}.npz',**{k:z[k] for k in ('jets','s','u','times','poles','pole_normals','G')})
    for i in range(cfg['expanded_steps']):
        old=[hd.short(v) for v in space.aggregate(worlds,cfg)]
        x,model=weak.collect(worlds,cfg['weak_training'],cfg,out,i)
        item=dict(model=model,trials=[],accepted=None);rep['steps'].append(item);save()
        old_score=score(old);best=old_score;scale=None
        for a in cfg['weak_scales']:
            trial=[lie.advance(z,x,a) for z in worlds]
            st=[hd.short(v) for v in space.aggregate(trial,cfg)]
            item['trials'].append(dict(amp=a,geometry=st));save()
            if max(v['e'] for v in st)<=max(v['e'] for v in old)+.00005 and score(st)<best-1e-6:
                best=score(st);scale=a
        item['accepted']=scale;save()
        print('EXPANDED_SPINDLE_STEP',json.dumps(dict(index=i,accepted=scale,metric=[max(v['e'] for v in p['geometry']) for p in item['trials']])),flush=True)
        if scale is None:break
        worlds=[lie.advance(z,x,scale) for z in worlds]
    rep['final']=[geometry(z,cfg) for z in worlds]
    for i,z in enumerate(worlds):np.savez_compressed(out/f'expanded-spindle-{i}.npz',**{k:z[k] for k in ('jets','s','u','times','poles','pole_normals','G')})
    save();print('EXPANDED_SPINDLE_FINAL',json.dumps(rep['final']),flush=True)


if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))

"""Measure the actual Cartesian six-jet, its quarter-registered landmarks and its reflected normal balls."""
import json
import sys
import time
import traceback
from pathlib import Path

import numpy as np
import r938_extend_the_exactly_closed_physical_meridians_to_one_disk_while_preserving_the_four_mirrors_of_every_angular_band as model
import r938_measure_the_complete_polar_disk_on_the_frozen_reached_radii_and_join_it_to_the_native_shoulder as measure

sp=model.sp
ORD=model.extension.ORD


def extremum(A,s,u):
    i,j=np.unravel_index(np.argmax(A),A.shape)
    return [float(A[i,j]),float(s[i]),float(u[j])]


def actual_marks(X,n,s,u):
    # Fit translations and the whole O(3) to eight equally weighted material
    # labels on each orbit. This works even if the saved numerical symmetry has a residual.
    A=X.reshape(len(s),4,n//4,3).transpose(0,2,1,3)
    A=np.concatenate((A,A*np.array([1.,1.,-1.])),axis=2)
    B=np.concatenate((np.roll(A[:,:,:4],-1,axis=2),np.roll(A[:,:,4:],-1,axis=2)),axis=2)
    ac=A-A.mean(axis=2,keepdims=True);bc=B-B.mean(axis=2,keepdims=True)
    C=ac.swapaxes(-1,-2)@bc/8
    val=((ac*ac+bc*bc).sum(axis=-1)).mean(axis=2)-2*np.linalg.svd(C,compute_uv=False).sum(axis=-1)
    bound=np.sqrt(np.maximum(val,0.))
    i,j=np.unravel_index(np.argmax(bound),bound.shape)
    return dict(rms_lower=extremum(bound,s,u[:n//4]),source_world=A[i,j],target_world=B[i,j])


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());tmp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    o=cfg['operator'];started=time.perf_counter_ns()
    doc=dict(status='entered',models=[],prior_meridian_optimizations_repeated=0,prior_common_clock_root_solves_repeated=0)
    def save():
        doc['inner_ns']=time.perf_counter_ns()-started
        p=out/'summary.tmp';p.write_text(json.dumps(sp.plain(doc),allow_nan=False)+'\n');p.replace(out/'summary.json')
    def emit(tag,record):print(tag,json.dumps(sp.plain(record),allow_nan=False),flush=True)
    def load(key):
        f=cfg['input_objects'][key];p=tmp/f['name']
        if sp.info(p)!=f:raise ValueError('Unregistered input '+key)
        if p.suffix=='.json':return json.loads(p.read_bytes())
        with np.load(p,allow_pickle=False) as z:return {k:z[k].copy() for k in z.files}
    def archive(name,**fields):
        p=out/name;np.savez_compressed(p,**fields);return sp.info(p)
    try:
        save()
        raw=load('root');proof=load('proof');held=load('held');state=load('state');native=load('native')
        if not proof['existence'] or not proof['cycles'][-1]['simultaneous_continuous_root']:raise ValueError('Missing continuous common-root predecessor')
        mer=model.Meridians(raw,proof);radius=model.Radius(mer,raw,o['reference_stations'])
        R=mer.R;H=mer.H;B=1/mer.r;rs=held['rho']
        P,v,k=radius.evaluate(rs);cur=mer.values(rs)[0];pos=cur[0].copy();pos[:,:,1]*=-1
        h0=radius.evaluate(np.array([R]));ids=np.linspace(0,len(radius.x)-2,3073).astype(int)
        vv=R*(radius.x[ids]+.41*(radius.x[ids+1]-radius.x[ids]))
        jm=sp.NativeRuling.restore(state)
        doc['parent']=dict(P_end=h0[0][0],v_end=h0[1][0],physical_endpoint_target=[float(raw['Pj']),-float(raw['vj'])],
            independent_radius_discrepancy=np.max(abs(P-held['P'])),independent_slope_discrepancy=np.max(abs(v-held['P_rho'])),
            independent_position_discrepancy=np.max(abs(pos-held['pos'])),ode_radius_discrepancy=radius.ode_max_value_residual,
            continuous_acceleration_representation_K_discrepancy=np.max(abs(radius.evaluate(vv)[2]-radius.true_k(vv/R))),
            exact_root_scope='The measured field uses the stored numerical multiplier pair and midpoint representatives of the proved small density corrections. The existence box in the predecessor contains a continuous exact root.')
        emit('CARTESIAN_REGISTERED_DISK_PARENT',doc['parent']);save()
        hard=[native['X'][::o['hard_stride']],native['N'][::o['hard_stride']]]
        ha=np.arange(107)*2*np.pi/107
        for t in [0.,.004,.008,o['true_seam_distance']]:
            D=jm.rectangle(t,ha)[0];N=np.cross(D[0,1],D[1,0]);N/=np.linalg.norm(N,axis=-1,keepdims=True)
            hard=[np.vstack((a,b)) for a,b in zip(hard,(D[0,0],N))]
        for d in o['designs']:
            opt=dict(o,width_fractions=d['width_fractions'])
            surf=model.Disk(mer,radius,raw,jm,opt);scale=d['scale'];cap=d['cap'];u4=surf.mir
            definition=archive('canonical-registered-polar-disk-'+d['id']+'.npz',
                 corrected_turning_density=mer.coeff,polar_acceleration_coefficients=radius.acc.c,polar_acceleration_breaks=radius.acc.x,
                 log_radius_knots=surf.y,angular_acceleration=surf.dtab,frequency_edges=surf.band,physical_band_widths=surf.widths,
                 relative_clock_windows=raw['windows'],numerical_clock_amplitudes=raw['amplitudes'],scale=scale,cap=cap,R=R,H=H,r=mer.r,
                 donor_state_sha256=cfg['input_objects']['state']['sha256'],raw_sha256=cfg['input_objects']['root']['sha256'],
                 **{'angular_primary_'+str(i):coef for i,(kk,coef) in enumerate(surf.fourier)})
            rec=dict(id=d['id'],canonical_definition=definition,layouts=[]);doc['models'].append(rec);save()
            s=rs[1:];p,v,k=radius.evaluate(s);W=surf.evaluate(s,u4,scale,cap);rep,N,I,ev=measure.summarize(W,p,s,u4,H)
            obs=np.stack((np.stack((W[0,:,0,0],W[0,:,1,1]),axis=1),H-W[0,:,:2,2]),axis=-1)
            nr=-sp.dot(W[3],N)/sp.dot(W[1],W[1]);le=-sp.dot(W[5],N)/sp.dot(W[2],W[2])
            dg=np.stack((2*sp.dot(W[1],W[4]),(sp.dot(W[4],W[2])+sp.dot(W[1],W[5]))/p[:,None],2*sp.dot(W[2],W[5])/p[:,None]**2))
            th=np.arctan2(-W[1,:,:2,2],np.stack((W[1,:,0,0],W[1,:,1,1]),axis=1))
            q=model.extension.m.quarter(rs/R,np.r_[0.,p],np.r_[1.,v],np.r_[radius.K0,k],np.vstack((np.zeros(2),th)),
                              np.concatenate((np.zeros((1,2,2)),obs)),B)
            rec['mirrors']=dict(maximum_axis_position_change=np.max(abs(obs-held['pos'][1:])),
                angular_bands_mirror_values_and_slopes=np.max([np.max(abs(v0[:,:2])) for v0 in surf.axis_rim[:-1]]),
                common_hard_projection_by_radial_and_angular_order=np.max(abs(surf.axis_rim[-1]),axis=(2,3)),
                raw_final_transverse_adjustment=np.max(abs(surf.force_pre_closure)),
                maximum_meridional_curvature_change=np.max(abs(nr[:,:2]-held['n'][1:])),
                maximum_transverse_curvature_change=np.max(abs(le[:,:2]-held['ell'][1:])),
                max_abs_Gauss_identity=np.max(abs(nr*le-k[:,None])),normalized_Gram=rep['metric_peak'],
                angular_first_derivative_of_normalized_Gram=np.max(abs(dg),axis=(1,2)),quarter_excess=np.max(q,axis=1))
            emit('CARTESIAN_REGISTERED_DISK_AXES',dict(id=d['id'],**rec['mirrors']));save()
            for index,(ns,na,sh) in enumerate(o['layouts']):
                s=R*np.unique(np.r_[np.geomspace(2e-5,.0041,6),(np.arange(ns)+sh)/ns,1-np.array([.085,.053,.021,.011,.0063,.002,.00061,.00019]),1])
                ring=(np.arange(na)+sh)*2*np.pi/na
                u=np.unique(np.r_[ring,u4,np.mod(u4[:,None]+np.array([-.02,-.007,-.002,.002,.007,.02]),2*np.pi).ravel()])
                p,v,k=radius.evaluate(s);W=surf.evaluate(s,u,scale,cap);rep,N,I,ev=measure.summarize(W,p,s,u,H)
                j=np.searchsorted(u,ring);assert np.array_equal(u[j],ring) and na%4==0
                marks=actual_marks(W[0][:,j],na,s,ring)
                hardjets=jm.rectangle(surf.hard_distance,u)[0]
                errors=[np.max(abs(W[jj,-1]-(-1)**a*hardjets[a,b])) for jj,(a,b) in enumerate(ORD)]
                geo=measure.cloud_check(W,N,hard,mer.r,o['ball_radial'],o['ball_angular'],H)
                hh=archive('complete-registered-disk-six-jets-'+d['id']+'-'+str(index)+'.npz',rho=s,u=u,P=p,P_rho=v,K=k,
                        six_physical_jets=W,physical_normal=N,material_angular_origin=sh,design=d['id'])
                result=dict(index=index,canonical_definition=definition['sha256'],actual=rep,controls=marks,
                            observed_reflected_geometry=geo,hard_rim_six_errors=errors,field=hh)
                rec['layouts'].append(result);emit('CARTESIAN_REGISTERED_DISK_FULL',dict(id=d['id'],**result));save()
        doc['status']='complete';save()
    except BaseException as e:
        doc.update(status='partial',error=repr(e),traceback=traceback.format_exc());save();raise
    finally:emit('CARTESIAN_REGISTERED_DISK_FINAL',dict(status=doc['status'],inner_ns=doc['inner_ns'],error=doc.get('error')))

if __name__=='__main__':main()

"""Read the full frequency-propagated disk on two independent material layouts and the registered mirror grid."""
import json
import sys
import time
import traceback
from pathlib import Path

import numpy as np
import r938_propagate_each_registered_shoulder_frequency_with_its_own_physical_length_and_restore_the_transverse_mirror_shape as modal
import r938_measure_the_entire_registered_polar_disk_its_true_reflected_diameter_and_the_best_rigid_fit_of_its_material_quarter_orbits as former

parent=modal.parent
sp=modal.sp
measure=former.measure


def hard_cloud(ruling,native,o):
    hard=[native['X'][::o['hard_stride']],native['N'][::o['hard_stride']]]
    u=np.arange(113)*2*np.pi/113
    for t in [0.,.004,.008,o['true_seam_distance']]:
        W=ruling.rectangle(t,u)[0];n=np.cross(W[0,1],W[1,0]);n/=np.linalg.norm(n,axis=-1,keepdims=True)
        hard=[np.vstack((a,b)) for a,b in zip(hard,(W[0,0],n))]
    return hard


def quarter_orbits(X,s,u):
    n=len(u);quarter=former.actual_marks(X,n,s,u)
    best=[];yaw_excess=[]
    for j in range(n//4+1):
        th=2*np.pi*j/n;co=np.cos(th);si=np.sin(th)
        rot=np.array([[co,si,0],[-si,co,0],[0,0,1.]])
        Y=np.roll(X,-j,axis=1)
        err=np.linalg.norm(X@rot-Y,axis=-1)
        best.append([th,*former.extremum(err,s,u)])
        if j==n//4:
            cross=X[:,:,0]*Y[:,:,1]-X[:,:,1]*Y[:,:,0]
            yaw_excess=[float(np.min(cross)),float(np.min(X[:,:,2]*Y[:,:,2]))]
    return dict(quarter=quarter,largest_sampled_residual_for_one_rigid_yaw_at_each_phase=max(best,key=lambda a:a[1]),
                quarter_single_rotation=best[-1],quarter_signs=yaw_excess,sampled_phases=len(best))


def axes(surface,held,scale,width):
    rs=held['rho'];s=rs[1:];R=surface.R;H=surface.H
    p,v,k=surface.radius.evaluate(s);W=surface.evaluate(s,surface.mir,scale,width)
    rep,N,I,ev=measure.summarize(W,p,s,surface.mir,H)
    obs=np.stack((np.stack((W[0,:,0,0],W[0,:,1,1]),axis=1),H-W[0,:,:2,2]),axis=-1)
    th=np.arctan2(-W[1,:,:2,2],np.stack((W[1,:,0,0],W[1,:,1,1]),axis=1))
    nr=-sp.dot(W[3],N)/sp.dot(W[1],W[1]);le=-sp.dot(W[5],N)/sp.dot(W[2],W[2])
    q=parent.extension.m.quarter(rs/R,np.r_[0.,p],np.r_[1.,v],np.r_[surface.radius.K0,k],np.vstack((np.zeros(2),th)),
                    np.concatenate((np.zeros((1,2,2)),obs)),surface.B)
    stable=surface.radius.transverse(s,surface.ell)
    def loc(e):
        i,j=np.unravel_index(np.argmax(abs(e)),e.shape)
        return dict(absolute=float(abs(e[i,j])),rho=float(s[i]),axis=int(j),actual=float(le[i,j]),
                   stored=float(held['ell'][i+1,j]),continuous_ratio=float(stable[i,j]),n=float(nr[i,j]),K=float(k[i]))
    return dict(position_error=float(np.max(abs(obs-held['pos'][1:]))),meridional_curvature_error=float(np.max(abs(nr[:,:2]-held['n'][1:]))),
                transverse_against_saved=loc(le[:,:2]-held['ell'][1:]),transverse_against_stable_ratio=loc(le[:,:2]-stable),
                ratio_against_saved=loc(stable-held['ell'][1:]),reference_Gauss_error=float(np.max(abs(le*nr-k[:,None]))),
                Gram=rep['metric_peak'],hard_transverse_direct_difference=float(np.max(abs(surface.force_pre_closure))),quarter_excess=np.max(q,axis=1))


def old_peak(saved,canonical,new_surface):
    # Attribute the curvature of the saved world at the two measured sharp sites.
    # Only these sites are evaluated in the old mode decomposition.
    base=parent.Disk.__new__(parent.Disk);base.__dict__.update(new_surface.__dict__)
    edges=canonical['frequency_edges']
    base.fourier=[(np.arange(lo,hi),canonical['angular_primary_'+str(i)])
                  for i,(lo,hi) in enumerate(zip(np.r_[0,edges[:-1]],edges))]
    base.rim_cache={};base.axis_raw=base.raw(base.mir)
    out=[]
    for s0,u0 in [(1.6959320595500875,3.7207396492921903),(.9751606652967504,5.7683848610069655)]:
        i=np.argmin(abs(saved['rho']-s0));j=np.argmin(abs(saved['u']-u0));s=saved['rho'][i:i+1];u=saved['u'][j:j+1]
        if abs(s[0]-s0)+abs(u[0]-u0)>1e-12:raise ValueError('Previous peak changed its material label')
        X,T,U,A,M,D=saved['six_physical_jets'][:,i,j];N=saved['physical_normal'][i,j]
        F=np.stack((T,U),axis=-1);C=np.linalg.inv(np.linalg.cholesky(F.T@F))
        II=-np.array([[N@A,N@M],[N@M,N@D]]);val,V=np.linalg.eigh(C@II@C.T)
        where=np.argmax(abs(val));a,b=C.T@V[:,where]
        def second(Q):return float(-N@(a*a*Q[2,0,0]+2*a*b*Q[1,1,0]+b*b*Q[0,2,0]))
        low=second(base.low(s,u)[:,:,0])
        vals=[]
        for w,trace in zip(canonical['physical_band_widths'],base.rim_data(u)):
            c=sp.cardinal(s-base.R,w,1)[:,:,0]
            vals.append(second(np.einsum('ia,ajuc->ijuc',c,trace)))
        out.append(dict(rho=s0,u=u0,stored_curvature=val[where],low_position_part=low,
                        physical_band_parts=vals,angular_acceleration_part=float(val[where]-low-sum(vals))))
    return out


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());tmp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    o=cfg['operator'];start=time.perf_counter_ns();doc=dict(status='entered',worlds=[],old_world_evaluations=0)
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start;p=out/'summary.tmp'
        p.write_text(json.dumps(sp.plain(doc),allow_nan=False)+'\n');p.replace(out/'summary.json')
    def emit(k,d):print(k,json.dumps(sp.plain(d),allow_nan=False),flush=True)
    def read(key):
        item=cfg['input_objects'][key];p=tmp/item['name']
        check=sp.info(p)
        if check['sha256']!=item['sha256'] or ('bytes' in item and check['bytes']!=item['bytes']):raise ValueError('Changed input '+key)
        if p.suffix=='.json':return json.loads(p.read_bytes())
        with np.load(p,allow_pickle=False) as z:return {k:z[k].copy() for k in z.files}
    def arch(name,**args):
        p=out/name;np.savez_compressed(p,**args);return sp.info(p)
    try:
        save()
        raw=read('root');held=read('held');proof=read('proof');canon=read('canonical');past=read('previous_six')
        mer=parent.Meridians(raw,proof)
        if not np.array_equal(mer.coeff,canon['corrected_turning_density']):raise ValueError('Physical meridians changed')
        radius=modal.RestoredRadius(mer,raw,canon);jm=sp.NativeRuling.restore(read('state'));hard=hard_cloud(jm,read('native'),o)
        S=None
        for j,d in enumerate(o['designs']):
            model=modal.Surface(mer,radius,jm,raw,held,canon,o,d,spectrum=S);S=model.spec
            if j==0:
                doc['former_peak_decomposition']=old_peak(past,canon,model);emit('FREQUENCY_CONTINUATION_PREVIOUS_PEAK',doc['former_peak_decomposition'])
                common=arch('fully-resolved-original-material-shoulder-primary-fourier-traces.npz',k=S.k,coefficients=S.coeff,angle_count=o['angular_source_count'],
                            raw_sha256=cfg['input_objects']['root']['sha256'],source_state=cfg['input_objects']['state']['sha256'])
                doc['common_spectrum_file']=common
            rec=dict(design=d,layouts=[],mirrors=axes(model,held,d['scale'],d['cap']));doc['worlds'].append(rec);save()
            rec['definition']=arch('individually-propagated-world-definition-'+str(j)+'.npz',log_rho_knots=model.y,angular_acceleration=model.dtab,
               decay=model.rate,physical_outer_width=model.width,scale=d['scale'],cap=d['cap'],R=mer.R,H=mer.H,r=mer.r,
               original_spectrum=doc['common_spectrum_file']['sha256'],previous_clock_definition=cfg['input_objects']['canonical']['sha256'])
            emit('FREQUENCY_CONTINUATION_AXES',dict(index=j,mirrors=rec['mirrors'],definition=rec['definition']));save()
            for l,(ns,na,shift) in enumerate(o['layouts']):
                s=mer.R*np.unique(np.r_[(np.arange(ns)+shift)/ns,np.geomspace(.000034,.0045,5),1-np.geomspace(6e-6,.17,39),1.,
                         np.array([1.6959320595500875,.9751606652967504,1.6908174130964453])/mer.R])
                s[-1]=mer.R
                ring=(np.arange(na)+shift)*2*np.pi/na
                u=np.unique(np.r_[ring,model.mir,3.7207396492921903,5.7683848610069655,5.717574619297098,
                   np.mod(model.mir[:,None]+np.array([-.019,-.006,-.0019,.0019,.006,.019]),2*np.pi).ravel()])
                p,v,k=radius.evaluate(s);W=model.evaluate(s,u,d['scale'],d['cap']);rep,N,I,shape=measure.summarize(W,p,s,u,mer.H)
                jj=np.searchsorted(u,ring);assert np.array_equal(u[jj],ring)
                marks=quarter_orbits(W[0][:,jj],s,ring);geo=measure.cloud_check(W,N,hard,mer.r,o['ball_radial'],o['ball_angular'],mer.H)
                J=jm.rectangle(o['true_seam_distance'],u)[0];err=[np.max(abs(W[i,-1]-(-1)**a*J[a,b])) for i,(a,b) in enumerate(former.ORD)]
                f=arch('physical-disk-frequency-continuation-'+str(j)+'-'+str(l)+'.npz',rho=s,u=u,P=p,P_rho=v,K=k,six_physical_jets=W,physical_normal=N)
                rec['layouts'].append(dict(index=l,actual=rep,marks=marks,geometry=geo,hard_six_errors=err,object=f))
                emit('FREQUENCY_CONTINUATION_WHOLE',dict(index=j,**rec['layouts'][-1]));save()
        doc['status']='complete';save()
    except BaseException as exc:
        doc.update(status='partial',error=repr(exc),traceback=traceback.format_exc());save();raise
    finally:emit('FREQUENCY_CONTINUATION_FINAL',dict(status=doc['status'],inner_ns=doc['inner_ns'],error=doc.get('error')))

if __name__=='__main__':main()

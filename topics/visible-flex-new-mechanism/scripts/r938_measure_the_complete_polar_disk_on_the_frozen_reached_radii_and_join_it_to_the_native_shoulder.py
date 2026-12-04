"""Measure the actual Cartesian disk generated from the two accepted meridians, both native rim jets and the same radial metric."""
import json,sys,time,traceback
from pathlib import Path
import numpy as np
from scipy.spatial.distance import cdist
import r938_extend_the_two_reached_polar_meridian_jets_to_one_complete_cartesian_disk_with_bounded_angular_acceleration as model
sp=model.sp;m=model.m
ORD=model.ORD


def summarize(W,P,s,u,H):
    X,T,U,A,M,D=W;n=np.cross(T,U);area=sp.norm(n);N=n/np.maximum(area[:,:,None],1e-26)
    b=P[:,None,None];G=np.stack((T,U/b),axis=-1);I=G.transpose(0,1,3,2)@G
    val=np.linalg.eigvalsh(I);err=np.max(abs(val-1),axis=-1)
    nA=sp.dot(A,N);nM=sp.dot(M,N)/b[:,:,0];nD=sp.dot(D,N)/b[:,:,0]**2
    II=np.stack((-nA,-nM,-nM,-nD),axis=-1).reshape(I.shape)
    k=np.full_like(val,0.)
    good=val[:,:,0]>1e-12
    if good.any():
        inv=np.linalg.inv(np.linalg.cholesky(I[good]));k[good]=np.linalg.eigvalsh(inv@II[good]@inv.transpose(0,2,1))
    if np.all(~good):raise ValueError('Entire angular disk is singular')
    def point(F,largest=True):
        i,j=np.unravel_index((np.argmax(F) if largest else np.argmin(F)),F.shape)
        return [float(F[i,j]),float(s[i]),float(u[j])]
    rr=sp.norm(X);origin_support=sp.dot(X,N)
    kr=np.where(good,np.maximum(abs(k[:,:,0]),abs(k[:,:,1])),0.)
    return dict(metric_peak=point(err),minimum_metric_eigenvalue=point(val[:,:,0],False),principal_curvature_peak_on_immersed_points=point(kr),
                bad_metric_points=int((~good).sum()),minimum_determinant=point(np.prod(val,axis=-1),False),
                maximum_origin_radius=point(rr),minimum_origin_support=point(origin_support,False),
                minimum_height=point(X[:,:,2],False),negative_shape_points=int((k[:,:,0]<0).sum()),
                minimum_gauss_curvature=point(np.prod(k,axis=-1),False)),N,I,k


def cloud_check(W,N,hard,r,nr,na,H):
    X=W[0];ii=np.unique(np.round(np.linspace(0,len(X)-1,min(nr,len(X)))).astype(int))
    jj=np.unique(np.round(np.linspace(0,X.shape[1],min(na,X.shape[1]),endpoint=False)).astype(int))%X.shape[1]
    x=np.vstack(([0,0,H],X[ii][:,jj].reshape(-1,3),hard[0]))
    normal=np.vstack(([0,0,1],N[ii][:,jj].reshape(-1,3),hard[1]))
    flip=np.array([1.,1.,-1.]);x=np.vstack((x,x*flip));normal=np.vstack((normal,normal*flip))
    # The original source can duplicate a geometric point in its last few bits.
    # Keep all actual pairs and report a strictly positive violation as measured.
    bal=sp.balls(x,normal,r,28)
    diam=0.;idx=None
    for i in range(0,len(x),36):
        d=cdist(x[i:i+36],x);a,b=np.unravel_index(np.argmax(d),d.shape)
        if d[a,b]>diam:diam=float(d[a,b]);idx=[int(i+a),int(b)]
    return dict(normal_balls=bal,radius=r,diameter_lower=diam,diameter_pair=idx,
                second_read_radius_from_observed_diameter=diam/10,
                balls_at_observed_diameter=(sp.balls(x,normal,diam/10,28) if abs(diam/10-r)>1e-8 else bal))


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());tmp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    opt=cfg['full_disk'];t0=time.perf_counter_ns();doc=dict(status='entered',old_radius_fits=0,old_axis_fits=0,old_quarter_fits=0,models=[])
    def save():
        doc['inner_ns']=time.perf_counter_ns()-t0;p=out/'summary.tmp';p.write_text(json.dumps(sp.plain(doc),allow_nan=False)+'\n');p.replace(out/'summary.json')
    def emit(tag,z):print(tag,json.dumps(sp.plain(z),allow_nan=False),flush=True)
    try:
        save()
        def get(k):
            obj=cfg['input_objects'][k];p=tmp/obj['name']
            if sp.info(p)!=obj:raise ValueError('Changed awarded '+k)
            return np.load(p)
        with get('state') as f:ruling=sp.NativeRuling.restore(f)
        with get('definition') as f:surface=model.Polar(f,ruling,opt)
        R,H,B=surface.R,surface.H,surface.B;u4=surface.mir
        with get('selected_held') as f:old={k:f[k] for k in ('s','P','P_rho','theta','pos','n','ell','quarter')}
        with get('native') as f:hard=(f['X'][::opt['hard_stride']],f['N'][::opt['hard_stride']])
        # Include a true open portion of the restored flat shoulder; it is the same
        # continuous ruled map on the far side of the seam for every design below.
        aa=np.arange(83)*2*np.pi/83
        for t in [0.,.004,.008,opt['true_seam_distance']]:
            ww=ruling.rectangle(t,aa)[0];xx=ww[0,0];nu=np.cross(ww[0,1],ww[1,0]);nu/=np.linalg.norm(nu,axis=-1,keepdims=True)
            hard=tuple(np.vstack((a,b)) for a,b in zip(hard,(xx,nu)))
        ov=surface.trace_s;data=dict(radial_velocity_knots=ov,log_radius_knots=surface.y,angular_acceleration_D=surface.dtab,
                                     native_frequency_groups=surface.band,native_radial_cardinal_widths=surface.widths,
                                     Pj=surface.Pj,R=R,H=H,B=B,origin_z=opt['origin_z'])
        for i,vel in enumerate(surface.vel):data['meridian_velocity_Bernstein_'+str(i)]=vel.c
        for i,(k,co) in enumerate(surface.fourier):data['frequency_group_'+str(i)]=k;data['native_primary_residual_'+str(i)]=co
        fp=out/'common-complete-polar-position-primitives-on-the-selected-meridians.npz';np.savez_compressed(fp,**data)
        pp=surface.radius.evaluate(old['s'])[0];pre=surface.curve(old['s'])[0]
        pre_z=H-pre[:,:,1];pre_reference=np.stack((pre[:,:,0],pre_z),axis=2)
        result=dict(definition=sp.info(fp),rho_stations=len(ov),native_primary_samples=opt['native_sampling'],
                    integrated_meridian_endpoint_errors=surface.integration_error,
                    maximum_unrepaired_curve_position_error=float(np.max(abs(pre_reference-old['pos']))),
                    original_radius_identity=float(np.max(abs(old['P']-pp))),
                    pre_zeroing_final_transverse_residual=float(np.max(abs(surface.force_pre_closure))))
        doc['common']=result;emit('COMPLETE_REACHED_POLAR_COMMON',result);save()
        for iz,(scale,cap) in enumerate(opt['extensions']):
            rec=dict(index=iz,log_scale=scale,angular_width=cap,layouts=[]);doc['models'].append(rec)
            # The entire mirror family is re-read from this actual position.
            s=old['s'][1:];P,v,K=surface.radius.evaluate(s);u=u4[:2]
            W=surface.evaluate(s,u,scale,cap);rep,N,I,curv=summarize(W,P,s,u,H)
            pos=np.stack([W[0,:,0,0],W[0,:,1,1]],axis=1);z=H-W[0,:,:,2];pq=np.stack((pos,z),axis=2)
            tang=W[1];th=np.arctan2(-tang[:,:,2],np.stack((tang[:,0,0],tang[:,1,1]),axis=1))
            q=m.quarter(np.r_[0.,s]/R,np.r_[0.,P],np.r_[1.,v],np.r_[surface.radius.K0,K],
                        np.vstack((np.zeros(2),th)),np.concatenate((np.zeros((1,2,2)),pq)),B)
            nr=-sp.dot(W[3],N)/sp.dot(W[1],W[1]);le=-sp.dot(W[5],N)/sp.dot(W[2],W[2])
            angular=np.stack((2*sp.dot(W[1],W[4]),(sp.dot(W[4],W[2])+sp.dot(W[1],W[5]))/P[:,None],
                              2*sp.dot(W[2],W[5])/P[:,None]**2))
            rec['actual_two_axes']=dict(maximum_position_change=float(np.max(abs(pq-old['pos'][1:]))),
                maximum_meridional_curvature_change=float(np.max(abs(nr-old['n'][1:]))),
                maximum_transverse_curvature_change=float(np.max(abs(le-old['ell'][1:]))),
                curvature_identity_residual=float(np.max(abs(nr*le-K[:,None]))),Gram=rep['metric_peak'],
                angular_derivative_normalized_Gram=np.max(abs(angular),axis=(1,2)),four_frames=np.max(q,axis=1),
                maximum_actual_curvature=rep['principal_curvature_peak_on_immersed_points'])
            emit('COMPLETE_REACHED_POLAR_AXES',dict(index=iz,**rec['actual_two_axes']))
            for j,(nn,na,shift) in enumerate(opt['layouts']):
                s=R*np.unique(np.r_[.00012,.00045,.0012,(np.arange(nn)+shift)/nn,
                                     [.939,.965,.985,.994,.998,.9997,.99993],1.])
                u=np.unique(np.r_[model.TAU*(np.arange(na)+shift)/na,u4,
                                    np.mod(u4[:,None]+np.array([-.014,-.003,.003,.014])[None,:],model.TAU).ravel()])
                p,v,k=surface.radius.evaluate(s);W=surface.evaluate(s,u,scale,cap);rep,N,_,_=summarize(W,p,s,u,H)
                hardjet=ruling.rectangle(opt['true_seam_distance'],u)[0]
                err=[float(np.max(abs(W[l,-1]-(-1)**i*hardjet[i,b]))) for l,(i,b) in enumerate(ORD)]
                cr=cloud_check(W,N,hard,H/5,opt['ball_radial'],opt['ball_angular'],H)
                stats=dict(shape=list(W.shape),actual=rep,coordinatewise_hard_six_errors=err,reflected_cloud=cr)
                f=out/('whole-cartesian-polar-surface-and-true-six-jets-%d-%d.npz'%(iz,j))
                np.savez_compressed(f,physical_radius=s,material_u=u,six_jets_outward=W,actual_normal=N,
                                    P=p,P_rho=v,K=k,angular_width=cap,log_scale=scale,source_definition=cfg['input_objects']['definition']['name'])
                stats['object']=sp.info(f);rec['layouts'].append(stats);emit('COMPLETE_REACHED_POLAR_WORLD',dict(index=iz,layout=j,**stats));save()
        doc['status']='complete';doc['scope']='Each complete finite position uses a single integrated velocity spline on each mirror, the original native ruling for its three full radial traces and its open outer collar, and the exact two primitives of one continuous angular acceleration interpolant. The frozen reference radius is unchanged. Axis discrepancies and all three families of finite world measurements are reported. Sampled curvature and ball checks do not certify a closed tube.';save()
    except BaseException as e:
        doc.update(status='partial',error=repr(e),traceback=traceback.format_exc());save();raise
    finally:emit('COMPLETE_REACHED_POLAR_FINAL',dict(status=doc['status'],inner_ns=doc['inner_ns'],error=doc.get('error')))
if __name__=='__main__':main()

"""Read two independent complete negative shoulders and one single registered closed trial."""
import argparse
import hashlib
import json
from pathlib import Path
import time
import traceback
import numpy as np
from scipy.signal import resample
from scipy.spatial import cKDTree

import r938_develop_the_full_relief_waist_in_fixed_turning_labels_and_a_rising_negative_curvature as model
import r938_read_a_registered_negative_shoulder_and_positive_spindle_as_one_closed_trial_position as geom


def record(path,**arrays):
    np.savez_compressed(path,**arrays)
    with path.open('rb') as f:return dict(name=path.name,bytes=path.stat().st_size,sha256=hashlib.file_digest(f,'sha256').hexdigest())


def angular_closure(s,E):
    p,v,pp,q,cb,C,m,n,speed=E.physical_shapes(s,E.state)
    theta=np.arange(2*E.n)*np.pi/E.n;rho=E.wa.radius(theta)[0]
    C,m=resample(np.stack((C,m)),2*E.n,axis=1)
    X,T,e,N=E.body
    R=np.stack((e[0],T[0],N[0]),axis=1);start=R.copy()
    pos=X[0].copy();frame_error=0.;pos_error=0.;h=2*np.pi/E.n
    def deriv(j,F):
        j%=len(theta);w=rho[j]
        a=1/C[j];b=p*m[j]
        B=w*np.array(((0.,v,-a),(-v,0.,-b),(a,b,0.)))
        return F@B,p*w*F[:,0]
    for j in range(E.n):
        j2=2*j
        a,xa=deriv(j2,R);b,xb=deriv(j2+1,R+h*a/2)
        c,xc=deriv(j2+1,R+h*b/2);d,xd=deriv(j2+2,R+h*c)
        R+=h*(a+2*b+2*c+d)/6;pos+=h*(xa+2*xb+2*xc+xd)/6
        k=(j+1)%E.n
        frame_error=max(frame_error,float(np.linalg.norm(R-np.stack((e[k],T[k],N[k]),axis=1))))
        pos_error=max(pos_error,float(np.linalg.norm(pos-X[k])))
    return dict(SE3_frame_closure=float(np.linalg.norm(R-start)),position_closure=float(np.linalg.norm(pos-X[0])),
                max_frame_vs_radial=frame_error,max_position_vs_radial=pos_error,
                independent_tangent_period=float(np.linalg.norm(2*np.pi*p*np.mean(e*E.rho[:,None],axis=0))))


def level(root,opt,design,times,labels,doc,save):
    n=opt['angles'];wa=model.Waist(design,opt['waist_gauss'])
    mer=model.Meridian(design);E=model.Evolution(mer,wa,n);ar=geom.AngleRead(wa,labels,n)
    log=dict(options=opt,waist=dict(mean_window=wa.mu,plateau_radius=wa.rhostar,
        x_tip=float(wa.R*wa.A),y_tip=float(wa.R*wa.B),quarter_witness=wa.R*(wa.A-wa.B),
        material_halfwidth=.09*wa.rhostar),rings=[])
    doc['levels'].append(log);save()
    coeffs=[];states=[];jets=[];values=[];origin=None;pieces=[]
    def checkpoint():
        log['restorable']=record(root/f'shoulder-{n}-restorable-field.npz',s=times[:len(coeffs)],
             t=times[:len(coeffs)],theta=E.theta,material_u=E.u,rho=E.rho,rho_theta=E.rhot,
             residual_C_and_signed_Y=np.array(states),meridian=np.array(values),
             shoulder_primary_coefficients=np.array(coeffs),material_labels=labels,six_at_labels=np.array(jets),
             final_unprojected_radial_frame=E.body,mean_window=wa.mu,
             metric_columns=np.array(['p','p_s','p_ss','sqrt(p_ss/p)']),
             shape_convention='inward N=T cross e; C=1/(p ell), Y=p^2 C m; actual primary X,T,nN at s knots',
             single_map='quintic Hermite in physical s for the three radial traces, full real Fourier in theta, u=int rho; analytic corrections for s<.005 as in projected_station')
        save()
    for i,t in enumerate(times):
        if i:E.advance(times[i-1],t,opt['max_step'],opt['cfl'])
        raw,lmn,metrics=E.quantities(t);primary=raw[[0,1,3]]
        cf,original=geom.modes(primary)
        if origin is None:origin=cf.copy()
        at_labels=geom.projected_station(wa,mer,t,ar,cf,origin)
        v=mer.data(t);values.append(v);states.append(E.state.copy())
        jets.append(at_labels);coeffs.append(cf)
        met=geom.measures(at_labels[:,None],.25,np.array([v[0]]))
        log['rings'].append(dict(t=float(t),raw_full_grid=metrics,registered=met,
            parity_coefficient_l1_max=float(np.max(np.sum(abs(cf-original),axis=-2))),
            integration=dict(accepted=E.steps,rejected_stages=E.rejections,max_observed_angular_speed=E.max_speed,max_accepted_CFL=E.max_cfl)))
        piece=root/f'shoulder-{n}-station-{i:03}.npz'
        log['rings'][-1]['partial_field']=record(piece,physical_s=t,theta=E.theta,material_u=E.u,
            physical_clock=v,residual_C_and_signed_Y=E.state,radial_body=E.body,
            primary_coefficients=cf,material_labels=labels,six_at_labels=at_labels)
        pieces.append(piece);save()
    checkpoint()
    # The consolidated file now retains all completed states. Until this point each completed circle
    # already has its own independently readable checkpoint if a later step raises.
    for piece,row in zip(pieces,log['rings'],strict=True):
        row['before_consolidation_sha256']=row.pop('partial_field')['sha256']
        piece.unlink()
    save()
    log['final_angular_development']=angular_closure(times[-1],E);save()
    check_idx=np.unique(np.r_[np.arange(0,len(times)-1,5),len(times)-2])
    sublabels=(labels[::4]+.37*(2*np.pi/len(labels)))%(2*np.pi)
    shifted=geom.AngleRead(wa,sublabels,n);midpos=[];midreads=[]
    for j in check_idx:
        at=times[j]+.61*(times[j+1]-times[j])
        V=geom.inside_shoulder(wa,mer,shifted,at,times,coeffs);midpos.append(V)
        midreads.append(dict(s=float(at),**geom.measures(V[:,None],.25,np.array([mer.data(at)[0]]))))
    log['independent_interior_position']=midreads;save()
    return dict(wa=wa,mer=mer,coeff=coeffs[-1],jets=np.array(jets),shape=lmn,midpos=np.array(midpos),
                theta=E.theta,body=E.body.copy(),origin=origin)


def slopes_and_ball(W):
    X,T,U=W[:3]
    C=np.cross(U,T);A=np.linalg.norm(C,axis=-1)
    if np.any(A<=1e-11):raise ArithmeticError('Degenerate closed-trial position')
    return X.reshape(-1,3),(C/A[...,None]).reshape(-1,3)


def full_pairs(xpoints,r):
    x=np.concatenate([o[0] for o in xpoints]);nu=np.concatenate([o[1] for o in xpoints])
    flip=np.array([1.,1.,-1.])
    X=np.concatenate((x,x*flip));N=np.concatenate((nu,nu*flip));tree=cKDTree(X)
    ans=[]
    for sign in (-1,1):
        dst,ind=tree.query(X+sign*r*N,k=1);j=np.argmin(dst)
        ans.append(dict(sign=sign,margin=float(dst[j]-r),source=X[j].tolist(),other=X[ind[j]].tolist(),
                        chord=float(np.linalg.norm(X[j]-X[ind[j]]))))
    return dict(samples=len(X),normal_ball_rows=ans,
                actual_opposite_diameter=float(2*np.max(np.linalg.norm(X,axis=1))))


def completed_trial(root,design,data,cap,labels):
    H=design['pole_height'];L=design['trial_bridge_length'];wa=data['wa'];mer=data['mer']
    carrier=geom.CompleteTrial(wa,mer,data['coeff'],cap,H,L);result=[]
    for rad,nu in design['trial_meshes']:
        x=np.linspace(0.,1.,rad);u=2*np.pi*np.arange(nu)/nu
        left,right=carrier.boundary(u);W=carrier.bridge(x,u)
        def pack(v):return np.stack([v[i,j] for i,j in geom.orders])
        left_six,right_six=pack(left),pack(right)
        cap_native=cap.endpoint(u)
        native=np.stack([cap_native[k] for k in ('X','T','U','TT','TU','UU')]);native[0,:,2]+=H
        cf=left_six[0]-right_six[0];chords=np.linalg.norm(cf,axis=1)
        g=np.sum(W[2]**2,axis=-1);bestp=np.sqrt((g.min(axis=1)+g.max(axis=1))/2)
        r=np.linspace(cap.r/(2*rad),cap.r,rad);disk=cap.evaluate(r[:,None],u[None,:])
        dW=np.stack((disk['X'].copy(),-disk['Xr']/cap.S,disk['Xu'],disk['Xrr']/cap.S**2,
                     -disk['Xru']/cap.S,disk['Xuu']))
        dW[0,...,2]+=H
        eps=geom.measures(dW,.25,cap.S*np.sin(r))
        eps['polar_principal_abs']=[cap.h/cap.S,1/(cap.h*cap.S)]
        points=[slopes_and_ball(W),slopes_and_ball(dW),
                slopes_and_ball(data['jets'].transpose(1,0,2,3)),
                (np.array([[0.,0.,H]]),np.array([[0.,0.,1.]]))]
        seams=[[float(z) for z in np.linalg.norm(W[:,i]-Y,axis=-1).max(axis=1)]
               for i,Y in ((0,left_six),(-1,right_six))]
        result.append(dict(mesh=[rad,nu],pose=dict(pole_height=H),
            mandatory_bridge_length_from_same_label_chord=float(chords.max()),
            active_label=float(u[np.argmax(chords)]),axial_chords=chords[[0,nu//4]].tolist(),
            length_only_trial=L,trial_seam_errors=seams,
            independent_disk_endpoint_vs_polar_derivatives=np.linalg.norm(native-right_six,axis=-1).max(axis=1).tolist(),
            trial=geom.measures(W,.25,bestp),meridian_radii_for_sampled_angular_gram_only=bestp.tolist(),
            cap=eps,full_sampled_normal_balls=full_pairs(points,.25)))
    # Uniform circle traces make a direct independent handoff in original u.
    left,right=carrier.boundary(labels)
    final_diff=np.linalg.norm(np.stack([left[i,j] for i,j in geom.orders])-data['jets'][-1],axis=-1).max(axis=1)
    for row in result:row['registered_shoulder_outlet_vs_last_spatial_station']=final_diff.tolist()
    blob=record(root/'both-full-registered-outlets.npz',u=labels,left=left,right=right,
                left_turning_theta=geom.register(wa,labels),
                trace_order='[physical radial derivative 0,1,2; original u derivative 0,1,2; u; Cartesian]',
                shoulder_s=design['shoulder_length'],pole_height=H,trial_length=L)
    return result,blob


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--config',type=Path,required=True);ap.add_argument('--out',type=Path,required=True)
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());d=cfg['design'];a.out.mkdir(exist_ok=True,parents=True)
    before=time.perf_counter_ns();doc=dict(status='entered',levels=[],previous_fits=0,previous_fields=0,old_Dirichlet_solves=0)
    def save():
        doc['inner_ns']=time.perf_counter_ns()-before
        temp=a.out/'summary.tmp';temp.write_text(json.dumps(doc,allow_nan=False)+'\n');temp.replace(a.out/'summary.json')
    save()
    try:
        times=np.unique(np.r_[np.linspace(0,d['shoulder_length'],d['stored_intervals']+1),
                        0.001,0.002,0.003,0.004,*d['curvature_window']])
        labels=np.arange(d['common_full_labels'])*2*np.pi/d['common_full_labels']
        levels=[]
        for opt in d['independent']:levels.append(level(a.out,opt,d,times,labels,doc,save))
        lh,hh=levels
        if len(hh['theta'])!=2*len(lh['theta']):raise ValueError('Independent nesting of original turning labels required')
        err=np.linalg.norm(lh['jets']-hh['jets'],axis=-1)
        doc['registered_refinement']={'each_ring':np.max(err,axis=-1).tolist(),'entire':np.max(err,axis=(0,2)).tolist(),
            'shifted_radial_and_angular_interior_six':np.linalg.norm(lh['midpos']-hh['midpos'],axis=-1).max(axis=(0,2)).tolist(),
            'same_theta_endpoint_shape':np.max(abs(lh['shape']-hh['shape'][:,::2]),axis=1).tolist(),
            'same_theta_endpoint_body':np.max(np.linalg.norm(lh['body']-hh['body'][:,::2],axis=-1),axis=1).tolist(),
            'same_matched_grid_u_discrepancy':float(np.max(abs(lh['wa'].evaluate(lh['theta'])[0]-hh['wa'].evaluate(hh['theta'][::2])[0])))}
        save()
        cap=geom.polar.design.Spindle(d['cap_scale'],d['cap_rim'],d['spindle_h'])
        doc['trial'],doc['boundary_object']=completed_trial(a.out,d,hh,cap,labels)
        doc['status']='complete';save()
    except Exception as e:
        doc.update(status='partial',exception=repr(e),traceback=traceback.format_exc());save();raise

if __name__=='__main__':main()

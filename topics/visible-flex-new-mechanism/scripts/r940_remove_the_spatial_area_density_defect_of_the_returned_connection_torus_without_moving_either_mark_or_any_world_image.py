"""A positive-density Moser transport on the actual complete connection/Gram world return."""
import json
import time
from pathlib import Path
import numpy as np
import r940_transport_two_positive_periodic_torus_area_densities_by_a_divergence_flux_fixing_both_material_witnesses as flux
import r940_move_the_registered_material_net_in_world_space_by_its_full_metric_and_levi_civita_connection_under_all_physical_guards as actual
fm=actual.maps
def grid(n,m,a=0.,b=0.):
    return np.stack(np.meshgrid((np.arange(n)+a)/n,(np.arange(m)+b)/m,indexing='ij'),axis=-1).reshape(-1,2)


def fields(body,t,p):
    st=body.m.at(t);c=st.b@body.Cstar
    f,g=fm.basis(p,body.m.anchors);i=min(15,int(16*t));a=16*t-i;co=(1-a)*body.C[i]+a*body.C[i+1]
    T=st.registered(c,p+f@co)[1];return (np.eye(2)+g@co)@T


def area(T):return np.linalg.norm(np.cross(T[:,0],T[:,1]),axis=1)


def prices(L,T,target):
    S=L@T;e=np.linalg.eigvalsh(S@S.swapaxes(1,2));logs=np.log(e);r=area(T)/target
    return dict(log=float(abs(logs).max()),relative=float(abs(e-1).max()),rms=float(np.sqrt(np.mean(logs**2))),
                log_area_range=[float(np.log(r).min()),float(np.log(r).max())],
                max_conformal_shape_log=float(((logs[:,1]-logs[:,0])/2).max()))


def main():
    tic=time.monotonic();body=actual.World();pool=Path('connection-step')
    result=json.loads(next(pool.rglob('true-connection-work-and-complete-torus-physical-spectrum.json')).read_text())
    items=list(pool.rglob('torus-spatial-world-controls-with-fixed-target-and-fixed-new-registration.npz'))
    if items:body.Cstar=np.load(items[0])['controls']
    elif result['accepted']==0 and result['new_control_norm']==0:body.Cstar=body.initial.copy()
    else:raise ArithmeticError('missing accepted connection field')
    xv=grid(67,39,.211,.37);ht=body.m.H(xv);rho=np.sqrt(np.linalg.det(ht))
    L=np.linalg.inv(np.linalg.cholesky(ht));hist=[];nets=[]
    for level,(n,m) in enumerate([(61,37),(103,57)]):
        p=grid(n,m);target=np.sqrt(np.linalg.det(body.m.H(p)));mean=target.mean()
        ts=[0.,.5,1.] if level==0 else np.linspace(0.,1.,33)
        rows=[];surrogate=[];extra=None
        for t in ts:
            t=float(t);rw=area(fields(body,t,p)).reshape(n,m);H0=target.reshape(n,m)
            eq=flux.Flux(H0,rw,body.m.anchors)
            X=eq.apply(xv,8,1);mapped=X[:,1:3]@fields(body,t,X[:,0]%1);pre=fields(body,t,xv)
            imap=eq.apply(body.m.anchors,12,1);mk=float(abs(imap[:,0]-body.m.anchors).max())
            sig=np.linalg.svd(X[:,1:3],compute_uv=False)[:,-1].min()
            current=prices(L,mapped,rho);original=prices(L,pre,rho);bg=float(np.log(rw.mean()/mean))
            defect=max(abs(np.asarray(current['log_area_range'])-bg))
            row=dict(t=t,original=original,actual=current,constant_area_log=bg,
               excess_log_area=float(defect),flow=eq.check(xv,X),min_singular=float(sig),anchor_world_coordinate_error=mk,
               minimum_density_controls=[float(eq.r.min()),float(eq.s.min())],condition=eq.control_condition)
            if t in (0.,.5,1.):
                ids=np.arange(3,len(xv),37);x=xv[ids]
                hi=eq.apply(x,16,2);mid=eq.apply(x,8,2)
                e=2e-5;errs=[]
                for j in (0,1):
                    d=np.eye(2)[j]*e;a=eq.apply(x+d,16,1);b=eq.apply(x-d,16,1)
                    expected=hi[:,[3,4] if j==0 else [4,5]]
                    errs.append(float(np.max(abs((a[:,1:3]-b[:,1:3])/(2*e)-expected))))
                row['doubled_time_step_comparison']=abs(hi-mid).max(axis=(0,2)).tolist()
                row['jet_finite_difference']=errs
            rows.append(row);surrogate.append(eq.s)
            print('TRUE MAPPED PHASE',level,t,current['log'],row['excess_log_area'],flush=True)
        hist.append(dict(grid=[n,m],target_quadrature_area=float(mean),phases=rows))
        if level==1:
            np.savez_compressed('positive-area-surrogates-and-the-registered-torus-transport.npz',
                times=np.asarray(ts),reference=eq.r,moving=np.asarray(surrogate),marks=body.m.anchors,world_controls=body.Cstar)
        Path('full-area-form-transport-and-every-physical-phase.json').write_text(json.dumps(hist))
    r=hist[-1]['phases']
    ret=dict(original_peak=max(z['original']['log'] for z in r),new_peak=max(z['actual']['log'] for z in r),
             new_relative=max(z['actual']['relative'] for z in r),maximum_original_spatial_log_area=max(np.ptp(z['original']['log_area_range']) for z in r),
             maximum_actual_spatial_log_area=max(np.ptp(z['actual']['log_area_range']) for z in r),
             largest_actual_area_excess=max(z['excess_log_area'] for z in r),maximum_surrogate_transport_error=max(z['flow'][1] for z in r),
             maximum_divergence_error=max(z['flow'][0] for z in r),max_marker_drift=max(z['anchor_world_coordinate_error'] for z in r),
             true_density_ratio_minimum_lower=min(z['minimum_density_controls'][0]/max(float(np.max(s)),1.e-300) for z,s in zip(r,surrogate)),
             log_total_area_range=[min(z['constant_area_log'] for z in r),max(z['constant_area_log'] for z in r)],
             minimum_held_singular=min(z['min_singular'] for z in r),comparison_coarse_fine=[hist[0]['target_quadrature_area'],hist[1]['target_quadrature_area']],
             seconds=time.monotonic()-tic)
    print('RESULT '+json.dumps(ret,separators=(',',':')),flush=True)

if __name__=='__main__':main()

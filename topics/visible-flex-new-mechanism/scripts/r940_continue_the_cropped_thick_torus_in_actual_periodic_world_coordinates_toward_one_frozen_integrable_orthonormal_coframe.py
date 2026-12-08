"""Cropped registered closed torus, with a fixed target and additive physical XYZ."""
import json
import time
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.spatial import ConvexHull
from scipy.spatial.distance import pdist
import r940_project_a_periodic_torus_coframe_to_three_single_valued_coordinates_with_two_periods_and_true_second_jets as coframe
import r940_price_and_continue_the_complete_torus_against_a_frozen_smooth_metric_by_exact_contact_transport_and_measured_normal_stresses as saved

base, chart = saved.base, saved.chart
END = 47/80
DEFINITION = np.arange(48)/80
MARKS = chart.grid(96,32)[[1160,2696]]


def sample(scene, material, clock):
    return np.array([scene.six(float(h),material) for h in clock])


def frozen_metric(scene, material):
    G=base.gram(sample(scene,material,DEFINITION)).swapaxes(0,1)
    center,info=base.fit(G)
    # Exactly one choice at every material label, locked before any updates.
    return np.cosh(info['soft_value'])[:,None,None]*center


def costs(W, H):
    inv=np.linalg.inv(np.linalg.cholesky(H))
    A=inv[None]@W[:,:,1:3]
    val=np.linalg.eigvalsh(A@A.swapaxes(-1,-2))
    log=np.log(val)
    location=np.unravel_index(abs(log).argmax(),log.shape)
    return dict(peak=float(abs(log[location])),relative=float(np.max(abs(val-1))),
                rms=float(np.sqrt(np.mean(log**2))),extreme_index=list(map(int,location)),
                eigenvalue_range=[float(val.min()), float(val.max())])


def focal(W):
    tangent=W[...,1:3,:]
    inv=np.linalg.inv(np.linalg.cholesky(tangent@tangent.swapaxes(-1,-2)))
    normal=np.cross(tangent[...,1,:],tangent[...,0,:])
    normal/=np.linalg.norm(normal,axis=-1)[...,None]
    II=np.einsum('...jd,...d->...j',W[...,3:,:],normal)[...,[0,1,1,2]].reshape(*normal.shape[:-1],2,2)
    k=np.linalg.eigvalsh(inv@II@inv.swapaxes(-1,-2))
    idx=np.unravel_index(abs(k).argmax(),k.shape)
    return float(1/abs(k[idx])),list(map(int,idx))


def true_geo(W, marker):
    g=saved.geometry(W)
    x0,x1=marker[:, :,0,:]
    g['marked_half_change']=float(abs(np.linalg.norm(x0[0]-x0[1])-np.linalg.norm(x1[0]-x1[1]))/2)
    g['marked_surplus']=g['marked_half_change']-.3*g['diameters'][0]
    g['image_sample_half_difference']=float(abs(np.diff(g['diameters'])[0])/2)
    g['work_surplus']=float(min(g['focal'],min(g['radii']))-.1*g['diameters'][0])
    return g


def values(basis, material, coef, clock, clock_def):
    B=basis.six(material)
    cf=CubicSpline(clock_def,coef,axis=0)(clock)
    return np.einsum('pxk,tkd->tpxd',B,cf,optimize=True)


def closure_audit(W, H, shape, frame_indices):
    reports=[]
    for i in frame_indices:
        n,m=shape
        T=W[i,:,1:3]
        L=np.linalg.cholesky(H)
        target,sg=coframe.nearest_coframe(T,L)
        Delta=(target-T).reshape(n,m,2,3)
        dY,report=coframe.full_hodge(Delta)
        residual=np.linalg.solve(L,dY.reshape(-1,2,3)-(target-T))
        eta=float(np.linalg.svd(residual,compute_uv=False).max())
        candidate=T+dY.reshape(-1,2,3)
        normalized=np.linalg.solve(L,candidate)
        gram=normalized@normalized.swapaxes(-1,-2)
        actual=float(np.max(abs(np.linalg.eigvalsh(gram)-1)))
        report.update(stage=int(i), max_whitened_unintegrable=eta,
            gram_error_after_full_flat_projection=actual, transfer_bound=2*eta+eta**2,
            stiefel_identity_error=float(np.max(abs(target@target.swapaxes(-1,-2)-H))))
        reports.append(report)
    return reports


def audit_invariants(W,n,m):
    ans=[]
    for w in W:
        p=saved.post.adj.Periods(w[:,1:3].reshape(n,m,2,3))
        G=p.H/np.sqrt(np.linalg.det(p.H))
        ans.append([np.log(G[0,0]),G[0,1],np.log(np.mean(p.density))])
    return np.asarray(ans)


def main():
    start=time.monotonic()
    parent,raw,replay=saved.reconstruct()
    basis=coframe.Basis(8,4)
    n,m=65,31
    train=chart.grid(n,m)
    train_H=frozen_metric(parent,train)
    train_L=np.linalg.cholesky(train_H)
    # All candidate directions share this fixed, smooth temporal parameterization.
    times=np.linspace(0,END,17)
    validation=np.unique(np.r_[np.linspace(0,END,37),DEFINITION])
    labels=(chart.grid(91,39)+[.213/91,.317/39])%1
    held_H=frozen_metric(parent,labels)
    geom_times=np.unique(np.r_[np.linspace(0,END,29),DEFINITION[[0,8,22,47]]])
    geom_material=chart.grid(101,39)
    W=sample(parent,train,times)
    W0=W.copy()
    held=sample(parent,labels,validation)
    shape=sample(parent,geom_material,geom_times)
    mark=sample(parent,MARKS,[0,END])
    B=basis.six(train)
    phi_mark=basis.six(MARKS)[:,0]
    phase=np.empty((basis.size,3))
    cumulative=np.zeros((len(times),*phase.shape))
    closure0=closure_audit(W,train_H,(n,m),[0,4,8,12,16])
    old=costs(held,held_H);old_geo=true_geo(shape,mark)
    original,original_geo=old.copy(),old_geo.copy()
    trials=[];accepted=[];direction_checks=[]
    initial_invs=audit_invariants(W,n,m)
    print('START',original,original_geo,flush=True)
    for iteration in range(4):
        choices=[]
        for expo,reg,guard in [(8,.000025,True),(28,.00008,True),(50,.000025,True),(20,.00015,False)]:
            freqs=np.linalg.norm(basis.freq,axis=1)/(2*np.pi)
            # Penalize high frequencies in the *new physical displacement* only.
            ridge=reg*(1+freqs**4)
            ds=[];proof=[]
            for j,world in enumerate(W):
                control,info=coframe.solve_step(world,train_L,B,phi_mark,ridge,expo,guard)
                ds.append(control);proof.append(info)
            ds=np.asarray(ds)
            direction_checks.append(dict(step=iteration,exponent=expo,guard=guard,
                maximum_constraint_error=max(ii['kernel_residual'] for ii in proof),
                descent_identity_gap=max(abs(ii['derivative']-ii['constrained_identity']) for ii in proof),
                descent_range=[min(ii['derivative'] for ii in proof),max(ii['derivative'] for ii in proof)]))
            dh=values(basis,labels,ds,validation,times)
            dg=values(basis,geom_material,ds,geom_times,times)
            dm=values(basis,MARKS,ds,[0.,END],times)
            for step in (1,.5,.25,.125,.0625,.03125,.015625,.0078125,.00390625,.001953125):
                clean=costs(held+step*dh,held_H)
                rec=dict(iteration=iteration,exponent=expo,regularizer=reg,guarded=guard,step=step,
                         log_peak=clean['peak'],rms=clean['rms'])
                trials.append(rec)
                if clean['peak']>=old['peak']-3e-8 or clean['rms']>old['rms']*1.003:
                    rec['outcome']='fixed common tensor';continue
                g0,ix=focal(shape+step*dg)
                if g0<.948:
                    rec.update(outcome='sampled focal',focal=g0,location=ix);continue
                test=true_geo(shape+step*dg,mark+step*dm)
                rec['geometry']=test
                if min(test['work_surplus'],test['marked_surplus'])<0 or min(test['radii'])<.948:
                    rec['outcome']='sampled physical guard';continue
                rec['outcome']='accepted candidate'
                choices.append((clean['peak'],step*ds,clean,test,dict(rec)))
                break
        if not choices:
            print('NO STEP',iteration+1,flush=True);break
        _,d,old,old_geo,record=min(choices,key=lambda el:el[0])
        cumulative+=d
        W+=values(basis,train,d,times,times)
        held+=values(basis,labels,d,validation,times)
        shape+=values(basis,geom_material,d,geom_times,times)
        mark+=values(basis,MARKS,d,[0,END],times)
        accepted.append(record)
        print('ACCEPTED',iteration+1,old,old_geo,flush=True)
    final=coframe.Correction(parent,basis,times,cumulative)
    high_clock=np.linspace(0,END,97)
    hgrid=(chart.grid(121,51)+[.417/121,.113/51])%1
    heldmax=[0.,0.];heldloc=[None,None];rms=[0.,0.]
    rel=[0.,0.];arbitrary=0.
    for j in range(0,len(hgrid),240):
        x=hgrid[j:j+240];HH=frozen_metric(parent,x)
        parent_w=sample(parent,x,high_clock)
        new_w=parent_w+values(basis,x,cumulative,high_clock,times)
        for state,ww in enumerate([parent_w,new_w]):
            out=costs(ww,HH)
            if out['peak']>heldmax[state]:
                a,b,_=out['extreme_index']
                heldmax[state]=out['peak'];heldloc[state]=[float(high_clock[a]),*x[b].tolist()]
            rms[state]+=len(x)*out['rms']**2;rel[state]=max(rel[state],out['relative'])
        _,meta=base.fit(base.gram(new_w[::3]).swapaxes(0,1))
        arbitrary=max(arbitrary,float(max(meta['unrestricted_log_lower'])))
    # All smooth corrections use actual analytic spatial derivatives on the
    # original surface. No derivative of an interpolated surface is used.
    material=chart.grid(96,32);out_clock=np.arange(48)/80
    out=sample(final,material,out_clock).reshape(48,96,32,6,3)
    hgeo_t=np.linspace(0,END,65);hgeo_x=chart.grid(141,51)
    hgeo=true_geo(sample(final,hgeo_x,hgeo_t),sample(final,MARKS,[0,END]))
    closure1=closure_audit(W,train_H,(n,m),[0,4,8,12,16])
    final_invs=audit_invariants(W,n,m)
    res=dict(parent_replay_per_jet=replay,interval=[0,END],fixed_metric_definition='balanced hyperbolic smooth center of original j/80, j=0..47',
        spatial_modes=basis.size,temporal_knots=times.tolist(),accepted=len(accepted),
        starting_geometry=original_geo,ending_geometry=old_geo,held65_geometry=hgeo,
        starting_fixed_gram=original,ending_fixed_gram=old,
        independent97_log_peaks=heldmax,independent97_relative_peaks=rel,independent97_worst=heldloc,
        independent97_rms=np.sqrt(np.array(rms)/len(hgrid)).tolist(),
        final_separate_free_center_lower33=arbitrary,initial_invariant_spans=np.ptp(initial_invs,axis=0).tolist(),
        final_invariant_spans=np.ptp(final_invs,axis=0).tolist(), initial_hodge=closure0,final_hodge=closure1,
        step_derivative_guards=direction_checks, runtime=time.monotonic()-start)
    np.savez_compressed('complete-cropped-physical-torus-and-spectral-coframe-corrections.npz',
        six=out,clock=out_clock,correction_clock=times,coefficients=cumulative,
        Fourier_frequency=basis.freq,Fourier_phase=basis.phase,fixed_metric_sites=train,
        fixed_metric=train_H,initial_invariants=initial_invs,final_invariants=final_invs,
        retained_marks=MARKS,interval=np.array([0.,END]))
    with open('whole-torus-coframe-and-two-period-integration-report.json','w') as file:
        json.dump(dict(summary=res,accepted=accepted,trials=trials),file)
    print('RESULT '+json.dumps(res,separators=(',',':')),flush=True)


if __name__=='__main__':main()

"""Price the same complete positive comparison metric against the actual torus, both spectra, and intrinsic Gaussian curvature."""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,hstack,vstack
from spatial_target import SpatialTarget,exact_positive,radius,matrix
from target_curvature import TargetCurvature,check_conformal_formula
from registered_short_world import ShortWorld,material,Anchors,LocalCardinal


def stats(curvature,C):
    p=curvature.jets(C)
    a,b,c=p[:,0].T
    density=np.sqrt(a*c-b*b)
    K=curvature.evaluate(C)
    return K,density


def area_gradient(curvature,C,K,J,density):
    # The log-Cholesky frame is fixed, so d(log area) is tr(T^{-1}dT)/2.
    B=curvature.B[0];T=matrix(B@C)
    inv=np.linalg.inv(T)
    weight=np.where(K>0,K*density,0.)
    metric=hstack([B.multiply((weight*inv[:,i,j]*(1. if i!=j else .5))[:,None])
                   for i,j in ((0,0),(0,1),(1,1))],format='csr')
    active=(K>0)*density
    return np.asarray((J.T@active+np.asarray(metric.sum(axis=0)).ravel())/len(K))


def moment_stats(evaluator,C,r):
    K,density=stats(evaluator,C)
    return dict(kmin=float(K.min()),kmax=float(K.max()),
                focal_product=float(r*r*max(abs(K))),
                positive_gauss_integral=float(np.mean(np.maximum(K,0.)*density)),
                signed_gauss_integral=float(np.mean(K*density)),area=float(density.mean()))


def violation(row):
    return max(0.,row['focal_product']-1.,1-row['positive_gauss_integral']/(4*np.pi))


def run(target,curvature,held_curvature,r,out,history):
    n=target.n
    for iteration in range(8):
        C=target.C.copy();e0=radius(target.A,matrix(target.B@C))[0]
        K,J,fd=curvature.check(C)
        _,density=stats(curvature,C)
        posgrad=area_gradient(curvature,C,K,J,density)/(4*np.pi)
        positive=np.mean(np.maximum(K,0.)*density)/(4*np.pi)
        old=moment_stats(held_curvature,C,r)
        start=violation(old)
        part=target.worst_rays(C,700)
        lower=np.linalg.eigvalsh(matrix(C))[:,0]
        budget=np.tile(np.minimum(.14,.3*lower),3)
        accepted=None;seen=[]
        for exchange in range(5):
            cone,bound=target.cone(C,e0,part)
            cone=hstack([cone,csr_matrix((len(bound),1))],format='csr')
            values=np.r_[np.ones(len(K)),np.ones(len(K)),1.]
            Acurv=vstack([r*r*J,-r*r*J,-posgrad[None,:]],format='csr')
            Acurv=hstack([Acurv,csr_matrix((len(values),1)),-values[:,None]],format='csr')
            rhs=np.r_[bound,1-r*r*K,1+r*r*K,positive-1.]
            table=vstack([cone,Acurv],format='csr')
            bounds=[(-u,u) for u in budget]+[(-.30,.35),(0.,0.) if start<1e-10 else (0.,max(2.,start+1.))]
            unit=np.zeros(len(bounds));unit[-1 if start>=1e-10 else -2]=1.
            first=linprog(unit,A_ub=table,b_ub=rhs,bounds=bounds,method='highs')
            if not first.success:
                seen.append(dict(status=first.message));break
            if start>=1e-10:
                bounds[-1]=(0.,max(0.,first.x[-1])+3e-6)
                unit[-1]=0.;unit[-2]=1.
                first=linprog(unit,A_ub=table,b_ub=rhs,bounds=bounds,method='highs')
                if not first.success:
                    seen.append(dict(status=first.message));break
            delta=first.x[:3*n].reshape(3,n).T;proposed=C+delta
            for frac in (1.,.5,.25,.125,.0625):
                test=C+frac*delta
                eps=radius(target.A,matrix(target.B@test))[0]
                new=moment_stats(held_curvature,test,r);debt=violation(new)
                if start>=1e-10:
                    good=debt<start-1e-6 and eps<=e0+.10
                    key=(debt,eps)
                else:
                    good=debt<=1e-10 and eps<e0-1e-7
                    key=(eps,debt)
                seen.append(dict(frac=frac,epsilon=eps,curvature=new,phase_one_violation=debt))
                if good and (accepted is None or key<accepted[0]):accepted=(key,test.copy())
            if accepted is not None:break
            part.extend(target.worst_rays(proposed,350))
        record=dict(iteration=iteration,start_epsilon=e0,baseline=old,fd=fd,proposals=seen,
                    accepted=accepted is not None)
        history.append(record)
        if accepted is None:break
        target.C=accepted[1]
        np.savez_compressed(out/'positive-tensor-with-physical-and-intrinsic-curvature-exchanges.npz',
                            control=target.C,frame=target.frame_controls,shape=target.shape)
    return history


def main():
    prev=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    world=ShortWorld(prev)
    rows=json.loads((prev/'all-positive-harmonic-short-step-material-comparisons.json').read_text())
    ia=min(range(len(rows)),key=lambda i:rows[i]['full_tensor']['whole_table_primal_epsilon'])
    a=np.load(prev/'anchored-harmonic-shear-of-the-one-sixteenth-physical-world.npz')
    if np.max(abs(a['sites']-world.fam.fixed))>1e-12:raise ArithmeticError('wrong material anchors')
    h=float(a['step'][ia]);C=a['coeff']
    if abs(h-rows[ia]['fraction'])>1e-14:raise ArithmeticError('different initial material registration')
    anchor=Anchors(world.fam.fixed);local=LocalCardinal(tuple(a['control_shape']),anchor)
    low=local.certify(C,h)
    def gram(t,z):
        sites,J=local.apply(z,np.broadcast_to(np.eye(2),(len(z),2,2)),C,t,h)
        _,V=world.field(t,sites)
        X=J.swapaxes(1,2)@V
        return X@X.swapaxes(1,2)
    z=material((41,47),.418);hold=material((61,67),.726)
    ts=np.unique(np.r_[0.,(np.arange(21)+.157)/21,1.])
    more=np.unique(np.r_[0.,(np.arange(47)+.421)/47,1.])
    store_train={};store_held={}
    for t in np.unique(np.r_[ts,more]):
        t=float(t);train=t in ts;test=t in more
        points=np.vstack([z,hold]) if train and test else (z if train else hold)
        result=gram(t,points)
        if train:store_train[t]=result[:len(z)]
        if test:store_held[t]=result[-len(hold):]
        world.cache.pop(t,None);world.fam.cache.pop(t,None)
    G=np.stack([store_train[float(t)] for t in ts])
    F=np.stack([store_held[float(t)] for t in more])
    from exact_harmonic_target import compare
    gauge,chosen,best=compare(z,G,(41,47),hold,F,material((69,79),.173),(13,15),world.cap/10)
    (out/'one-torus-target-with-prescribed-harmonic-class-and-total-area.json').write_text(json.dumps(gauge))
    maps,density=chosen
    np.savez_compressed(out/'one-global-positive-density-and-material-chart-with-exact-area-and-periods.npz',
                        chart=np.stack([c for axis,c in maps]),density=density,
                        H=gauge[best]['H_parameters'],area=float(gauge[best]['intrinsic_curvature_grid']['input_target_area']),
                        shape=[13,15],physical_material_fraction=h,candidate=best)
    print('one comparison metric in the required marked conformal and area class',gauge,flush=True)
    obj=SpatialTarget(z,G,shape=(13,15))
    raw=obj.C.copy();first=obj.fit();e0=obj.evaluate(hold,F)
    zc=material((35,39),.31);zh=material((69,79),.173)
    k0=TargetCurvature(zc,obj.shape,obj.frame_controls)
    k1=TargetCurvature(zh,obj.shape,obj.frame_controls)
    r=world.cap/10
    baseline=moment_stats(k1,obj.C,r)
    variation=check_conformal_formula(zh)
    fit=[];run(obj,k0,k1,r,out,fit)
    final=moment_stats(k1,obj.C,r);e1=obj.evaluate(hold,F)
    certificate=exact_positive(obj.C)
    np.savez_compressed(out/'positive-tensor-with-physical-and-intrinsic-curvature-exchanges.npz',
                        control=obj.C,frame=obj.frame_controls,shape=obj.shape,
                        initial_control=raw,selected_fraction=h)
    summary=dict(material_fraction=h,material_coordinate_derivative_lowers=[str(v) for v in low],
                 physical_radius=r,held=[len(more),len(hold)],fit=[len(ts),len(z)],
                 initial_conformal_curvature_formula_error=variation,original_fitted_curvature=baseline,
                 physical_unconstrained_two_sided_price=e0,final_curvature=final,
                 final_physical_two_sided_price=e1,global_target_control_spd=certificate,
                 pointwise_free_target=first['pointwise'],same_actual_two_signed_witnesses=world.row['signed'],
                 unchanged_physical_curvature_and_ball=[world.row['focal'],world.row['ball']],
                 old_harmonic_epsilon=rows[ia]['full_tensor']['whole_table_primal_epsilon'],
                 history=fit,continuous_intrinsic_curvature_certificate=False,continuous_Gram_certificate=False)
    (out/'true-two-dimensional-torus-target-gram-and-intrinsic-curvature.json').write_text(json.dumps(summary))
    print('actual spatial torus target, its full two-sided physical spectrum and intrinsic curvature',summary,flush=True)


if __name__=='__main__':
    main()

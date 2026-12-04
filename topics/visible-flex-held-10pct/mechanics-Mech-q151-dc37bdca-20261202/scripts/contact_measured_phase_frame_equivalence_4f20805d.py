"""Audit a rebuilt fixed-hand chart and preserve the actual native coordinate arrays for continuation."""
import os
from pathlib import Path
import tempfile
import numpy as np
from contact_F15_30deg_fine_4f20805d import check,digest,raw,save


def leaf_differences(old,new,prefix=()):
    if isinstance(old,dict) and isinstance(new,dict):
        out=[]
        for k in sorted(set(old)|set(new)):
            if k not in old or k not in new:out.append(dict(path=list(prefix+(k,)),before=old.get(k),current=new.get(k)))
            else:out.extend(leaf_differences(old[k],new[k],prefix+(k,)))
        return out
    return [] if old==new else [dict(path=list(prefix),before=old,current=new)]


def classify(old,new,folder,registration):
    differences=leaf_differences(old,new)
    labels=set(old['phase']['added'])
    allowed=[v['path']==['coordinates','y0'] or
             (len(v['path'])==3 and v['path'][:2]==['phase','native_coefficients'] and v['path'][2] in labels)
             for v in differences]
    info=dict(original_owner=old,current_owner=new,differences=differences,original_failure=registration,
              allowed_difference_classes=all(allowed),raw_owner_equal=not differences)
    save(folder/'frame_identity_audit.json',info)
    check(all(allowed),'Different physical material, angular nodes, weights, old basis order or natural reference')
    return info


def physical_checks(old,fine,geom,H,A,W,guard,out):
    from contact_F15_append_direct_midphases_4f20805d import normalized_source_probes
    from q151_ritz import D
    p=normalized_source_probes(old,fine,geom)
    info=dict(normalized_direct_six_jet_comparison={k:p[k] for k in ('columns','threshold','passed')},natural_actions=[])
    def emit():save(out/'physical_frame_audit.json',info)
    emit();check(p['passed'],'Current normalized direct shape functions fail the source six-jet comparison')
    grid=old.grid
    natural_checks=[]
    for chart,select in (('shoulder',grid.dq<0),('cap',grid.dq>=0)):
        for side in (1,-1):
            sq=np.zeros(6);den=np.zeros(6);peak=np.zeros(6)
            rows=np.flatnonzero(select&(grid.side==side))
            for first in range(0,len(rows),2):
                guard();idx=rows[first:first+2]
                truth=np.asarray(geom.jets(chart,grid.q[idx],grid.u,side=side,markers=True))*old.scale*150/geom.height
                delta=truth-grid.y0[:,idx];axes=(1,2,3)
                sq+=np.sum(delta**2,axis=axes);den+=np.sum(truth**2,axis=axes)
                peak=np.maximum(peak,np.max(abs(delta),axis=axes))
            relative=np.sqrt(sq/np.maximum(den,np.finfo(float).tiny))
            natural_checks.append(dict(chart=chart,side=side,rows=len(rows),u_nodes=grid.nt,
                                       max_abs_by_jet=peak.tolist(),relative_L2_by_jet=relative.tolist()))
            info['natural_direct_separate_jets']=natural_checks;emit()
            check(np.max(relative)<1e-7,'Current natural geometry does not reproduce the six source jets')
    n=fine.size
    check((old.size,n)==(627,639) and H.shape==(n,n) and W.shape==(n,632) and A.shape==(7,n),'Different fixed synchronous frame')
    action=fine.hessian_action(np.zeros(n))
    for j in list(range(n-12,n))+[-1,-2]:
        guard()
        if j>=0:
            v=np.zeros(n);v[j]=1.
        else:
            v=np.cos((.619 if j==-1 else 1.117)*(1+np.arange(n)));v/=np.linalg.norm(v)
        actual=action(v);reference=H@v
        error=np.linalg.norm(actual-reference);scale=np.linalg.norm(actual)
        relative=float(error/max(scale,np.finfo(float).tiny))
        info['natural_actions'].append(dict(direction=j,absolute_l2=float(error),applicable_norm=float(scale),relative=relative))
        emit();check(relative<2e-8,'Current physical natural stiffness action disagrees with the original full signed reference')
    top,bot=(fine.frame(((fine.grid.d<=.1*D)&(fine.grid.side==sg))[:,None]) for sg in (1,-1))
    actual=np.vstack((top,bot[-1]));r=np.linalg.norm(actual-A,axis=1)/np.linalg.norm(A,axis=1)
    aw=float(np.max(abs((actual/np.linalg.norm(actual,axis=1)[:,None])@W)))
    info.update(physical_control_row_relative=r.tolist(),current_constraints_times_signed_W_inf=aw,
        signed_H0=raw(H),signed_A=raw(A),signed_W=raw(W))
    emit();check(float(max(r))<2e-10 and aw<1e-7,'Different measured seven physical control rows or admitted directions')


def datum(reference,current,values,atol,rtol=0.):
    result={}
    for name in values:
        a=np.asarray(reference[name]);b=np.asarray(current[name])
        check(a.shape==b.shape and np.isfinite(a).all() and np.isfinite(b).all(),'Changed finite measurement '+name)
        err=float(np.max(np.abs(b-a)))
        result[name]=dict(error_inf=err,signed_value=reference[name],current_value=current[name],
                          within_original_replay_tolerance=bool(np.allclose(a,b,rtol=rtol,atol=atol)))
    return result


def observe(reference,current,out,label,material=None):
    sel=('projected_inf','projected_l2','amplitude_ratio','C_over_C0','upper_drive_torque_Nm',
         'lower_drive_torque_Nm','drive_torque_Nm','contact_J','finger_J','total_potential_J')
    tests=datum(reference,current,sel,2e-7)
    tests.update(datum(reference,current,('membrane_J','bending_J','shell_J','min_area_ratio'),2e-8))
    tests.update(datum(reference,current,('finger_N','finger_travel_mm','finger_area_mm2'),2e-7,2e-7))
    tests.update(datum(reference['quadrature_strain_extrema'],current['quadrature_strain_extrema'],
                      tuple(reference['quadrature_strain_extrema']),2e-8))
    ok=all(x['within_original_replay_tolerance'] for x in tests.values())
    info=dict(observable_replay=tests,passed=ok,proper_pose=current['proper_pose'],
              normalized_control_residual=current['constraint_residual'],
              original_operator=reference['operator_identity'],current_operator=current['operator_identity'])
    if material is not None:
        old_g,new_g,allowed=material
        err=np.linalg.norm(new_g-old_g);scale=np.linalg.norm(old_g)
        r=float(err/max(scale,np.finfo(float).tiny))
        info.update(material_gradient_size=len(old_g),old_shell_gradient=raw(old_g),current_shell_gradient=raw(new_g),
                    shell_gradient_absolute_l2=float(err),shell_gradient_relative_l2=r,
                    original_W_gradient_difference_inf=float(max(abs(allowed.T@(new_g-old_g)))))
        ok=ok and (r<1e-7 or err<1e-11) and info['original_W_gradient_difference_inf']<2e-7
    info['passed']=bool(ok and current['proper_pose'] and current['constraint_residual']<1e-7)
    save(out/(label+'.json'),info)
    check(info['passed'],'The actual chart cannot reproduce the signed material/hand measurements at '+label)


def capture(fine,owner,folder,guard):
    folder=folder/'captured_native';folder.mkdir(exist_ok=True)
    arrays={}
    for name,v in vars(fine.grid).items():
        if isinstance(v,np.ndarray) and v.dtype.kind in 'biufc':arrays['grid_'+name]=v
    for key in ('B','H'):
        group=getattr(fine.basis,key)
        if isinstance(group,np.ndarray):arrays['basis_'+key]=group
        else:
            for j,b in enumerate(group):arrays['basis_'+key+'_'+str(j)]=np.asarray(b)
    for j,v in enumerate(fine.basis.extra):arrays['extra_'+str(j)]=v
    for k,v in fine.enrichment_coeff.items():arrays['triangle_'+k]=v
    for k in ('gauge','observables','natural_observables','weights','rings','registration_weights','registration_template','centroid','centered'):
        arrays[k]=np.asarray(getattr(fine,k))
    info=dict(owner=owner,enrichment_order=list(fine.enrichment),arrays={})
    for k,v in arrays.items():
        guard();check('/' not in k and v.dtype.kind in 'biufc','Unexpected native numeric capture')
        path=folder/(k+'.npz');rh=raw(v)
        with tempfile.NamedTemporaryFile(dir=folder,delete=False) as fp:
            tmp=Path(fp.name);np.savez_compressed(fp,values=v);fp.flush();os.fsync(fp.fileno())
        tmp.replace(path);info['arrays'][k]=dict(path='captured_native/'+path.name,shape=list(v.shape),dtype=v.dtype.str,raw_sha256=rh,npz_sha256=digest(path))
    check(len(fine.basis.extra)==27 and 'grid_y0' in arrays and all(raw(arrays['triangle_'+k])==v for k,v in owner['phase']['native_coefficients'].items()),
          'Incomplete direct chart capture')
    save(folder/'capture.json',info)
    return digest(folder/'capture.json')

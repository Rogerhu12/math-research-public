"""Recover available original radial six-jets, add paired physical changes, and requalify the real shell."""
import hashlib
import io
from pathlib import Path

import numpy as np

import r765_augmented_instruments as ops
import r765_radial_transfer as transfer
import r765_true_paired_hessian as second
import r765_same_representative_u as original_u

pair,model=ops.pair,ops.model


def master(paid,phase,degree,q,identity):
    key=[phase,degree,identity(q)]
    if not paid.r760.has('qualification',key):return None
    record=paid.import_r760('qualification',key)
    path='physical/'+Path(record['physical_archive']).name
    raw=paid.r760.zip.read(path)
    if hashlib.sha256(raw).hexdigest()!=record['archive_sha256']:
        raise ValueError('different R760 original physical archive')
    with np.load(io.BytesIO(raw),allow_pickle=False) as z:
        if z['degree']!=degree or z['phase']!=phase or not np.array_equal(q,z['q']):
            raise ValueError('different physical source controls in R760 archive')
        return dict(archive_identity=record['archive_sha256'],**{k:z[k] for k in ('r','s','source_jets','physical_jets','cartesian_curl',
                                'centre_drift','boundary_derivative_drift','physical_center_jets')})


def indices(before,now):
    common,prior,wanted=np.intersect1d(before,now,assume_unique=True,return_indices=True)
    return prior,wanted


def baseline(paid,physics,build,phase,degree,q,r,s,order,fd,reference,identity,original):
    cuts=physics.true_breaks(build,r);partition=identity(cuts)
    native_order=max(6,4+2*paid.r760.level)
    native_fd=2.4e-7/(build.ring.length*paid.r760.level)
    old=original if (original is not None and order==native_order and fd==native_fd
                    and np.array_equal(physics.true_breaks(build,original['r']),cuts)) else None
    donor='new' if old is None else old['archive_identity']
    key=[phase,degree,identity(q),identity(r),identity(s),order,fd,partition,reference,donor]
    kind='r765_original_position_jets'
    if paid.filename(kind,key).is_file():return paid.get(kind,key,None)
    n,m=len(r),len(s)
    j=np.empty((6,n,m,3));src=np.empty_like(j);K=np.empty((n,m,3))
    b=np.empty((m,3));bs=np.empty_like(b)
    hit=np.array([],int)
    # Equal panels, Gauss order and FD aperture are necessary. Only import a
    # column when every requested radius already occurs on this exact instrument.
    if old is not None:
        oi,ii=indices(old['r'],r);oj,hit=indices(old['s'],s)
        if len(ii)!=n:hit=np.array([],int)
        else:
            for dst,name in ((j,'physical_jets'),(src,'source_jets')):
                dst[:,:,hit]=old[name][:,oi][:,:,oj]
            K[:,hit]=old['cartesian_curl'][oi][:,oj]
            b[hit]=old['centre_drift'][oj];bs[hit]=old['boundary_derivative_drift'][oj]
    todo=np.setdiff1d(np.arange(m),hit,assume_unique=True)
    for lo in range(0,len(todo),12):
        cc=todo[lo:lo+12];ss=s[cc]
        pk=[phase,degree,identity(q),identity(r),identity(ss),order,fd,partition]
        def evaluate():
            data=physics.disk_lift(build,phase,q,degree,r,ss,order,fd)
            return {k:data[k] for k in ('jets','source_jets','curl','centre_drift','boundary_derivative_drift')}
        x=paid.get('r765_full_partition_original_jets',pk,evaluate)
        j[:,:,cc]=x['jets'];src[:,:,cc]=x['source_jets'];K[:,cc]=x['curl']
        b[cc]=x['centre_drift'];bs[cc]=x['boundary_derivative_drift']
    return paid.get(kind,key,lambda:dict(jets=j,source_jets=src,curl=K,centre_drift=b,
            boundary_derivative_drift=bs,full_partition=partition,donor_identity=donor,
            inherited_original_physical_grid_points=n*len(hit)))


def angular_correction(paid,build,phase,degree,old,y,r,s,order,breaks,identity,second_derivative=False):
    if not np.any(y):return np.zeros((len(r),len(s),3) if second_derivative else (len(r),len(s),2,3))
    result=[]
    for lo in range(0,len(s),12):
        ss=s[lo:lo+12]
        key=[phase,degree,identity(r),identity(ss),order]
        # The radial integrand does not depend on R763's circumferential twist.
        k=key+[identity(old),identity(y)]
        if paid.filename('r765_true_paired_partial',k).is_file():data=paid.get('r765_true_paired_partial',k,None)
        else:
            kernel=paid.get('r765_true_paired_radial_kernel',key,
                       lambda:transfer.kernel(build,phase,degree,r,ss,order,breaks))
            data=paid.get('r765_true_paired_partial',k,lambda:transfer.partial(kernel,old,y))
        if second_derivative:
            name='r765_same_integral_true_pair_hessian'
            if paid.filename(name,k).is_file(): exact=paid.get(name,k,None)
            else:
                kernel=paid.get('r765_true_paired_radial_kernel',key,None)
                active=ss[kernel['active']]
                pss=second.radial.implicit.lookup(paid,build,phase,active)
                exact=paid.get(name,k,lambda:second.partial(build,phase,kernel,old,y,pss,data['position_and_s']))
            result.append(exact['position_ss'])
        else:result.append(data['position_and_s'])
    return np.concatenate(result,axis=1)


def lift(paid,physics,build,phase,degree,allq,r,s,order,fd,ref,identity,old_master):
    old,z,y=ops.split(allq,degree);key=[phase,degree,identity(allq),identity(r),identity(s),order,fd]
    key.extend([bool(ref),identity(physics.true_breaks(build,r)),None if old_master is None else old_master['archive_identity']])
    kind='r765_complete_changed_two_jet'
    if paid.filename(kind,key).is_file():return paid.get(kind,key,None)
    base=baseline(paid,physics,build,phase,degree,old,r,s,order,fd,ref,identity,old_master)
    pos=angular_correction(paid,build,phase,degree,old,y,r,s,order,physics.true_breaks,identity)
    low=angular_correction(paid,build,phase,degree,old,y,r,s-fd,order,physics.true_breaks,identity)
    high=angular_correction(paid,build,phase,degree,old,y,r,s+fd,order,physics.true_breaks,identity)
    true_ss=angular_correction(paid,build,phase,degree,old,y,r,s,order,physics.true_breaks,identity,True)
    ucols,ubase=original_u.old_u_position_ss(paid,physics,build,phase,degree,old,r,s,order,base['source_jets'][5],identity)
    local={name:np.zeros_like(base['curl']) for name in ('Pr','Prr','Prs')}
    k=np.array(base['curl'],copy=True)
    if np.any(z) or np.any(y):
        for lo in range(0,len(s),12):
            ss=s[lo:lo+12];pk=[phase,degree,identity(r),identity(ss)]
            rowkey=pk+[identity(allq)]
            if paid.filename('r765_qualification_local_update',rowkey).is_file():
                data=paid.get('r765_qualification_local_update',rowkey,None)
            else:
                f=paid.get('r765_original_qualification_frame',pk,
                           lambda:model.R760Frame(build,phase,r[:,None],ss[None,:],degree))
                ex=paid.get('r765_qualification_partner_frame',pk,lambda:ops.geometry(build,phase,f))
                original_curl=k[:,lo:lo+len(ss)].copy().reshape(-1,3)
                def local_data():
                    delta={name:np.zeros_like(original_curl) for name in ('Pr','Prs','Prr')}
                    for ids,ff,gg,aux,pp,first in ops.contexts(f,ex):
                        if gg is None:continue
                        a=transfer.correction_jets(ff,gg,old,z,y,aux,pp,first)
                        for name in delta:delta[name][ids]=a[name]
                    return dict(curl=ops.residual(f,ex,allq,original_curl),
                                **{name:a.reshape(len(r),len(ss),3) for name,a in delta.items()})
                data=paid.get('r765_qualification_local_update',rowkey,local_data)
            k[:,lo:lo+len(ss)]=data['curl'].reshape(len(r),len(ss),3)
            for name in local:local[name][:,lo:lo+len(ss)]=data[name]
    def finish():
        j=transfer.assembled_physical(base['jets'],pos,local,low,high,fd)
        j=list(j);fd_pair=(high[:,:,1]-low[:,:,1])/(2*fd)
        baseline_fd_change=np.max(abs(base['jets'][5][:,ucols]-ubase)) if len(ucols) else 0.
        j[5]=base['jets'][5]+true_ss
        j[5][:,ucols]=ubase+true_ss[:,ucols]
        j=tuple(j)
        j0=tuple(base['source_jets']);n,g0,metric,curvature=physics.geometry(j,j0)
        cj,c0=physics.center_jets(build,phase,old,degree,model.old.core_shift(build,phase))
        cn,cg,ce,ck=physics.geometry(cj,c0)
        return dict(P=j[0],N=n,jets=j,g0=g0,metric=metric,curvature=curvature,curl=k,centre=cj[0],
                 centre_n=cn,centre_metric=ce,centre_curvature=ck,centre_g0=cg,centre_jets=cj,
                 source_jets=j0,source_center=c0[0],centre_drift=base['centre_drift'],
                 boundary_derivative_drift=base['boundary_derivative_drift'],
                 true_pair_hessian=True,analytic_original_U_columns=ucols,
                 original_U_ss_FD_comparison=float(baseline_fd_change),
                 paired_ss_FD_comparison=float(np.max(abs(true_ss-fd_pair))),
                 outside_U_original_ss='original two-scale finite angular instrument',
                 continuous_whole_shell_second_jet_bound=False,
                 identical_original_endpoint_derivatives=True,physical_pair_increment=float(np.max(abs(pos))))
    return paid.get(kind,key,finish)

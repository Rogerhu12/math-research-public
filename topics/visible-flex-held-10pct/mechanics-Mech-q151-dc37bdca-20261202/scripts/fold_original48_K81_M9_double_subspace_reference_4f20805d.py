"""Assemble the missing entries of the K81/M9 natural metric from the two recorded lower-dimensional spaces."""
from copy import copy
import json
from pathlib import Path
import time

import numpy as np
from q151_ritz import NU, ORD, forms, dot
import amplitude_local_angular_order_4f20805d as angular
import amplitude_multithickness_registered_sweeps_4f20805d as archive
import amplitude_nested_equilibria_4f20805d as nested
import amplitude_nested_spectrum_4f20805d as fetch
import amplitude_radial_equilibrium_4f20805d as radial
import fold_actual_wall_angular_first_variation_4f20805d as signed
import fold_source_center_4f20805d as fold
import fold_source_checkpoint_4f20805d as cp

require=fold.require


def load_metric(a,producer,spec,n,tmp):
    mf,sha=signed.header(a,producer)
    prefix='reference_matrices/'+spec['identity']+'/'
    pointers=[name for name in mf['outputs'] if name.startswith(prefix)]
    require(mf['outputs'][prefix+'index.json']['sha256']==spec['index_sha256'] and
            mf['outputs'][spec['transfer']]['sha256']==spec['transfer_sha256'], 'Wrong natural matrix or transfer pointer')
    root,proof=fetch.fetch_members(a,producer['producer'],pointers+[spec['transfer']],tmp)
    require(proof['receipt_sha256']==sha,'Wrong matrix producer')
    values,audit=archive.take_metric(root,spec['identity'],n)
    return values, audit, json.loads((root/spec['transfer']).read_bytes())


def reference(a,old,model,p,tmp,base):
    require(old.size==3660 and model.size==4632 and model.K==81 and model.M==9 and old.M==7,
            'Incorrect original K81 spaces')
    old_spec=p['existing_K81_M7']
    h7,old_audit,old_transfer=load_metric(a,p['parent'],old_spec,old.size,tmp)
    H7=h7['direct']
    old_snapshot=old_transfer['shared_native_reference']
    require(old_snapshot['identity']==old_spec['identity'] and
            radial.digest(H7)==old_spec['matrix_sha256']==old_transfer['natural_metric_sha256'] and
            old_audit['native_metric_reference_h_mm']==old.h and old_snapshot['retained_dimension']==2940,
            'Different signed K81/M7 reference')
    old._reference=H7
    spec=p['existing_K65_M9']
    low5=fold.nested_shell(base,65)
    low5._geom=model._geom
    low7,_=angular.build(low5,7)
    low,_=angular.build(low7,9)
    coeffs,low_audit,low_transfer=load_metric(a,spec['source'],spec,low.size,tmp)
    require(low_transfer['shared_native_reference']['native_component_index']=='reference_matrices/'+spec['identity']+'/index.json' and
            low_audit['done']==len(low.grid.q) and low_audit['source_K']==65 and low_audit['source_M']==9 and
            all(radial.digest(coeffs[k])==v for k,v in spec['component_sha256'].items()) and
            set(coeffs)==set(spec['component_sha256'])=={'membrane_per_h','bending_per_h3'},
            'Different completed K65/M9 physical components')
    h=old.h
    H65=h*coeffs['membrane_per_h']+h**3*coeffs['bending_per_h3']
    P=model.angular_parent_indices
    Q=cp.indices_for_parent(model,65)
    require(len(P)==old.size and len(Q)==low.size==3720 and
        all(np.array_equal(u,v[:,:,:65]) for u,v in zip(low.basis.B,model.basis.B,strict=True)) and
        all(np.array_equal(u,v) for u,v in zip(low.basis.H,model.basis.H,strict=True)) and
        all(u is v for u,v in zip(low.basis.extra,model.basis.extra,strict=True)) and
        np.allclose(low.gauge,model.gauge[:,Q],rtol=2e-12,atol=2e-13) and
        np.allclose(low.observables,model.observables[:,Q],rtol=2e-12,atol=2e-13),
        'K65/M9 directions differ from their K81/M9 physical embedding')
    old_probes=cp.reference_probes(old.size)
    action=old.hessian_action(np.zeros(old.size))
    err7=cp.max_relative(H7@old_probes,np.column_stack([action(v) for v in old_probes.T]))
    probes=cp.reference_probes(low.size)
    err65={}
    for key,tangent_coeffs in [('membrane_per_h',(low.Cm/h,0.)),('bending_per_h3',(0.,low.Cb/h**3))]:
        proxy=copy(low)
        proxy.Cm,proxy.Cb=tangent_coeffs
        action=proxy.hessian_action(np.zeros(low.size))
        err65[key]=cp.max_relative(coeffs[key]@probes,np.column_stack([action(v) for v in probes.T]))
    require(max([err7,*err65.values()])<=1e-8,'Retrieved material components failed independent native actions')
    del coeffs
    raw=cp.grid_identity(model)
    old_raw=p['K81_M7_native_grid']
    use7=old_raw==raw
    use65=low_audit['raw_native_grid']==raw
    joint,i7,i65=np.intersect1d(P,Q,assume_unique=True,return_indices=True)
    require(len(joint)==2940,'The two retained spaces have a different intersection')
    a7=H7[np.ix_(i7,i7)]
    a65=H65[np.ix_(i65,i65)]
    exact=np.array_equal(a7,a65)
    discrepancy=cp.max_relative(a7,a65)
    del a7,a65
    if use7 and use65 and not exact:
        # A common numerical layout alone does not establish identical entries on the intersection.
        use65=False
    all_ids=np.arange(model.size)
    retained=np.union1d(P if use7 else [],Q if use65 else []).astype(int)
    new=np.setdiff1d(all_ids,retained)
    both=use7 and use65
    left=np.setdiff1d(P,joint) if both else np.array([],int)
    right=np.setdiff1d(Q,joint) if both else np.array([],int)
    require(not both or (len(new),len(left),len(right))==(192,720,780),
            'Wrong uncovered combinations of meridian and angular basis functions')
    registry=nested.signature(dict(entry=radial.sha(Path(__file__)),native=raw,old_K81=old_spec['matrix_sha256'],
        old_K65=spec['component_sha256'],reference_h=h,use_angular_parent=use7,use_radial_parent=use65))
    saved=archive.take_metric(a.out,registry,model.size)
    if saved is None:
        folder=a.out/'reference_matrices'/(registry+'-missing')
        folder.mkdir(parents=True,exist_ok=True)
        cursor=folder/'cursor.json'
        start=0;prev=None
        if cursor.exists():
            data=json.loads(cursor.read_bytes());start=data['done'];prev=folder/data['file']
            require(data['contract']==registry and radial.sha(prev)==data['sha256'] and
                    0<=start<=len(model.grid.q) and start%2==0,'Wrong native matrix prefix')
            with np.load(prev,allow_pickle=False) as z:cols,cross=z['columns'],z['cross']
        else:
            cols=np.zeros((model.size,len(new)));cross=np.zeros((len(left),len(right)))
        require(cols.shape==(model.size,len(new)) and cross.shape==(len(left),len(right)) and
                np.isfinite(cols).all() and np.isfinite(cross).all(),'Invalid saved unassembled block')
        def checkpoint(done,columns,between):
            nonlocal prev
            dest=folder/f'{done}.npz'
            if dest==prev:return
            archive.write_npz(dest,columns=columns,cross=between)
            cp.atomic_json(cursor,dict(contract=registry,done=done,file=dest.name,sha256=radial.sha(dest)))
            if prev is not None:prev.unlink(missing_ok=True)
            prev=dest
        accumulate(a.deadline,model,start,new,left,right,cols,cross,checkpoint)
        H=np.empty((model.size,model.size))
        if use7:H[np.ix_(P,P)]=H7
        if use65:H[np.ix_(Q,Q)]=H65
        if both:
            H[np.ix_(left,right)]=cross
            H[np.ix_(right,left)]=cross.T
        H[:,new]=cols
        H[np.ix_(new,retained)]=cols[retained].T
        H[np.ix_(new,new)]=(cols[new]+cols[new].T)/2
        require(np.isfinite(H).all() and np.array_equal(H,H.T) and
                (not use7 or np.array_equal(H[np.ix_(P,P)],H7)) and
                (not use65 or np.array_equal(H[np.ix_(Q,Q)],H65)), 'A retained block changed or matrix is incomplete')
        audit=dict(raw_native_grid=raw,reference_h_mm=h,completed_rows=len(model.grid.q),
            K81_M7_block_used=use7,K65_M9_block_used=use65,intersection_exact=exact,
            relative_intersection_difference=discrepancy,common_intersection=len(joint),
            new_full_columns=len(new),new_cross_dimensions=[len(left),len(right)],resumed_at_row=start)
        archive.retain_metric(a.out,registry,{'direct':H},audit)
    else:
        H,audit=saved[0]['direct'],saved[1]
        require(audit['raw_native_grid']==raw and audit['completed_rows']==len(model.grid.q),'Different completed native matrix')
    probes=cp.reference_probes(model.size)
    action=model.hessian_action(np.zeros(model.size))
    err=cp.max_relative(H@probes,np.column_stack([action(v) for v in probes.T]))
    require(err<=1e-8 and np.isfinite(H).all() and np.array_equal(H,H.T),'K81/M9 failed independent native actions')
    return H,dict(audit,identity=registry,H0_sha256=radial.digest(H),K81_M7_HVP_relative=err7,
        K65_M9_component_HVP_relative=err65,combined_HVP_relative=err)


def accumulate(deadline,model,start,new,left,right,cols,cross,checkpoint):
    s=model.s
    ind=np.arange(2,s.size)
    x=np.zeros(s.size)
    ph,amp,angle=s.phase_fields(x[0])
    y=s.g.y0+ph+x[1]*amp+s.basis.apply(x[2:])
    a,b,n,jac=forms(y)
    ia=(a[2]/jac**2,-a[1]/jac**2,a[0]/jac**2)
    gp=ia[0][...,None]*y[1]+ia[1][...,None]*y[2]
    gu=ia[1][...,None]*y[1]+ia[2][...,None]*y[2]
    # Co- and contravariant tangent vectors define the Christoffel symbols.
    gamma=[(dot(gp,v),dot(gu,v)) for v in y[3:]]
    extra=[(1+x[1])*angle,amp]+s.basis.extra
    ids=[0,1]+list(range(2+s.basis.size,s.size))
    basis=s.basis

    tcomp=lambda v:v.reshape(-1,3)
    vcomp=lambda v:v.reshape(-1)
    count=2 # peak storage proportional to two meridian rings per matrix
    for first in range(start,len(s.g.q),count):
        if time.monotonic()>=deadline:
            checkpoint(first,cols,cross)
            raise TimeoutError('K81 native border reached the recorded time budget')
        sl=slice(first,first+count)
        nr=len(s.g.q[sl]);nt=s.g.nt
        deriv=[]
        for i,j in ORD[1:]:
            f=np.einsum('rmk,um->rumk',basis.B[i][sl],basis.H[j])
            deriv.append(f.reshape(nr*nt,-1))
        p,q,nn=tcomp(y[1,sl]),tcomp(y[2,sl]),tcomp(n[sl])
        ww=(2*s.weights[sl]).ravel()
        ai=[vcomp(v[sl]) for v in s.ai]
        deti=vcomp(s.detai[sl])
        def pack(scalar,vec):
            return (scalar[:,:,None]*vec[:,None,:]).reshape(nr*nt,-1)
        def component(template):
            out=np.zeros((nr*nt,s.size))
            out[:,2:2+basis.size]=template
            return out
        dp,du,drr,dru,duu=deriv
        mem=[component(pack(dp,p)),component((pack(du,p)+pack(dp,q))/2),component(pack(du,q))]
        bend=[]
        for h,(cq,cu) in zip(deriv[2:],gamma):
            lap=h-vcomp(cq[sl])[:,None]*dp-vcomp(cu[sl])[:,None]*du
            bend.append(component(pack(lap,nn)))
        for j,field in zip(ids,extra):
            fp,fu,frr,fru,fuu=[tcomp(v[sl]) for v in field[1:]]
            for arr,v in zip(mem,(dot(p,fp),.5*(dot(p,fu)+dot(q,fp)),dot(q,fu))):arr[:,j]=v
            for arr,h,(cq,cu) in zip(bend,(frr,fru,fuu),gamma):
                arr[:,j]=dot(nn,h-vcomp(cq[sl])[:,None]*fp-vcomp(cu[sl])[:,None]*fu)
        # Factor the isotropic quadratic form in a reference orthonormal
        # frame to accumulate one symmetric BLAS product per component batch.
        # a^{-1}=L L^T, transformed strain is L^T eps L.
        l11=np.sqrt(ai[0]);l21=ai[1]/l11;l22=np.sqrt(deti)/l11
        for fields,C in [(mem,s.Cm),(bend,s.Cb)]:
            d,e,f=[m[:,ind] for m in fields]
            h11=l11[:,None]**2*d+2*(l11*l21)[:,None]*e+l21[:,None]**2*f
            h22=l22[:,None]**2*f
            h12=(l11*l22)[:,None]*e+(l21*l22)[:,None]*f
            isot=np.sqrt(.5*(1+NU)*ww*C)[:,None]*(h11+h22)
            dev=np.sqrt(.5*(1-NU)*ww*C)[:,None]*(h11-h22)
            shear=np.sqrt(2*(1-NU)*ww*C)[:,None]*h12
            A=np.vstack((isot,dev,shear))
            cols+=A.T@A[:,new]
            if len(left):
                cross+=A[:,left].T@A[:,right]
        last=min(first+count,len(s.g.q))
        if last%64==0 or last==len(s.g.q):
            checkpoint(last,cols,cross)

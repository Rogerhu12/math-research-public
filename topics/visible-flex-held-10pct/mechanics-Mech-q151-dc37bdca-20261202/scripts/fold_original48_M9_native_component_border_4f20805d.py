"""Share the original M7 natural components and add both normalized M9 coupling blocks at each native row."""
from copy import copy
import json
import os
import time
from pathlib import Path
import numpy as np
from q151_ritz import NU, ORD, forms, dot
import fold_original48_native_M7_components_4f20805d as common
from fold_source_checkpoint_4f20805d import atomic_json

radial,archive,cp,nested,require = common.radial,common.archive,common.cp,common.nested,common.require


def reference(a, old_model, model, p, tmp):
    require(p['K']==65 and old_model.M==7 and model.M==9,'Expected the actual K65/M7 native component source')
    oldH,proof=common.common_components(a,old_model,p,tmp)
    require(proof['done']==proof['reused_rows']==len(model.grid.q),'The M7 complete physical forms must have an actual source')
    old,old_audit=archive.take_metric(a.out,proof['state'],old_model.size)
    ids=model.angular_parent_indices
    raw=cp.grid_identity(model)
    same=old_audit['raw_native_grid']==raw
    new=np.setdiff1d(np.arange(model.size),ids) if same else np.arange(model.size)
    require(len(ids)==old_model.size and model.size-old_model.size==4*model.K*3,'Incorrect angular borders')
    registry=nested.signature(dict(entry=radial.sha(Path(__file__)),native=raw,original_M7=proof['structural_identity'],
        material=a.fold_plan['material'],K=model.K,M=model.M,scale=model.scale,retained=radial.digest(ids)))
    stored=archive.take_metric(a.out,registry,model.size)
    if stored is None:
        folder=a.out/'reference_matrices'/(registry+'-border')
        folder.mkdir(parents=True,exist_ok=True)
        cursor=folder/'cursor.json'
        start=0
        previous=None
        if cursor.exists():
            row=json.loads(cursor.read_bytes())
            previous=folder/row['member'];start=row['done']
            require(row['contract']==registry and row['raw_native_grid']==raw and radial.sha(previous)==row['sha256'] and
                0<=start<=len(model.grid.q) and start%2==0,'Wrong M9 natural component prefix')
            with np.load(previous,allow_pickle=False) as z:
                gm,gb=z['membrane'],z['bending']
            require(gm.shape==gb.shape==(model.size,len(new)) and np.isfinite(gm).all() and np.isfinite(gb).all(),
                    'Invalid M9 material coupling arrays')
        else:
            gm,gb=(np.zeros((model.size,len(new))) for _ in range(2))
        def save(done,gm,gb):
            nonlocal previous
            dest=folder/(str(done)+'.npz')
            if previous==dest:return
            archive.write_npz(dest,membrane=gm,bending=gb)
            atomic_json(cursor,dict(contract=registry,done=done,raw_native_grid=raw,member=dest.name,sha256=radial.sha(dest)))
            if previous is not None:previous.unlink(missing_ok=True)
            previous=dest
        if start<len(model.grid.q):
            accumulate_columns(a.deadline,model,start,new,gm,gb,save)
        result={}
        for key,cols in [('membrane_per_h',gm),('bending_per_h3',gb)]:
            if same:
                full=np.empty((model.size,model.size))
                full[np.ix_(ids,ids)]=old[key]
                full[:,new]=cols
                full[np.ix_(new,ids)]=cols[ids,:].T
                full[np.ix_(new,new)]=.5*(cols[new,:]+cols[new,:].T)
            else:
                full=.5*(cols+cols.T)
            require(np.array_equal(full,full.T) and (not same or np.array_equal(full[np.ix_(ids,ids)],old[key])),
                    'M9 component or registered M7 block changed')
            result[key]=full
        audit=dict(structural_identity=registry,done=len(model.grid.q),raw_native_grid=raw,
            original_M7_components=proof['structural_identity'],same_raw_material=same,
            retained_M7_block_reused=same,retained_dimension=len(ids),added_dimension=model.size-len(ids),
            accumulated_columns=len(new),resume_native_rows=start,source_K=model.K,source_M=model.M)
        archive.retain_metric(a.out,registry,result,audit)
        del gm,gb,cols
    else:
        result,audit=stored
    require(audit['raw_native_grid']==raw and audit['done']==len(model.grid.q),'Different completed M9 natural components')
    probes=cp.reference_probes(model.size)
    checks={}
    for key,coefs in [('membrane_per_h',(model.Cm/model.h,0.)),('bending_per_h3',(0.,model.Cb/model.h**3))]:
        proxy=copy(model)
        proxy.Cm,proxy.Cb=coefs
        action=proxy.hessian_action(np.zeros(model.size))
        checks[key]=cp.max_relative(result[key]@probes,np.column_stack([action(v) for v in probes.T]))
    H=model.h*result['membrane_per_h']+model.h**3*result['bending_per_h3']
    action=model.hessian_action(np.zeros(model.size))
    checks['combined']=cp.max_relative(H@probes,np.column_stack([action(v) for v in probes.T]))
    require(max(checks.values())<=1e-8 and np.array_equal(H,H.T),'New full native M9 physical metric failed its independent actions')
    # Even if another numerical Gauss layout required a fresh M9 metric, validate the old signed M7 field against its own metric.
    old_model._reference=oldH
    return H,dict(audit,component_action_relative=checks,H0_sha256=radial.digest(H),M7_matrix_sha256=radial.digest(oldH),
        native_component_index='reference_matrices/'+registry+'/index.json')


def accumulate_columns(deadline,model,start,new,gm,gb,write_checkpoint):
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
            write_checkpoint(first,gm,gb)
            raise TimeoutError('Native M9 component border reached its deadline; components are retained')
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
        for fields,C,H in [(mem,s.Cm/model.h,gm),(bend,s.Cb/model.h**3,gb)]:
            d,e,f=[m[:,ind] for m in fields]
            h11=l11[:,None]**2*d+2*(l11*l21)[:,None]*e+l21[:,None]**2*f
            h22=l22[:,None]**2*f
            h12=(l11*l22)[:,None]*e+(l21*l22)[:,None]*f
            isot=np.sqrt(.5*(1+NU)*ww*C)[:,None]*(h11+h22)
            dev=np.sqrt(.5*(1-NU)*ww*C)[:,None]*(h11-h22)
            shear=np.sqrt(2*(1-NU)*ww*C)[:,None]*h12
            A=np.vstack((isot,dev,shear))
            H+=A.T@A[:,new]
        last=min(first+count,len(s.g.q))
        if last%64==0 or last==len(s.g.q):
            write_checkpoint(last,gm,gb)

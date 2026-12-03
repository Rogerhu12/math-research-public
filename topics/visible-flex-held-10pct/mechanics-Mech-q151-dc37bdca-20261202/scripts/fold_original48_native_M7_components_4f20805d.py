"""Assemble the original native stress-free membrane/h and bending/h³ forms in one material traversal."""
import json
import os
from pathlib import Path
import shutil
import time
import numpy as np

from q151_ritz import NU,ORD,forms,dot
import amplitude_nested_equilibria_4f20805d as nested
import amplitude_radial_equilibrium_4f20805d as radial
import amplitude_multithickness_registered_sweeps_4f20805d as archive
import fold_source_checkpoint_4f20805d as cp

def require(test,reason):
    if not test:
        raise ValueError(reason)


def common_components(a,model,p,tmp):
    raw=cp.grid_identity(model)
    ids=radial.digest(model.angular_parent_indices)
    # The cross-angle contract identifies unscaled physical forms before any six-row gauge or two-row control.
    identity=nested.signature(dict(grid=[48,128,21,5],target=[65,7],geometry=a.fold_plan['material'],
        scale=model.scale,mapping=ids,components='membrane_per_mm_bending_per_mm3',
        base_source=radial.sha(Path(__file__)),koiter=radial.sha(Path(__file__).with_name('ritz_tangent.py'))))
    shape=model.size
    count=len(model.grid.q)
    base=a.out/'reference_matrices'
    base.mkdir(parents=True,exist_ok=True)
    pointer=base/'original48_M7_components.json'
    if 'existing_components' in p and not pointer.is_file():
        import amplitude_nested_spectrum_4f20805d as fetch
        source=p['existing_components']
        run,att,case,_,_=source['producer'].split('/')
        manifest=a.base/'results'/'runs'/run/f'extension-{att}-{case}'/'run.json'
        require(radial.sha(manifest)==source['manifest_sha256'],'Changed shared M7 producer')
        name=str(pointer.relative_to(a.out))
        storage,proof=fetch.fetch_members(a,source['producer'],[name],tmp)
        require(proof['members'][name]==source['pointer_sha256'],'Changed two-component reference pointer')
        value=json.loads((storage/name).read_bytes())
        require(value['identity']==identity and value['done']==count,'Incomplete shared M7 reference')
        prefix='reference_matrices/'+value['state']+'/'
        files=[n for n in json.loads(manifest.read_bytes())['outputs'] if n.startswith(prefix)]
        fetch.fetch_members(a,source['producer'],files,tmp)
        for n in files+[name]:
            dest=a.out/n
            dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(storage/n,dest)
    previous=None
    start=0
    lane=nested.signature(raw)
    lane_pointer=base/('original48_M7_partial_'+lane+'.json')
    selected=pointer
    if pointer.exists():
        published=json.loads(pointer.read_bytes())
        require(published['identity']==identity,'Unrecognized published reference')
        if published['done']<count and published['lane']!=lane:
            # Its signed rows remain on disk. A changed grid may own a separate partial sum.
            selected=lane_pointer
    if selected.exists():
        prev=json.loads(selected.read_bytes())
        previous=prev['state']
        start=prev['done']
        require(prev['identity']==identity and 0<=start<=count and start%2==0 and
                radial.sha(base/previous/'index.json')==prev['index_sha256'],'Different reference state or partial lane')
        matrices,record=archive.take_metric(a.out,previous,shape)
        require(record['done']==start and record['structural_identity']==identity,'Different saved reference terms')
        if start<count:
            require(record['raw_native_grid']==raw,'Cross-run partial reference cannot mix numerical material axes')
        gm,gb=matrices['membrane_per_h'],matrices['bending_per_h3']
    else:
        gm,gb=(np.zeros((shape,shape)) for _ in range(2))
    def write_checkpoint(done,gm,gb):
        nonlocal previous
        if previous is not None and done==start:
            return
        tag=identity+'-'+lane+'-'+str(done)
        if tag==previous:
            return
        archive.retain_metric(a.out,tag,dict(membrane_per_h=(gm+gm.T)/2,bending_per_h3=(gb+gb.T)/2),
              dict(structural_identity=identity,done=done,raw_native_grid=raw,reference_h_mm=model.h))
        val=dict(identity=identity,state=tag,lane=lane,done=done,total=count,index_sha256=radial.sha(base/tag/'index.json'))
        for dest in (lane_pointer,pointer):
            temp=dest.with_suffix('.tmp')
            temp.write_text(json.dumps(val,sort_keys=True)+'\n')
            os.replace(temp,dest)
        if previous is not None and previous!=tag:
            shutil.rmtree(base/previous)
        previous=tag
    if start<count:
        accumulate(a.deadline,model,start,gm,gb,write_checkpoint)
    mat=(gm+gm.T)*(.5*model.h)+(gb+gb.T)*(.5*model.h**3)
    probes=cp.reference_probes(model.size)
    from copy import copy
    zero=np.zeros(model.size)
    separate={}
    for label,term in (('membrane',gm),('bending',gb)):
        one=copy(model)
        one.Cm=model.Cm/model.h if label=='membrane' else 0.
        one.Cb=model.Cb/model.h**3 if label=='bending' else 0.
        action=one.hessian_action(zero)
        separate[label]=cp.max_relative(term@probes,np.column_stack([action(u) for u in probes.T]))
    require(max(separate.values())<=1e-8,'The two independent physical reference components changed')
    stored=model.hessian_action(zero)
    error=cp.max_relative(mat@probes,np.column_stack([stored(u) for u in probes.T]))
    require(np.isfinite(mat).all() and np.array_equal(mat,mat.T) and error<=1e-8,'Restored natural reference does not act on this material basis')
    obj=json.loads(pointer.read_bytes())
    return mat,dict(component_pointer=str(pointer.relative_to(a.out)),component_pointer_sha256=radial.sha(pointer),
        membrane_per_h_sha256=radial.digest((gm+gm.T)/2),bending_per_h3_sha256=radial.digest((gb+gb.T)/2),
        structural_identity=identity,done=count,reused_rows=start,native_reference_action_relative=error,individual_component_action_relative=separate,
        reference_seed_h_mm=model.h,actual_native_metric_sha256=radial.digest(mat),state=obj['state'])


def accumulate(deadline,model,start,gm,gb,write_checkpoint):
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
            raise TimeoutError('Native M7 reference reached its deadline; components are retained')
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
            H+=A.T@A
        last=min(first+count,len(s.g.q))
        if last%64==0 or last==len(s.g.q):
            write_checkpoint(last,gm,gb)

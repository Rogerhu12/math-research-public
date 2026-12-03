"""Extend a native K65 natural metric at the reference thickness by the true K81 radial columns."""
from pathlib import Path
import os
import json
import time
import numpy as np
from q151_ritz import NU,ORD,forms,dot
import amplitude_multithickness_registered_sweeps_4f20805d as saved
import amplitude_nested_equilibria_4f20805d as nested
import amplitude_radial_equilibrium_4f20805d as radial
import fold_source_checkpoint_4f20805d as cp
from fold_source_center_4f20805d import require


def metric(a,model,H65,producer,record,olds,tmp):
    raw=cp.grid_identity(model)
    run,_,case,_,_=producer['producer'].split('/')
    original=tmp/(run+'-'+case)/'reference_matrices'/producer['identity']/'index.json'
    parent=json.loads(original.read_bytes())['audit']
    require(radial.sha(original)==producer['index_sha256'] and parent['reference_h_mm']==a.fold_plan['seed_h_mm'],
            'Missing original natural metric identity')
    same=(parent['raw_grid']==raw)
    qcount=len(model.grid.q)
    new=np.setdiff1d(np.arange(model.size),olds)
    tag=nested.signature(dict(actual_parent=record['matrix_sha256'],raw_grid=raw,coordinates=radial.digest(olds),
        source=radial.sha(Path(__file__)),reference_h_mm=model.h))
    total=saved.take_metric(a.out,tag,model.size)
    if total is not None:
        H,audit=total[0]['direct'],total[1]
    else:
        path=a.out/'reference_matrices'/(tag+'-native-border')
        path.mkdir(parents=True,exist_ok=True)
        cursor=path/'cursor.json'
        start=0
        previous=None
        cols=np.zeros((model.size,len(new)))
        if same:
            if cursor.exists():
                c=json.loads(cursor.read_bytes());start=c['done']
                previous=path/c['file']
                require(c['contract']==tag and radial.sha(previous)==c['sha256'] and 0<=start<=qcount and start%2==0,
                        'Different signed native tangent prefix')
                with np.load(previous,allow_pickle=False) as z:
                    cols=z['columns']
                require(cols.shape==(model.size,len(new)) and np.isfinite(cols).all(),'Invalid native columns')
            def checkpoint(done,values):
                nonlocal previous
                newfile=path/f'columns-{done}.npz'
                if previous==newfile:
                    return
                saved.write_npz(newfile,columns=values)
                ptr=cursor.with_suffix('.tmp')
                ptr.write_text(json.dumps(dict(contract=tag,done=done,file=newfile.name,sha256=radial.sha(newfile)))+'\n')
                os.replace(ptr,cursor)
                if previous is not None and previous!=newfile:
                    previous.unlink()
                previous=newfile
            if start<qcount:
                accumulate(a.deadline,model,start,new,cols,checkpoint)
            H=np.empty((model.size,model.size))
            H[np.ix_(olds,olds)]=H65
            H[:,new]=cols
            H[np.ix_(new,olds)]=cols[olds].T
            H[np.ix_(new,new)]=(cols[new]+cols[new].T)/2
        else:
            # A different native material abscissa cannot be spliced into the stored original matrix.
            H=model.reference_stiffness()
        audit=dict(physical_native_axes_match=same,native_rows=qcount,retained_dimension=len(olds),
                   new_dimension=len(new),actual_original_reference=record,partial_native_rows_reused=start)
        saved.retain_metric(a.out,tag,{'direct':H},audit)
    probes=cp.reference_probes(model.size)
    action=model.hessian_action(np.zeros(model.size))
    error=cp.max_relative(H@probes,np.column_stack([action(v) for v in probes.T]))
    require(np.array_equal(H,H.T) and np.isfinite(H).all() and error<=1e-8 and
            (not same or np.array_equal(H[np.ix_(olds,olds)],H65)),'Retained native tangent or its action changed')
    return H,dict(audit,current_full_probe_relative=error,identity=tag,matrix_sha256=radial.digest(H))


def accumulate(deadline,model,start,new,cols,checkpoint):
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
            checkpoint(first,cols)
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
        last=min(first+count,len(s.g.q))
        if last%64==0 or last==len(s.g.q):
            checkpoint(last,cols)

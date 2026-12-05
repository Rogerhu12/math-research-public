"""Keep the actual 27 enrichment fields and border the .2 mm K28 chart with only the 204 missing native columns."""
from copy import copy
from types import MethodType

import numpy as np

from contact_F15_30deg_fine_4f20805d import check,raw


def coordinate_map():
    regular=np.arange(3*17*28).reshape(17,28,3)
    old=np.r_[regular[:,:24,:].ravel(),np.arange(1428,1455)]
    added=regular[:,24:,:].ravel()
    check(len(old)==1251 and len(added)==204 and np.array_equal(np.sort(np.r_[old,added]),np.arange(1455)),
          'Incomplete radial partition')
    return old,added


def enrich_radial_chart(parent,base):
    """The extra columns retain the complete signed native and off-grid fields of the parent."""
    from q151_ritz import Basis
    check((parent.K,parent.M,parent.h,parent.size)==(24,8,.2,1251) and
          (base.K,base.M,base.h,base.size)==(28,8,.2,1443) and len(parent.enrichment)==27 and
          len(base.enrichment)==15 and parent.enrichment[:15]==base.enrichment and
          all(np.array_equal(a,b) for a,b in zip(parent.basis.extra[:15],base.basis.extra)),
          'Different source phases or material native chart')
    for key in ('q','u','d','dq','dqq','side','w','polar','polq','polqq','y0'):
        check(np.array_equal(getattr(parent.grid,key),getattr(base.grid,key)),'Different native material coordinate '+key)
    kept,added=coordinate_map()
    fine=copy(base);fine.basis=copy(base.basis);fine.s=copy(base.s);fine.s.basis=fine.basis
    fine.basis.extra=list(parent.basis.extra);fine.enrichment=list(parent.enrichment)
    fine.enrichment_coeff=dict(parent.enrichment_coeff);fine.angles=parent.angles
    fine.size=fine.basis.size+len(fine.basis.extra);fine.s.size=fine.size+2;fine._reference=None
    fine.gauge=np.column_stack([base.gauge,parent.gauge[:,-12:]])
    fine.observables=np.column_stack([base.observables,parent.observables[:,-12:]])
    check(np.array_equal(fine.observables[:,kept],parent.observables) and np.array_equal(fine.gauge[:,kept],parent.gauge),
          'A retained coordinate changed the native observable or rigid registration')
    def sample(this,chart,q,u,side):
        view=parent.sample(chart,q,u,side)
        exact_extras=view.basis.extra
        mask=(np.ones_like(q,dtype=float),np.zeros_like(q,dtype=float),np.zeros_like(q,dtype=float))
        basis=Basis(view.grid,mask,this.K,this.M);basis.extra=exact_extras
        view.basis=basis;view.size=this.size
        return view
    fine.sample=MethodType(sample,fine)
    return fine,kept,added


def check_natural_actions(fine,H,action,guard):
    probes=[]
    for offset in (.413,1.193):
        guard()
        direction=np.sin(offset*(1.+np.arange(fine.size)))
        direction/=np.linalg.norm(direction)
        exact=action(direction)
        diff=H@direction-exact
        relative=float(np.linalg.norm(diff)/max(np.linalg.norm(exact),np.finfo(float).tiny))
        check(relative<2.e-8,'Target native metric disagrees with a physical shell action')
        probes.append(dict(direction=raw(direction),relative_l2=relative,maximum_absolute=float(max(abs(diff)))))
    return probes


def complete_native_metric(fine,parent_A,parent_H,guard):
    kept,added=coordinate_map()
    check(fine.size==1455 and parent_H.shape==(1251,1251) and parent_A.shape==(6,1251),
          'Different recorded native shell space')
    H=np.zeros((fine.size,fine.size))
    H[np.ix_(kept,kept)]=parent_H
    action=fine.hessian_action(np.zeros(fine.size))
    unit=np.zeros(fine.size)
    for k in added:
        guard()
        unit[k]=1.
        column=action(unit)
        unit[k]=0.
        check(column.shape==(fine.size,) and np.isfinite(column).all(),'Nonfinite natural metric column')
        H[:,k]=column
        H[k,kept]=column[kept]
    sub=H[np.ix_(added,added)]
    skew=float(np.linalg.norm(sub-sub.T)/max(1.,np.linalg.norm(sub)))
    check(skew<2.e-8,'New radial natural block has inconsistent reciprocal work')
    H[np.ix_(added,added)]=(sub+sub.T)*.5
    check(np.array_equal(H[np.ix_(kept,kept)],parent_H),'The actual K24 reference changed')
    probes=check_natural_actions(fine,H,action,guard)
    fine._reference=H
    return dict(retained_H0=raw(parent_H),target_H0=raw(H),common_raw_exact=True,native_new_columns=len(added),
                new_self_block_relative_skew=skew,source_metric_probes=probes,
                role='Stress-free native metric. The final loaded tangent is evaluated on its own G5 field.')


def restore_frame(a, parent, fine, kept, Wold, Hold, current_A, guard, worker):
    from hashlib import sha256
    from io import BytesIO
    import json
    from pathlib import Path
    import subprocess
    import sys
    from zipfile import ZipFile
    from contact_F15_30deg_fine_4f20805d import BASE,digest
    folder=a.grid_dir/'actual-phase-k28-stored-frame'
    folder.mkdir(parents=True,exist_ok=True)
    pack=folder/(str(a.resume_artifact_id)+'.zip')
    if not pack.exists():
        subprocess.run([sys.executable,str(BASE.parent/'scripts'/'resume_a1252693'/'recover_artifacts.py'),
                        '--out',str(folder),str(a.resume_artifact_id)],check=True)
    check(digest(pack)==a.resume_zip_sha256,'Different actual target frame archive')
    with ZipFile(pack) as z:
        raw_summary=z.read('ritz_summary.json')
        saved=json.loads(raw_summary)
        check(saved['parent']==parent and saved['producer_sha256']==worker and saved['plan_sha256']==a.plan_sha256 and
              saved['inclusion']['old_W_sha256']==raw(Wold) and saved['inclusion']['fine_allowed']==1449,
              'Different producer, parent, model or accepted source space')
        identity=saved['target_frame_identity']
        files=saved.get('target_frame',saved.get('terminal_arrays',{}))['files']
        names=['A']+[k+'_rows_'+str(i) for k in ('H0','W') for i in range(0,fine.size,256)]
        values={}
        for key in names:
            item=files[key]
            check(item['path']=='reference_arrays/'+key+'.npz','Unexpected frame member')
            blob=z.read(item['path'])
            check(sha256(blob).hexdigest()==item['npz_sha256'],'Different recorded target frame block')
            with np.load(BytesIO(blob),allow_pickle=False) as src:val=src['values'].copy()
            shape=(6,1455) if key=='A' else (min(256,1455-int(key.rsplit('_',1)[1])),1455 if key.startswith('H0') else 1449)
            check(val.shape==shape and list(shape)==item['shape'] and raw(val)==item['raw_sha256'],'Wrong target frame values')
            values[key]=val
            dest=a.out/item['path'];dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(blob)
    A=values['A']
    H=np.vstack([values['H0_rows_'+str(i)] for i in range(0,1455,256)])
    W=np.vstack([values['W_rows_'+str(i)] for i in range(0,1455,256)])
    check(all(raw(v)==identity[k+'_sha256'] for k,v in [('A',A),('W',W),('H0',H)]) and
          np.array_equal(H[np.ix_(kept,kept)],Hold) and np.array_equal(W[kept,:1245],Wold) and
          not np.any(W[np.setdiff1d(np.arange(fine.size),kept),:1245]) and
          np.max(np.linalg.norm(current_A-A,axis=1)/np.linalg.norm(A,axis=1))<2.e-10 and
          np.max(abs((current_A/np.linalg.norm(current_A,axis=1)[:,None])@W))<1.e-7,'Different target allowable coordinates')
    probes=check_natural_actions(fine,H,fine.hessian_action(np.zeros(fine.size)),guard)
    fine._reference=H
    return A,W,dict(identity,files={k:files[k] for k in names}),pack,dict(probes=probes,reused_native_new_columns=204),saved['inclusion'],saved['joined_native_reference']


def added_work(stream,z,kept,added,coarse_g,prior,guard):
    """Compute just the 204 missing Koiter derivative components on the same embedded physical field."""
    work=np.zeros(204);um=ub=0.;examples={}
    for i,(chart,side,_,_) in enumerate(stream.schedule):
        guard();block,_=stream.block(i)
        y=block.jets(z);forms=block.forms_at(y)
        block.jets=lambda _:y
        block.forms_at=lambda _:forms
        original=block.basis
        short=copy(original);short.B=[b[:,:,24:28] for b in original.B]
        short.shape=(17,4,3);short.size=204;short.extra=[]
        block.basis=short
        total,add=block.energy_gradient(z)
        bending=float(block.s.invariant(forms[3],block.Cb)[0].sum());um+=total-bending;ub+=bending
        work+=add
        if chart+str(side) not in examples:
            block.basis=original;full=block.energy_gradient(z)[1][added]
            error=float(np.max(abs(full-add)))
            check(np.allclose(full,add,rtol=2e-9,atol=2e-10),'Four-order adjoint does not reproduce the full signed tile')
            examples[chart+str(side)]=dict(tile=i,maximum_absolute=error)
    check(np.allclose([um/1000,ub/1000],[prior['membrane_J'],prior['bending_J']],rtol=2e-8,atol=2e-11),
          'Source re-evaluation differs from the registered embedded physical energy')
    gs=np.empty_like(z);gs[kept]=coarse_g;gs[added]=work
    return gs,dict(tiles=len(stream.schedule),membrane_J=um/1000,bending_J=ub/1000,
                   old_shell_gradient=raw(coarse_g),added_physical=raw(work),target_gradient=raw(gs),sample_checks=examples)

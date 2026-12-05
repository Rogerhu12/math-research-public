"""Keep the actual 27 enrichment fields and border the .8 mm K24 chart with its measured native stiffness."""
from copy import copy
from types import MethodType

import numpy as np

from contact_F15_30deg_fine_4f20805d import check,raw


def coordinate_map():
    regular=np.arange(3*17*24).reshape(17,24,3)
    old=np.r_[regular[:,:20,:].ravel(),np.arange(1224,1251)]
    added=regular[:,20:,:].ravel()
    check(len(old)==1047 and len(added)==204 and np.array_equal(np.sort(np.r_[old,added]),np.arange(1251)),
          'Incomplete radial partition')
    return old,added


def enrich_radial_chart(parent):
    """Retain the native and sampled 27 columns and every existing regular coefficient."""
    from q151_ritz import Basis
    check((parent.K,parent.M,parent.h,parent.size)==(20,8,.8,1047) and
          len(parent.enrichment)==len(parent.basis.extra)==27,'Different measured H080 phase field')
    kept,added=coordinate_map()
    def extended(g,current):
        mask=(np.ones_like(g.q),np.zeros_like(g.q),np.zeros_like(g.q))
        basis=Basis(g,mask,24,8)
        for j in range(3):
            check(np.allclose(basis.B[j][:,:,:20],current.B[j],rtol=2e-12,atol=2e-13) and
                  np.allclose(basis.H[j],current.H[j],rtol=2e-12,atol=2e-13),
                  'Different sampled retained radial/angular harmonics')
            basis.B[j][:,:,:20]=current.B[j]
            basis.H[j]=current.H[j]
        basis.extra=list(current.extra)
        return basis
    fine=copy(parent);fine.s=copy(parent.s);fine.K=fine.s.K=24
    fine.basis=extended(parent.grid,parent.basis);fine.s.basis=fine.basis
    fine.size=fine.basis.size+len(fine.basis.extra);fine.s.size=fine.size+2;fine._reference=None
    g=parent.grid
    fine.gauge=fine.pose_rows(parent.registration_weights,g.yr[0])
    er=np.stack((np.cos(g.u),np.sin(g.u),np.zeros_like(g.u)),axis=-1)
    fields=[]
    for trig in (np.cos,np.sin):
        f=np.zeros_like(g.y0[0])
        f[fine.rings]=er*(2*trig(2*g.u)/(len(g.u)*len(fine.rings)))[:,None]
        fields.append(fine.position_adjoint(f))
    fine.observables=np.array(fields)
    for left,right in [(fine.gauge,parent.gauge),(fine.observables,parent.observables)]:
        check(np.allclose(left[:,kept],right,rtol=2e-10,atol=2e-11),'A retained geometric measurement changed')
        left[:,kept]=right
    def sample(this,chart,q,u,side):
        view=parent.sample(chart,q,u,side)
        view.basis=extended(view.grid,view.basis);view.size=this.size
        return view
    fine.sample=MethodType(sample,fine)
    return fine,kept,added

def native_blocks(parent_A,parent_H,bulk_A,bulk_H):
    kept,added=coordinate_map();common=kept[:-12]
    check(parent_A.shape==(6,1047) and parent_H.shape==(1047,1047) and
          bulk_A.shape==(6,1239) and bulk_H.shape==(1239,1239),'Different source chart block shapes')
    e=bulk_H[np.ix_(common,common)]-parent_H[:-12,:-12]
    a=bulk_A[:,common]-parent_A[:,:-12]
    hrel=float(np.linalg.norm(e)/np.linalg.norm(parent_H[:-12,:-12]))
    arel=float(np.max(np.linalg.norm(a,axis=1)/np.linalg.norm(parent_A[:,:-12],axis=1)))
    check(hrel<2.e-9 and arel<1.e-11,'Common bulk metric or controls disagree with signed source')
    report=dict(original_allowed=1041,new_shell_directions=204,original_travel=0,target_allowed=1245,
          common_physical=1035,signed_bulk_H0=raw(bulk_H),signed_phase_H0=raw(parent_H),
          common_H0_exact=bool(np.array_equal(e,np.zeros_like(e))),common_H0_relative=hrel,
          common_H0_max_abs=float(np.max(abs(e))),common_A_exact=bool(np.array_equal(a,np.zeros_like(a))),
          common_A_max_abs=float(np.max(abs(a))),common_A_row_relative=arel)
    H=np.zeros((1251,1251));H[:1239,:1239]=bulk_H;H[np.ix_(kept,kept)]=parent_H
    A=np.column_stack([bulk_A,parent_A[:,-12:]])
    return H,A,report


def complete_native_metric(fine,parent_A,parent_H,bulk_A,bulk_H):
    """Compute only the 204 by 12 missing cross terms; verify the joined target with its own analytic actions."""
    H,A,note=native_blocks(parent_A,parent_H,bulk_A,bulk_H)
    kept,added=coordinate_map();phase=kept[-12:]
    action=fine.hessian_action(np.zeros(fine.size));unit=np.zeros(fine.size)
    errors=[]
    for j,index in enumerate(phase):
        unit[index]=1
        v=action(unit)
        unit[index]=0
        reference=parent_H[:,1035+j]
        err=float(np.linalg.norm(v[kept]-reference)/max(np.finfo(float).tiny,np.linalg.norm(reference)))
        check(np.isfinite(v).all() and err<2.e-8,'Different native shell derivative on the original phase chart')
        errors.append(err);H[added,index]=v[added];H[index,added]=v[added]
    probes=[]
    for off in (.413,1.193):
        probe=np.sin(off*(1.+np.arange(fine.size)));probe/=np.linalg.norm(probe)
        expected=action(probe);difference=H@probe-expected
        rel=float(np.linalg.norm(difference)/max(np.finfo(float).tiny,np.linalg.norm(expected)))
        check(rel<2.e-8,'Bordered physical matrix differs from direct natural shell action')
        probes.append(dict(vector_sha256=raw(probe),relative_l2=rel,maximum_absolute=float(np.max(abs(difference)))))
    fine._reference=H
    note.update(phase_column_action_relative_errors=errors,source_metric_probes=probes,
                new_cross_sha256=raw(H[np.ix_(added,phase)]),target_native_H0_sha256=raw(H),
                sign='Native stress-free Koiter second derivative. The loaded Hessian and fixed-pad contact terms are computed separately at each measured state.')
    return A,note

def measured_bulk(reg,folder):
    from contact_source_path_inputs_4f20805d import archive,member,raw_arrays
    import json
    rr,p=archive(reg,folder)
    with p as z:
        check(rr['script_sha256']==reg['worker_sha256'] and rr['outputs']['ritz_summary.json']['sha256']==reg['summary_sha256'],
              'Different K24 natural-metric archive')
        src=json.loads(member(z,rr,'ritz_summary.json'))
        ff=src['terminal_arrays']['files'];target=src['target_frame_identity']
        check(src['stage']=='complete' and (src['old_K'],src['target_K'],src['fixed_M'])==(20,24,8) and
              target==reg['target_frame_identity'],'Different K24 reference chart')
        def read(key,shape):
            rec=ff[key];arr=raw_arrays(z,rr,rec['path'])['values']
            check(arr.shape==shape and raw(arr)==rec['raw_sha256'] and rr['outputs'][rec['path']]['sha256']==rec['npz_sha256'],
                  'Different natural array '+key)
            return arr
        A=read('A',(6,1239))
        H=np.concatenate([read('H0_rows_'+str(i),(min(256,1239-i),1239)) for i in range(0,1239,256)])
        check(raw(A)==target['A_sha256'] and raw(H)==target['H0_sha256'],'Different natural reference')
        return A,H


def added_work(stream,z,kept,added,coarse_g,prior,guard):
    """Compute just the 204 missing Koiter derivative components on the same embedded physical field."""
    work=np.zeros(204);um=ub=0.;examples={}
    for i,(chart,side,_,_) in enumerate(stream.schedule):
        guard();block,_=stream.block(i)
        y=block.jets(z);forms=block.forms_at(y)
        block.jets=lambda _:y
        block.forms_at=lambda _:forms
        original=block.basis
        short=copy(original);short.B=[b[:,:,20:24] for b in original.B]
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

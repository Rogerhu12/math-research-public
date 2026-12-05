"""Keep the actual 27 enrichment fields and border the .2 mm K24 chart with its measured native stiffness."""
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


def enrich_radial_chart(parent,base):
    """The extra columns retain the complete signed native and off-grid fields of the parent."""
    from q151_ritz import Basis
    check((parent.K,parent.M,parent.h,parent.size)==(20,8,.2,1047) and
          (base.K,base.M,base.h,base.size)==(24,8,.2,1239) and len(parent.enrichment)==27 and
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


def native_blocks(parent_A,parent_H,bulk_A,bulk_H):
    kept,added=coordinate_map();common=kept[:-12]
    check(parent_A.shape==(6,1047) and parent_H.shape==(1047,1047) and
          bulk_A.shape==(6,1239) and bulk_H.shape==(1239,1239),'Different source chart block shapes')
    e=bulk_H[np.ix_(common,common)]-parent_H[:-12,:-12]
    a=bulk_A[:,common]-parent_A[:,:-12]
    hrel=float(np.linalg.norm(e)/np.linalg.norm(parent_H[:-12,:-12]))
    arel=float(np.max(np.linalg.norm(a,axis=1)/np.linalg.norm(parent_A[:,:-12],axis=1)))
    check(hrel<2.e-9 and arel<1.e-11,'Common bulk metric or controls disagree with signed source')
    report=dict(original_allowed=1041,new_shell_directions=204,original_travel=2,target_allowed=1247,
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
                sign='Native stress-free Koiter second derivative. The loaded Hessian and all two-finger coupling terms are computed separately at each measured state.')
    return A,note

"""Source-grid work and tangent for 27 global enrichment columns and retained compact pressure fields."""
from copy import copy
from pathlib import Path
import json
import numpy as np

from contact_F15_30deg_fine_4f20805d import check,raw
from contact_footprint_source_tangent_4f20805d import FootprintStream
from contact_grouped_material_tangent_4f20805d import checked_action
from contact_multiple_source_tiles_4f20805d import _atomic_state
from contact_parent_stream_rule_4f20805d import StreamedShell
from contact_phase_shoulder_moments_4f20805d import ShoulderMomentTangent


class PhasePressureStream(FootprintStream):
    """Use [original bulk, twelve phase fields, original local fields] as physical coordinates."""
    def __init__(self,phase_bulk,foot,record,*args,**kwargs):
        check(len(phase_bulk.basis.extra)==27 and foot.size in (36,72),'Incorrect source field family')
        StreamedShell.__init__(self,phase_bulk,*args,**kwargs)
        self.foot=foot
        self.size=phase_bulk.size+foot.size
        self.record=record
        self.calibrated=set()

    def tangent(self,x,W):
        from koiter_block_tangent_kernel_4f20805d import local_material_tangent,cartesian_tangent
        n=self.old.size
        check(x.shape==(self.size,) and W.shape[0]==self.size and W.ndim==2 and W.shape[1]>=12,
              'Incorrect complete compact-and-phase coordinate map')
        Wbulk,Wlocal=W[:n],W[n:]
        probe=np.cos(.713*np.arange(W.shape[1]))/np.sqrt(W.shape[1])
        direction=W@probe
        oldx,newx=x[:n],x[n:]
        cross=np.zeros((n,self.foot.size));reverse=np.zeros((self.foot.size,n))
        small=np.zeros((self.foot.size,self.foot.size));expected=np.zeros_like(x)
        seen=set()
        outer=self
        class CurrentBulk:
            def __getattr__(self,name):return getattr(outer,name)
            def explicit_block(self,i):
                b,j=StreamedShell.block(outer,i)
                b.size=n;added=outer.local(i)
                if added is not None:
                    old_jets=b.jets
                    shift=added@newx
                    b.jets=lambda coeff:old_jets(coeff)+shift
                if i in seen:return b,j
                seen.add(i)
                if added is None:
                    expected[:n]+=b.hessian_action(oldx)(direction[:n])
                    return b,j
                full=copy(b);full.size=len(x);full.basis=copy(b.basis)
                full.basis.extra=list(b.basis.extra)+list(np.moveaxis(added,-1,0))
                full.jets=lambda coeff: full.grid.y0+full.basis.apply(coeff)
                expected[:]+=full.hessian_action(x)(direction)
                L=local_material_tangent(b,oldx)
                nr,nt=L.shape[:2]
                F=added[1:].transpose(1,2,0,3,4).reshape(nr,nt,15,outer.foot.size)
                right=L@F;left=L.swapaxes(-1,-2)@F
                for c in np.flatnonzero(np.any(F!=0,axis=(0,1,2))):
                    cross[:,c]+=b.basis.adj(right[:,:,:,c].reshape(nr,nt,5,3).transpose(2,0,1,3))
                    reverse[c]+=b.basis.adj(left[:,:,:,c].reshape(nr,nt,5,3).transpose(2,0,1,3))
                small[:]+=F.reshape(-1,outer.foot.size).T@right.reshape(-1,outer.foot.size)
                return b,j
            def tangent(self,point,mapping):
                H=np.zeros((n,n));err=0.
                probe0=mapping@np.cos(.713*np.arange(mapping.shape[1]))/np.sqrt(mapping.shape[1])
                for i in range(len(outer.schedule)):
                    outer.guard();b,_=self.explicit_block(i)
                    tile=cartesian_tangent(b,point)
                    err=max(err,checked_action(tile@probe0,b.hessian_action(point)(probe0),'original bulk fallback on current field'))
                    H+=tile
                return mapping.T@H@mapping,err
        bulk=ShoulderMomentTangent(CurrentBulk(),self.record)
        bulk.calibrated=self.calibrated
        H,err=bulk.tangent(oldx,Wbulk)
        check(len(seen)==len(self.schedule),'Missing original material tiles')
        H+=(Wbulk.T@cross)@Wlocal
        H+=Wlocal.T@(reverse@Wbulk)
        H+=Wlocal.T@(small@Wlocal)
        new_err=checked_action(H@probe,W.T@expected,'current complete bulk and compact allowed tangent')
        self.record(dict(status='complete augmented tangent',source_tiles=len(seen),bulk_physical_coordinates=n,
                         added=self.foot.size,complete_allowed=len(H),whole_allowed_HVP_relative=new_err))
        return H,max(err,new_err)


def measure_phase_tile(block,x,local_size,direction,compare_full=False):
    """Evaluate twelve new phase works and one signed old-work probe at the exact old physical state."""
    b=block.basis
    check(len(b.extra)==27+local_size and x.shape==direction.shape==(b.size+15+local_size,),
          'The compact pressure unknowns or native harmonic slots changed')
    retained=copy(b);retained.extra=list(b.extra[:15])+list(b.extra[27:])
    modes=np.stack([v[1:] for v in b.extra[15:27]])
    old_action=retained.apply(direction)[1:]
    y=block.grid.y0+retained.apply(x)
    first=b.size+15
    total=np.r_[x[:first],np.zeros(12),x[first:]]
    measured=copy(block);measured.basis=copy(b);measured.jets=lambda _,y=y:y
    def reduce(force):
        return np.r_[np.einsum('aruvc,ruvc->a',modes,force,optimize=False),np.vdot(old_action,force).real]
    measured.basis.adj=reduce
    energy,g=measured.energy_gradient(total)
    audit=None
    if compare_full:
        e0,g0=block.energy_gradient(total)
        truth=np.r_[g0[first:first+12],np.r_[g0[:first],g0[first+12:]]@direction]
        err=float(np.max(abs(g-truth)))
        check(abs(e0-energy)<1e-10+1e-9*abs(e0) and err<1e-9+1e-8*np.max(abs(truth)),
              'Reduced pressure-and-phase work differs from its independently applied complete adjoint')
        audit=dict(energy_abs_Nmm=abs(e0-energy),work_max_abs_Nmm=err)
    return np.r_[g,energy],audit


def measure_missing(stream,x,gs,shell_J,source,destination,guard):
    n=stream.old.size-12+stream.foot.size
    check(x.shape==gs.shape==(n,),'Incorrect actual pressure parent or retained shell derivative')
    direction=np.sin(.827*(1+np.arange(n)));direction/=np.linalg.norm(direction)
    identity=dict(source=source,rule=stream.rule,actual_x=raw(x),actual_shell_g=raw(gs),actual_shell_J=shell_J,
        patches=stream.foot.patches,phase_labels=list(stream.old.enrichment[-12:]),direction=raw(direction),
        number_source_tiles=len(stream.schedule))
    destination=Path(destination);done=0;totals=np.zeros(14);checks={}
    if destination.is_file():
        with np.load(destination,allow_pickle=False) as saved:
            m=json.loads(saved['metadata'].item());totals=saved['totals'].copy();done=m['done'];checks=m['checks']
        check(m['identity']==identity and totals.shape==(14,) and raw(totals)==m['payload']['totals'] and
              0<=done<=len(stream.schedule),'Different partial material work')
    start=done
    groups={}
    for i,(chart,side,q,w) in enumerate(stream.schedule):groups.setdefault((chart,side),[]).append(i)
    test={indices[len(indices)//2] for indices in groups.values()}
    for patch in stream.foot.patches:
        sig=patch['sigma0'];side=1 if sig>=0 else -1
        indices=groups['shoulder',side]
        test.add(min(indices,key=lambda i:float(np.min(np.abs(side*stream.schedule[i][2]-sig)))))
    for i in range(done,len(stream.schedule)):
        guard();block,_=stream.block(i)
        values,audit=measure_phase_tile(block,x,stream.foot.size,direction,i in test)
        totals+=values
        if audit is not None:checks[str(i)]=audit
        if (i+1)%32==0 or i+1==len(stream.schedule):
            _atomic_state(destination,dict(identity=identity,done=i+1,checks=checks,payload={'totals':raw(totals)}),{'totals':totals})
    expected=gs@direction;de=float(abs(totals[-1]-shell_J*1000.));dg=float(abs(totals[-2]-expected))
    check(de<=2e-8+2e-8*abs(shell_J*1000.) and dg<=2e-8+2e-7*abs(expected),
          'The original pressure-field energy or retained material work did not replay on the source grid')
    return totals[:12].copy(),dict(identity=identity,restored_source_tiles=start,computed_source_tiles=len(stream.schedule)-start,
           retained_action_abs_Nmm=dg,retained_energy_abs_Nmm=de,independent_tiles=checks)

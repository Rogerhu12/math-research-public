"""Preserve an actual L2 dictionary and append one analytic material F5 direction."""
from copy import copy
from itertools import islice
import json
from pathlib import Path
import time
import numpy as np

import single_F5_material_direction_4f20805d as single
import amplitude_radial_equilibrium_4f20805d as radial
import amplitude_nested_equilibria_4f20805d as nested
import amplitude_multithickness_registered_sweeps_4f20805d as sweeps
from free_shell_4f20805d import Field

require=single.require


class ActualL2Phase(single.WithFixedF5):
    def sample(self,chart,q,u,side):
        old=self.parent
        view=old.sample(chart,q,u,side)
        raw=single.direct_source(old,chart,q,u,side,5.)
        interpolated=view.jets(old.phase_seed(5.))
        view.basis.extra.append((raw-interpolated)/self.fixed_F5_norm)
        view.size=self.size
        return view

    def phase_seed(self,degree):
        if abs(float(degree)%180.-5.)<1e-12:
            return np.r_[self.parent.phase_seed(5.),self.fixed_F5_norm]
        return np.r_[self.parent.phase_seed(degree),0.]


def build(old,normalization=None):
    require(old.size==2985 and old.M==5 and tuple(old.angles)==tuple(np.arange(15.,180.,15.)),
            'This successor preserves the exact original L2/F15 material dictionary')
    shell=copy(old)
    shell.__class__=ActualL2Phase
    shell.parent=old
    shell.parent_indices=np.arange(old.size)
    shell.whitening=None
    g=old.grid
    delta=np.empty_like(g.y0)
    seed=old.phase_seed(5.)
    interp=old.jets(seed)
    for side in (1,-1):
        for chart in ('shoulder','cap'):
            ids=np.flatnonzero((g.side==side)&((g.dq<0)==(chart=='shoulder')))
            for first in range(0,len(ids),16):
                ix=ids[first:first+16]
                exact=single.direct_source(old,chart,g.q[ix],g.u,side,5.)
                delta[:,ix]=exact-interp[:,ix]
    norm=float(np.sqrt(np.einsum('iruc,iruc,ru->',delta,delta,old.weights/old.area,optimize=True)))
    require(np.isfinite(norm) and norm>1e-11,'The one new physical phase direction was not resolved')
    shell.current_native_F5_norm=norm
    if normalization is not None:
        saved=float(normalization)
        require(np.isfinite(saved) and saved>0 and abs(norm-saved)<=1e-9*max(1.,abs(saved)),
                'The signed physical F5 normalization no longer describes this material field')
        norm=saved
    shell.fixed_F5_norm=norm
    shell.basis=copy(old.basis)
    shell.basis.extra=[*old.basis.extra,delta/norm]
    shell.enrichment=[*old.enrichment,'analytic_material_F5_after_L2']
    shell.size=old.size+1
    shell.s=copy(old.s)
    shell.s.basis,shell.s.size=shell.basis,shell.size+2
    shell.s.xrest=np.zeros(shell.s.size)
    shell.s._last=shell._reference=None
    shell.gauge=shell.pose_rows(shell.registration_weights,g.yr[0])
    er=np.column_stack((np.cos(g.u),np.sin(g.u),np.zeros(g.nt)))
    rows=[]
    for trig in (np.cos,np.sin):
        f=np.zeros_like(g.y0[0])
        f[shell.rings]=er*(2*trig(2*g.u)/(g.nt*len(shell.rings)))[:,None]
        rows.append(shell.position_adjoint(f))
    shell.observables=np.asarray(rows)
    require(shell.basis.shape==old.basis.shape and shell.basis.size==old.basis.size and
            all(a is b for a,b in zip(old.basis.extra,shell.basis.extra[:-1],strict=True)) and
            max(np.max(abs(shell.gauge[:,:-1]-old.gauge)),
                np.max(abs(shell.observables[:,:-1]-old.observables)))<=1e-9,
            'A retained Cartesian column, rigid gauge or C/S row changed')
    return shell


def audit(shell,x):
    original,true,proof=single.audit(shell,x)
    require(np.array_equal(original[:-1],x) and original[-1]==0. and shell.size==2986,
            'The signed L2 field is not an exact zero-tail embedding')
    proof.update(parent_dictionary='original48 L2/F15',new_material_carriers=1,
                 parent_indices_sha256=radial.digest(shell.parent_indices),
                 coordinate_meaning='analytic F5 minus the exact previous L2 phase_seed(5), normalized on unchanged native material nodes')
    return original,true,proof


def source_action(a,shell,rule,origin,vector,prepared=None):
    """One complete natural physical HVP; resume only a hash-identical physical action."""
    require(rule.meta['order']==3 and rule.meta['nt']==128 and rule.meta['cap_panels']==16,
            'The accepted natural metric uses the original G3 material rule')
    require(vector.shape==(shell.size,) and np.isfinite(vector).all(),'Invalid physical natural direction')
    layout=sweeps.bank.layout(shell)
    sig=nested.signature(dict(origin=origin,layout=layout,rule=rule.meta,h=shell.h,
        normalized_material_F5=shell.fixed_F5_norm,vector_sha256=radial.digest(vector)))
    folder=a.out/'phase_reference_actions'/sig
    folder.mkdir(parents=True,exist_ok=True)
    f=folder/'cursor.json'
    done=0
    total=np.zeros(shell.size)
    previous=None
    if f.is_file():
        previous=json.loads(f.read_bytes())
        done=previous['blocks']
        data=folder/previous['file']
        require(previous['contract']==sig and 0<done<=328 and radial.sha(data)==previous['sha256'],
                'Changed natural phase action prefix')
        with np.load(data,allow_pickle=False) as z:
            require(z['value'].shape==total.shape and np.isfinite(z['value']).all() and
                    np.array_equal(z['vector'],vector),'Wrong saved natural physical vector')
            total[:]=z['value']
    start=done
    if done<328:
        if prepared is not None and prepared.cached is not None:
            require(prepared.shell is shell and prepared.rule is rule,'Different cached natural phase operator')
            sequence=islice(prepared.blocks(),done,None)
        else:
            sequence=radial.SplitQuadrature(shell,sweeps.bank.RemainingRule(rule,done),False).blocks()
        zero=np.zeros(shell.size)
        for k,(b,_,_) in enumerate(sequence,done+1):
            total+=b.hessian_action(zero)(vector)
            require(np.isfinite(total).all(),'Nonfinite natural material action')
            expired=time.monotonic()>=a.deadline
            if k%8==0 or k==328 or expired:
                item=folder/('source_block_'+str(k)+'.npz')
                sweeps.write_npz(item,value=total,vector=vector)
                pointer=dict(contract=sig,blocks=k,file=item.name,sha256=radial.sha(item))
                radial.save(f,pointer)
                if previous and previous['file']!=item.name:
                    (folder/previous['file']).unlink(missing_ok=True)
                previous=pointer
            done=k
            if expired and k<328:
                raise TimeoutError('Saved the complete prefix of a new natural phase HVP')
    require(done==328,'Incomplete original material support in the new phase metric')
    return total,dict(contract=sig,source_blocks=done,resumed_source_blocks=start,
        vector_sha256=radial.digest(vector),result_sha256=radial.digest(total),
        stored_member=str((folder/previous['file']).relative_to(a.out)),stored_npz_sha256=previous['sha256'])


def qualify_reference(a,shell,oldsolver,rule,origin,prepared=None):
    """Reuse the accepted full L2 matrix; add one actual source column and its relaxed HVP."""
    require(oldsolver.s is shell.parent and oldsolver.s._reference is not None,
            'The actual retained source metric and its rigid gauge must be installed')
    calls=[]
    proxy=copy(shell)
    def at_zero(x):
        require(x.shape==(shell.size,) and np.count_nonzero(x)==0,'Natural metric action requested away from A')
        def action(v):
            g,rec=source_action(a,shell,rule,origin,v,prepared)
            calls.append(rec)
            return g
        return action
    # Only this temporary receiver is overridden. Source quadrature blocks are
    # made from the unmodified shell, so their local Hessian action remains physical.
    proxy.hessian_action=at_zero
    direction,record=single.natural_column(proxy,oldsolver)
    record.update(actual_physical_rule=rule.meta,complete_source_HVPs=calls,
                  previous_L2_matrix_reassembled=False,new_natural_columns=1,
                  original_algorithm_native_named_fields_evaluated_on_source_G3=True,
                  actual_relaxed_direction_sha256=radial.digest(direction))
    radial.save(a.out/('phase_reference_h'+format(shell.h,'.12g')+'.json'),record)
    require(record['identified'],'The new analytic F5 direction is not resolved by the true source natural metric')
    shell._reference=proxy._reference
    shell.whitening=proxy.whitening
    shell.whitening_min=proxy.whitening_min
    boundary=a.out/('phase_reference_h'+format(shell.h,'.12g')+'.npz')
    sweeps.write_npz(boundary,column=shell._reference[:,-1],relaxed_direction=direction)
    record.update(border_member=str(boundary.relative_to(a.out)),border_sha256=radial.sha(boundary),
                  complete_reference_sha256=radial.digest(shell._reference))
    radial.save(a.out/('phase_reference_h'+format(shell.h,'.12g')+'.json'),record)
    return record

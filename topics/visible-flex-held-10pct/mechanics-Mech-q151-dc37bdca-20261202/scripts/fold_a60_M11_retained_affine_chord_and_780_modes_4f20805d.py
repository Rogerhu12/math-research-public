"""Add M10/M11 to the original 60-degree material space and retain the last affine chord."""
from copy import copy
from pathlib import Path

import numpy as np

import fold_a60_actual_controlled_branch_coupled_center_4f20805d as own
import fold_a90_M13_actual_well_and_saddle_virtual_work_4f20805d as original

natural = original.new.natural
adapt = original.new.adapters.translated
native_chord = own.inputs.prior.setup.read.frame
radial, fold, require = own.radial, original.fold, own.require


class ChordAtOriginalMaterialPoints(native_chord.ExactChordFrame):
    def sample(self, chart, q, u, side):
        view = self.common.sample(chart,q,u,side)
        parent = self.chord_parent
        chord = native_chord.original.prior.probe.chord(parent.legacy_parent,chart,q,u,side)
        view.basis = copy(view.basis)
        view.basis.extra = [*view.basis.extra,chord/parent.chord_norm]
        view.size = self.size
        return view


def shell(old):
    require(type(old) is native_chord.ExactChordFrame and old.size==3745 and old.common.size==3744
            and old.chord_parent.legacy_parent is old.common.phase_parent and len(old.basis.extra)==40,
            'Different original affine chord and 24 material displacements')
    common,old_common,add,proof=natural.shell_at_M11(old.common)
    model=copy(old)
    model.__class__=ChordAtOriginalMaterialPoints
    model.common=common
    model.phase_parent=common.phase_parent
    model.M=11
    model.basis=copy(common.basis)
    model.basis.extra=[*common.basis.extra,old.basis.extra[-1]]
    model.size=common.size+1
    model.s=copy(common.s)
    model.s.basis,model.s.size=model.basis,model.size+2
    model.s.xrest=np.zeros(model.s.size)
    model.s._last=model._reference=None
    model.gauge=model.pose_rows(model.registration_weights,model.grid.yr[0])
    model.observables=natural.angular.material_rows(model)
    keep=np.r_[old_common,model.size-1]
    error=max(np.max(abs(model.gauge[:,keep]-old.gauge)),np.max(abs(model.observables[:,keep]-old.observables)))
    require(model.size==4525 and len(keep)==3745 and len(add)==780 and keep[-1]==4524 and error<1e-9
            and np.array_equal(np.sort(np.r_[keep,add]),np.arange(model.size)),
            'Incomplete old coefficient, chord or control embedding')
    model.angular_parent_indices=keep
    model.gauge[:,keep]=old.gauge
    model.observables[:,keep]=old.observables
    proof.update(original_affine_chord=3744,new_affine_chord=4524,old_control_row_error=float(error))
    return model,keep,add,proof


def setup(a,p,tmp,identity,pair):
    reg=own.inputs.checked(a,p['original_fold_plan'])
    connected=own.inputs.checked(a,reg['connected_request'])
    physical=own.inputs.checked(a,connected['parent_plan'])
    a.fold_plan=own.inputs.checked(a,physical['fold_plan'])
    oldsetup,_,_,info=own.inputs.initial(a,physical,tmp)
    old,_,_,L0,D0,_,rules=oldsetup
    a.coordinates=info['coordinates']
    chord=info['preserved_chord_coordinate']
    require(a.K==65 and a.angle==60 and old.size==3745 and D0.shape==(3745,3736)
            and not np.any(D0[-1]) and not np.any(L0[-1]) and info['old_reference_h_mm']==.028
            and not info['raw_chord_status']['chord_residual_resolved'] and chord==pair['affine_chord_coordinate']
            and [rules[k].meta['order'] for k in (3,5)]==[3,5],
            'Changed 60-degree fixed section, amplitude lift or frozen chord')
    fold.wall(old,.028)
    border=adapt(natural.native_border,[
        ("require(old.h==model.h==.024 and old._reference.shape==(3744,3744)",
         "fold.wall(model,.028)\n    require(old.h==model.h==.028 and old._reference.shape==(3745,3745)"),
        ("'native_M11_plus24'","'native_60_M11_plus24_fixed_original_chord'"),("retained=3744","retained=3745")])
    build=adapt(natural.build,[
        ("model.projected_equator(np.pi/2)","model.projected_equator(np.pi/3)"),
        ("D.shape==(4524,4516) and L.shape==(4524,2)","D.shape==(4525,4516) and L.shape==(4525,2)"),
        ("scale=np.linalg.norm(oldrows,axis=1)","scale=np.linalg.norm(oldrows[:,:-1],axis=1)"),
        ("lift,_,rank,_=np.linalg.lstsq(oldrows/scale[:,None],-constraints[:,added]/scale[:,None],rcond=None)",
         "lift=np.zeros((old.size,len(added)))\n        lift[:-1],_,rank,_=np.linalg.lstsq(oldrows[:,:-1]/scale[:,None],-constraints[:,added]/scale[:,None],rcond=None)"),
        ("D.shape==(4524,4516) and err","D.shape==(4525,4516) and err"),
        ("'Same 24 resolved columns and 11 legacy labels as the source.'",
         "'The original 60-degree chord and 24 resolved columns are retained. The chord coordinate stays fixed.'")],
        shell_at_M11=shell,native_border=border)
    enlarged,keep,add,proof=build(a,identity,oldsetup)
    model,_,_,L,D,_,_=enlarged
    require(np.array_equal(D[keep,:3736],D0) and not np.any(D[add,:3736]) and
            not np.any(D[-1]) and not np.any(L[-1]),'The independent physical directions moved the affine chord')
    fold.wall(old,pair['h_mm'])
    fold.wall(model,pair['h_mm'])
    return oldsetup,enlarged,keep,add,proof,info


def incremental_basis(basis):
    # Check the original chord's physical work in addition to the usual seven old columns.
    if not hasattr(incremental_basis,'apply'):
        nested=original.prior.inputs.incremental_basis
        incremental_basis.apply=adapt(nested,[
            ("len(basis.extra)==39","len(basis.extra)==40"),("extras=(0,14,15,38)","extras=(0,14,15,38,39)")])
    return incremental_basis.apply(basis)

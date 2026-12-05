"""Read each integration geometry once for the 23 positive H.6/30 fields with untested material directions."""
from pathlib import Path
import time

import numpy as np

import amplitude_H060_fixed_curve_archived_source_fields_4f20805d as parents
import amplitude_joint_material_half_read_4f20805d as source
from amplitude_joint_material_half_space_4f20805d import replay

require,radial=parents.require,source.radial


def face_peaks(block, surface_sign, jets):
    _,_,strain,curvature=block.forms_at(jets)
    values=[]
    for form in (strain,strain-surface_sign*block.h*curvature/2,strain+surface_sign*block.h*curvature/2):
        aa,ab,bb=form
        ai=block.s.ai
        center=(ai[0]*aa+2*ai[1]*ab+ai[2]*bb)/2
        radius=np.sqrt(np.maximum(0.,center**2-block.s.detai*(aa*bb-ab**2)))
        values.append(float(np.max(abs(center)+radius)))
    return values


def evaluate(a, model, rule, fields, records, bank, contract):
    tag='G'+str(rule.meta['order'])
    ids=tuple(sorted(fields))
    require(ids and set(ids)==set(records), 'Different fixed-C field and physical source lists')
    keys=[radial.digest(fields[i]) for i in ids]
    coverage=source.blocks.spans(rule)
    total=len(coverage)
    require(total==(328 if tag=='G3' else 556),'Changed original integration span count')
    owners=[bank[key][1] if key in bank else None for key in keys]
    for pos,key in enumerate(keys):
        if owners[pos] is not None:
            energies=owners[pos]['energies_J']
            obs=records[ids[pos]]['original'][tag]
            require(all(abs(e-obs[name])<=max(1e-12,abs(e)*1e-8)
                        for e,name in zip(energies,('membrane_J','bending_J'),strict=True)),
                    'Original force bank has different same-x energies')
    fingerprint=source.nested.signature(dict(physical=contract,order=tag,rule=rule.meta,fields=keys,
                                             original_forces=owners))
    folder=a.out/'embedded_sources'
    folder.mkdir(parents=True,exist_ok=True)
    prefix=folder/(tag+'.npz')
    n=len(keys)
    data=dict(old_missing_g=np.zeros((n,2985)),canonical_shape_work=np.zeros((n,39)),
              replay=np.zeros((39,6)),energy=np.zeros((n,2)),peaks=np.zeros((n,3)),
              area=np.full(n,np.finfo(float).max),independent_work=np.zeros(n))
    start=0
    if prefix.exists():
        with np.load(prefix,allow_pickle=False) as z:
            start=int(z['done'])
            require(str(z['contract'])==fingerprint and 0<start<=total,'Different shared source cursor')
            for name,arr in data.items():
                require(z[name].shape==arr.shape and np.isfinite(z[name]).all(),'Invalid saved '+name)
                data[name]=z[name].copy()
    probe=np.zeros(2985)
    probe[[0,1485,2973,2984]]=[.43,-.57,.71,-.91]
    for done,(chart,side,sl) in enumerate(coverage[start:],start+1):
        tile=source.pieces.ChartBlock(rule,chart,side,sl)
        (old,j0,sign),=radial.SplitQuadrature(model.legacy,tile,False).blocks()
        (can,j1,sign1),=radial.SplitQuadrature(model.canonical,tile,False).blocks()
        require(old.h==can.h==.6 and sign==sign1
                and np.max(abs(j0-j1))<=1e-8*max(1.,float(abs(j0).max()))
                and np.max(abs(old.grid.y0-can.grid.y0),axis=(1,2,3)).max()<=
                    1e-8*max(1.,float(np.max(abs(old.grid.y0))))
                and np.max(abs(old.s.weights-can.s.weights))<=1e-8*max(1.,float(abs(old.s.weights).max())),
                'Different old and canonical source geometry or quadrature')
        data['replay']=np.maximum(data['replay'],replay(old,can,model.canonical_indices,model.canonical_transform))
        # The 24 independent additions and the 15 canonical reconstruction witnesses share all tile geometry.
        modes=np.stack([v[1:].ravel() for v in can.basis.extra])
        witness=old.basis.apply(probe)[1:].ravel()
        batch=[]
        for pos,i in enumerate(ids):
            y,force,wm,wb,jac=source.forces(old,fields[i])
            flat=force.ravel()
            if owners[pos] is None:
                data['old_missing_g'][pos]+=old.basis.adj(force)
            batch.append(flat)
            if len(batch)==6 or pos+1==n:
                start_row=pos+1-len(batch)
                data['canonical_shape_work'][start_row:pos+1]+=np.stack(batch)@modes.T
                batch.clear()
            data['independent_work'][pos]+=float(witness@flat)
            data['energy'][pos]+=(wm.sum(),wb.sum())
            data['area'][pos]=min(data['area'][pos],float(np.min(jac/j0)))
            data['peaks'][pos]=np.maximum(data['peaks'][pos],face_peaks(old,sign,y))
        if done%8==0 or done==total or time.monotonic()>=a.deadline:
            source.sweeps.write_npz(prefix,contract=fingerprint,done=done,**data)
            radial.save(folder/(tag+'_cursor.json'),dict(contract=fingerprint,completed=done,total=total,
                count=n,reused_2985_forces=sum(v is not None for v in owners),
                measured_2985_forces=sum(v is None for v in owners),concurrent_fields=list(ids)))
            if done<total and time.monotonic()>=a.deadline:
                raise TimeoutError('Saved '+tag+' actual shared source prefix at '+str(done))
    result={}
    for pos,i in enumerate(ids):
        key=keys[pos]
        oldg=bank[key][0] if owners[pos] is not None else data['old_missing_g'][pos]
        require(abs(float(oldg@probe)-data['independent_work'][pos])<=1e-8*max(1.,np.linalg.norm(oldg,np.inf)),
                'Original gradient cannot reproduce the independent physical work witness')
        original=records[i]['original'][tag]
        m,b=data['energy'][pos]/1000
        mid,outer,inner=data['peaks'][pos]
        obs=dict(total_J=float(m+b),membrane_J=float(m),bending_J=float(b),
                 quadrature_mid_abs=float(mid),quadrature_exterior_abs=float(outer),
                 quadrature_interior_abs=float(inner),maximum_surface_abs=float(max(outer,inner)),
                 min_area_ratio=float(data['area'][pos]))
        require(all(abs(obs[name]-original[name])<=max(1e-11,1e-7*abs(original[name]))
                    for name in obs if name in original) and obs['min_area_ratio']>0,
                'Original energies, shell faces or area disagree at i'+str(i))
        can=np.r_[oldg[:2970],data['canonical_shape_work'][pos]]
        joint=np.r_[oldg,can[2970+model.canonical_indices]]
        record=dict(source_contract=fingerprint,field_sha256=key,
                    old_gradient_sha256=radial.digest(oldg),original_bank=owners[pos],
                    canonical_gradient_at_original_field_sha256=radial.digest(can),
                    joined_gradient_sha256=radial.digest(joint),actual_full_cartesian_new_directions=24,
                    canonical_dictionary_work_witnesses=15,same_x_work=float(data['independent_work'][pos]),
                    constraint_and_strain_observables=obs)
        result[i]=(oldg,can,record)
    radial.save(folder/(tag+'_received.json'),dict(contract=fingerprint,source_npz_sha256=radial.sha(prefix),
            field_records={str(i):result[i][2] for i in ids},completed_blocks=total,
            max_six_jet_reconstruction_relative=float(data['replay'].max())))
    return result

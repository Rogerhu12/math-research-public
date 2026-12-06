"""Evaluate one affine chord on the original polar probes and positive-weight material nodes."""
import argparse
from copy import copy
from decimal import Decimal as D, localcontext
import hashlib
from io import BytesIO
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import numpy as np

import a60_phase_seed_fourier_derivatives_on_original_source_domain_4f20805d as observed
import a60_precise_material_phase_cap_and_shoulder_jets_4f20805d as hp
import fold_actual_single_phase_virtual_work_4f20805d as actual
import fold_measured_24_material_space_4f20805d as material
import fold_a60_material_chord_physical_rank_4f20805d as rank
import q151_geometry as geometry
import regular_tensor_cap
import smallcut_c2_representative
import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as archived

BASE=Path(__file__).resolve().parents[1]
require=archived.require


def signed(spec):
    path=BASE/spec['path']
    raw=path.read_bytes() if path.is_file() else b''
    if hashlib.sha256(raw).hexdigest()!=spec['sha256']:
        raw=subprocess.check_output(['git','-C',str(BASE),'show',spec['ref']+':./'+spec['path']])
    require(len(raw)==spec['bytes'] and len(raw)<100000 and hashlib.sha256(raw).hexdigest()==spec['sha256'],
            'Different registered original document '+spec['path'])
    return json.loads(raw)


def geometric_frame(a,p,geo,scale,norm,old_doc):
    entry=signed(p['minimum'])['qualified_root']['by_rule']['G5']
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        archive=Path(tmp)/'well.zip'
        archived.archive_download(p['well_archive'],archive)
        with ZipFile(archive) as z:
            raw=z.read(entry['state'])
        require(hashlib.sha256(raw).hexdigest()==entry['state_sha256'],'Different signed representation of the well')
        with np.load(BytesIO(raw),allow_pickle=False) as data:
            meta=json.loads(str(data['metadata']))
            rows=np.vstack((data['gauge'],data['control_rows']))
            require(meta['angle_deg']==60 and meta['M']==9 and meta['K']==65 and meta['order']==5 and
                    meta['x_sha256']==old_doc['original_field']==material.radial.digest(data['x']) and
                    meta['status']=='solved' and meta['h_mm']==old_doc['h_mm'] and rows.shape==(8,3745),
                    'Different original field or physical eight rows')
    old=material.phase.FreeShell(a.cache,48,128,65,9,.028,grid_dir=a.grid_dir)
    old._geom=geo
    units=np.asarray(signed(p['units'])['geometry']['coordinate_units'])
    require(units.shape==(35,) and old.size==3720 and len(old.basis.extra)==15 and
            old.angles==tuple(range(15,180,15)) and old.grid.nt*old.grid.ss==256 and scale==150/geo.height,
            'Different retained M9 material and native angular grid')
    common=copy(old)
    common.__class__=material.CommonMaterialShell
    common.size=3744
    common.phase_parent=old
    common.phase_units=units.copy()
    common.old_label_error_upper=np.zeros((len(material.OLD_LABELS),6))
    raw=np.zeros(3745)
    raw[-1]=1.
    for angle,w in ((55,.5),(60,-1.),(65,.5)):
        j=material.phase.DEGREES.index(angle)
        raw[:old.size]-=(w/norm)*old.phase_seed(angle)
        if angle!=60:
            k,=np.flatnonzero(material.SELECT==j)
            raw[old.size+k]=-(w/norm)*units[j]
    norms=np.linalg.norm(rows[:,:-1],axis=1)
    archived_values=old_doc['direction']
    # Reuse the measured eight RHS values. The subtraction can lose digits if recomputed.
    rhs=np.asarray(archived_values['raw_rows'])
    correction,_,rrank,_=np.linalg.lstsq(rows[:,:-1]/norms[:,None],rhs/norms,rcond=None)
    require(rrank==8 and abs(np.linalg.norm(raw)-archived_values['raw_coefficient_norm'])<1e-9 and
            abs(np.linalg.norm(correction)-archived_values['correction_coefficient_l2'])<1e-19,
            'Different old coefficient direction or saved eight-row correction')
    direction=raw.copy()
    direction[:-1]-=correction
    require(max(abs(rows@direction))<1e-8,'Replayed direction does not preserve original pose or harmonics')
    detail=dict(rows_sha256=material.radial.digest(rows),state=entry['state_sha256'],
        legacy_coefficients=material.radial.digest(raw),direction_sha256=material.radial.digest(direction),
        raw_row_replay=(rows@raw).tolist(),saved_raw_rows=rhs.tolist(),feasible_rows=(rows@direction).tolist(),
        correction_l2=float(np.linalg.norm(correction)),saved_correction_l2=archived_values['correction_coefficient_l2'],
        source_units_sha256=material.radial.digest(units))
    return common,raw,direction,detail


def original_actions(common,raw,d,q,u,chart,side):
    view=common.uncached_sample(chart,np.array([q]),np.array([u]),side)
    chord=actual.chord(common.phase_parent,chart,np.array([q]),np.array([u]),side)
    view.basis.extra.append(chord/common.chord_norm)
    for direction in (raw,d,d-raw):
        jet,absolute=rank.jets(view,direction)
        yield jet[:,0,0,:],absolute[:,0,0,:]


def precise_sample(geo,poly,q,u,chart,side,n,norm,scale,precision,node_cache):
    with localcontext() as ctx:
        ctx.prec=precision
        pi=+D(hp.PI_DIGITS)
        qd,ud,alpha=hp.exact(q),hp.exact(u),pi/3
        key=(q,chart,side,precision)
        if key not in node_cache:
            fn=(hp.cap_functions(geo,qd,side,hp.exact(geometry.INNER),hp.exact(geometry.OUTER),poly)
                if chart=='cap' else hp.shoulder_function(geo,qd,side))
            nodes=[fn(2*pi*j/n) for j in range(n)]
            node_cache[key]=(fn,nodes)
        fn,nodes=node_cache[key]
        polar=chart=='cap' and q<=geometry.INNER
        target=fn(ud if polar else ud-alpha)
        weights=[hp.interpolation_weights(ud-alpha-2*pi*j/n,n) for j in range(n)]
        old,consistent,_=hp.phase_difference(nodes,weights,target)
        factor=hp.exact(scale)/hp.exact(norm)
        def result(first,second):
            # All output compares actual Cartesian derivatives in the receiving coordinates.
            return [[format(y,'.27E') for y in hp.scale(hp.rotate(hp.subtract(v,w),ud),factor)]
                    for v,w in zip(first,second,strict=True)]
        return dict(separate_legacy_F60_minus_exact_F60=result(old,target),
                    position_Fourier_derivatives_minus_separate_jets=result(consistent,old),
                    position_Fourier_field_minus_exact_F60=result(consistent,target))


def main(a,p):
    require(all(observed.sha(BASE/name)==sha for name,sha in p['operators'].items()) and
            observed.sha(Path(regular_tensor_cap.__file__))==p['polynomial_sha256'] and
            observed.sha(Path(smallcut_c2_representative.__file__))==p['quintic_sha256'] and
            observed.sha(Path(observed.phase_mesh.__file__))==p['mesh_sha256'],
            'Different analytic shell, original rank check or source implementation')
    archive=signed(p['direction'])
    reference=signed(p['original_geometry'])
    rule_source=signed(p['original_rules'])
    norm=archive['direction']['chord_norm']
    geo=geometry.Q151Geometry.from_cache(a.cache)
    scale=150/geo.height
    require(scale==reference['physical_length_scale'] and norm==reference['raw_chord_norm'] and
            archive['tested_raw_last_coefficient']==1. and archive['original_field']==reference['physical_x_sha256'] and
            archive['original_final_coefficient']==p['affine_coefficient'] and geo.R>geometry.OUTER>geometry.INNER,
            'Different original 60-degree direction or coordinate scale')
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.out.mkdir(parents=True,exist_ok=True)
    old,raw,d,identity=geometric_frame(a,p,geo,scale,norm,archive)
    old.chord_norm=norm
    inputs=tuple(a.cache/path for path in ('15391484434/tensor.npz','15391678210/cap-field.npz',
                                          'joined/cartesian-cap-basis.npz'))
    poly,cap=regular_tensor_cap.polynomials(*inputs,radius=geometry.RADIUS,slope=geometry.SLOPE,metric_sha=geometry.METRIC)
    require(cap['exact_common_cartesian_twojet'],'Different source cap polynomial')
    tests=[]
    for chart,side,q,u,label in material.phase.single.probe_sets(old.phase_parent):
        if label=='fixed_polar_markers' and side==1:
            for index in range(3):
                target_u=index*np.pi/2+.053
                tests.append((chart,side,float(q[-2]),float(u[np.argmin(abs(u-target_u))]),'north_marker_'+str(index+1),None))
        if label=='fixed_polar_markers' and side==-1:
            tests.append((chart,side,float(q[1]),float(u[np.argmin(abs(u-.053))]),'south_central_marker',None))
    for order in (3,5):
        expected=rule_source['levels']['G'+str(order)]['source']['rule']
        base=observed.RadialRule(geo,order,128,16 if order==3 else 32)
        rule,proof=observed.polynomial(base,geo,expected)
        require(proof['original_nodes_and_weights'] and rule.meta==expected,'Different original positive-weight rule')
        for chart in ('shoulder','cap'):
            q,w,u,wu=rule.integration(chart,1)
            j=int(np.argmin(abs(q-.45*geo.L))) if chart=='shoulder' else 0
            k=19
            require(w[j]>0 and wu[k]>0 and q[j]>geometry.INNER,'Different ordinary material node')
            tests.append((chart,1,float(q[j]),float(u[k]),'G'+str(order)+'_'+chart,
                dict(radial_index=j,angular_index=k,q_weight=float(w[j]),u_weight=float(wu[k]),axes=rule.meta)))
    output={'source':p,'physical_field':archive['original_field'],'coordinate_identity':identity,
            'reference_chord_norm':norm,'scale':scale,'jet_order':list(observed.JET_NAMES),
            'cap_maximum_exact_angular_frequency':max(m+(axis<2) for (axis,m),values in poly.items() if any(values)),
            'physical_scope':'Analytic F60 versus the retained periodic interpolant, with the measured eight-row correction reported separately. Sampled differences do not certify rank against the full retained physical basis.',
            'material_force_or_H_evaluations':0,'new_equilibria':0,'probes':[]}
    node_cache={}
    dest=a.out/'a60_precision_source_chord_cap_and_shoulder_probes.json'
    for chart,side,q,u,label,rule in tests:
        numbers=[precise_sample(geo,poly,q,u,chart,side,256,norm,scale,n,node_cache) for n in (50,90)]
        (computed,abs0),(feasible,abs1),(fix,absfix)=original_actions(old,raw,d,q,u,chart,side)
        combined=np.asarray(numbers[-1]['separate_legacy_F60_minus_exact_F60'],float)+fix
        difference={name:[float(max(abs(D(v)-D(w)) for v,w in zip(a,b,strict=True))) for a,b in
                           zip(numbers[0][name],numbers[1][name],strict=True)] for name in numbers[0]}
        sample=dict(label=label,chart=chart,side=side,q_model=q,u_radians=u,source_rule=rule,
            decimal_precisions=[50,90],precision_change_by_jet=difference,analytic_90_digit=numbers[-1],
            archived_geometry_raw_jet=computed.tolist(),archived_geometry_feasible_jet=feasible.tolist(),
            eight_row_old_space_correction_jet=fix.tolist(),old_space_correction_sum_abs=absfix.tolist(),
            old_space_fix_evaluation='Reference basis at the actual node; binary64 source jets with extended summation.',
            high_precision_raw_plus_same_feasible_correction=combined.tolist(),original_feasible_sum_abs=abs1.tolist())
        output['probes'].append(sample)
        archived.save(dest,output)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    for key in ('plan','cache','grid-dir','out'):parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha',required=True)
    a=parser.parse_args()
    require(observed.sha(a.plan)==a.plan_sha,'Changed source registration')
    main(a,json.loads(a.plan.read_bytes()))

"""Extend the measured 654-coordinate compliant synchronous 90-degree field at its middle-strain minimum."""
import argparse
from contextlib import contextmanager
from copy import copy
from hashlib import sha256
from io import BytesIO
import inspect
import json
from pathlib import Path, PurePosixPath
import shutil
from tempfile import TemporaryDirectory
import traceback
from types import FunctionType
from unittest.mock import patch
from zipfile import ZipFile

import contact_H080_soft_sync90_shared_surface_curvature_at_the_accepted_positive_material_field_4f20805d as native
import numpy as np

HERE = Path(__file__).resolve()
BASE = HERE.parents[1]
physical = native.physical
check, raw, digest, signed = native.check, native.raw, native.digest, physical.signed
SCHEMA = 'q151-h080-sync90-middle-membrane-linear-657-v1'
WORK = 'middle_membrane_657'
ORIGIN = 'H080_sync90_middle_membrane_physical_origin.json'
REPORT = 'H080_sync90_measured_middle_membrane_space.json'
STOP = 'H080_sync90_middle_membrane_stop.json'
RESUME = 'q151-h080-sync90-middle-membrane-restoration-v1'
RULES = ('g5t512', 'g3t512')
PRIMARY = 'g5t512_rect8'


def encoded(obj):
    return (json.dumps(obj, separators=(',', ':'), allow_nan=False) + '\n').encode()


def save(path, value):
    body = encoded(value)
    check(len(body) < 100000, 'Oversized scientific receipt')
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix('.tmp')
    tmp.write_bytes(body)
    tmp.replace(path)


def actual_ref(path, sig):
    path = Path(path).resolve()
    check(digest(path) == sig, 'Different physical request or recovery')
    return [path.relative_to(BASE).as_posix(), sig]


def ref_bytes(z, ref):
    name, size, signature = ref[:3]
    check(z.getinfo(name).file_size == size, 'Different source member size ' + name)
    body = z.read(name)
    check(sha256(body).hexdigest() == signature, 'Different source member bytes ' + name)
    return body


def array_file(body, keys):
    with np.load(BytesIO(body), allow_pickle=False) as data:
        check(set(data.files) == set(keys) | {'metadata'}, 'Different saved array layout')
        meta = json.loads(data['metadata'].item())
        vals = [data[k].copy() for k in keys]
    check(all(np.isfinite(v).all() for v in vals), 'Nonfinite saved arrays')
    return meta, vals


@contextmanager
def archive(directory, name, spec):
    path = directory / name
    physical.download(spec, path)
    check(path.stat().st_size == spec['archive_bytes'] and digest(path) == spec['archive_sha256'],
          'Different registered physical archive')
    with ZipFile(path) as z:
        check(len(z.namelist()) == len(set(z.namelist())), 'Duplicate ZIP members')
        yield z


def inputs(ref):
    q = signed(ref)
    check(q['schema'] == SCHEMA and q['entry'] == ['scripts/' + HERE.name, digest(HERE)] and
          q['fixture'] == [.8, 'compliant', 'sync', 18] and q['radius_policy'] == 'original plus_pad radius_mm' and
          q['dimensions'] == [[654, 647, 2], [657, 650, 2]], 'Different membrane increment')
    for path, sig in q['implementations']:
        check(digest(BASE / path) == sig, 'Different frozen material implementation ' + path)
    read = signed(q['parent_receipt'])
    original = signed(q['parent_report'])
    reg = signed(q['parent_restore'])
    source = q['native_request']
    old = signed(source)
    check(q['native_entry'] == [str(native.HERE.relative_to(BASE)), digest(native.HERE)] and
          reg['entry'] == q['native_entry'][1] and reg['plan'] == source[1] and
          reg['archive'] == read['archive'] == q['parent_archive'] and
          read['restore_registration']['sha256'] == q['parent_restore'][1] and
          original['source'] == old['received'], 'Different 654 parent archive or restoration registration')
    # The old receipt carries a different case-directory alias. Bind the actual
    # published path and the identical original ZIP member by their full bytes.
    orig = read['original_report']
    check(q['parent_report'][1] == orig[2] == reg['initial_source_report'][1] and
          (BASE / q['parent_report'][0]).stat().st_size == orig[1] and
          read['restore_registration']['archive_report_member'] == orig, 'Different actual 654 report')
    check(read['restorable'] and read['reported_current_matches'] and
          len(read['accepted_updates']) == 24 and read['accepted_updates'] == original['accepted_updates'] and
          read['current_point'] == [original['final_x'], original['final_d']] and
          read['terminal']['source'] == [original['endpoint'][k] for k in ('path','bytes','sha256')] and
          read['frame'] == original['frame'] and read['operator'] == original['operator'] and
          read['face_grids'] == original['face_grids'] and
          set(read['current_sources']) == {t + '_rect' + k for t in RULES for k in ('4','8')} and
          all(v['stationary'] for v in read['current_sources'].values()) and
          read['space_comparison']['middle_max_abs_strain'] == original['surface_and_load_comparison_651_to_654']['middle_max_abs_strain'] and
          read['space_comparison']['middle_max_abs_strain']['within_two_percent'] is False,
          'Different measured field or triggering middle-strain comparison')
    return q, read, original


def parent_values(z, read, original):
    check(ref_bytes(z, read['original_report']) == (BASE / original['published_file']).read_bytes(),
          'Different signed published and archived 654 result')
    meta, (x,d) = array_file(ref_bytes(z, read['terminal']['source']), ('x','d'))
    check((x.shape, d.shape) == ((654,), (2,)) and [raw(x),raw(d)] == read['current_point'] and
          (meta['x'], meta['d'], meta['operator']) == (raw(x),raw(d),read['operator']) and
          meta['field'] == read['reported_current'] and meta['gradient_arrays'] == original['endpoint']['arrays'],
          'Different signed terminal field')
    m, vals = array_file(ref_bytes(z, read['accepted_state']['source']), ('x','d','secant_s','secant_y'))
    check(m['history'] == read['accepted_updates'] and m['payload'] == [raw(a) for a in vals] ==
          read['accepted_state']['payload'] and [raw(a) for a in vals[:2]] == read['current_point'] and
          vals[2].shape == vals[3].shape == (24,647), 'Different recorded 654 accepted prefix')
    states = {}
    for row in read['current_material_cursors']:
        tag = row['rule']
        check(tag in RULES and tag not in states and row['point'] == read['current_point'],
              'Different 654 parent rule or field')
        data = json.loads(ref_bytes(z,row['source']))
        arrays = {}
        for kind,keys in (('uniform',('sums','gradient','peaks')),('rectangles',('energy','gradient','counters'))):
            item = row[kind]
            m, values = array_file(ref_bytes(z,item['source']), keys)
            check(item['remaining'] == 0 and m['payload'] == item['payload'] == [raw(y) for y in values],
                  'Different completed parent source')
            if kind == 'uniform':
                owner = json.loads(m['identity'])
                check((owner['x'],owner['travel'],owner['operator'],owner['A'],owner['W']) ==
                      (raw(x),raw(d),read['operator'],read['frame']['A'],read['frame']['W']) and
                      m['next_tile'] == owner['tiles'] == item['done'] == item['total'] and
                      values[1].shape == (654,), 'Different 654 uniform gradient')
                arrays['uniform_g'] = values[1]
            else:
                owner = json.loads(m['field'])
                check((owner['x'],owner['d'],owner['model'],owner['H0'],owner['A'],owner['W']) ==
                      (raw(x),raw(d),read['operator'],read['frame']['H0'],read['frame']['A'],read['frame']['W']) and
                      m['done'] == m['total'] == item['done'] == item['total'] == 95 and
                      values[1].shape == (3,654) and owner['orders'] == [4,8],'Different 654 rectangle source')
                arrays['correction'] = values[1]
        for j,k in enumerate(('4','8'), 1):
            record = data['orders'][k]
            response = read['current_sources'][tag+'_rect'+k]
            obs = record['actual']
            check(record['allowed'] and response['stationary'] and all(obs[n] == t for n,t in response['actual'].items()) and
                  (obs['x_sha256'],obs['d_sha256'],obs['operator_identity']) ==
                  (raw(x),raw(d),read['operator']), 'Different signed 654 material response')
            vals = []
            for key, size, ref in zip(('shell_gradient','projected_total'),(654,649),response['force_members'],strict=True):
                signed_force = record['arrays'][key]
                check(ref[0] == row['source'][0].removesuffix('_measured.json') + '/order_'+k+'/'+signed_force['path'] and
                      ref[2:] == [signed_force['npz_sha256'],signed_force['raw_sha256']], 'Different source force identity')
                with np.load(BytesIO(ref_bytes(z,ref)),allow_pickle=False) as datafile:
                    force = datafile['values'].copy()
                check(force.shape == (size,) and raw(force) == ref[3], 'Different parent force')
                vals.append(force)
            check(np.array_equal(vals[0], arrays['uniform_g'] + arrays['correction'][j] - arrays['correction'][0]),
                  'Different sum of retained material components')
            arrays[k] = (obs, *vals)
        states[tag] = data, arrays
    check(set(states) == set(RULES), 'Missing one of the completed parent sources')
    return x, d, states


def linear_membrane(shell, x, sites, faces, frozen=None):
    from contact_H040_strain_peak_material_windows_4f20805d import PeakWindows
    from contact_material_footprint_ritz_4f20805d import Footprints
    from contact_readback_4f20805d import Sample
    from q151_ritz import forms, L
    hit = faces['coordinates']['middle_min']
    check(hit['chart'] == 'shoulder' and hit['side'] == 1 and
          -hit['strain'] == faces['envelope']['middle_max_abs_strain'],
          'Different controlling middle-strain extremum')
    q, u, side = hit['q'], hit['u_rad'], hit['side']
    sample = Sample(shell,'shoulder',side,np.array([q]),np.array([u]))
    a, _, _, _ = forms(sample.field.jets(x))
    pp, pu, uu = np.asarray(sample.components([(v-o)/2 for v,o in zip(a,sample.a)])).reshape(3)
    tensor = np.array([[pp,pu],[pu,uu]])
    vals, axes = np.linalg.eigh(tensor)
    check(np.isclose(vals[0],hit['strain'],rtol=2e-8,atol=2e-11),
          'Different current principal middle strain at the signed peak')
    v = axes[:,0].copy()
    if v[np.argmax(abs(v))] < 0:
        v *= -1
    dx = sample.field.grid.y0[1,0,0]*side
    dy = sample.field.grid.y0[2,0,0]
    a,b,c = map(float,(dx@dx,dx@dy,dy@dy))
    patch = dict(label='middle_min_654', source_peak=dict(chart='shoulder',side=side,q=q,u=u),
                 sigma0=side*q, u0=u, radius_mm=sites[0]['radius_mm'], g_sigma_sigma=a,
                 g_sigma_u=b, g_u_u=c, sigma_bound=sites[0]['radius_mm']/np.sqrt(a-b*b/c))
    check(sites[0]['label'] == 'plus_pad' and abs(patch['sigma0'])+patch['sigma_bound'] < L,
          'Different original radius or patch reaches the shoulder joint')
    dq = float(sample.t11.item()*v[0])
    du = float(sample.t21.item()*v[0] + sample.t22.item()*v[1])
    axis = np.array([side*np.sqrt(a)*dq + b*du/np.sqrt(a), np.sqrt(c-b*b/a)*du])
    axis /= np.linalg.norm(axis)
    if frozen is not None:
        fv = np.asarray(frozen['principal_tangent'])
        old_axis = np.asarray(frozen['linear_coefficients'])
        check(frozen['peak'] == hit and frozen['site'] == patch and
              np.allclose(tensor@fv,vals[0]*fv,atol=2e-11,rtol=2e-8) and
              np.allclose(fv,v,atol=2e-11,rtol=2e-8) and np.allclose(old_axis,axis,atol=2e-11,rtol=2e-8),
              'Different frozen principal middle-strain direction')
        axis = old_axis
    class Membrane(PeakWindows):
        def scalar_jets(self, chart, qq, uu, sg):
            primitive = Footprints.scalar_jets(self,chart,qq,uu,sg)
            return (primitive[...,1:3] @ axis)[...,None]
    foot = Membrane([patch])
    jets = foot.scalar_jets('shoulder',np.array([q]),np.array([u]),side).reshape(6)
    response = float((dq*jets[1]+du*jets[2])*patch['radius_mm'])
    check(foot.size == 3 and abs(jets[0]) < 1e-12 and np.isclose(response,1,rtol=2e-8,atol=2e-11),
          'Missing intended first derivative along the signed material direction')
    proof = dict(peak=hit,site=patch,principal_strains=vals.tolist(),principal_tangent=v.tolist(),
                 linear_coefficients=axis.tolist(),middle_strain_tensor=tensor.tolist(),
                 material_jets_at_site=jets.tolist(),dimensionless_derivative=response,
                 scalar='compact C3 bump times directional linear material coordinate',
                 radius_source='signed parent plus_pad', cartesian_displacements=3)
    return foot, frozen if frozen is not None else proof


def compare(before,after,*,near_zero=False):
    from contact_H040_strain_peak_material_windows_4f20805d import compare as original_compare
    return original_compare(before,after,near_zero=near_zero)


only_new_rectangle_columns = native.only_new_rectangle_columns


def extended_shell(a,ctrl,foot,x,obs):
    import contact_H040_fixed_sync_return105_two_actual_pressure_windows_4f20805d as rings
    from contact_H080_sync_return310_M24_pressure36_4f20805d import frame
    def preserve(unused,old,added,sh,columns,rebuilt,xx,t):
        rg=np.asarray(old.rings);sample=rings.ring_columns(old.grid,rg,added)
        unit=np.stack((np.cos(old.grid.u),np.sin(old.grid.u),np.zeros_like(old.grid.u)),axis=-1)
        independent=[]
        for trig in (np.cos,np.sin):
            weights=unit*(2*trig(2*old.grid.u)/(len(old.grid.u)*len(rg)))[:,None]
            independent.append(np.einsum('uc,rucj->j',weights,sample,optimize=False))
        independent=np.asarray(independent)
        joined=np.column_stack((old.observables,independent))
        check(old.size==654 and added.size==3 and np.allclose(sample,columns[0,rg],rtol=2e-12,atol=2e-13) and
              np.allclose(rebuilt,joined,rtol=2e-10,atol=2e-11) and
              np.allclose(old.natural_observables+old.observables@x,[obs['projected_C_mm'],obs['projected_S_mm']],
                          rtol=2e-7,atol=2e-8),'Different retained and added two-ring observables')
        return joined
    build=FunctionType(rings.joined_shell.__code__,dict(rings.joined_shell.__globals__,restore_rows=preserve))
    return build(a,ctrl.shell,foot,x,dict(final=obs)),frame


def new_space(a,p,doc,req,ctrl,make,origin,source,guard):
    from amplitude_radial_equilibrium_4f20805d import RadialRule
    import contact_footprint_shell_embedding_4f20805d as embedding
    from contact_footprint_source_work_4f20805d import shell_terms,contact_terms
    from contact_H080_sync_return310_M24_pressure36_4f20805d import saved
    from contact_H040_strain_peak_material_windows_4f20805d import JoinedWindows,compare
    from contact_F15_native_frame_replay_4f20805d import preserve_arrays
    from contact_F15_held_face_peaks_4f20805d import read_level,envelope
    from contact_source_predict_correct_4f20805d import ShellRule

    class CompleteWindows(JoinedWindows):
        def support_rows(self,chart,q,side):
            return self.old.support_rows(chart,q,side) or self.added.support_rows(chart,q,side)

    check((ctrl.p.h,ctrl.p.gap,ctrl.p.end,ctrl.stiffness,ctrl.p.penalty,ctrl.p.gtol,origin['index'])==
          (.8,'compliant','sync',1.,128.,2.e-5,18) and ctrl.W.shape==(654,647) and
          ctrl.A.shape==(7,654) and req['sites']==signed(p['native_request'])['sites'] and len(req['sites'])==4 and req['angular_background']==512,
          'Different seven retained controls, two springs or four positive material supports')
    x,d,states=source
    check(doc['frame']==dict(A=raw(ctrl.A),W=raw(ctrl.W),H0=raw(ctrl.shell._reference)) and
          doc['operator']==ctrl.operator_identity,'Different retained live 654 frame')
    actual=states['g5t512'][1]['8'][0]
    source=ShellRule(None,'g5t512_rect8')
    source.bind_signed(x,1000*actual['shell_J'],states['g5t512'][1]['8'][1],
                       {k:actual[k] for k in ('membrane_J','bending_J','shell_J')})
    _,proj,old=ctrl.read(source,x,d)
    close=lambda v,w:bool(np.allclose(v,w,rtol=2e-7,atol=2e-8))
    check(ctrl.allowed(old) and close(proj,states['g5t512'][1]['8'][2]),'Different old positive balance')
    top=a.out/REPORT
    sites=req['sites']
    high=make(5,512,32,0.)
    try:
        original=high.stream
        bulk=original.old
        oldfoot=original.foot
        check((bulk.size,oldfoot.size)==(639,15) and oldfoot.patches==sites,'Different retained four compact displacements')
        geometry=a.out/'geometry.json'
        recovered=json.loads(geometry.read_bytes()) if geometry.is_file() else None
        foot,proof=linear_membrane(ctrl.shell,x,sites,doc['face_grids']['48x512'],recovered)
        if recovered is None:
            save(geometry,proof)
        result=dict(origin=origin,parent=p['parent_receipt'],parent_report=p['parent_report'],
                    parent_frame=doc['frame'],parent_operator=ctrl.operator_identity,
                    parent_x=raw(x),parent_d=raw(d),old_dimensions=[654,647,2],new_dimensions=[657,650,2],
                    geometry=proof,new_path_controls=0,accepted_updates=[],source_results={},face_grids={},
                    stage='measured principal middle-strain direction')
        save(top,result)
        shell,frame=extended_shell(a,ctrl,foot,x,old)
        joined=CompleteWindows(oldfoot,foot)
        # Displacement support includes the new window; the four quadrature subdomains stay fixed.
        joined.patches=oldfoot.patches
        def rule(o):
            r=make(o,512,32 if o==5 else 16,0.)
            check(r.stream.old.size==639 and r.stream.foot.patches==sites,'Different retained source constructor')
            r.stream.foot=joined;r.stream.size=657
            return r
        owner=dict(parent_endpoint=p['parent_terminal_sha256'],x=raw(x),d=raw(d),A=raw(ctrl.A),W=raw(ctrl.W),
                   H0=raw(ctrl.shell._reference),operator=ctrl.operator_identity,plan=a.plan_sha256,
                   actual=p['parent_receipt'],windows=proof)
        work_terms=physical.replace(shell_terms,'np.any(scalar[0]!=0.,axis=(0,2))','np.any(scalar!=0.,axis=(0,1,3))')
        def increment(o):
            tag='g%dt512'%o
            def work():
                vec=np.cos(.713*(1+np.arange(3)));vec/=np.linalg.norm(vec)
                g,gram,scale,v=work_terms(ctrl.shell,x,foot,RadialRule(original.sp.geometry,o,512,32 if o==5 else 16),512,vec)
                fd=v['central_shell_action_Nmm']
                check(abs(v['source_action_Nmm']-fd[-1])<=5*abs(fd[0]-fd[-1])+1.e-6*max(1.,abs(v['source_action_Nmm'])),
                      'Different material action on the three added columns')
                return dict(g=g,gram=gram,source_map=scale),v
            return saved(a.out/'new_material_work'/tag,dict(owner,rule=tag),work)
        work,witness=increment(5)
        def natural_border():
            matrices,info=frame(shell,ctrl.shell,foot,ctrl.A,ctrl.W,ctrl.shell._reference,work['source_map'],guard)
            info=dict(info,scope='Literal 654 parent and three membrane coordinates; full natural action checked.')
            return matrices,info
        mats,native=saved(a.out/'new_natural_frame',owner,natural_border)
        H=np.block([[ctrl.shell._reference,mats['cross']],[mats['cross'].T,mats['small']]])
        W=np.block([[ctrl.W,mats['top']],[np.zeros((3,647)),mats['local']]])
        A=np.column_stack((ctrl.A,np.zeros((7,3))))
        check(W.shape==(657,650) and np.array_equal(W[:654,:647],ctrl.W) and
              np.array_equal(H[:654,:654],ctrl.shell._reference) and np.array_equal(A[:,:654],ctrl.A) and
              np.max(abs((A/np.linalg.norm(A,axis=1)[:,None])@W))<1.e-7,'Changed original natural block or seven constraints')
        check(np.array_equal(W[654:,:647],np.zeros((3,647))) and np.array_equal(W[654:,647:],mats['local']) and
              np.isfinite(mats['local']).all() and np.linalg.slogdet(mats['local'])[0] != 0,
              'Three actual material columns must survive the original constraint projection')
        shell._reference=H
        def whiten(rows):
            if rows.shape==A[:6].shape:
                check(close(rows,A[:6]),'Different upper polar mean rows')
                return None
            check(rows.shape==A.shape and max(np.linalg.norm(rows-A,axis=1)/np.linalg.norm(A,axis=1))<2e-10,
                  'Different synchronous mean rows')
            return W
        shell.whitener=whiten
        try:ex=type(ctrl.ex)(shell,None,ctrl.p)
        finally:del shell.whitener
        # Unwrap the original 639-dimensional material contact coordinates, keeping
        # the original integration nodes, anchors, material weights and band objects.
        base=copy(ctrl.cp);base.shell=bulk;base.bands=[]
        for band in ctrl.cp.bands:
            b=copy(band)
            b.extra=[v.original for v in band.extra]
            b.size=639;b.extra_bound=band.extra_bound[:-15];b.anchor_x=band.anchor_x[:-15]
            check(b.anchor_x.shape==(639,) and len(b.extra)==3,'Different original contact coordinates')
            base.bands.append(b)
        cp=physical.replace(embedding.augmented_contact,'np.any(scalar[0]!=0,axis=-1)',
                'np.any(scalar[:3]!=0,axis=(0,-1))')(base,shell,joined)
        for new_band,old_band in zip(cp.bands,ctrl.cp.bands,strict=True):
            # The cached positions refer to the whole 654-coordinate old anchor.
            new_band.anchor_x=np.r_[old_band.anchor_x,np.zeros(3)]
            new_band.anchor_pos=old_band.anchor_pos
        ex.W=W;ex.Wrel=None;ex.constraint_rows=A;ex.contact=cp
        new_model=dict(parent=owner,A=raw(A),W=raw(W),H0=raw(H),source='g5t512_rect8')
        fresh=type(ctrl)(shell,ex,cp,W,ctrl.p,ctrl.theta,sha256(json.dumps(new_model,sort_keys=True).encode()).hexdigest())
        fresh.refine_contact_switch=True
        z=np.r_[x,np.zeros(3)]
        embedded=a.out/'embedded_field.npz'
        em=dict(parent=p['parent_receipt'],x=raw(z),d=raw(d),operator=fresh.operator_identity,
                parent_x=raw(x),parent_operator=ctrl.operator_identity,
                parent_slices=dict(W=raw(W[:654,:647]),A=raw(A[:,:654]),H0=raw(H[:654,:654])),
                frame=dict(W=raw(W),A=raw(A),H0=raw(H)), border={k:raw(t) for k,t in mats.items()},
                payload=[raw(z),raw(d)])
        if embedded.exists():
            with np.load(embedded,allow_pickle=False) as data:
                check(json.loads(data['metadata'].item())==em and [raw(data[k]) for k in ('x','d')]==em['payload'],
                      'Different retained 654 field or natural frame embedding')
        else:
            temp=embedded.with_suffix('.tmp')
            with temp.open('wb') as out:
                np.savez_compressed(out,metadata=np.array(json.dumps(em,allow_nan=False)),x=z,d=d)
            temp.replace(embedded)
        cc,contact_work=contact_terms(ctrl.cp,x,ctrl.theta,d,ctrl.p,foot)
        _,gc0,gd0,_,oldhand=ctrl.cp.value(x,ctrl.theta,d,ctrl.p.penalty)
        _,gc,gd,_,hand=cp.value(z,ctrl.theta,d,ctrl.p.penalty)
        check(close(gc[:654],gc0) and close(gc[654:],cc) and close(gd,gd0) and
              [f['active_nodes'] for f in oldhand['fingers']]==[f['active_nodes'] for f in hand['fingers']],
              'Different actual loaded pad work on embedding')
        result.update(stage='retained frame and three local natural columns measured',operator=fresh.operator_identity,
                      frame={k:new_model[k] for k in ('A','W','H0')},natural_frame=dict(native,scope='Literal 654 parent and three new membrane columns'),contact_work=contact_work,
                      initial_extra_uniform_work=witness)
        save(top,result)
        def measure(xx,dd,o):
            tag='g%dt512'%o
            where=a.out/'material_fields'/(raw(xx)+'_'+raw(dd));folder=where/tag
            rec=where/(tag+'_measured.json')
            if not rec.exists():
                guard()
                r=rule(o)
                try:
                    if np.array_equal(xx,z) and np.array_equal(dd,d):
                        parent_data,parent_force=states[tag]
                        added_g=work['g'] if o==5 else increment(o)[0]['g']
                        # The accepted uniform sources and both rectangle rules already
                        # exist for all 654 retained coordinates at this same field.
                        uniform=parent_data['uniform'];bg=np.r_[parent_force['uniform_g'],added_g]
                        r.bind_signed(xx,1000*uniform['shell_J'],bg,{k:uniform[k] for k in ('membrane_J','bending_J','shell_J')})
                        _,_,base_obs=fresh.read(r,xx,dd)
                        ee,gg,done,total,tests=only_new_rectangle_columns(where,r,fresh,xx,dd,base_obs,bg,sites,guard)
                        check(done==total==95 and np.isfinite(gg).all(),'Incomplete added-column material work')
                        data=dict(orders={},uniform=base_obs,meridional_spans=total,new_shell_work_columns=3,
                                  retained_force_source=p['parent_receipt'],same_midpoint_witnesses=tests)
                        for ix,n in enumerate(('4','8'),1):
                            prev,prev_g,prev_proj=parent_force[n]
                            ext=np.r_[prev_g,added_g+gg[ix]-gg[0]]
                            local=ShellRule(None,tag+'_rect'+n)
                            local.bind_signed(xx,1000*prev['shell_J'],ext,{k:prev[k] for k in ('membrane_J','bending_J','shell_J')})
                            _,projected,observed=fresh.read(local,xx,dd)
                            check(close(np.r_[projected[:647],projected[-2:]],prev_proj) and close(observed['finger_N'],prev['finger_N']) and
                                  close(observed['total_potential_J'],prev['total_potential_J']),'Different retained loads or original work')
                            dst=folder/('order_'+n);dst.mkdir(parents=True,exist_ok=True)
                            refs=preserve_arrays(dst,dict(shell_gradient=ext,projected_total=projected))
                            data['orders'][n]=dict(actual=observed,allowed=fresh.allowed(observed),arrays=refs)
                    else:
                        folder.mkdir(parents=True,exist_ok=True)
                        physical.radial(folder,fresh,xx,dd,r,origin)
                        _,_,base_obs=fresh.read(r,xx,dd)
                        data=physical.panels.integrate(where,fresh,r,xx,dd,base_obs,r(xx)[1],sites,guard)
                        data['uniform']=base_obs
                    save(rec,data)
                finally:r.stream.close()
            data=json.loads(rec.read_bytes())
            s=data['orders']['8'];obs=s['actual'];refs=s['arrays']
            check((obs['x_sha256'],obs['d_sha256'],obs['operator_identity'],obs['source_rule'])==
                  (raw(xx),raw(dd),fresh.operator_identity,tag+'_rect8'),'Different saved material field')
            return data,(obs['total_potential_J']*1000,physical.array(folder/'order_8',refs['projected_total'],652),
                         obs,physical.array(folder/'order_8',refs['shell_gradient'],657))
        initial=measure(z,d,5)[1]
        result.update(initial=initial[2],added_projected_work_Nmm=initial[1][647:650].tolist())
        result['embedded_zero_extension']=dict(file=embedded.name,bytes=embedded.stat().st_size,
                                               sha256=digest(embedded),parent_slices=em['parent_slices'])

        save(top,result)
        if fresh.allowed(initial[2]) and not (a.out/'accepted_material_field.npz').is_file():
            xx,dd=z,d
            data,v=measure(z,d,5)
        else:
            solver=material_solver(p,a,ctrl,fresh,work,mats)
            xx,dd,data,v=solver(a,dict(endpoint=p['parent_terminal_sha256']),fresh,z,d,guard,measure,result,top)
        result.update(stage='retained positive-8 field measured',current=v[2],final_x=raw(xx),final_d=raw(dd),
                      primary_stationarity=fresh.allowed(v[2]))
        save(top,result)
        if not fresh.allowed(v[2]):return
        dst=a.out/'terminal';dst.mkdir(exist_ok=True)
        _,cg,cd,_,hand=cp.value(xx,fresh.theta,dd,ctrl.p.penalty)
        refs=preserve_arrays(dst,dict(shell_gradient=v[3],contact_gradient=cg,contact_travel_gradient=cd,
                            spring_gradient=fresh.stiffness*dd,projected_total=v[1]))
        meta=dict(plan=a.plan_sha256,origin=origin,operator=fresh.operator_identity,frame=new_model,
                  x=raw(xx),d=raw(dd),field=v[2],gradient_arrays=refs)
        file=dst/'field.npz';temp=file.with_suffix('.tmp')
        with temp.open('wb') as out:np.savez_compressed(out,metadata=np.array(json.dumps(meta,allow_nan=False)),x=xx,d=dd)
        temp.replace(file)
        result['endpoint']=dict(path='terminal/field.npz',bytes=file.stat().st_size,sha256=digest(file),arrays=refs)
        def changes(a0,a1):
            keys=('membrane_J','bending_J','shell_J','contact_J','finger_J','total_potential_J','amplitude_ratio',
                  'upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm')
            ret={k:compare(a0[k],a1[k],near_zero=k.endswith('_Nm')) for k in keys}
            for k in ('finger_N','finger_travel_mm'):ret[k]=[compare(t,w) for t,w in zip(a0[k],a1[k],strict=True)]
            return ret
        for o in (5,3):
            source_data,_=measure(xx,dd,o)
            for n,s in source_data['orders'].items():
                obs=s['actual']
                check((obs['x_sha256'],obs['d_sha256'],obs['operator_identity'])==(raw(xx),raw(dd),fresh.operator_identity),
                      'Different final positive source')
                result['source_results'][obs['source_rule']]=dict(actual=obs,arrays=s['arrays'],stationary=bool(fresh.allowed(obs)),
                        versus_primary=changes(obs,v[2]))
            save(top,result)
        for nr,nt in req['face_grids']:
            key=str(nr)+'x'+str(nt)
            owner=dict(x=raw(xx),d=raw(dd),operator=fresh.operator_identity,grid=[nr,nt],origin=origin)
            facepath=a.out/'face_grids'/(key+'.json')
            if facepath.is_file():
                cached=json.loads(facepath.read_bytes())
                check(cached['owner']==owner,'Different cached 657 face owner')
                face=cached['face']
            elif np.array_equal(xx,z) and np.array_equal(dd,d):
                face=doc['face_grids'][key]
                save(facepath,dict(owner=owner,face=face,parent_source=p['parent_report']))
            else:
                guard();lv=read_level(shell,[('loaded',18,hand,xx,dd)],nr,nt)[0]
                face=dict(envelope=envelope(lv),coordinates=lv['extrema'])
                save(facepath,dict(owner=owner,face=face,parent_source=None))
            result['face_grids'][key]=face
            save(top,result)
        fine=result['face_grids']['48x512'];prior=doc['face_grids']['48x512']
        result['load_comparison_654_to_657']=changes(actual,v[2])
        result['common_middle_654_to_657']=compare(prior['envelope']['middle_max_abs_strain'],
                                                   fine['envelope']['middle_max_abs_strain'])
        result['baseline_grid']=[48,512]
        result['read_grid_comparisons']={k:{name:compare(face['envelope'][name],value) for name,value in fine['envelope'].items()}
                for k,face in result['face_grids'].items() if k!='48x512'}
        result['stage']='measured four material sources and common middle-strain comparison'
        save(top,result)
    finally:high.stream.close()



def change_once(body, before, after):
    check(body.count(before) == 1, 'Changed signed implementation anchor ' + before[:80])
    return body.replace(before, after)


def material_solver(q, a, parent, ctrl, work, mats):
    """Use the real previous shell proposal and new measured fine block only for new search directions."""
    import contact_H080_soft_sync90_resume_the_signed_i12_with_the_exact_recovered_projection_4f20805d as exact
    from contact_H080_sync_return310_M24_pressure36_4f20805d import saved
    outer = exact.read_plan(q['parent_wrapper_plan'])
    diagnostic = signed(outer['projection_diagnostic'])
    previous_model = diagnostic['expected_432'][-1]
    owner = dict(parent_W=raw(parent.W), parent_H0=raw(parent.shell._reference),
                 W=raw(ctrl.W), A=raw(ctrl.A), H0=raw(ctrl.shell._reference), operator=ctrl.operator_identity,
                 parent_model=previous_model, fine_gram=raw(work['gram']), local=raw(mats['local']))
    check(diagnostic['frame_runs']['432']['frame'] == dict(A=raw(parent.A),W=raw(parent.W),
          H0=raw(parent.shell._reference)),'Different previous exact proposal frame')

    def build():
        _, retained, _, _ = exact.load_projection(a,outer,native)
        new = mats['local'].T @ work['gram'] @ mats['local']
        model = np.zeros((650,650))
        model[:647,:647] = retained
        model[647:,647:] = (new+new.T)/2
        return dict(H=model), dict(parent_model=raw(retained),new_local_block=raw(model[647:,647:]),
                                   assembly='old signed shell proposal and new measured fine local Gram')

    def shell_model():
        vals, info = saved(a.out/'proposal_model',owner,build)
        H = vals['H']
        check(H.shape == (650,650) and np.isfinite(H).all() and
              raw(H[:647,:647]) == info['parent_model'] == previous_model and
              raw(H[647:,647:]) == info['new_local_block'] and np.array_equal(H,H.T) and
              not np.any(H[:647,647:]),'Different retained shell proposal on resume')
        return H

    def slope(i,x,d,v,delta):
        path = a.out/'surface_search'/str(i)/'slope.json'
        anchor = dict(plan=a.plan_sha256,operator=ctrl.operator_identity,i=i,x=raw(x),d=raw(d),
                      g=raw(v[1]),delta=raw(delta),energy_Nmm=v[0])
        if path.exists():
            rec = json.loads(path.read_bytes())
            check(rec['owner']==anchor,'Different actual slope owner')
            return rec['slope_Nmm']
        value = float(delta @ v[1])
        save(path,dict(owner=anchor,slope_Nmm=value))
        return value

    def decision(i,alpha,x,d,nx,nd,v,other,delta,slope_value,accepted):
        path=a.out/'surface_search'/str(i)/('decision_'+float(alpha).hex()+'.json')
        rec=dict(i=i,alpha=alpha,parent=[raw(x),raw(d)],trial=[raw(nx),raw(nd)],delta=raw(delta),
                 parent_g=raw(v[1]),trial_g=raw(other[1]),parent_Nmm=v[0],trial_Nmm=other[0],
                 slope_Nmm=slope_value,armijo_work_Nmm=1.e-4*alpha*slope_value,
                 difference_Nmm=other[0]-v[0],projected_inf=other[2]['projected_inf'],accepted=bool(accepted))
        if path.is_file():
            check(json.loads(path.read_bytes())==rec,'Different resumed decision for the same measured trial')
        else:
            save(path,rec)

    original=inspect.getsource(native.ORIGINAL_AFTER)
    original=change_once(original,'baseHs=ctrl.W.T@ctrl.shell._reference@ctrl.W','baseHs=shell_model()')
    original=change_once(original,'slope=float(delta@v[1])','slope=step_slope(it,x,d,v,delta)')
    original=change_once(original,'                if not ok:continue',
                         '                write_decision(it,alpha,x,d,nx,nd,v,other,delta,slope,ok)\n                if not ok:continue')
    req=signed(q['native_request'])
    # Preserve the original search, adaptive lengths, full contact Hessian, shell-only
    # BFGS updates, pose test and Armijo inequality. Fresh 650-vectors have no old secant rows.
    return native.native_method(BASE/req['search_method'][0],'solve',[
        ('base=inspect.getsource(common.after)','base=signed_after'),
        ("a.out/'fields'/(key[0]+'_'+key[1])/'g5t4096'/'observed.json'",
         "a.out/'material_fields'/(key[0]+'_'+key[1])/'g5t512_measured.json'"),
        ('env=dict(common.after.__globals__,assemble_loaded=assemble_loaded,',
         'env=dict(original_after_globals,shell_model=shell_model,step_slope=step_slope,write_decision=write_decision,assemble_loaded=assemble_loaded,')
        ],dict(signed_after=original,original_after_globals=native.ORIGINAL_AFTER.__globals__,
               shell_model=shell_model,step_slope=slope,write_decision=decision))


def work_names(z):
    out=[]
    for name in z.namelist():
        if not name.startswith(WORK+'/'):
            continue
        p=PurePosixPath(name)
        if z.getinfo(name).is_dir():
            check(not p.is_absolute() and '..' not in p.parts and p.as_posix()+'/'==name,'Unexpected work directory')
            continue
        if name==WORK+'/surface_source_trials.jsonl':
            continue  # Every measured decision has its individual signed numerical JSON.
        check(not p.is_absolute() and p.as_posix()==name and '..' not in p.parts and
              p.suffix in ('.npz','.json'),'Unexpected work member '+name)
        out.append(name)
    return sorted(out)


def inventory(z, names, destination=None):
    records=[]
    for n in names:
        body=z.read(n)
        records.append([n,len(body),sha256(body).hexdigest()])
        if destination is not None:
            path=destination/n
            path.parent.mkdir(parents=True,exist_ok=True)
            path.write_bytes(body)
    return len(records),sha256(encoded(records)).hexdigest()


def restore_work(a, q, plan):
    if a.resume is None:
        check(a.resume_sha256 is None,'Missing registered restoration file')
        return None
    ref=actual_ref(a.resume,a.resume_sha256)
    r=signed(ref)
    check(r['schema']==RESUME and r['entry']==q['entry'] and r['plan']==plan and
          r['parent']==q['parent_receipt'] and r['work_members']>0,'Different new-space restoration')
    with archive(a.grid_dir,'resume657.zip',r['archive']) as z:
        mark=z.read(ORIGIN)
        check(sha256(mark).hexdigest()==r['origin_sha256'] and json.loads(mark)['plan']==plan,
              'Different previous physical origin')
        names=work_names(z)
        # Restore atomically in the output filesystem. A job interrupted during copy
        # cannot publish a work directory that dropped earlier material or accepted steps.
        with TemporaryDirectory(dir=a.out) as td:
            tmp=Path(td)
            check(inventory(z,names,tmp)==(r['work_members'],r['inventory_sha256']),
                  'Different saved work inventory')
            check(not (a.out/WORK).exists(),'Destination already contains another physical execution')
            (tmp/WORK).replace(a.out/WORK)
    return ref


def live_parent(a,q,read,original,states):
    import contact_H080_soft_sync90_resume_the_signed_i12_with_the_exact_recovered_projection_4f20805d as exact
    old=signed(q['native_request'])
    req=signed(old['original_plan'])
    prior=signed(old['received'])
    replay=copy(a)
    replay.out=a.grid_dir/'frame_654'
    replay.plan=BASE/old['original_plan'][0]
    replay.plan_sha256=old['original_plan'][1]
    replay.resume=replay.resume_sha256=None
    outside=copy(a)
    outside.out=a.out/WORK
    outside.out.mkdir(parents=True,exist_ok=True)
    # The old frame and its 3 local curvature columns keep their original plan,
    # actual signed 651 parent and exact material/natural arrays.
    child=copy(a)
    child.out=replay.out
    child.plan=BASE/q['native_request'][0]
    child.plan_sha256=q['native_request'][1]
    child.embedded_source=original

    def receive(fresh,old_make,joined,origin,guard):
        check(raw(fresh.W)==read['frame']['W'] and raw(fresh.A)==read['frame']['A'] and
              raw(fresh.shell._reference)==read['frame']['H0'] and fresh.operator_identity==read['operator'],
              'Different physical 654 parent at handoff')
        def make654(order,nt,radial,cache):
            rule=old_make(order,nt,radial,cache)
            check(rule.stream.old.size==639 and rule.stream.foot.size==12 and
                  rule.stream.foot.patches==req['sites'],'Different original physical stream')
            rule.stream.foot=joined
            rule.stream.size=654
            return rule
        return new_space(outside,q,read,req,fresh,make654,origin,states,guard)

    source=inspect.getsource(native.next_space)
    cutoff='        fresh.refine_contact_switch=True\n'
    check(source.count(cutoff)==1,'Different stable parent frame handoff')
    source=source.split(cutoff,1)[0]+cutoff+'        return receive(fresh,make,joined,origin,guard)\n    finally:high.stream.close()\n'
    source=change_once(source,'    from contact_H080_sync_return310_M24_pressure36_4f20805d import saved',
                       '    from contact_H080_sync_return310_M24_pressure36_4f20805d import saved as native_saved\n'
                       '    def saved(folder,owner,compute):\n'
                       '        check((folder/"identity.json").is_file(),"Missing registered 654 frame or material work")\n'
                       '        def absent():raise ValueError("Refusing to recompute registered 654 work")\n'
                       '        return native_saved(folder,owner,absent)')
    scope=dict(native.__dict__, receive=receive)
    exec(compile(source,str(HERE)+'::signed_654_frame','exec'),scope)
    build=scope['next_space']

    def entered(_a,case,ctrl,make,x,d,obs,grad,origin,contract,guard,unused):
        check(case==req and (raw(x),raw(d),ctrl.operator_identity)==(req['x'],req['d'],req['operator']),
              'Different signed positive source reconstruction')
        return build(child,old,prior,req,ctrl,make,origin,contract,guard)

    # Keep the genuine, signed 639-face replay used by 457. The four old material
    # windows, the 651 patch and the later 654 curvature field stay intact.
    audit={}
    with exact.signed_original_face(exact.read_plan(q['parent_wrapper_plan']),native,audit,lambda:None):
        with patch.object(physical,'after',entered):
            result=physical.run(replay)
    check(audit['original_face_replay']['received_report_verified'] and
          audit['original_face_replay']['cache_uses']==1,'Missing original signed 639 face')
    return result


def run(a):
    plan=actual_ref(a.plan,a.plan_sha256)
    q,read,original=inputs(plan)
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    resume=restore_work(a,q,plan)
    mark=dict(schema=SCHEMA,entry=q['entry'],plan=plan,resume=resume,parent_receipt=q['parent_receipt'],
              parent_report=q['parent_report'],parent_restore=q['parent_restore'],parent_archive=q['parent_archive'],
              parent_terminal=read['terminal']['source'])
    save(a.out/ORIGIN,mark)
    check(q['parent_terminal_sha256']==read['terminal']['source'][2],'Different parent endpoint')
    with archive(a.grid_dir,'committed654.zip',q['parent_archive']) as z:
        original_with_path=dict(original,published_file=q['parent_report'][0])
        states=parent_values(z,read,original_with_path)
        for name,ref in read['retained_frame_members'].items():
            check(name==ref[0] and name.startswith(('new_natural_frame/','new_material_work/g5t512/')),
                  'Unexpected registered 654 frame path')
            path=a.grid_dir/'frame_654'/name
            path.parent.mkdir(parents=True,exist_ok=True)
            path.write_bytes(ref_bytes(z,ref))
    return live_parent(a,q,read,original,states)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','cache','grid-dir','out'):
        parser.add_argument('--'+key,required=True,type=Path)
    parser.add_argument('--plan-sha256',required=True)
    parser.add_argument('--resume',type=Path)
    parser.add_argument('--resume-sha256')
    parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--minutes',type=float,default=270.)
    parser.add_argument('--kernel-cache-mib',type=float,default=0.)
    args=parser.parse_args()
    try:
        raise SystemExit(run(args))
    except Exception as exc:
        args.out.mkdir(parents=True,exist_ok=True)
        save(args.out/STOP,dict(error=type(exc).__name__,message=str(exc),trace=traceback.format_exc()[-6000:]))
        raise

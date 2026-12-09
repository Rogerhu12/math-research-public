"""Assemble the registered H080 material basis and explicitly replace the missing allowed-coordinate chart."""
import argparse
import ast
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import sys
from types import SimpleNamespace
from zipfile import ZipFile

import numpy as np
from scipy.linalg import null_space

import contact_H080_neighbour_registered_coordinate_inputs_4f20805d as io
from contact_F15_30deg_fine_4f20805d import raw


def registered_array(z, description, prefix=''):
    name = prefix + description['path']
    v = io.array(z,[name,description.get('bytes'),description['npz_sha256']])
    io.require(list(v.shape)==description['shape'] and raw(v)==description['raw_sha256'], 'Different array '+name)
    return v


def capture(p, path, directory, owner):
    with ZipFile(path) as z:
        source = json.loads(io.signed_member(z,['captured_native/capture.json',None,p['capture_hash']]))
        actual = source['owner']
        io.require(actual['coordinates']==owner['grid'] and actual['phase']['native_coefficients']==owner['coefficients']
                   and actual['source_geometry']==owner['material_geometry'],'Different physical phase capture')
        arrays = {}
        for name,row in source['arrays'].items():
            if name.startswith(('grid_','extra_','triangle_')) or name in (
                'centroid','centered','weights','natural_observables','rings','registration_weights',
                'registration_template','gauge','observables'):
                v = registered_array(z,row)
                io.require(v.dtype.str==row['dtype'],'Different captured array dtype '+name)
                arrays[name] = v
    grid = {name[5:]:v for name,v in arrays.items() if name.startswith('grid_')}
    io.require(len(grid)==15 and grid['y0'].shape==(6,168,128,3),'Different material quadrature')
    path = directory/'ritzgrid6_16_128_0.05000_2.npz'
    if path.exists():
        with np.load(path,allow_pickle=False) as prev:
            io.require(set(prev.files)==set(grid) and all(raw(prev[k])==raw(v) for k,v in grid.items()),
                       'Different existing native grid')
    else:
        with path.open('wb') as fp:
            np.savez(fp,**grid)
    return source['enrichment_order'],arrays


def block_array(root, name, value):
    path = root/name
    buff = BytesIO()
    np.savez_compressed(buff,values=value)
    data = buff.getvalue()
    io.require(len(data)<5000000,'Oversized coordinate block')
    io.write(path,data)
    return [name,len(data),sha256(data).hexdigest(),raw(value),list(value.shape)]


def basis(root,A0):
    root.mkdir(exist_ok=True,parents=True)
    path = root/'base.json'
    if path.exists():
        info = json.loads(path.read_bytes())
        io.require(info['A0']==raw(A0),'Different base-coordinate owner')
        parts=[]
        for i,rec in enumerate(info['parts']):
            name,n,h,expected,shape=rec
            io.require(name=='base_%03d.npz'%i and (root/name).stat().st_size==n and io.digest(root/name)==h,
                       'Different saved coordinate block')
            with np.load(root/name,allow_pickle=False) as f:
                part=f['values'].copy()
            io.require(list(part.shape)==shape and raw(part)==expected,'Different base-coordinate rows')
            parts.append(part)
        Z=np.concatenate(parts)
        io.require(raw(Z)==info['sha256'],'Different complete saved coordinates')
    else:
        Z=np.ascontiguousarray(null_space(A0/np.linalg.norm(A0,axis=1)[:,None]))
        io.require(Z.shape==(2967,2961),'Different base allowed dimension')
        parts=[block_array(root,'base_%03d.npz'%(k//96),Z[k:k+96]) for k in range(0,len(Z),96)]
        io.save(path,dict(A0=raw(A0),parts=parts,sha256=raw(Z),shape=list(Z.shape)))
    io.require(Z.shape==(2967,2961) and np.isfinite(Z).all(),'Invalid saved coordinate basis')
    return Z


def frame(a,p,paths,guard):
    from contact_cycle_4f20805d import Contact,Experiment,FreeShell
    from q151_geometry import Q151Geometry
    from q151_ritz import D
    from contact_common_phase_carrier_fields_4f20805d import TiledGeometry,shared_shell
    from contact_K24_retained_geometry_phase_columns_4f20805d import install_material_columns
    from contact_footprint_shell_embedding_4f20805d import augmented_contact,augmented_shell
    from contact_material_footprint_ritz_4f20805d import Footprints
    from contact_H040_strain_peak_material_windows_4f20805d import PeakWindows,JoinedWindows
    from contact_inactive_native_band_4f20805d import install
    from contact_measured_outer_band_evidence_4f20805d import registered_separation
    from contact_source_predict_correct_4f20805d import LoadedControl,ShellRule
    from contact_material_phase_on_pressure_footprints_4f20805d import PhasePressureStream
    from contact_parent_stream_rule_4f20805d import StreamedShell

    inventory=io.doc(p['inventory'])
    native=io.doc(p['native_cycle'])
    params=argparse.Namespace(**native['parameters'])
    params.contact_radial,params.contact_angular,params.penalty=96,3072,128.
    io.require((params.h,params.end,params.gap,params.finger_stiffness,params.gtol,params.radius)==
               (.8,'free','compliant',1.,2e-5,10.),'Different fixture or original tolerance')
    with ZipFile(paths['phase']) as z:
        r=inventory['phase12']['frame']
        phase=json.loads(io.signed_member(z,['phase_frame.json',r['bytes'],r['sha256']]))
        border=registered_array(z,phase['arrays']['phase_reference_border'])
        io.require(raw(border)==inventory['phase12']['physical_natural_border']['raw_sha256'],'Different phase border')
    owner=phase['owner']
    labels,arrays=capture(p,paths['capture'],a.grid_dir,owner)
    geom=Q151Geometry.from_cache(a.cache)
    tiled=TiledGeometry(geom)
    base=FreeShell(a.cache,16,128,24,20,.8,grid_dir=a.grid_dir)
    base._geom=tiled
    bulk=shared_shell(base)
    install_material_columns(base,bulk,tiled,labels,arrays)
    del arrays
    io.require({k:raw(getattr(base.grid,k)) for k in owner['grid']}==owner['grid'] and
               {k:raw(bulk.enrichment_coeff[k]) for k in labels[15:]}==owner['coefficients'],
               'Different grid or twelve geometric coefficients')

    copy=io.doc(p['base_copy'])
    with ZipFile(paths['base']) as z:
        def read_block(s,expected):
            values=io.fields(z,s['output'])
            vals=[v for v in values.values() if v.shape==tuple(s['shape']) and v.dtype.str==s['dtype']]
            io.require(len(vals)==1 and raw(vals[0])==expected,'Different A/H0 matrix payload')
            return vals[0]
        A0=read_block(copy['A'],copy['A']['expected_raw_sha256'])
        H0=np.concatenate([read_block(r,r['raw_sha256']) for r in copy['H0']['copied_donor_blocks']])
    io.require(raw(H0)==copy['H0']['raw_sha256'] and H0.shape==(2967,2967) and A0.shape==(6,2967),
               'Different M20 free base matrices')
    with ZipFile(paths['pressure']) as z:
        local=json.loads(io.signed_member(z,p['pressure_identity']))
        io.require(local['owner']['original_A']==raw(A0) and local['owner']['original_H0']==raw(H0),
                   'Different pressure base matrices')
        B=registered_array(z,local['arrays']['local_W'])
        C=registered_array(z,local['arrays']['coupling'])
    with ZipFile(paths['joined']) as z:
        rec=inventory['pressure36_and_joined_48']['joined48_member_registration']['members'][0]
        joined=json.loads(io.signed_member(z,[rec['path'],rec['bytes'],rec['sha256']]))
        mats={k:registered_array(z,v,'reference/') for k,v in joined['arrays'].items()}
    pressure=Footprints(joined['owner']['patches'])
    H=np.empty((2979,2979))
    H[:2967,:2967]=H0
    H[:,2967:]=border
    H[2967:,:2967]=border[:2967].T
    H=np.block([[H,mats['cross']],[mats['cross'].T,mats['local_self']]])
    shell=augmented_shell(bulk,pressure)
    measured=shell.frame(((shell.grid.d<=.1*D)&(shell.grid.side==1))[:,None])
    keep=np.r_[np.arange(2967),np.arange(2979,3015)]
    oldA=np.column_stack((A0,np.zeros((6,36))))
    io.require(max(np.linalg.norm(measured[:,keep]-oldA,axis=1)/np.linalg.norm(oldA,axis=1))<2e-10
               and not np.count_nonzero(measured[:,2979:]),'Different physical pressure pose')
    A=measured.copy()
    A[:,keep]=oldA
    io.require(raw(A)==joined['checks']['joint_A_sha256'] and raw(H)==joined['checks']['joint_H0_sha256'],
               'Different joined natural or pose matrix')
    Z=basis(a.out/'coordinates',A0)
    Q=np.zeros((3015,3009))
    Q[:2967,:2961]=Z
    Q[2979:,2961:2997]=B
    Q[:,2997:]=mats['phase_modes']
    fnpath=io.signed(p['curvature_method'])
    body=fnpath.read_text()
    classes=[n for n in ast.walk(ast.parse(body)) if isinstance(n,ast.ClassDef) and n.name=='PrincipalWindows']
    io.require(len(classes)==1,'Different signed principal-window class')
    ns=dict(PeakWindows=PeakWindows,Footprints=Footprints,np=np)
    exec(compile(ast.Module([classes[0]],[]),str(fnpath)+'::signed_principal_windows','exec'),ns)
    windows=pressure
    for tag,window_type in [('membrane',PeakWindows),('curvature',ns['PrincipalWindows'])]:
        with ZipFile(paths[tag]) as z:
            row=p['added_frame_identities'][tag]
            saved=json.loads(io.signed_member(z,row))
            v={k:registered_array(z,desc,'new_natural_frame/') for k,desc in saved['arrays'].items()}
        world=saved['owner']
        io.require(world['existing']==windows.patches,'Different retained physical supports')
        windows=JoinedWindows(windows,window_type(world['new_windows']))
        H=np.block([[H,v['cross']],[v['cross'].T,v['small']]])
        A=np.column_stack((A,np.zeros((6,6))))
        Q=np.block([[Q,v['top']],[np.zeros((6,Q.shape[1])),v['local']]])
    ref=inventory['curvature6']['final_frame']
    io.require((raw(A),raw(H))==(ref['A'],ref['H0']) and Q.shape==(3027,3021) and raw(Q)!=ref['W']
               and B.shape==(36,36) and C.shape==(2961,36),'Different final physical space')
    shell=augmented_shell(bulk,windows)
    shell._reference=H
    def allowed(rows):
        io.require(rows.shape==A.shape and max(np.linalg.norm(rows-A,axis=1)/np.linalg.norm(A,axis=1))<2e-10,
                   'Different physical constraint at the new search chart')
        return Q
    shell.whitener=allowed
    try:
        ex=Experiment(shell,None,params)
    finally:
        del shell.whitener
    ex.W=ex.Wrel=Q
    ex.constraint_rows=A
    original_geom=base._geom
    try:
        base._geom=geom
        original=Contact(bulk,96,3072,10.)
    finally:
        base._geom=original_geom
    bands=io.doc(p['pressure_request'])['outer_band_documentation']
    def band_record(key):
        r=bands[key]
        return io.doc([r['path'],r['sha256']])
    sep=registered_separation(band_record('replay'),band_record('summary'),band_record('plan'))
    wanted=sep['original']
    actual=[raw(b.weights) for b in original.bands]
    io.require(len(actual)==len(wanted)==25 and actual[1:]==wanted[1:],'Different moving-pad nodes')
    outer=None
    if actual!=wanted:
        lim=sep['limit']
        outer=install(original,lim['current_native_weight_sha256'],lim['signed_native_weight_sha256'],
                      actual,wanted,raw,lambda problem:io.save(a.out/'outside_replay_failure.json',problem))
    cp=augmented_contact(original,shell,windows)
    if outer is not None:
        band=cp.bands[0]
        io.require(not np.any(outer.outer[band.extra[0].keys//len(band.u)]),'Window reaches excluded annulus')
        active=type(band).candidates.__get__(band,type(band))
        def verified(x,centers,radius,h):
            outer(x[:bulk.size],centers,radius,h)
            return active(x,centers,radius,h)
        band.candidates=verified
    receipt=dict(schema='q151-H080-explicit-neighbour-coordinates-v1',A=raw(A),H0=raw(H),Q=raw(Q),
                 old_W=ref['W'],base=raw(Z),pressure_local=raw(B),original_pressure_coupling=raw(C),
                 known24=raw(Q[:,-24:]),basis_source=p['inventory'],installed_original_W=False,
                 degree=p['degree'],physical_rows=[2967,12,36,6,6],allowed_columns=[2961,36,12,6,6])
    key=sha256(json.dumps(receipt,sort_keys=True).encode()).hexdigest()
    ctrl=LoadedControl(shell,ex,cp,Q,params,np.deg2rad(float(p['degree'])),key)
    receipt['operator']=ctrl.operator_identity
    receipt['coordinate_parts']={key:block_array(a.out/'coordinates',key+'.npz',value) for key,value in
        (('pressure_B',B),('pressure_C',C),('original_known24',Q[:,-24:]))}
    io.save(a.out/'coordinates'/'frame.json',receipt)
    summary=io.doc(p['M20_summary'])
    oracle=io.module(p['original_residual']).OriginalResidual(A0,H0,Z,B,C,Q[:,-24:],
               dict(summary=summary,source_ref=p['M20_summary_registration'],map_ref=p['M20_mapping_registration']))
    io.save(a.out/'coordinates'/'original_scale_support.json',dict(
        source=p['original_residual'],operator=ctrl.operator_identity,supported=bool(oracle.supported),
        reason=getattr(oracle,'reason',None),diagnostics=oracle.diagnostics))
    class Stream(PhasePressureStream):
        def __init__(self,order,nt,cap):
            directory=a.grid_dir/'source'
            directory.mkdir(parents=True,exist_ok=True)
            StreamedShell.__init__(self,bulk,SimpleNamespace(geometry=geom),None,'source',nt,None,cap,order,
                                   directory,0.,2,guard)
            self.foot=windows
            self.size=bulk.size+windows.size
            self.calibrated=set()
            self.record=lambda row:None
    def make(order,nt,cap):
        stream=Stream(order,nt,cap)
        name='g%dt%d'%(order,nt)
        if (order,nt)==(5,4096):
            cache=io.module(p['tile_cache'])
            cache.attach(stream,a.grid_dir,14000,dict(geometry=p['capture_hash'],operator=ctrl.operator_identity,
                         rule=name),guard)
        return ShellRule(stream,name)
    return ctrl,oracle,make,receipt

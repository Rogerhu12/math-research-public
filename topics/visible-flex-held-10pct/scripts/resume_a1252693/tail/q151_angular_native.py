"""Bind an angularly refined field and every previously represented native graph row."""
import base64
import gzip
import hashlib
import json
import math
import sys
from fractions import Fraction as Q
from pathlib import Path

import numpy as np

from q151_annulus import R, W, SOURCES, digest, fl

ORDERS=(32,40,42,44,48)
PORT32='7bde99a871b4abac6fc398c49c2d60843b80fdb1518145c56d407461a716e81c'


def read(path):
    return json.loads(path.read_text())


def word_bytes(values):
    return np.asarray(values,dtype='<f8').tobytes()


def checked_rim_dimensions(field,path,reference):
    missing=[]
    for name,expected in (('R',R),('W',W)):
        if name in field.files:
            assert float(field[name])==expected
        else:
            missing.append(name)
    if missing:
        # The pinned e459 replay predates the redundant R/W columns.
        # Its original physical template and independently bound rim supply the units.
        assert digest(path)=='5b492b4ea5841b54020f457b5661c1e27235af301bb8a9b428c1d48e50ac47cf'
        assert field['geometry'].item()=='e4591df0fd113d235ea9f5f8cefab4a5aed3b6e2ebdc5048b73f3e230963ca6e'
        assert reference['template']=='8269f46bb405ec999c17a462a305c7f2ad5e3d3a842bf96e0ac31499b061172d'
        h=float(reference['h'])
        assert h>0 and reference['physical_ri']==R*h and reference['physical_w']==1.1*h*W


def check_graph_chain(template_graph, template_port, target_path, previous_paths, expected):
    target=read(target_path)
    target_graph=target_path.with_name('graph.json.gz')
    assert target['modes']==expected and expected in ORDERS[1:] and len(target['D'])==expected
    assert target['graph_sha256']==digest(target_graph) and target['verified_prefix_graph_sha256']==digest(template_graph)
    assert np.isfinite(target['D']).all()
    full=json.loads(gzip.decompress(target_graph.read_bytes()))
    sources=[(template_port,template_graph)]+[(read(p),p.with_name('graph.json.gz')) for p in previous_paths]
    assert previous_paths and digest(previous_paths[0])==PORT32
    checked=[]
    last=0
    for j,(prior,graph) in enumerate(sources):
        m=len(prior['D'])
        assert (j or m==24) and (j!=1 or m==32) and last<m<expected
        assert prior['config_sha256']==target['config_sha256'] and digest(graph)==prior['graph_sha256']
        assert prior['steps']==target['steps'] and prior['stages']==target['stages']
        assert float(prior['cut_radius']).hex()==float(target['cut_radius']).hex() and float(prior['w']).hex()==float(target['w']).hex()
        assert word_bytes(prior['D'])==word_bytes(target['D'][:m])
        lower=json.loads(gzip.decompress(graph.read_bytes()))
        for key,n in [('graphs',target['stages']+1),('gains',target['stages'])]:
            assert len(lower[key])==len(full[key])==n
            for prior_row,target_row in zip(lower[key],full[key],strict=True):
                prefix=base64.b64decode(prior_row,validate=True);entire=base64.b64decode(target_row,validate=True)
                assert len(prefix)==8*m and len(entire)==8*expected and entire[:len(prefix)]==prefix
        checked.append(dict(modes=m,graph_sha256=digest(graph),port_sha256=digest(previous_paths[j-1]) if j else None))
        last=m
    return checked


def check_field(args,ds,saved,geom,port,field_sha,graph_chain):
    """Reinsert the complete high field at the same physical g and the specified genuine endpoint."""
    geometry_dir=Path(__file__).resolve().parent.parent/'geometry'
    sys.path.insert(0,str(geometry_dir))
    from annulus_lobatto import Annulus, assemble
    from affine_macro_model import BASE, metric_key, specification, install_background
    from cut_transport import fixed_cut_interval
    if args.angular_reference_binding is None or args.angular_field_angles is None:
        raise ValueError('High angular order requires the lower-order physical binding and the actual field angular quadrature')
    ref=read(args.angular_reference_binding)
    H=ds['Hphysical'];M=len(H);t=ds['x'];y=ds['y'].T;v=ds['dy'].T;na=args.angular_field_angles
    radial=getattr(args,'same_order_radial',False)
    assert M==port['modes']==args.angular_modes==saved['modes'] and M in ORDERS and (M>32 or args.physical_depth>8 or radial)
    assert na>6*M and saved.get('angles',na)==na
    assert saved['field_sha256']==field_sha and saved['accepted'] and saved['radial_nodes']==len(t)
    assert y.shape==v.shape==(len(t),2*M+1) and all(np.isfinite(a).all() for a in (t,y,v,H))
    assert H.shape==(M,) and float(ds['R'])==R and float(ds['W'])==W
    field_port=args.angular_field_port or args.angular_port
    assert saved['source_sha256']==list(SOURCES) and saved['port_sha256']==digest(field_port)
    if field_port.resolve()!=args.angular_port.resolve():
        fp=read(field_port);asset=field_port.with_name('graph.json.gz')
        assert fp['graph_sha256']==digest(asset) and fp['modes']>=M and len(fp['D'])==fp['modes']
        for name in ('config_sha256','steps','stages','cut_radius','w'):
            assert fp[name]==port[name]
        assert word_bytes(fp['D'][:M])==word_bytes(port['D'])
        fgraph=json.loads(gzip.decompress(asset.read_bytes()))
        tgraph=json.loads(gzip.decompress(args.angular_port.with_name('graph.json.gz').read_bytes()))
        for name,rows in [('graphs',port['stages']+1),('gains',port['stages'])]:
            assert len(fgraph[name])==len(tgraph[name])==rows
            for high,low in zip(fgraph[name],tgraph[name],strict=True):
                high=base64.b64decode(high,validate=True);low=base64.b64decode(low,validate=True)
                assert len(high)==8*fp['modes'] and len(low)==8*M and high[:8*M]==low
    metric=ds['geometry'].item()
    depth_info=None
    if args.physical_depth>8:
        from q151_depth_graph_chain import check_depth_reference
        depth_info=check_depth_reference(args,ref,ds,port,metric)
    elif radial:
        assert M==32==ref['angular_modes'] and args.physical_depth==8 and not graph_chain
        assert field_port.resolve()==args.angular_port.resolve() and digest(field_port)==PORT32
        assert ref['actual_graph']==port['graph_sha256'] and ref['graph']==port['verified_prefix_graph_sha256']
        assert ref['template']==port['config_sha256'] and ref['annulus_geometry']==metric
        assert args.angular_anchor_field is not None and args.angular_anchor_boundary is not None
        assert ref['annulus_sha256']==digest(args.angular_anchor_field)
    else:
        assert ref['actual_graph'] in [p['graph_sha256'] for p in graph_chain if p['modes']>=32]
        assert ref['template']==port['config_sha256'] and ref['graph']==port['verified_prefix_graph_sha256']
    coeff=None
    if 'macro_affine' in geom:
        cells=geom['log_bernstein'];coeff=ds['coefficients'];assert coeff.shape==(13,) and np.isfinite(coeff).all()
        assert metric_key(cells)==BASE and geom==specification(cells,coeff) and metric_key(geom)==metric
        assert saved['fixed_full_geometry']==metric==saved['metric'] and saved.get('original_annular_metric',geom['base_metric'])==geom['base_metric']==BASE
        assert saved['geometry_file_sha256']==digest(args.geometry)
        assert [float(x).hex() for x in H]==saved['target_height_hex'] and [float(x).hex() for x in coeff]==saved['coefficients_hex']
    else:
        cells=geom['geometry'];assert geom['source_sha256']==list(SOURCES)
        assert metric_key(cells)==metric and any(rec.get('accepted') and rec['metric']==metric for rec in geom['history'])
    germ_reference=None
    if args.angular_germ_reference_field:
        assert args.physical_depth==8 and coeff is not None and metric_key(cells)==BASE
        path=args.angular_germ_reference_field;assert ref['annulus_geometry']==BASE and digest(path)==ref['annulus_sha256']
        with np.load(path) as anchor:
            a=len(anchor['Hphysical'])
            assert a<M and a==len(ref['normalized_U']) and anchor['geometry'].item()==BASE
            assert anchor['x'][0]==t[0] and anchor['x'][-1]==t[-1]
            checked_rim_dimensions(anchor,path,ref)
            assert anchor['y'].shape==(2*a+1,len(anchor['x'])) and word_bytes(anchor['y'][:a,0])==word_bytes(ref['normalized_U'])
        germ_reference=dict(field=digest(path),metric=BASE,scope='Lower-order original graph and unaltered deep germ only')
    else:
        assert metric==ref['annulus_geometry']
    fl.RO=Q(1,100000)
    cc=[(Q(l),Q(r),list(map(Q,c))) for l,r,c in cells]
    mesh=fl.numerical(cc);assert t[0]==0 and t[-1]==mesh[1] and np.all(np.diff(t)>0)
    left,right,first=cc[0];width=right-left
    assert left==0 and len(first)==6 and first[0]==fl.AA==Q(float(1.1))*Q(W)/Q(R)
    assert 5*(first[1]-first[0])/width==-fl.AA and 20*(first[2]-2*first[1]+first[0])/width**2==fl.AA
    h=np.exp(-float(t[-1]));assert ref['h']==h and ref['physical_ri']==R*h and ref['physical_w']==1.1*h*W
    lo,hi=fixed_cut_interval(cc[-1][1]);assert 0<lo<=hi
    er=max(abs(Q(float(h))*Q(R)-lo),abs(Q(float(h))*Q(R)-hi),abs(Q(float(R*h))-lo),abs(Q(float(R*h))-hi))/lo
    assert er<Q(2,10**14)
    model=Annulus(mesh,H.copy(),np.array(port['D']),na)
    if coeff is not None:install_background(model,coeff)
    anchor=args.angular_anchor_boundary
    if anchor:
        ar=read(anchor.with_name('return.json'))
        assert ar['verified'] and (ar.get('verified_nonlinear_deep') or 'audit' in ar)
        assert max(ar['root_blocks'].values())<1e-9 and min(ar['min_A'],ar['min_D'])>0
        assert ar['boundary_sha256']==digest(anchor)==saved['native_boundary_sha256'] and args.angular_anchor_field is not None
        af=args.angular_anchor_field
        assert digest(af)==saved['anchor_field_sha256']==ar['field']
        with np.load(anchor) as z, np.load(af) as az:
            assert z['source_field'].item()==ar['field'] and az['geometry'].item()==z['geometry'].item()==ar['metric']
            if ar['metric']!=metric:
                assert metric_key(cells)==BASE and (ar['metric']==BASE or metric_key(specification(cells,az['coefficients']))==ar['metric'])
            assert az['x'][0]==t[0] and az['x'][-1]==t[-1]
            checked_rim_dimensions(az,af,ref)
            if radial:
                assert coeff is not None and word_bytes(az['coefficients'])==word_bytes(coeff)
                assert word_bytes(az['Hphysical'])==word_bytes(H) and az['geometry'].item()==metric
                oldx=az['x'];indices=np.searchsorted(t,oldx)
                assert len(oldx)<len(t) and np.all(indices<len(t)) and word_bytes(t[indices])==word_bytes(oldx)
                assert word_bytes(az['y'][:M,0])==word_bytes(ref['normalized_U'])
                radial_info=dict(reference_binding=digest(args.angular_reference_binding),original_nodes=len(oldx),current_nodes=len(t),
                                 prior_field=digest(af),prior_cut=digest(anchor),fixed_H_sha256=hashlib.sha256(word_bytes(H)).hexdigest(),
                                 old_radial_words_sha256=hashlib.sha256(word_bytes(oldx)).hexdigest(),
                                 new_radial_words_sha256=hashlib.sha256(word_bytes(t)).hexdigest())
            U,P,J=[z[key].copy() for key in ('U','P','J')]
            am=len(U);assert 0<am<=M and ar['J_shape']==[3*am+2,am]
            assert U.shape==(am,) and P.shape==(am+1,) and J.shape==(am+1,am) and all(np.isfinite(q).all() for q in (U,P,J))
            assert word_bytes(U)==word_bytes(az['y'][:am,0]) and az['y'].shape[0]==2*am+1
            if am<M:
                assert saved['native_model']=='lower-order nonlinear anchor block plus original zero-height high-mode diagonal'
            model.U0[:am]=U;model.P0[:am+1]=P;model.J0[:am+1,:am]=J
        endpoint='full affine response at named nonlinear anchor' if am==M else 'lower-order nonlinear anchor block plus original zero-height high-mode diagonal'
    else:
        assert not saved.get('native_boundary_sha256') and args.angular_anchor_field is None
        am=0;endpoint='recomputed same-order zero-height graph'
    residual,domain=assemble(model,t,np.column_stack((y,v)),1.)
    norm=float(np.max(abs(residual)));assert np.isfinite(norm) and norm<3e-9 and domain>0
    record=dict(schema='q151-angular-fixed-metric-v1',geometry_file=digest(args.geometry),annular_history=digest(args.history),
                reference_binding=digest(args.angular_reference_binding),actual_order=M,physical_angles=na,
                verified_prefixes=graph_chain,actual_outer_height_hex=[float(x).hex() for x in H],
                actual_outer_H_sha256=hashlib.sha256(word_bytes(H)).hexdigest(),actual_inner_U_sha256=hashlib.sha256(word_bytes(y[0,:M])).hexdigest(),
                annulus_physical_residual=norm,annulus_min_D=float(domain),model_at_annular_acceptance=endpoint,
                annular_endpoint_sha256=digest(anchor) if anchor else digest(field_port),annular_height_port_sha256=digest(field_port),
                actual_native_target_port_sha256=digest(args.angular_port),annular_anchor_modes=am,
                annular_anchor_field_sha256=digest(args.angular_anchor_field) if anchor else None,unchanged_log_end=str(cc[-1][1]),
                analytic_cut='(1/100000)*exp(-B)',analytic_h='ri/R',analytic_slope_twojet='(AA*ri,0,0)',
                same_native_h_hex=float(h).hex(),cut_relative_difference_upper=math.nextafter(float(er),math.inf))
    if radial:record['same_order_radial']=radial_info
    if germ_reference:record['same_germ_reference']=germ_reference
    if depth_info:record['same_order_depth_comparison']=depth_info
    if coeff is not None:record.update(base_metric=BASE,actual_coefficients_hex=[float(x).hex() for x in coeff])
    return dict(saved,metric=metric),record

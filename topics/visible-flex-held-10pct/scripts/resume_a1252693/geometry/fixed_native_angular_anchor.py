"""Recover an actual M-mode native slope and its complete analytic Jacobian at a padded 32-mode cut input."""
import gzip
import hashlib
import importlib.util
import json
import mmap
from pathlib import Path
import struct

import numpy as np


def digest(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream,'sha256').hexdigest()


def read(path):
    return json.loads(path.read_text())


def binary64_words(values):
    return np.ascontiguousarray(values,dtype='<f8').tobytes()


def stream_original_rows(m,inp,wire,parser,st,rho,q,scales,g,y,hist):
    k=2*m;data_type=np.dtype([('i','<i4',(2,)),('y','<f8',(k+2,)),('J','<f8',(k+2,k)),('stats','u1',(64,))])
    with inp.open('rb') as fi,mmap.mmap(fi.fileno(),0,access=mmap.ACCESS_READ) as mm,wire.open('rb') as fo:
        parsed=parser.split_wire(mm);token=parsed['token']
        assert parsed['modes']==m and parsed['count']==1152 and parsed['jac']==1 and token.decode()==hist['input_fingerprint']
        check=hashlib.sha256(mm[:44]);check.update(memoryview(mm)[108:]);assert check.hexdigest().encode()==token
        assert fo.read(88)==b'VFN4OUT1'+struct.pack('<4i',1,m,1152,1)+token
        shoot=0.;A=D=float('inf')
        for j,(offset,stop) in enumerate(parsed['spans']):
            assert struct.unpack_from('<2i',mm,offset)==(st[j]['nsteps'],st[j]['npoints'])
            assert mm[offset+8:offset+8+8*k]==binary64_words(y[j+1])
            data=fo.read(data_type.itemsize);assert len(data)==data_type.itemsize
            rec=np.frombuffer(data,dtype=data_type,count=1)[0]
            assert tuple(rec['i'])==(j,0) and np.isfinite(rec['J']).all() and np.isfinite(rec['y']).all()
            v=rec['y'][:k].copy();v[m:]/=rho[j]
            shoot=max(shoot,float(np.max(abs(v-y[j])/scales[j])))
            stats=struct.unpack_from('<3Q5d',data,len(data)-64);A=min(A,stats[3]);D=min(D,stats[4])
        assert not fo.read(1)
    blocks=dict(shooting=shoot,cut=float(np.max(abs(q-y[0,:m]))/scales[0]),far=float(np.max(abs(y[-1,m:]-g*y[-1,:m]))/scales[-1]))
    assert blocks==hist['blocks'] and min(A,D)>0 and (A,D)==(hist['A'],hist['D'])
    return blocks,A,D


def verified_original_rows(stage,complete,reg,chart,m):
    original=stage/'original-solve';root=original/'original-root';native=original/'native'
    wire=original/'wire/final/004.output';inp=wire.with_suffix('.input');packet_file=wire.with_suffix('.output.parallel.json')
    archived=root; recovery=None
    if 'node0_projection' in complete:
        recovery=read(stage/'recovery-binding.json')
        assert digest(stage/'recovery-binding.json')==complete['node0_projection']
        assert recovery['original_fixed_input']==digest(original/'fixed-input.json')==digest(stage/'fixed-input.json')
        assert recovery['reconstructed_fixed_input']==digest(stage/'reconstructed-fixed-input.json')
        archived_root=read(archived/'return.json')
        assert archived_root['root']==recovery['original_root']==complete['paid_unprojected_original_root']==digest(archived/'verified-state.npz')
        assert digest(archived/'history.json')==recovery['original_history'] and digest(archived/'return.json')==recovery['original_receipt']
        assert archived_root['stored_full_tangents']==digest(archived/'node-tangents.npz')==recovery['original_QR_tangents']
        root=stage/'original-root'
        assert digest(root/'verified-state.npz')==recovery['canonical_root'] and digest(root/'history.json')==recovery['canonical_history']
        assert digest(root/'return.json')==recovery['canonical_receipt']
    rr=read(root/'return.json');hist=read(root/'history.json')[-1];packet=read(packet_file)
    assert rr['verified'] and rr['modes']==m and rr['stages']==1152 and rr['rows']==(2*m)*1153
    assert rr['root']==complete['new_original_root']==digest(root/'verified-state.npz')==chart['source_root']
    assert packet['success'] and packet['parent_returncode']==0 and packet['with_jacobian'] and packet['all_original_stage_payloads_verified']
    assert packet['modes']==m and packet['stages']==1152 and rr['final_original_FJ_receipt']==digest(packet_file)
    assert packet['original_input']['sha256']==rr['final_original_input']==chart['final_original_input']==digest(inp)
    assert packet['complete_output']['sha256']==rr['final_original_output']==complete['new_original_FJ']==chart['final_original_output']==hist['output_sha256']==digest(wire)
    assert hist['fresh_jacobian'] and hist['norm']==max(hist['blocks'].values())<1e-9
    assert hist['blocks']==chart['original_blocks']==rr['original_blocks']
    manifest=read(native/'native/native-manifest.json')
    assert packet['native_cli']['sha256']==manifest['native_files']['executable']['sha256']
    parser_path=Path(__file__).resolve().parents[2]/'resume_n4_tail/native_extended/parallel_native_batch.py'
    assert digest(parser_path)==packet['parent_parallel_source']['sha256']==manifest['native_files']['parallel_wrapper']['sha256']
    spec=importlib.util.spec_from_file_location('actual_archive_wire_parser',parser_path)
    parser=importlib.util.module_from_spec(spec);spec.loader.exec_module(parser)
    gfile=native/'graph.json';assert chart['native_graph']==reg['graph']==digest(gfile)
    native_input=read(native/'initial-export.json')
    assert native_input==reg['first']
    if recovery is None:
        assert native_input['original_static']['native-fields/static-metadata.json.gz']==chart['reference_stage_metadata']
    else:
        assert (recovery['original_FJ'],recovery['original_input'],recovery['packet'])==(digest(wire),digest(inp),digest(packet_file))
        rebuilt=read(stage/'reconstructed-fixed-input.json');old_static=native_input['original_static'];new_static=rebuilt['first']['original_static']
        assert {k:v for k,v in reg.items() if k!='first'}=={k:v for k,v in rebuilt.items() if k!='first'}
        assert old_static['native-fields/static-metadata.json.gz']==recovery['original_metadata']
        assert new_static['native-fields/static-metadata.json.gz']==recovery['reconstructed_metadata']==chart['reference_stage_metadata']
        assert old_static['native-fields/static-template.bin']==new_static['native-fields/static-template.bin']==recovery['original_static_template']==recovery['reconstructed_static_template']
        assert native_input['authenticated_original_first_input']==rebuilt['first']['authenticated_original_first_input']==recovery['original_first']==recovery['reconstructed_first']
    material=stage/'reference-native';small=material/'native-fields/static-metadata.json.gz';lo_input=read(material/'initial-export.json')
    assert digest(small)==lo_input['original_static']['native-fields/static-metadata.json.gz'] and lo_input['field']==reg['fixed_reference_field']
    low_meta=json.loads(gzip.decompress(small.read_bytes()));assert low_meta['scope']['M']==32 and low_meta['scope']['stageCount']==1152
    # Original subdividePhysical works before attaching a Fourier engine. Exactly one of every 144
    # subcells carries the raw-cell port ratio. Its value and location here come from the paid physical material.
    st=low_meta['stages'];rho=np.array([v['portRatio'] for v in st]);assert np.array_equal([v['stage'] for v in st],np.arange(1152))
    assert np.array_equal(np.flatnonzero(rho!=1),np.arange(0,1152,144)) and len(set(rho[::144]))==1
    ready=read(native/'ready.json');binding=read(native/'binding.json')
    assert binding['fixed_port_angular_refinement']['lower_root']==reg['lower_root'] and binding['annulus_geometry']==reg['fixed_metric']
    assert np.array_equal(ready['parameters']['a'],low_meta['physicalParameters']['a'])
    graph=read(gfile);g=np.array(graph['graphs'][-1]);gains=np.array(graph['gains'])[:,0]
    q=np.asarray(binding['computational_H'])/ready['cut']['radius']**4
    scales=np.empty(1153);scales[0]=max(1.e-250,max(abs(q)))
    for j in range(1152):scales[j+1]=scales[j]/abs(gains[j])
    assert digest(stage/'chart/verified-state.npz')==chart['root'] and digest(stage/'chart/node-tangents.npz')==chart['all_node_tangents']
    with np.load(root/'verified-state.npz') as orig,np.load(stage/'chart/verified-state.npz') as zr:
        y=orig['states'];assert y.shape==(1153,2*m) and binary64_words(y)==binary64_words(zr['states'])
    with np.load(stage/'chart/node-tangents.npz') as T:
        assert T['state_tangent'].shape==(1153,2*m,m) and T['input_fingerprint'].item()==hist['input_fingerprint']
    if recovery is not None:
        with np.load(archived/'verified-state.npz') as paid,np.load(root/'verified-state.npz') as canonical:
            before=paid['states']
            for k in ('graph','physical_computational_H','linear_backward_error'):assert paid[k].tobytes()==canonical[k].tobytes()
        assert binary64_words(before[1:])==binary64_words(y[1:]) and binary64_words(before[0,m:])==binary64_words(y[0,m:])
        assert binary64_words(y[0,:m])==binary64_words(q)
        archived_blocks,old_A,old_D=stream_original_rows(m,inp,wire,parser,st,rho,q,scales,g,before,read(archived/'history.json')[-1])
        assert archived_blocks==recovery['archived_blocks'] and hist['blocks']==recovery['canonical_blocks']
        assert [old_A,old_D]==recovery['guards'] and hist['blocks']['cut']==0
    blocks,A,D=stream_original_rows(m,inp,wire,parser,st,rho,q,scales,g,y,hist)
    return dict(source_input=digest(inp),source_output=digest(wire),source_packet=digest(packet_file),
                checked_original_nodes=1153,checked_original_stage_jacobians=1152,original_blocks=blocks,actual_state_guard=[A,D])


def fixed_angular_anchor(completion,boundary,field,shoulder_height,port,metric):
    stage=completion.parent
    complete=read(completion)
    registration=stage/'fixed-input.json';reg=read(registration)
    assert complete['verified'] and complete['native_input']==digest(registration)
    assert complete['lower_native']==reg['lower_root'] and complete['lower_original_cut']==reg['lower_actual_cut']
    m=reg['output_modes']
    assert reg['input_modes']==32 and reg['represented_reference_annulus_modes']==32 and m in (40,48)
    assert reg['fixed_metric']==metric and reg['fixed_reference_field']==digest(field)
    assert complete['rank']==m and complete['original_rows']==2*m*1153 and complete['physical_shape']==[3*m+2,m]
    verified=read(boundary.with_name('return.json'))
    assert complete['actual_cut']==verified['boundary_sha256']==digest(boundary) and verified['saved_root']==complete['new_root']
    assert verified['verified_nonlinear_deep'] and verified['metric']==metric and verified['field']==digest(field)
    assert verified['J_shape']==[3*m+2,m] and max(verified['root_blocks'].values())<1e-9 and min(verified['min_A'],verified['min_D'])>0
    assert reg['checked_prefixes'][0]['modes']==24 and reg['checked_prefixes'][1]['modes']==32
    assert port['modes']==m and port['stages']==1152 and complete['experiment']=='fixed native input U32 plus zero new angular coefficients'
    chart=read(stage/'chart/return.json')
    assert chart['modes']==m and chart['stages']==1152 and chart['mantissa_precision_bits']==113
    assert chart['final_original_output']==complete['new_original_FJ'] and chart['root']==complete['new_root']
    assert chart['source_root']==complete['new_original_root'] and chart['all_node_tangents']==complete['all_node_tangent']
    assert chart['native_graph']==reg['graph']
    # The named high-order linear port must be the exact archived graph used by this nonlinear native completion.
    source_check=verified_original_rows(stage,complete,reg,chart,m)
    high_binding=read(stage/'native/binding.json')
    assert digest(stage/'native/binding.json')==reg['binding']==chart['native_binding']
    assert high_binding['actual_graph']==port['graph_sha256'] and high_binding['fixed_port_angular_refinement']['lower_root']==reg['lower_root']
    assert digest(stage/'physical.npz')==complete['full_analytic_matrix']
    with np.load(field) as low,np.load(boundary) as cut,np.load(stage/'physical.npz') as ph:
        assert low['geometry'].item()==metric and cut['geometry'].item()==metric and cut['source_field'].item()==digest(field)
        assert low['y'].shape==(65,len(low['x'])) and low['Hphysical'].shape==(32,)
        merged=np.zeros(m);merged[:32]=low['y'][:32,0]
        H=np.zeros(m);H[:32]=low['Hphysical']
        assert binary64_words(merged)==binary64_words(cut['U'])==binary64_words([float.fromhex(x) for x in reg['normalized_U_zero_extended_hex']])
        assert binary64_words(H)==binary64_words(shoulder_height)==binary64_words([float.fromhex(x) for x in reg['outer_H_zero_extended_hex']])
        P=cut['P'].copy();a=ph['assembled'];assert P.shape==(m+1,) and a.shape==(3*m+2,m)
        # Same normalization as the original q151_bound_cut physical slope derivative.
        J=np.asarray(np.longdouble(.295)*np.vstack([a[2*m],a[:m]]),dtype=np.float64)
        assert J.shape==(m+1,m) and np.isfinite(J).all() and np.isfinite(P).all()
    metadata=dict(verified_original_native=source_check,fixed_native_experiment=digest(completion),physical_analytic_matrix=complete['full_analytic_matrix'],
                  output_order=m,input_order=m,original_FJ=complete['new_original_FJ'],chart=chart['root'],
                  lower_reference_field=digest(field),original_native_input_sha256=hashlib.sha256(binary64_words(merged)).hexdigest(),
                  normalized_analytic_slope_sha256=hashlib.sha256(binary64_words(J)).hexdigest())
    return [merged,P,J],metadata

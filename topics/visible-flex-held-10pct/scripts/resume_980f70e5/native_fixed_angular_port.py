"""Solve the original high angular native BVP at a literally fixed lower-order cut port with zero new input modes."""
import argparse
import base64
import gzip
import hashlib
import json
from pathlib import Path
import sys
from types import SimpleNamespace

import numpy as np

HERE=Path(__file__).resolve().parent
TAIL=HERE.parent/'resume_a1252693/tail'
sys.path.insert(0,str(TAIL))
from q151_angular_native import check_graph_chain
from q151_native_dn import CONFIG,GRAPH,data,emit_registered_factory
from q151_bound_native import bound_batch
from q151_affine_deep_warm import first_binding
from q151_step_refine import authentic_jacobian,public_row
from q151_deep_qr import solve_graph
from native_grassmann import digest,read


def save(p,d):p.write_text(json.dumps(d,indent=2,allow_nan=False)+'\n')

def words(a):return np.ascontiguousarray(a,dtype='<f8').tobytes()

def padded(a,m):
    old=np.asarray(a,dtype='<f8');assert old.ndim==1 and len(old)==32 and np.isfinite(old).all()
    new=np.zeros(m,dtype='<f8');new[:len(old)]=old;return new


def original_data(a):
    old=a.lower;native=old/'native';root=old/'root-quad';cut=old/'cut-quad';b=read(native/'binding.json');c=read(cut/'return.json');q=read(root/'return.json');hist=read(root/'history.json')[-1]
    assert b['annulus_sha256']==c['field']==q['field']==digest(a.field)==a.field_sha
    assert b['annulus_geometry']==c['metric']==q['metric']==a.metric
    assert q['native_binding']==digest(native/'binding.json') and q['root']==c['saved_root']==digest(root/'verified-state.npz')
    assert c['verified_nonlinear_deep'] and c['boundary_sha256']==digest(cut/'boundary.npz') and c['J_shape']==[98,32]
    assert hist['fresh_jacobian'] and hist['blocks']==c['root_blocks'] and hist['norm']==max(hist['blocks'].values())<1e-9 and min(hist['A'],hist['D'])>0
    assert q['final_original_output']==hist['output_sha256'] and q['original_root_unchanged_nodal_states']
    assert q['modes']==32 and q['stages']==1152 and q['mantissa_precision_bits']==113
    assert digest(a.geometry)==b['accepted_geometry']
    with np.load(a.field) as za,np.load(cut/'boundary.npz') as zc,np.load(root/'verified-state.npz') as zr:
        u=np.asarray(b['normalized_U']);h=za['Hphysical'].copy();y=zr['states'].copy();g=zr['graph'].copy()
        assert za['geometry'].item()==a.metric and len(h)==32 and za['y'].shape==(65,len(za['x']))
        assert words(za['y'][:32,0])==words(u)==words(zc['U']) and zc['source_field'].item()==a.field_sha and zc['geometry'].item()==a.metric
        assert y.shape==(1153,64) and g.shape==(32,32) and np.isfinite(y).all() and np.isfinite(g).all()
        rad=read(native/'ready.json')['cut']['radius'];assert words(y[0,:32])==words(np.asarray(b['computational_H'])/rad**4)
    assert words(np.asarray(b['normalized_U'])*float(.295)*b['physical_w'])==words(b['computational_H'])
    return b,q,c,y,h


def prepare(a):
    b,q,c,y,h=original_data(a);m=a.modes;N=a.out/'native';assert not N.exists()
    graph_path=a.port.with_name('graph.json.gz');port=read(a.port);packed=data(a.template,'graph.json.gz',GRAPH);config=read(data(a.template,'design.json',CONFIG))
    assert config['depth']==8 and read(a.lower/'native/runtime.json')['steps']==16 and port['modes']==m and port['stages']==1152 and port['steps']==2048
    preceding=[a.prefix_port]
    if m==48:
        preceding.extend(a.port.parent.parent/f'm{prior}/linear-port.json' for prior in (40,42))
    chain=check_graph_chain(packed,read(packed.with_name('linear-port.json')),a.port,preceding,m)
    assert digest(a.prefix_port.with_name('graph.json.gz'))==b['actual_graph']
    prefix=json.loads(gzip.decompress(a.prefix_port.with_name('graph.json.gz').read_bytes()));old_graph=read(a.lower/'native/graph.json')
    assert q['native_graph']==digest(a.lower/'native/graph.json')
    for key in ('gains','graphs'):
        assert len(prefix[key])==len(old_graph[key])
        for row,arr in zip(prefix[key],old_graph[key],strict=True):assert base64.b64decode(row,validate=True)==words(arr)
    fields=('annulus_sha256','annulus_geometry','annulus_scale','h','physical_ri','physical_w','template','graph','accepted_geometry')
    source={k:b[k] for k in fields}
    for name in ('normalized_U','computational_H','height_physical'):source[name]=padded(b[name],m).tolist()
    lift=dict(input_modes=32,output_modes=m,lower_registered= digest(a.lower/'native/binding.json'),lower_root=q['root'],
        lower_final_original_FJ=q['final_original_output'],lower_actual_cut=c['boundary_sha256'],represented_reference_annulus_modes=32,
        fixed_reference_field=a.field_sha,fixed_metric=a.metric,outer_H_lower=hashlib.sha256(words(h)).hexdigest(),
        outer_H_zero_extended_hex=[float(z).hex() for z in padded(h,m)],normalized_U_zero_extended_hex=[float(z).hex() for z in padded(b['normalized_U'],m)],
        checked_prefixes=chain,scope='The high-order deep equations use the same cut U with zero new input coefficients. The named annulus and its outer H are the actual unchanged 32-mode reference. No high-order annulus solve is asserted.')
    source.update(actual_graph=digest(graph_path),angular_modes=m,fixed_port_angular_refinement=lift)
    cfg=SimpleNamespace(work=N,chord=a.chord,factory=a.factory,export_first_batch=False,export_input_only=True,nonlinear_steps=16,workers=a.workers)
    emit_registered_factory(cfg,config,graph_path,source,port,True)
    ret=read(N/'initial-export.json');assert ret['field']==a.field_sha and ret['metric']==a.metric and ret['stages']==1152
    save(a.out/'fixed-input.json',dict(**lift,binding=digest(N/'binding.json'),first=ret,graph=digest(N/'graph.json')))


def additional_rows(batch,ev):
    m=batch.m
    normalized=ev['r']/batch.scale[:-1,None]
    return max(float(np.max(abs(normalized[:,32:m]))),float(np.max(abs(normalized[:,m+32:]))))


def solve_angular(a):
    low,q,c,y,h=original_data(a);m=a.modes;N=a.out/'native';probing=a.phase=='probe';work=a.out/('zero-lift-probe' if probing else 'original-root');work.mkdir(exist_ok=False)
    raw=a.out/('probe-wire' if probing else 'wire');raw.mkdir(exist_ok=True);trials=raw/'trials';trials.mkdir(exist_ok=True)
    b=bound_batch(N,work,trials);first=first_binding(N,b);assert b.m==m and b.n==1152
    source=read(N/'binding.json');reg=read(a.out/'fixed-input.json');assert digest(N/'binding.json')==reg['binding'] and reg['lower_root']==q['root']
    for name in ('normalized_U','computational_H','height_physical'):
        assert words(source[name])==words(padded(low[name],m))
    Y=np.zeros((1153,2*m));Y[:,:32]=y[:,:32];Y[:,m:m+32]=y[:,32:];assert np.array_equal(Y[0,:m],b.q)
    ev=b.run(Y,False);history=[]
    for i in range(13):
        row=public_row(ev);assert min(row['A'],row['D'])>0;row.update(iteration=i,fresh_jacobian=False);history.append(row);save(work/'history.json',history)
        np.savez_compressed(work/f'accepted-{i:03}.npz',states=Y)
        if i==0:
            residual=ev['r'];assert residual.shape==(1152,2*m)
            save(work/'initial-zero-lift.json',dict(first_original_factory_input=first,lower_root=q['root'],field=a.field_sha,metric=a.metric,new_modes=m,
                 complete_original_blocks=row['blocks'],added_height_rows=float(np.max(abs(residual[:,32:m])/b.scale[:-1,None])),
                 added_momentum_rows=float(np.max(abs(residual[:,m+32:])/b.scale[:-1,None])),higher_input_modes_exact_zero=True,first_high_F_fingerprint=ev['input_fingerprint'],original_high_F_output=ev['output_sha256']))
            if probing:return
        # A small original residual alone does not demonstrate movement of the new nodal variables.
        # Always make one genuine Newton correction of the padded reference unless it solves every row exactly.
        final=ev['norm']<1e-9 and (i>0 or ev['norm']==0.)
        dest=raw/('final' if final else f'correction-{i:03}')
        true=authentic_jacobian(b,Y,dest,a.workers,a.span)
        assert true['blocks']==ev['blocks'] and min(true['A'],true['D'])>0
        print('AUTHENTIC HIGH ORDER F/J',m,i,public_row(true),flush=True)
        if final:
            row=public_row(true);row.update(iteration=i,fresh_jacobian=True);history[-1]=row;save(work/'history.json',history)
            G,bw=solve_graph(b,true['J'],true,tangent=True,save_full_tangent=True)
            assert bw<1e-11;np.savez_compressed(work/'verified-state.npz',states=Y,graph=G,physical_computational_H=b.q*b.zero**4,linear_backward_error=bw)
            save(work/'return.json',dict(verified=True,scope='original nonlinear fixed angular port, real high node variables',modes=m,stages=b.n,
                 rows=(2*m)*(b.n+1),field=a.field_sha,metric=a.metric,source_root=q['root'],first_zero_lift=digest(work/'initial-zero-lift.json'),
                 root=digest(work/'verified-state.npz'),stored_full_tangents=digest(work/'node-tangents.npz'),final_original_input=digest(dest/'004.input'),
                 final_original_output=digest(dest/'004.output'),final_original_FJ_receipt=digest(dest/'004.output.parallel.json'),original_blocks=row['blocks'],
                 solved_new_height_node_max=float(np.max(abs(Y[:,32:m])/b.scale[:,None])),solved_new_momentum_node_max=float(np.max(abs(Y[:,m+32:])/b.scale[:,None]))))
            return
        step,bw=solve_graph(b,true['J'],true)
        baseline_high=additional_rows(b,ev)
        for j in range(13):
            Z=Y+2.**(-j)*step;vz=b.run(Z,False)
            if min(vz['A'],vz['D'])<=0:continue
            improves=vz['norm']<ev['norm']
            high=additional_rows(b,vz)
            resolves_new=i==0 and max(vz['norm'],ev['norm'])<1e-9 and high<baseline_high
            if improves or resolves_new:
                if i==0 and baseline_high>0 and not (np.any(Z[:,32:m]) or np.any(Z[:,m+32:])):continue
                row.update(accepted_step=2.**(-j),backward_error=bw,added_row_norm_before=baseline_high,added_row_norm_after=high,
                           full_residual_decreases=bool(improves))
                save(work/'history.json',history);Y,ev=Z,vz;break
        else:raise ArithmeticError('No full original high-order residual descent at the genuine fresh Jacobian')
    raise ArithmeticError('Original fixed-port high angular root did not meet the original acceptance gate')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--phase',choices=('prepare','probe','solve'),required=True)
    for k in ('lower','field','geometry','out'):p.add_argument('--'+k,required=True,type=Path)
    for k in ('template','chord','factory','port','prefix-port'):p.add_argument('--'+k,type=Path)
    p.add_argument('--field-sha',required=True);p.add_argument('--metric',required=True);p.add_argument('--modes',type=int,choices=(40,48),required=True)
    p.add_argument('--workers',type=int,default=4);p.add_argument('--span',type=int,default=12);a=p.parse_args();a.out.mkdir(exist_ok=True,parents=True)
    if not 1<=a.workers<=4 or a.span<1:raise ValueError('Invalid worker/block size')
    if a.phase=='prepare':prepare(a)
    else:solve_angular(a)

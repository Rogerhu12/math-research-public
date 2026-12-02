"""Refine the genuine nonlinear RK quadrature at the identical finite physical core, angle order and height."""
import argparse
import copy
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shutil
import struct
import subprocess
import sys

import numpy as np
from q151_affine_deep_warm import first_binding,public_row,save_json,wire_signature
from q151_binary_shooting import file_sha,read
from q151_bound_native import bound_batch
from q151_deep_qr import solve_graph



def compare_registered(previous,current):
    """Require every physical word and source ID. Independently revalidate the two floating assembly summaries."""
    def split(value):
        record=dict(value)
        detail=record.get('affine_validation')
        if not detail:return record,{}
        detail=dict(detail);record['affine_validation']=detail
        diagnostics={k:detail.pop(k) for k in ('annulus_physical_residual','annulus_min_D')}
        return record,diagnostics
    left,a=split(previous);right,b=split(current)
    def differ(x,y,prefix=''):
        if isinstance(x,dict) and isinstance(y,dict):
            paths=[]
            for k in sorted(set(x)|set(y)):
                path=prefix+'.'+k if prefix else k
                if k not in x or k not in y:paths.append((path,'present' if k in x else 'missing','present' if k in y else 'missing'))
                else:paths.extend(differ(x[k],y[k],path))
            return paths
        if x!=y:return [(prefix,str(x)[:256],str(y)[:256])]
        return []
    errors=differ(left,right)
    if errors:raise ValueError('Different physical binding words or provenance: '+repr(errors[:12]))
    assert a.keys()==b.keys()
    if a:
        for d in (a,b):
            assert np.isfinite(list(d.values())).all() and 0<=d['annulus_physical_residual']<3e-9 and d['annulus_min_D']>0
        if abs(a['annulus_min_D']-b['annulus_min_D'])>1e-12 or abs(a['annulus_physical_residual']-b['annulus_physical_residual'])>1e-12:
            raise ValueError('Independent annular residual/minimum discrepancies exceed the declared rounding cross-check: '+repr((a,b)))
    return dict(archived=a,reassembled=b)


def bind_refinement(args,source,modes,depth):
    old=args.step_reference_work;root=args.step_reference_root;cut=args.step_reference_boundary
    if not all((old,root,cut)) or not args.export_input_only:
        raise ValueError('Supply the preceding registered factory, original verified root and its actual cut before refining')
    prior=read(old/'binding.json');cfg=read(old/'runtime.json');rec=read(cut.with_name('return.json'))
    unchanged={k:v for k,v in prior.items() if k!='nonlinear_integration_refinement'}
    diagnostic=compare_registered(unchanged,source)
    if depth!=cfg['depth'] or modes!=cfg['modes']:raise ValueError(f"Old/current native depth/order mismatch {cfg['depth'],cfg['modes']} != {depth,modes}")
    print('ORIGINAL BINDING REASSEMBLY',diagnostic,flush=True)
    n=cfg['steps'];next_steps=args.nonlinear_steps
    # The two higher grids can start independently at the same authenticated RK128 root.
    # load_prior still checks strict nesting and all shared original coefficient words.
    assert (n,next_steps) in ((16,32),(32,64),(64,128),(128,256),(128,512),(256,512),(256,1024),(256,2048))
    assert cfg['linearSteps']==2048 and cfg['quadrature']==512 and cfg['spacing']==2
    assert rec['verified'] and (rec.get('verified_nonlinear_deep') or 'audit' in rec)
    assert rec['field']==source['annulus_sha256'] and rec['metric']==source['annulus_geometry']
    last=read(root/'history.json')[-1];assert rec['saved_root']==file_sha(root/'verified-state.npz')
    assert rec['boundary_sha256']==file_sha(cut) and rec['root_blocks']==last['blocks']
    assert last['fresh_jacobian'] and last['norm']==max(last['blocks'].values())<1e-9 and min(last['A'],last['D'])>0
    assert rec['J_shape']==[3*modes+2,modes]
    return dict(separately_reassembled_diagnostics=diagnostic,original_RK_steps=n,refined_RK_steps=args.nonlinear_steps,stable_graph_steps=2048,
                preceding_depth=depth,preceding_modes=modes,preceding_root=rec['saved_root'],
                preceding_FJ=last['output_sha256'],preceding_binding=file_sha(old/'binding.json'),
                preceding_boundary=file_sha(cut),preceding_runtime=file_sha(old/'runtime.json'))


def actual_stage_points(wire,span,m):
    start,end=span;count,points=struct.unpack_from('<2i',wire,start)
    width=8*(m+12);base=start+8+8*(2*m+2);rows=base+width*points
    assert rows+36*count==end
    values={};starts=set()
    for j in range(count):
        profile,step,ia,ib,ic,x,h=struct.unpack_from('<5i2d',wire,rows+36*j)
        starts.add((profile,x.hex()))
        assert 0<=x<1 and 0<h<=1
        for index,position in ((ia,x),(ib,x+h/2),(ic,x+h)):
            assert 0<=index<points
            key=(profile,position.hex());raw=wire[base+index*width:base+(index+1)*width]
            if key in values:assert values[key]==raw
            else:values[key]=raw
    return starts,values


def load_prior(batch,oldroot,oldwork,output):
    original=batch.work/'native-source-template/parallel_native_batch.py'
    spec=importlib.util.spec_from_file_location('genuine_step_grid_wire',original)
    fmt=importlib.util.module_from_spec(spec);spec.loader.exec_module(fmt)
    prior_input=output.with_suffix('.input');wire=prior_input.read_bytes();parsed=fmt.split_wire(wire)
    assert parsed['count']==batch.n and parsed['modes']==batch.m and parsed['jac']
    old_steps=[struct.unpack_from('<i',wire,p[0])[0] for p in parsed['spans']]
    new_wire=fmt.split_wire(batch.raw)
    new_steps=[struct.unpack_from('<i',batch.raw,p[0])[0] for p in new_wire['spans']]
    assert parsed['header'][:40]==new_wire['header'][:40] and parsed['header'][108:]==new_wire['header'][108:]
    digest_common=hashlib.sha256();common=moved=0
    for i,(s0,s1) in enumerate(zip(parsed['spans'],new_wire['spans'],strict=True)):
        starts0,points0=actual_stage_points(wire,s0,batch.m)
        starts1,points1=actual_stage_points(batch.raw,s1,batch.m)
        assert starts0<starts1  # both dyadic grids contain the same genuine cusp breakpoints
        shared=points0.keys() & points1.keys();assert starts0<=shared
        for profile,x in sorted(shared):
            key=(profile,x);assert points0[key]==points1[key]
            digest_common.update(struct.pack('<iid',i,profile,float.fromhex(x)));digest_common.update(points0[key])
        common+=len(shared);moved+=len(points1.keys()-points0.keys())
    assert all(high>low>0 for low,high in zip(old_steps,new_steps,strict=True))
    old=copy.copy(batch);old.off=[p[0]+8 for p in parsed['spans']]
    old.raw=wire;old.first_output=output
    with np.load(oldroot/'verified-state.npz') as z:
        Y=z['states'].copy()
        assert Y.shape==(batch.n+1,2*batch.m) and np.isfinite(Y).all() and float(z['linear_backward_error'])<1e-11
    assert np.array_equal(Y[0,:batch.m],batch.q)  # original cut equation is checked numerically again below
    prior=read(oldroot/'history.json')[-1];report=read(output.with_suffix('.output.parallel.json'))
    assert report['success'] and report['with_jacobian'] and report['all_original_stage_payloads_verified']
    assert report['native_cli']['sha256']==file_sha(batch.work/'batch')
    assert report['complete_output']['sha256']==file_sha(output)==prior['output_sha256']
    ih,tk=wire_signature(old,Y);assert ih==report['original_input']['sha256']==file_sha(prior_input)
    assert tk==prior['input_fingerprint'] and prior['fresh_jacobian']
    old.record=dict(payload_token=tk,input={'sha256':ih},output=report['complete_output'])
    ev=old.run(Y,True,True)
    assert ev['blocks']==prior['blocks'] and ev['A']==prior['A'] and ev['D']==prior['D'] and ev['norm']<1e-9
    assert read(batch.work/'ready.json')['cut']==read(oldwork/'ready.json')['cut']
    return Y,ev['J'],dict(previous_input=ih,previous_FJ=prior['output_sha256'],previous_blocks=ev['blocks'],
             old_counts=old_steps,new_counts=new_steps,old_total=sum(old_steps),new_total=sum(new_steps),
             original_cusp_interval_starts_strictly_nested=True,common_original_points=common,fine_only_points=moved,
             all_shared_geometry_coefficients_sha256=digest_common.hexdigest())


def residual_word_receipt(ev):
    result={}
    for k in ('r','cut','end'):
        a=np.ascontiguousarray(ev[k],dtype='<f8')
        result[k]=dict(shape=list(a.shape),sha256=hashlib.sha256(a.tobytes()).hexdigest())
    return result


def accepted_coarser_seed(directory,batch,current,expected):
    """Authenticate a paid RK1024 state as an initial guess for new RK2048 rows."""
    note_path=directory/'accepted-final-input.json'
    assert file_sha(note_path)==expected=='1543fc4e298da9bdf75d92a124238cf4a3578ae5096260b9dbe94ca0389b1b5b'
    note=read(note_path);portable=directory.parent/'portable-native'
    old_binding=read(portable/'binding.json');old_runtime=read(portable/'runtime.json')
    old_stable={k:v for k,v in old_binding.items() if k!='nonlinear_integration_refinement'}
    stable={k:v for k,v in current.items() if k!='nonlinear_integration_refinement'}
    compare_registered(old_stable,stable)
    now=read(batch.work/'runtime.json');ignore={'steps','auditSteps','traceFile'}
    assert {k:v for k,v in now.items() if k not in ignore}=={k:v for k,v in old_runtime.items() if k not in ignore}
    assert old_runtime['steps']==note['steps']==1024 and now['steps']==2048
    assert note['binding']==file_sha(portable/'binding.json')
    assert note['field']==current['annulus_sha256'] and note['metric']==current['annulus_geometry']
    assert note['rows']==(batch.n+1)*2*batch.m and note['original_cli']==file_sha(batch.work/'batch')
    prior=note['raw_state_only'];assert not prior['fresh_jacobian']
    assert prior['norm']==max(prior['blocks'].values())<1e-9 and prior['blocks']['cut']==0 and min(prior['A'],prior['D'])>0
    path=directory/note['state'];assert file_sha(path)==note['state_sha256']
    with np.load(path) as z:y=z['states'].copy()
    assert y.shape==(batch.n+1,2*batch.m) and np.isfinite(y).all() and np.array_equal(y[0,:batch.m],batch.q)
    return y,dict(source_run=46882221033,source_artifact=15610790461,accepted_source=expected,
                  state=note['state_sha256'],binding=note['binding'],old_steps=1024,new_steps=2048,
                  old_original_input=note['original_input'],old_original_residual_words=note['raw_residual_words'],
                  scope='Only an authenticated initial guess. All new RK2048 nonlinear rows and the complete final F/J are evaluated independently.')


def final_input(b,Y,path):
    path.mkdir(parents=True,exist_ok=True);inp=path/'004.input'
    buf=bytearray(b.raw);struct.pack_into('<i',buf,40,1)
    for j,off in enumerate(b.off):
        buf[off:off+16*b.m]=np.asarray(Y[j+1],'<f8').tobytes()
    h=hashlib.sha256(buf[:44]);h.update(memoryview(buf)[108:]);token=h.hexdigest();buf[44:108]=token.encode()
    if inp.exists():assert file_sha(inp)==hashlib.sha256(buf).hexdigest()
    else:inp.write_bytes(buf)
    return inp,token


def authentic_jacobian(b,Y,path,workers,span):
    inp,token=final_input(b,Y,path);out=path/'004.output'
    note=out.with_suffix('.output.parallel.json')
    if not note.exists():
        subprocess.run([sys.executable,Path(__file__).with_name('q151_resume_batch.py'),'--work',b.work,
                        '--input',inp,'--output',out,'--blocks',path/'blocks','--workers',str(workers),'--span',str(span)],check=True)
    sig=read(note)
    assert sig['success'] and sig['all_original_stage_payloads_verified'] and sig['with_jacobian']
    assert sig['stages']==b.n and sig['modes']==b.m and sig['native_cli']['sha256']==file_sha(b.work/'batch')
    assert sig['original_input']['sha256']==file_sha(inp) and sig['complete_output']['sha256']==file_sha(out)
    b.record=dict(payload_token=token,input=sig['original_input'],output=sig['complete_output']);b.first_output=out
    return b.run(Y,True,True)


def main():
    ag=argparse.ArgumentParser(description=__doc__)
    for key in ('work','prior-work','prior-root','prior-boundary','prior-output','out','wire'):
        ag.add_argument('--'+key,type=Path,required=True)
    ag.add_argument('--defer-final-input',action='store_true',help='Freeze the accepted state and complete original F/J input for independently computed stage shards.')
    ag.add_argument('--resume-state',type=Path)
    ag.add_argument('--coarser-accepted',type=Path)
    ag.add_argument('--coarser-accepted-sha256')
    ag.add_argument('--coarsest-root',type=Path,help='Compare the two immediately coarser authenticated roots in this exact fine-grid residual')
    ag.add_argument('--workers',type=int,default=4);ag.add_argument('--span',type=int,default=18)
    a=ag.parse_args();assert 1<=a.workers<=4 and a.span>0
    out=a.out.resolve();out.mkdir(parents=True,exist_ok=False)
    wire=a.wire.resolve();wire.mkdir(parents=True,exist_ok=True);trials=wire/'trials';trials.mkdir(exist_ok=True)
    w=a.work.resolve();ow=a.prior_work.resolve();pr=a.prior_root.resolve()
    bound=read(w/'binding.json');cfg=read(w/'runtime.json');before=read(ow/'runtime.json')
    stable={k:v for k,v in bound.items() if k!='nonlinear_integration_refinement'}
    class Args:pass
    args=Args();args.step_reference_work=ow;args.step_reference_root=pr;args.step_reference_boundary=a.prior_boundary;args.export_input_only=True;args.nonlinear_steps=cfg['steps']
    check=bind_refinement(args,stable,cfg['modes'],cfg['depth']);assert check==bound['nonlinear_integration_refinement']
    ignore={'steps','auditSteps','traceFile'}
    assert {k:v for k,v in cfg.items() if k not in ignore}=={k:v for k,v in before.items() if k not in ignore}
    scope=read(w/'native/native-manifest.json')['fixed_scope'];assert scope['steps']==cfg['steps'] and cfg['auditSteps']>=cfg['steps']
    b=bound_batch(w,out,trials);init=first_binding(w,b)
    Y,J,reported=load_prior(b,pr,ow,a.prior_output)
    save_json(out/'step-grids.json',dict(original_first_fine_input=init,binding=file_sha(w/'binding.json'),
              field=bound['annulus_sha256'],metric=bound['annulus_geometry'],refinement=check,**reported))
    if a.coarsest_root:
        assert before['steps'] in (32,64) and cfg['steps']==2*before['steps']
        earlier=read(ow/'binding.json')['nonlinear_integration_refinement']
        assert 2*earlier['original_RK_steps']==before['steps'] and earlier['preceding_root']==file_sha(a.coarsest_root/'verified-state.npz')
        with np.load(a.coarsest_root/'verified-state.npz') as z:
            baseline=z['states'].copy()
        assert baseline.shape==Y.shape and np.isfinite(baseline).all()
        e16=b.run(baseline,False);e32=b.run(Y,False)
        assert min(e16['A'],e16['D'],e32['A'],e32['D'])>0
        save_json(out/f"same-{cfg['steps']}-residual.json",dict(fixed_field=bound['annulus_sha256'],fixed_metric=bound['annulus_geometry'],
                  steps=[earlier['original_RK_steps'],before['steps']],reference_RK_steps=cfg['steps'],both_original_full_F_values=[public_row(e16),public_row(e32)],
                  decreases=e32['norm']<e16['norm']))
        print(f"SAME {cfg['steps']}-STEP PHYSICAL EQUATION ON BOTH COARSER ROOTS",read(out/f"same-{cfg['steps']}-residual.json"),flush=True)
    if a.resume_state:
        side=read(a.resume_state.with_suffix('.json'));assert side['binding']==file_sha(w/'binding.json') and side['state']==file_sha(a.resume_state)
        with np.load(a.resume_state) as z:Y=z['states'].copy()
    if a.coarser_accepted:
        assert not a.resume_state and a.coarser_accepted_sha256 and a.defer_final_input
        Y,seed=accepted_coarser_seed(a.coarser_accepted,b,bound,a.coarser_accepted_sha256)
        save_json(out/'coarser-accepted-seed.json',seed)
    else:
        assert a.coarser_accepted_sha256 is None
    ev=b.run(Y,False);hist=[]
    for i in range(15):
        assert min(ev['A'],ev['D'])>0
        row=public_row(ev);row.update(fresh_jacobian=False,iteration=i)
        state=out/f'accepted-{i:03d}.npz';np.savez_compressed(state,states=Y)
        save_json(state.with_suffix('.json'),dict(state=file_sha(state),binding=file_sha(w/'binding.json'),raw=row))
        hist.append(row);save_json(out/'history.json',hist);print('FINE ORIGINAL BLOCKS',row,flush=True)
        if ev['norm']<1e-9:
            if a.defer_final_input:
                inp,token=final_input(b,Y,wire/'final')
                save_json(out/'accepted-final-input.json',dict(field=bound['annulus_sha256'],metric=bound['annulus_geometry'],
                          steps=cfg['steps'],binding=file_sha(w/'binding.json'),state=state.name,state_sha256=file_sha(state),
                          raw_state_only=row,raw_residual_words=residual_word_receipt(ev),original_input=file_sha(inp),original_token=token,rows=b.n*2*b.m+2*b.m,
                          original_cli=file_sha(w/'batch'),parent_parallel_source=file_sha(w/'native-source-template/parallel_native_batch.py')))
                return
            final=wire/'final';fresh=authentic_jacobian(b,Y,final,a.workers,a.span)
            assert fresh['blocks']==ev['blocks'] and min(fresh['A'],fresh['D'])>0
            fr=public_row(fresh);fr.update(fresh_jacobian=True,accepted_node_state=file_sha(state))
            hist[-1]=fr;save_json(out/'history.json',hist)
            G,bw=solve_graph(b,fresh['J'],fresh,tangent=True,save_full_tangent=True)
            np.savez_compressed(out/'verified-state.npz',states=Y,graph=G,physical_computational_H=b.q*b.zero**4,linear_backward_error=bw)
            save_json(out/'return.json',dict(verified=True,nonlinear_steps=cfg['steps'],field=bound['annulus_sha256'],metric=bound['annulus_geometry'],
                root=file_sha(out/'verified-state.npz'),all_node_tangents=file_sha(out/'node-tangents.npz'),fine_original_blocks=fr['blocks'],
                final_input=file_sha(final/'004.input'),final_output=file_sha(final/'004.output'),final_stage_receipt=file_sha(final/'004.output.parallel.json')))
            print('VERIFIED ON REFINED ORIGINAL CUSP GRID',read(out/'return.json'),flush=True);return
        for freshen in (False,True):
            if freshen or (i>0 and i%3==0 and not freshen):
                use=authentic_jacobian(b,Y,wire/f'correction-{i:03d}',a.workers,a.span);J=use['J']
                assert use['blocks']==ev['blocks'] and min(use['A'],use['D'])>0
            dx,bw=solve_graph(b,J,ev)
            for j in range(12):
                trial=Y+(2.**(-j))*dx
                if a.defer_final_input:trial[0,:b.m]=b.q
                v=b.run(trial,False)
                if min(v['A'],v['D'])>0 and v['norm']<ev['norm']:
                    row.update(step=2.**(-j),backward_error=bw);Y,ev=trial,v;break
            else:
                if freshen:raise ArithmeticError('No original refined-grid residual descent with fresh F/J')
                continue
            break
    raise ArithmeticError('Original refined system exhausted the iteration budget')


if __name__=='__main__':
    main()

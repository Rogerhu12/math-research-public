"""Pass from the genuine M42 pair to M48 one physical Fourier mode at a time at one fixed external target."""
import argparse
import json
import os
import sys
from pathlib import Path

import numpy as np

from run_angular_refinement import HERE,SHOULDER,digest,read,rules,run,write
from affine_macro_model import install_background,metric_key,specification
from annulus_lobatto import Annulus, Q, assemble, fl


METRIC='7dbece97bee21ef7c3c7ea5c340752e391896712bd0edc115d6dd1c910ca077c'
FIELD='e7eff83dd7774fa5ff4d1699d9f72794ee7c3921015bd4eea9dfe9ed4b3af873'
RAW='054cc63e744c04b91ebc881dc159f3a1748ea9172cb69a6541aada05d39e13b4'
PHYS='050cb9a7fcf4ac8dfb936f193b79df40dec4b93d583e1854591c3cfc07989af7'
GRAPH48='de1f4349030679c4ec6977b41182ac19d58404592ccdb226173cdc166481c68b'
PORT48='ee380f867a8566710ec212e23612da0659e11f80c9c29ee613c42f02ae8422e6'


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--root',type=Path,required=True)
    p.add_argument('--skip-shoulder',action='store_true',help='Preserve only the six physical annular roots')
    a=p.parse_args();r=a.root.resolve();base=r/'source-42';source=base/'m42'
    science=r/'angular-macro04';science.mkdir(exist_ok=True)
    meta=read(source/'selected.json');manifest=read(base/'m42-sha256.json')
    assert all(digest(base/name)==checksum for name,checksum in manifest.items())
    assert meta['order']==42 and meta['label']=='free-002' and meta['metric']==METRIC
    f=base/meta['field'];sh=base/meta['packet'];original=f;z0=np.load(f)
    assert digest(f)==meta['field_sha256']==FIELD and digest(sh/'state.npz')==meta['raw_sha256']==RAW and digest(sh/'physical.npz')==meta['physical_sha256']==PHYS
    row0=read(f.parent/'final.json');gh=f.parent/row0['geometry'];g=read(gh)
    assert row0['metric']==METRIC and row0['geometry_file_sha256']==digest(gh) and metric_key(g)==METRIC
    H0=z0['Hphysical'].copy();C=z0['coefficients'].copy();X0=z0['x'].copy();sm=read(sh/'summary.json')
    assert sm['fixed'] and sm['solver_success'] and np.array_equal(H0,sm['imposed_height']) and H0.shape==(42,)
    assert specification(g['log_bernstein'],C)==g
    original_peak=sm['peak'];original_caps=sm['turn_caps']
    port=r/'graphs/m48/linear-port.json';pr=read(port)
    assert digest(port)==PORT48 and digest(port.with_name('graph.json.gz'))==GRAPH48 and pr['graph_sha256']==GRAPH48 and pr['modes']==48
    native=r/'deep-42/actual-native';cut=native/'jets/boundary.npz';st=read(native/'status.json');cr=read(cut.with_name('return.json'))
    assert st['root_verified'] and st['modes']==42 and st['annulus']==FIELD and st['physical_metric']==METRIC
    assert cr['verified'] and cr['field']==FIELD and cr['metric']==METRIC and cr['boundary_sha256']==st['actual_native_boundary']==digest(cut)
    assert cr['saved_root']=='381b605ef89449c45469848dc0cfb51cca57270589f30f0c14edf19214f3c0d6'
    assert st['original_input']=='ab5faa5fddfce0e222466dc9ca7f0f7d4eed898a9c281f052b810e39a72c0395'
    assert st['original_output']=='c104d225dde53b20421a992e3b00fb55b1456e9c61a0f804c5b47df7b7750a40'
    assert digest(cut)=='a2ed4e3fc80e11bc2572bea8b3bb5e4bbd4fed2be8d4d879e987668f4eac9c34'
    assert st['new_outer_dn_verified'] and st['outer_packet']=='f4e98ec7f7d5dc0d3e8c59b208560424037774455d3b247781f9529793f54115'
    assert max(cr['root_blocks'].values())<1e-9 and min(cr['min_A'],cr['min_D'])>0
    assert digest(native/'original-wire/final.input')==st['original_input'] and digest(native/'original-wire/final.output')==st['original_output']
    assert digest(native/'verified/verified-state.npz')==cr['saved_root']
    with np.load(cut) as sub:
        U,P,J=[sub[k].copy() for k in ('U','P','J')]
    assert np.array_equal(U,z0['y'][:42,0]) and J.shape==(43,42)
    fl.RO=Q(1,100000);grid=fl.numerical([(Q(l),Q(u),list(map(Q,c))) for l,u,c in g['log_bernstein']])
    md=Annulus(grid,H0.copy(),np.asarray(pr['D'][:42]),row0['angles']);install_background(md,C)
    md.U0=U;md.P0=P;md.J0=J
    eq,dom=assemble(md,X0,np.c_[z0['y'].T,z0['dy'].T],1.)
    initial=float(np.max(abs(eq)));assert np.isfinite(initial) and dom>0
    info=dict(initial_field=FIELD,metric=METRIC,source_raw=RAW,source_physical=PHYS,source_m42_cut=digest(cut),
              native42_root=cr['saved_root'],source_actual_depth=8,source_M42_rows=initial,source_M42_domain=dom,
              complete_M48_port=PORT48,complete_M48_graph=GRAPH48,source_height_hex=[float(x).hex() for x in H0],
              peak_hex=float(original_peak).hex(),turn_caps_hex=[float(x).hex() for x in original_caps],stages=[])
    status=science/'one-mode-path.json';write(status,info);cmd=[sys.executable,'-u']
    def call(file,*args):return run([*cmd,file,*args],r)
    # A changed inner endpoint needs a true same-order rebind only if its own original rows require it.
    orders=([42] if initial>=2e-9 else [])+list(range(43,49))
    for m in orders:
        stage=science/f'm{m}';stage.mkdir(exist_ok=True);ring=stage/'ring-single'
        goal=np.r_[H0,np.zeros(m-42)]
        args=['--field',f,'--geometry',gh,'--port',port,'--native-anchor-field',original,'--boundary',cut,
              '--rim-shoulder',sh,'--modes',m,'--angles',400,'--tol',2e-9,'--step',.5,'--min-step',1/4096,
              '--max-attempts',64,'--iterations',12,'--out',ring]
        if m==48:args+=['--full-dn','--dn-batch',8]
        code=call(HERE/'annulus_angular_response.py',*args)
        item=dict(modes=m,from_field=digest(f),exit=code);info['stages'].append(item);write(status,info)
        if code:
            attempts=ring/'attempts.json';partial=ring/'latest-homotopy.npz'
            if attempts.exists():item['attempts_sha256']=digest(attempts)
            if partial.exists():
                with np.load(partial) as last:item['last_homotopy_fraction']=float(last['fraction'])
                item['last_homotopy_sha256']=digest(partial)
            write(status,info);raise RuntimeError(f'Order {m} has no accepted original unit-residual-homotopy solution')
        row=read(ring/'final.json');nf=ring/row['field'];z=np.load(nf);newg=ring/row['geometry']
        assert row['accepted'] and row['metric']==METRIC and row['modes']==m and row['original_node_mid_boundary_residual']<2e-9
        assert digest(nf)==row['field_sha256'] and digest(newg)==digest(gh) and np.array_equal(C,z['coefficients'])
        assert np.array_equal(z['Hphysical'],goal) and np.array_equal(z['x'],X0) and z['y'].shape==(2*m+1,len(X0))
        assert row['native_boundary_sha256']==digest(cut) and row['anchor_field_sha256']==FIELD and row['frequency_port_modes']==48
        assert call(HERE/'annulus_angular_spectrum.py','--field',nf,'--geometry',newg,'--out',ring/'spectrum.json')==0
        sp=read(ring/'spectrum.json');assert sp['field_sha256']==digest(nf) and sp['geometry_sha256']==METRIC
        raw=sp['extrema']['raw'];item.update(field=str(nf.relative_to(science)),field_sha256=digest(nf),spectrum=digest(ring/'spectrum.json'),
            original_rows=row['original_node_mid_boundary_residual'],true42_U_difference=float(np.max(abs(z['y'][:42,0]-U))),
            actual_new_U_hex=[float(x).hex() for x in z['y'][:m,0]],min_S=sp['extrema']['S'],raw={k:v for k,v in raw.items() if k!='cosine_coefficients_frequency_2_through_4M'},
            retained_RMS=sp['extrema']['root_mean_square_projected'],above_order_RMS=sp['extrema']['root_mean_square_high'],
            eight_mode_C2=[sp['extrema'][k]['value'] for k in ('high8_angular_hessian','high8_mixed_hessian','high8_radial_hessian')])
        write(status,info);print('ACCEPTED_ONE_PHYSICAL_MODE',json.dumps({k:v for k,v in item.items() if k!='actual_new_U_hex'}),flush=True)
        f=nf
    if a.skip_shoulder:return
    assert m==48 and digest(ring/'outer-dn.npz')==read(ring/'outer-dn.json')['packet']
    assert call(SHOULDER/'restore_sources.py','--repo',os.environ['GITHUB_WORKSPACE'],'--out',r/'native-shoulder')==0
    src=r/'native-shoulder/bundle/topics/visible-flexible-closed-surface';dest=stage/'shoulder-single';factors=r/'angular-factors'
    code=call(SHOULDER/'e459_angular_shoulder.py','--source',src,'--seed',sh,'--annulus',ring,
              '--tail',ring/'outer-dn.npz','--out',dest,'--allow-affine-end','--tol',5e-8,'--max-nodes',4000,
              '--warm-stride',3,'--paged-storage',r/'angular-paged','--factor-work',factors,'--fractions','.25,.0625,.015625')
    inf=dest/'angular-joint.json';assert inf.exists(),f'No claimed true M48 shoulder; exit {code}'
    j=read(inf);packet=dest/'dirichlet-001';sm=read(packet/'summary.json');assert sm['solver_success'] and sm['fixed']
    assert j['field']==digest(f) and j['raw']==digest(packet/'state.npz') and j['metric']==METRIC
    assert sm['modes']==48 and sm['peak']==original_peak and sm['turn_caps']==original_caps and np.array_equal(sm['imposed_height'],goal)
    result=dict(metric=METRIC,order=48,label='single-mode-closure',field=str(f.relative_to(science)),packet=str(packet.relative_to(science)),
                field_sha256=digest(f),raw_sha256=digest(packet/'state.npz'),physical_sha256=digest(packet/'physical.npz'),
                nonconstant_slope_max=float(max(map(abs,j['actual_slope_coefficients'][1:]))),slope_gap=j['slope_gap'],second_gap=j['second_gap'],G=j['G'],
                annulus_spectrum=item['spectrum'],annulus_angular_DN=digest(ring/'outer-dn.npz'),deep_at_this_field=False,
                near_endpoint='Complete M42 nonlinear response at its original actual U, plus the true G48 zero-height diagonal only in the six new modes')
    write(stage/'pairs.json',[result]);write(stage/'selected.json',result);info['actual_pair']=result;write(status,info)
    print('REAL_ONE_MODE_48_PAIR',json.dumps(result),flush=True)
    # Native evaluation consumes this actual ring independently, in a separate workflow step.
    rules(r)


if __name__=='__main__':main()

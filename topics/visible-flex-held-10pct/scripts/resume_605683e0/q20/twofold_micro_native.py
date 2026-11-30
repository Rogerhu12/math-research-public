"""Solve full twofold microscopic shooting with a fixed positive cuff and a real quadratic-height polar boundary."""
import argparse,base64,gzip,json,math,os,shutil,subprocess,sys
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from regular_cap_darboux import METRIC,R,W,digest,write
from regular_tensor_cap import polynomials
from regular_flat_inputs import values
from new_metric_dn import install_physical
from resume import once
HERE=Path(__file__).resolve().parent;SCRIPTS=HERE.parents[1]
sys.path.insert(0,str(HERE.parent/'g_branch'))
import reach10_m3_native_dn as native
CONFIG='8269f46bb405ec999c17a462a305c7f2ad5e3d3a842bf96e0ac31499b061172d'
GRAPH='871b94a871dedd61544462a0a11995bb38e415df1704cbc013c81f8c70740e99'
GEOMETRY='d6160a1b9584d0dc4ae41073158adeff6eebd73385443f65a4b3bdbb6a61dd63'
EXPECTED=['e55a88b006cbad2151355b8c86744fde1715eb0367efa243f09c29c1a902b414','7786c3683b8bd4d0239301bfb96e02361f25985c4426448dd5bbeb6a1ac3d0ce','00a659fa155441bfcaa777e8419d7a7a3144d8c84cad9a0515fb7a781f7a386d']

def data(root,name,sha=None):
    for p in root.rglob(name):
        if sha is None or digest(p)==sha:return p
    raise ValueError('Missing checked input '+name)

def shape(r0,w0):
    # All dimensional scale constants are the binary64 values actually used by native.
    ri=Q(1,100000);g=Q(float(1.1));h=Q(float(ri/Q(r0)));r=h*Q(r0);ro=2*r;delta=ro-r
    k=15*Q(W)/(8*Q(R));x=ro/Q(R);v=Q(W)*x*(15-10*x*x+3*x**4)/8
    d=k*(1-x*x)**2;dd=-4*k*x*(1-x*x)/Q(R);wi=g*h*Q(w0)
    B=[wi,wi,wi,v-2*delta*d/5+delta*delta*dd/20,v-delta*d/5,v]
    db=[5*(b-a)/delta for a,b in zip(B,B[1:])]
    assert min(B)>0 and max(map(abs,db))<Q('2.06') and max(B)/r<Q('.814')
    assert g*Q(float(2.65))*(1+Q('0.130000000001')**2)**2<Q('3.016')
    return r,h,g,B,dict(r_inner=float(r),r_outer=float(ro),fixed_flat_radius=float(h*(Q(r0)-Q(float(.245)))),
        horizontal=float(h),vertical_over_h2=float(g),outer_transition_bernstein=[str(v) for v in B],
        pole_metric=METRIC,inner_template=CONFIG,lower_w=float(min(B)),connector_abs_dwr_upper=2.06,
        connector_abs_w_over_r_upper=.814,template_abs_dwr_scaled_upper=3.016,
        geometry='For r<=ri use the actual selected no-valley R=.295 template scaled by r=h*r_old,w=gamma*h*w_old; then a quintic Bernstein connector with two common w jets to the original R295 regular disk at 2ri. Its exact parameters are fixed before any shooting multiplier.')

def screen(graph,geometry,hh,r,g,H):
    # Separate observable on the actual stored 1152-stage graph. A suffix
    # screen is not a solution of that suffix nor a far-depth replacement.
    mu,ri,wi,ro,wo,ratio,raw,piece=geometry.T
    G=graph['graphs'][:,0];gain=graph['gains'][:,0]
    q=np.ones(1153)
    for i in range(1152):q[i+1]=q[i]/gain[i]
    pi=G*q;m=2
    s=float(hh*g)
    Ci=np.sqrt(12)*mu*pi[1:]/(ri**4*wi**2)-s*s*wi*m*m*ri**3*q[1:]
    Co=np.sqrt(12)*mu*pi[:-1]*ratio/(ro**4*wo**2)-s*s*wo*m*m*ro**3*q[:-1]
    suffix=np.maximum.accumulate(np.maximum(abs(Ci),abs(Co))[::-1])[::-1]
    C=float(H/r**2);rows=[]
    for n in range(360):
        if not math.isfinite(q[n]) or q[n]==0:continue
        factor=C/(float(g)*ro[n]**2*q[n]);maxA=abs(factor)*suffix[n]
        rows.append(dict(initial_stage=n,raw=int(raw[n]),piece=int(piece[n]),r=float(ro[n]),w=float(wo[n]),
            normalized_height=C*ro[n]/(float(g)*wo[n]),maximum_absolute_linear_dA=float(maxA)))
    return dict(original=rows[0],lowest=sorted(rows,key=lambda x:x['maximum_absolute_linear_dA'])[:8],
        scope='Same 1152-boundary finite graph; only a screening diagnostic of hypothetical later cuts. A new truncation would need its own full template, connector, far and nonlinear solve.')

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('work','template','source','tensor','joint','basis'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--floquet',type=Path,help='Checked complete fixed seven-cycle Jacobi design')
    p.add_argument('--annulus',type=Path,help='Accepted nonlinear annulus on that same metric and source height')
    a=p.parse_args();work=a.work.resolve();events=work/'events';events.mkdir();pre=events/'input';pre.mkdir()
    ten,field,basis=[data(o,n,d) for o,n,d in zip((a.tensor,a.joint,a.basis),('tensor.npz','cap-field.npz','cartesian-cap-basis.npz'),EXPECTED)]
    cfgf=data(a.template,'design.json',CONFIG);graphf=data(a.template,'graph.json.gz',GRAPH);geom=data(a.template,'geometry.json',GEOMETRY)
    cfg=native.read(cfgf);port=native.read(graphf.parent/'linear-port.json')
    assert port['graph_sha256']==GRAPH and port['config_sha256']==CONFIG and port['modes']==24 and port['stages']==1152 and port['steps']==2048
    assert cfg['spacing']==2 and cfg['valleyControls']==[0]*160 and cfg['rCut']==R and cfg['wCut']==W
    previous=native.read(data(a.template,'certificate.json'));assert previous['config_sha256']==CONFIG and previous['all_cells_slope_upper']<=.130000000001
    r,h,g,bern,model=shape(cfg['rCut'],cfg['wCut'])
    poly,definition=polynomials(ten,field,basis);assert definition['exact_common_cartesian_twojet']
    x=r/Q(R);allH={m:values(row,x)[0] for (axis,m),row in poly.items() if axis==2 and m}
    H=[float(allH[2*j]) for j in range(1,25)]
    floquet=None
    if a.floquet:
        fdata=data(a.floquet,'linear-whole-field.npz')
        floquet=native.read(fdata.parent/'return.json')
        assert digest(fdata)==floquet['field_sha'] and floquet['template']==CONFIG and floquet['graph']==GRAPH
        assert [floquet[k] for k in ('source_shoulder_tensor','source_disk','source_cartesian_basis')]==EXPECTED
        ri=floquet['config']['ri'];h=Q(float(ri/R));r=h*Q(R)
        model=dict(floquet_field_sha=floquet['field_sha'],fixed_design=floquet['config'],r_inner=float(r),
            represented_jacobi_ri=ri,relative_native_chart_rounding=float(abs(r-Q(ri))/r),
            horizontal=float(h),vertical_over_h2=float(g),pole_metric=METRIC,inner_template=CONFIG,
            geometry='Seven fixed log-periodic cells, two two-jet connectors and original R295 cap. Native inner template uses the displayed binary float scaled coordinates.')
        H=floquet['inner_H']
        if a.annulus:
            ret=data(a.annulus,'return.json');q=native.read(ret)
            field=ret.parent/'full-annulus.npz'
            assert q['accepted'] and q['source']==floquet['field_sha'] and digest(field)==q['full_field']
            with np.load(field) as zz:
                assert np.array_equal(zz['outer_H'],np.array(floquet['q120_boundary_H'])*q['scale'])
                H=zz['inner_H'].tolist()
            assert H==q['audit1024']['inner_H']
            model.update(annulus_state_sha=q['full_field'],annulus_source_return_sha=digest(ret),annulus_outer_scale=q['scale'],
                annulus_inner_slope=q['audit1024']['inner_slope'])
        allH={2*j:Q(z) for j,z in enumerate(H,1)}
    elif a.annulus:raise ValueError('An annulus response requires its fixed seven-cycle design')
    wi=float(g*h*Q(W))
    packed=json.loads(gzip.decompress(graphf.read_bytes()))
    ar={k:np.stack([np.frombuffer(base64.b64decode(row),dtype='<f8') for row in packed[k]]) for k in ('graphs','gains')}
    graph=work/'linear-graph.json';native.dump(graph,{k:v.tolist() for k,v in ar.items()})
    diag=screen(ar,np.array(native.read(geom)),h,r,g,allH[2]);native.dump(pre/'original-and-suffixes.json',diag)
    print('TRUE-M2-LINEAR',json.dumps(diag),flush=True)
    model.update(H=H,unrepresented_H_l1_upper=math.nextafter(float(sum(abs(v) for m,v in allH.items() if m>48)),math.inf),
        physical_w=wi,physical_U2=H[0]/(float(r)*wi),height_tensor_sha=EXPECTED[0],source_cap_sha=EXPECTED[1],
        source_basis_sha=EXPECTED[2],graph=GRAPH,geometry=GEOMETRY,original_angular_modes=48,represented_tail_modes=24,
        requested='The complete first 24 source heights themselves are inputs; the old positive-cap radial derivative is not imposed. Full source multiplier is one; outer 2ri continuation and feedback are separate.')
    if floquet:
        model['requested']='The actual full 24-component supplied inner height at the reported outer-design scale. Its multiplier and the outer boundary homotopy are independent.'
        model['original_angular_modes']=24
    source=work/'actual-binding.json';native.dump(source,model);shutil.copy(source,pre/'actual-binding.json')
    chord=work/'chord-source';ns=work/'native-source';native.instrument(chord/'scripts')
    physical=install_physical(a.source.resolve(),work)
    worker=chord/'scripts/950f-tail-stage-port-v3.mjs';s=worker.read_text()
    import_line=next(row for row in s.splitlines() if 'import {createRecalibrationFactory}' in row)
    s=once(s,import_line,"import {createRecalibrationFactory} from "+json.dumps(physical.as_uri())+";")
    s=once(s,'const physical=createRecalibrationFactory(cfg).assemble();',"""const base=createRecalibrationFactory(cfg).assemble();
const physical=scaledMicroTail(base,cfg.microHorizontal,cfg.microVertical,cfg.microParent);
physical.parameters={...physical.parameters,constructor:'twofold_fixed_oscillatory_microtail_v1'};""")
    s="import {scaledMicroTail} from "+json.dumps((HERE/'threefold_micro_scale.mjs').as_uri())+";\n"+s
    worker.write_text(s)
    assert cfg['projectionFloor']==.01 and cfg['cuspAwareFlow'] is True
    # The original N4 executable limited its accepted profile constants to .05/.1.
    # Bind exactly the physical M2 guard in both ABI and manifest; all formulas
    # continue to read c.floor from the serialized original stage samples.
    ext=work/'original-twofold-native';shutil.copytree(SCRIPTS/'resume_n4_tail/native_extended',ext)
    cpp=ext/'frozen_flow_production.cpp';cpp.write_text(once(cpp.read_text(),'!(c.floor==.1||c.floor==.05)','c.floor!=.01'))
    installer=ext/'prepare_recovered_native.py';installer.write_text(once(installer.read_text(),'projectionFloor=.05','projectionFloor=.01'))
    subprocess.run(['g++','-std=c++17','-O2','-fno-fast-math','-ffp-contract=off','-fexcess-precision=standard','-frounding-math','-DVF_BUILD_MAIN',cpp,'-o',work/'frozen_flow_batch','-lm'],check=True)
    cmd=[sys.executable,ext/'prepare_recovered_native.py','--source-topic',chord,'--dest',ns,
         '--native-cli',work/'frozen_flow_batch','--modes','24','--spacing','2','--quadrature','512','--steps','16','--workers','2']
    subprocess.run(cmd,check=True)
    cfg.update(modes=24,spacing=2,quadrature=512,steps=16,microHorizontal=float(h),microVertical=float(g),microParent=CONFIG,
        solveTolerance=1e-9,chordMaxCorrections=3,maxIterations=12,traceFile=str(work/'worker-trace.jsonl'))
    run=work/'runtime.json';native.dump(run,cfg);manifest=ns/'native-manifest.json';root=ns/'repro/source-root'
    env=dict(os.environ,VISIBLE_FLEX_SOURCE_ROOT=str(root),CLOSING_TAIL_CACHE=str(root/'topics/large-amplitude-twist-flex/scripts'),
        VISIBLE_FLEX_NATIVE_MANIFEST=str(manifest),VISIBLE_FLEX_NATIVE_MANIFEST_SHA256=digest(manifest),VISIBLE_FLEX_NATIVE_RUN_DIR=str(work/'native-fields'),
        VISIBLE_FLEX_SPARSE_PYTHON=sys.executable,VISIBLE_FLEX_SPARSE_LINEAR_HELPER=str(SCRIPTS/'nonlinear_tail/m3_sparse_shooting_deliverable/sparse_shooting_linear.py'),
        M3_FULL_GRAPH=str(graph),M3_FULL_GRAPH_SHA256=digest(graph),M3_FULL_SOURCE=str(source),M3_FULL_EVENTS=str(events))
    for k in ('LD_LIBRARY_PATH','LD_PRELOAD'):env.pop(k,None)
    queue=[2.**-21,2.**-19,2.**-17,2.**-15,2.**-13,2.**-11,2.**-9,2.**-7,2.**-5,2.**-3,.5,1.]
    if floquet:queue=[1.]
    last=0.;sequence=[]
    with subprocess.Popen(['node','--max-old-space-size=9000',ns/'scripts/950f-tail-stage-port-v3.mjs',run],
          env=env,stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True) as proc:
        ready=json.loads(proc.stdout.readline());par=ready['parameters'];cut=ready['cut']
        assert par['constructor']=='twofold_fixed_oscillatory_microtail_v1' and par['spacing']==2 and par['depth']==1152 and par['physicalDepth']==8
        assert abs(cut['radius']/float(r)-1)<5e-13 and abs(cut['backgroundSlope']/wi-1)<5e-13
        assert max(abs(y*float(h)-v)/max(1,abs(v)) for y,v in zip(ready['linearSlope'],port['D'],strict=True))<1e-9
        native.dump(pre/'ready.json',ready);shutil.copy(manifest,pre/'native-manifest.json');native.publish(pre)
        for i in range(1,22):
            if not queue:break
            scale=queue.pop(0);definitive=last==0 or scale==1
            req=dict(height=[z*scale for z in H],jacobian=definitive,audit=definitive)
            proc.stdin.write(json.dumps(req)+'\n');proc.stdin.flush()
            while True:
                response=json.loads(proc.stdout.readline())
                if response.get('event')!='saved_original_iteration':break
                # Keep the original files on every iteration; upload accepted/final
                # and the last nonconverged field without repeatedly copying all 55k rows.
            ok=response.get('converged') is True;folder=events/f'return-{i:03d}';folder.mkdir()
            packet=folder/'packet.json.gz';record=dict(source=model,scale=scale,request=req,response=response)
            packet.write_bytes(gzip.compress(json.dumps(record,allow_nan=False,separators=(',',':')).encode(),mtime=0))
            cp=response.get('checkpoint')
            if ok:
                assert cp['cutHeight']==req['height'] and np.asarray(cp['states']).shape==(1153,48) and np.isfinite(cp['states']).all()
                assert max(response['blocks'].values())==response['residual']<1e-9 and min(response['minA'],response['minD'])>0
                if definitive:assert len(response['heightJetJacobian'])==1776 and np.isfinite(response['heightJetJacobian']).all() and response['audit']['minD']>0
                last=scale
            ret=dict(scale=scale,accepted=ok,norm=response.get('residual'),error=response.get('error',response.get('failed')),
                A=response.get('minA'),D=response.get('minD'),blocks=response.get('blocks'),full_DN=ok and definitive,
                full_H2=H[0],actual_H2=req['height'][0],last_accepted=last,sha256=digest(packet))
            native.dump(folder/'return.json',ret);native.publish(folder);sequence.append(ret)
            if 'adapter scope mismatch' in str(ret['error']).lower() or 'original point-root rules changed' in str(ret['error']):raise RuntimeError(ret['error'])
            print('ACTUAL-SCALED-M2',json.dumps(ret),flush=True)
            if not ok:
                if scale-last<max(2**-29,last*.01):break
                queue[:0]=[(scale+last)/2,scale]
        proc.stdin.write('{"stop":true}\n');proc.stdin.flush();proc.wait(timeout=60)
    native.dump(work/'terminal.json',dict(complete_inner=last==1,full_outer_feedback=False,sequence=sequence))
if __name__=='__main__':main()

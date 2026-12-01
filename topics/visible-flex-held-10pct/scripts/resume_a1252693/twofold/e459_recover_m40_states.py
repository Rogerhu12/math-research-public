"""Verify stored intermediate M40 states against the original equations at their actual physical H, then solve one full shoulder."""
import argparse
import json
from pathlib import Path
import sys
import numpy as np
import shoulder_dirichlet
from shoulder_dirichlet import R,W,read_tail
from shoulder_rim import read_rim,measure
from e459_high_feedback import GEO,TAIL,bits,read,write,sha,require,ring_paths,packet

sys.path[:0]=[str(GEO),str(TAIL)]
from affine_macro_model import specification,metric_key,install_background
from annulus_lobatto import Annulus,Q,fl,SOURCES,assemble,physical,interpolated
from annulus_steer import curv

FIELD='c7df7481f883057121bf8d25b1c221a987a66aee4cd46aba7c715cb1b855a825'
CUT='52e5cac0f2e9e605403382d5faa72716bb5c789f1200ebc7cbc6834835c0b964'
OUTER='08ec20453e758f760a6c17353acc5545c0ebefad42604eb98d7bef9680b57713'
POST='c7b3843c03014e493103f6192c176fc7e670b35119a1ac7640adb33918af7879'
PROGRESS='6e59741471bea049ab1f08d04872ba46f3c5af2cf8ab93ee8e22fb9afb0e717e'
RAW='e80a5e76490d682b7afe8674473657f9ac57c464106d0b8bfcbcdc9170ca60dc'
PP='957b94c42fc2d5007088a523051e41d547805e103cd68cf1d517afc400a6b741'
TOL=2e-9


def peak(x):
    return float(np.max(np.abs(x)))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('ring','post','native','source','out','scratch'):
        p.add_argument('--'+key,type=Path,required=True)
    a=p.parse_args()
    for k in vars(a):setattr(a,k,getattr(a,k).resolve())
    out=a.out;out.mkdir(exist_ok=True,parents=True);a.scratch.mkdir(exist_ok=True,parents=True)
    home=a.post/'calculation';manifest=read(a.post/'manifest.json')
    require(all(sha(a.post/k)==v for k,v in manifest.items()),'Archive manifest mismatch')
    require(sha(home/'handoff.json')==POST and sha(home/'progress.json')==PROGRESS,'Different original solver run')
    h=read(home/'handoff.json');stages=read(home/'progress.json')['stages'];seed=home/h['baseline']['packet'];sm=packet(seed)
    require(sm['raw_sha256']==RAW and sm['quintic_sha256']==PP,'Different original 747-node shoulder')
    rr,base,geom=ring_paths(a.ring);cut=a.native/'jets/boundary.npz';outer=a.native/'outer/outer-dn.npz'
    tail=read_tail(outer);deep=read(cut.with_name('return.json'));g=read(geom);m=40;k=2*m+1
    require(sha(base)==FIELD and sha(cut)==CUT and sha(outer)==OUTER and tail['verified_deep'] and deep['verified']
            and tail['field'].item()==deep['field']==FIELD and tail['inner_boundary'].item()==deep['boundary_sha256']==CUT
            and max(deep['root_blocks'].values())<1e-9 and rr['modes']==40 and rr['angles']==400,'Mismatched true input')
    with np.load(base) as z,np.load(cut) as b:
        H=z['Hphysical'];t=z['x'];initial=np.c_[z['y'].T,z['dy'].T];coef=z['coefficients'];scale=float(z['scale'])
        base_field=str(z['base_field'].item()) if 'base_field' in z else FIELD
        U0,P0,J0=(b[key] for key in ('U','P','J'))
        require(bits(H)==bits(tail['physical_H'])==bits(sm['imposed_height']) and bits(U0)==bits(initial[0,:m])
                and b['source_field'].item()==FIELD and b['geometry'].item()==sm['annular_metric']==rr['metric']==metric_key(g)
                and g==specification(g['log_bernstein'],coef) and list(SOURCES)==rr['source_sha256'],'Different frozen metric or trace')
    fl.RO=Q('.00001');grid=fl.numerical([(Q(lo),Q(hi),list(map(Q,c))) for lo,hi,c in g['log_bernstein']])
    def model(height,angles):
        md=Annulus(grid,height.copy(),np.zeros(m),angles);install_background(md,coef)
        md.U0,md.P0,md.J0=U0,P0,J0
        return md
    original=model(H,rr['angles']);F0,domain0=assemble(original,t,initial,1.)
    require(domain0>0 and peak(F0)<3e-9,'Original unchanged physical seed failed')
    report=[];accepted=[]
    for i,tr in enumerate(h['trials']):
        label='trial-%03d'%i;phase=stages[label+'-ring'];attempt=home/phase['directory'];hist=read(attempt/'attempts.json')
        latest=attempt/'latest-homotopy.npz';target=home/(label+'.json');f1=read(target)
        require(not tr['ring_returned'] and sha(target)==tr['target'] and f1['metric']==rr['metric'],'Original target changed')
        good=[v for v in hist if v['success']]
        entry=dict(original_attempt=sha(attempt/'attempts.json'),original_target=sha(target),alpha=tr['fraction'],returned_final_target=False)
        report.append(entry)
        if not good or not latest.is_file():
            entry.update(accepted=False,status='No stored converged offset state');continue
        tau=float(good[-1]['fraction']);h1=np.array([float.fromhex(v) for v in f1['target_height_hex']])
        Htau=H+tau*(h1-H)
        with np.load(latest) as v:
            require(float(v['fraction'])==tau and v['metric'].item()==rr['metric'] and bits(v['x'])==bits(t),'Different paid homotopy checkpoint')
            y,dv=v['y'].T,v['dy'].T;Y=np.c_[y,dv]
        md=model(h1,rr['angles']);f1base,_=assemble(md,t,initial,1.);f1live,_=assemble(md,t,Y,1.)
        offset=f1live-(1-tau)*f1base
        md.H=Htau.copy();actual,dom=assemble(md,t,Y,1.)
        identity=peak(actual-offset-(1-tau)*F0);rows=actual.reshape(len(t),2*k)
        require(identity<2e-12 and abs(peak(offset)-good[-1]['homotopy_residual'][-1])<2e-11,'Literal homotopy replay failed')
        valid=bool(dom>0 and peak(actual)<TOL)
        entry.update(checkpoint=sha(latest),tau=tau,alpha_times_tau=tau*tr['fraction'],offset_rows=peak(offset),
                     unchanged_baseline_rows=peak(F0),full_original_rows=peak(actual),node_rows=peak(rows[:,:k]),
                     midpoint_rows=peak(rows[:-1,k:]),outer_rows=peak(rows[-1,k:k+m]),inner_rows=peak(rows[-1,k+m:]),
                     affine_identity_roundoff=identity,minD=dom,accepted=valid,actual_inner_U_change=peak(y[0,:m]-U0))
        if not valid:continue
        folder=out/('ring-%03d'%i);folder.mkdir(exist_ok=True)
        ck=model(Htau,2*rr['angles']);checks=[]
        for frac in (0.,.25,.5,.75,1.):
            yt,vt=interpolated(y,dv,np.diff(t),frac);fv,dc=physical(ck,t[:-1]+frac*np.diff(t),yt,vt)
            checks.append(dict(radial_fraction=frac,projected=peak(fv),S=float(dc[0]),D=float(dc[1]),raw=float(dc[2]),physical_Darboux=float(dc[3])))
        K,S=curv(t,Y,m,md.background(t),257);A=md.background(t[-1:])[2][0]
        slope=W*y[-1,m:];second=W/R*(dv[-1,m:]+A*y[-1,m:])
        require(np.isfinite(np.r_[slope,second]).all() and abs(W*A/R)<1e-13,'Changed outside metric jet')
        doc=dict(metric=rr['metric'],target_height_hex=list(map(float.hex,map(float,Htau))),fixed_peak_hex=float(sm['peak']).hex(),
                 fixed_turn_caps_hex=list(map(float.hex,map(float,sm['turn_caps']))),base=FIELD,original_target=sha(target),checkpoint=sha(latest),tau=tau)
        target_file=folder/'actual-H.json';write(target_file,doc)
        f=folder/'field-000.npz';geo=folder/'geometry-000.json';geo.write_bytes(geom.read_bytes())
        np.savez_compressed(f,x=t,y=y.T,dy=dv.T,Hphysical=Htau,slope=slope,second=second,R=R,W=W,geometry=rr['metric'],
                            coefficients=coef,scale=scale,fraction=1.,base_field=base_field)
        rim=dict(kind='full absolute H recovered from an actual accepted residual-homotopy checkpoint',source=sha(target_file),
                 fixed_peak_hex=doc['fixed_peak_hex'],fixed_turn_caps_hex=doc['fixed_turn_caps_hex'],
                 fixed_reference_shoulder_raw=RAW,fixed_reference_shoulder_physical=PP)
        row=dict(rr,accepted=True,field=f.name,field_sha256=sha(f),geometry=geo.name,geometry_file_sha256=sha(geo),source_field_sha256=FIELD,
                 target_sha256=sha(target_file),target_height_hex=doc['target_height_hex'],rim=rim,original_node_mid_boundary_residual=peak(actual),
                 anchor_field_sha256=FIELD,native_boundary_sha256=CUT,nonlinear_deep_at_this_field=False,
                 native_model='full affine response at named nonlinear anchor',homotopy_points=[],checks=checks,minS=float(np.min(S)),
                 sampled_local_principal=float(np.max(K)),recovered_offset_state=sha(latest),recovered_tau=tau,
                 original_attempt_sha256=entry['original_attempt'],used_original_ring_Newton_iterations=0)
        write(folder/'history.json',[row]);write(folder/'final.json',row)
        entry.update(field=sha(f),height=sha(target_file),sampled_local_principal=row['sampled_local_principal'],sampled_S=row['minS'])
        accepted.append((entry['alpha_times_tau'],folder))
    write(out/'recovery.json',report)
    print('RECOVERED_OLD_RING_STATES',json.dumps(report),flush=True)
    if not accepted:
        write(out/'handoff.json',dict(status='No signed intermediate field passed the 2e-9 original physical equation gate',recovery=sha(out/'recovery.json')));return
    _,folder=max(accepted,key=lambda q:q[0])
    row,f,geo=ring_paths(folder)
    with np.load(f) as z:
        trace=dict(physical_H=z['Hphysical'],slope=z['slope'],second=z['second'],field=np.array(sha(f)),metric=np.array(rr['metric']),angles=2*np.arange(1,m+1))
        deltaU=peak(z['y'][:m,0]-U0)
    def verified_trace(field,geometry,history):
        require(field==f and geometry==geo and history==folder/'history.json','Changed verified physical rim')
        return trace
    sh=out/'actual-shoulder';cur=sh/'dirichlet-001'
    shoulder_dirichlet.read_design=verified_trace
    sys.argv=['shoulder_dirichlet.py','--source',str(a.source),'--packet',str(seed),'--design-field',str(f),'--design-geometry',str(geo),
              '--design-history',str(folder/'history.json'),'--out',str(sh),'--tol','2e-8','--steps','1','--warm-stride','3',
              '--max-nodes','4000','--paged-storage',str(a.scratch/'shoulder-factor')]
    shoulder_dirichlet.main()
    result=packet(cur)
    require(result['specification_sha256']==sha(f) and result['parent']==RAW and bits(result['imposed_height'])==bits(trace['physical_H'])
            and result['peak']==sm['peak'] and result['turn_caps']==sm['turn_caps'] and result['meridian_length']==sm['meridian_length'],
            'Changed real shoulder, H, or frozen meridian')
    result.update(angular_source_field=sha(f),angular_geometry_file=sha(geo));write(cur/'summary.json',result)
    _,rim=read_rim(a.source,cur,trace,4096);joint=measure(trace,rim)
    diff=np.asarray(result['physical_slope'])-trace['slope'];d2=np.asarray(result['physical_second'])-trace['second']
    score=peak(diff[1:]);before=h['baseline']['nonconstant_slope_max']
    joint.update(field=sha(f),raw=result['raw_sha256'],physical=result['quintic_sha256'],metric=rr['metric'],order=m,G=result['axis_support_gap'],
                 deep_at_current_U=False,source_native_cut=CUT,normalized_inner_input_change=deltaU,
                 actual_slope_coefficients=diff.tolist(),actual_second_coefficients=d2.tolist())
    jp=sh/'angular-joint.json';write(jp,joint)
    chosen=dict(ring=str(folder.relative_to(out)),field=f.name,field_sha256=sha(f),geometry=geo.name,geometry_sha256=sha(geo),
                history_sha256=sha(folder/'history.json'),packet=str(cur.relative_to(out)),raw_sha256=result['raw_sha256'],
                physical_sha256=result['quintic_sha256'],joint_sha256=sha(jp),target_height_hex=row['target_height_hex'],
                native_at_current_U=False,nonconstant_slope_max=score,G=result['axis_support_gap'],actual_4096=joint)
    answer=dict(status='Actual recovered ring and full physical shoulder returned',order=m,metric=rr['metric'],
                recovery_sha256=sha(out/'recovery.json'),previous_nonconstant=before,strict_decrease=score<before,previous_G=sm['axis_support_gap'],
                trial=dict(strict_decrease=score<before,previous=before,nonconstant_slope_max=score,
                           physical_slope_gap=joint['slope_gap'],physical_second_gap=joint['second_gap'],
                           actual_G_change=result['axis_support_gap']-sm['axis_support_gap']))
    answer['selected' if score<before else 'measured_pair']=chosen
    write(out/'handoff.json',answer)
    print('ACTUAL_RECOVERED_PAIR',json.dumps(answer),flush=True)


if __name__=='__main__':main()

"""Evaluate the original 977 annulus and prescribed-height shoulder at jointly changed fixed metric/trace candidates."""
import argparse
import json
import os
from pathlib import Path
import sys

import numpy as np

from affine_macro_model import BASE,install_background,metric_key,specification
from annulus_lobatto import Annulus,Q,R,W,fl,assemble,interpolated
from run_angular_refinement import digest,read,write,run
from radial977_joint_design import FIELD,REF,METRIC,CUT,OUTER,SH,PHYS,SHJ,PACK,magnitudes

HERE=Path(__file__).resolve().parent
TWO=HERE.parent/'twofold'
sys.path.insert(0,str(TWO))


def unique_file(folder,name,token):
    matches=sorted(p for p in folder.rglob(name) if digest(p)==token)
    if not matches:raise FileNotFoundError(f'{folder}/{name} at {token}')
    return matches[0]


def source_shoulder(r):
    archive=r/'old-shoulder';seed=unique_file(archive,'state.npz',SH).parent
    meta=read(seed/'summary.json');port=seed.parent/'regular-port-48.json'
    if port.is_file() and digest(port)==meta['port_file_sha256']:
        return seed
    actual_port=unique_file(archive,'regular-port-48.json',meta['port_file_sha256'])
    root=r/'joint-registered-seed';root.mkdir(exist_ok=True);registered=root/'seed';registered.mkdir(exist_ok=True)
    links=[(root/'regular-port-48.json',actual_port),*((registered/p.name,p) for p in seed.iterdir() if p.is_file())]
    for dest,source in links:
        if dest.is_symlink():
            assert dest.resolve()==source.resolve()
        else:
            dest.symlink_to(source.resolve())
    assert digest(registered/'state.npz')==SH and digest(registered/'physical.npz')==PHYS
    return registered


def actual_shape(md,t,y,v):
    m=md.M;B=md.co;T=md.dt;U=md.dtt
    lowS=np.inf;lowD=np.inf;highK=0.
    for frac in (0.,.25,.5,.75,1.):
        yy,vv=interpolated(y,v,np.diff(t),frac);xx=t[:-1]+frac*np.diff(t)
        for j in range(0,len(xx),24):
            sl=slice(j,j+24);r,w,A=md.background(xx[sl]);w=w[:,None];a=w/r[:,None];e=1+w*w;A=A[:,None]
            u=yy[sl,:m]@T[1:];utt=yy[sl,:m]@U[1:];p=yy[sl,m:]@B;b=yy[sl,m:]@T-u;vp=vv[sl,m:]@B
            S=1+p+e*utt;D=1-w*w*((1+p)**2/e+u*u)
            if np.min(D)<=0:return dict(minS=float(np.min(S)),minD=float(np.min(D)),maxK=None)
            X=a/e*(vp+A*(1+p)/e)/np.sqrt(D);Y=a*b/np.sqrt(e*D);Z=a*((1+p)/e+utt)/np.sqrt(D)
            K=(abs(X+Z)+np.hypot(X-Z,2*Y))/2;lowS=min(lowS,float(S.min()));lowD=min(lowD,float(D.min()));highK=max(highK,float(K.max()))
    return dict(minS=lowS,minD=lowD,maxK=highK,angles=md.co.shape[1],radial_fractions=[0,.25,.5,.75,1.],scope='Actual field samples; continuous geometry needs its own same-field proof.')


def trace_at(field,geo,cut,baseline):
    row=next(v for v in read(field.parent/'history.json') if v['accepted'] and v['field_sha256']==digest(field))
    with np.load(field) as z,np.load(cut) as bb,np.load(baseline) as old:
        H=z['Hphysical'];c=z['coefficients'];t=z['x'];y=z['y'].T;v=z['dy'].T
        g=read(geo);key=metric_key(g);m=len(H)
        assert m==32 and z['base_field'].item()==REF and g==specification(g['log_bernstein'],c)
        assert key==z['geometry'].item()==row['metric'] and row['geometry_file_sha256']==digest(geo)
        assert row['native_boundary_sha256']==CUT==digest(cut) and row['anchor_field_sha256']==FIELD==digest(baseline)
        assert bb['source_field'].item()==FIELD and bb['geometry'].item()==METRIC and np.array_equal(bb['U'],old['y'][:m,0])
        assert np.array_equal(t,old['x']) and len(t)==977 and row['angles']==264 and row['radial_nodes']==977
        assert row['target_height_hex']==[float(i).hex() for i in H] and row['coefficients_hex']==[float(i).hex() for i in c]
        fl.RO=Q(1,100000);grid=fl.numerical([(Q(l),Q(h),list(map(Q,b))) for l,h,b in g['log_bernstein']])
        md=Annulus(grid,H.copy(),np.zeros(m),264);install_background(md,c);md.U0,md.P0,md.J0=bb['U'],bb['P'],bb['J']
        eq,dom=assemble(md,t,np.c_[y,v],1.);err=float(np.max(abs(eq)));assert dom>0 and err<3e-9
        new=Annulus(grid,H.copy(),np.zeros(m),528);install_background(new,c)
        shape=actual_shape(new,t,y,v)
        A=md.background(t[-1:])[2][0];slope=W*y[-1,m:];second=(W/R)*(v[-1,m:]+A*y[-1,m:])
        assert abs(W*A/R)<1e-13 and np.array_equal(slope,z['slope']) and np.max(abs(second-z['second']))<1e-13
        return dict(physical_H=H,metric=np.array(key),field=np.array(digest(field)),slope=slope,second=second,angles=2*np.arange(1,m+1)),dict(
            field=digest(field),geometry=digest(geo),metric=key,source_cut=CUT,normalized_U_difference=float(np.max(abs(y[0,:m]-md.U0))),
            actual_original_rows=err,actual_domain=float(dom),sampled_shape=shape,changed_U_is_fresh_native=bool(np.array_equal(y[0,:m],md.U0) and key==METRIC))


def shoulder_once(r,trial,field,geo,seed,baseline,cut):
    import shoulder_dirichlet
    from shoulder_rim import read_rim,measure
    sh=read(seed/'summary.json')
    assert sh['fixed'] and sh['solver_success'] and digest(seed/'state.npz')==sh['raw_sha256']==SH and digest(seed/'physical.npz')==PHYS
    trace,record=trace_at(field,geo,cut,baseline);seedg=trace['metric'].item()
    def verified(f,g,h):
        assert f==field and g==geo and h==field.parent/'history.json'
        return trace
    shoulder_dirichlet.read_design=verified
    output=trial/'shoulder';packet=output/'dirichlet-001'
    if not (packet/'summary.json').exists():
        sys.argv=['shoulder_dirichlet.py','--source',str(r/'native-shoulder/bundle/topics/visible-flexible-closed-surface'),'--packet',str(seed),
                  '--design-field',str(field),'--design-geometry',str(geo),'--design-history',str(field.parent/'history.json'),'--out',str(output),
                  '--steps','1','--tol','2e-8','--warm-stride','3','--max-nodes','4000','--paged-storage',str(r/'joint-factors'/trial.name)]
        shoulder_dirichlet.main()
    n=read(packet/'summary.json')
    assert n['solver_success'] and n['fixed'] and n['parent']==SH and n['peak']==sh['peak'] and n['turn_caps']==sh['turn_caps']
    assert n['meridian_length']==sh['meridian_length']
    assert n['annular_metric']==seedg and n['specification_sha256']==digest(field) and np.array_equal(n['imposed_height'],trace['physical_H'])
    assert n['raw_sha256']==digest(packet/'state.npz') and n['quintic_sha256']==digest(packet/'physical.npz')
    n.update(angular_source_field=digest(field),angular_geometry_file=digest(geo))
    write(packet/'summary.json',n)
    source=r/'native-shoulder/bundle/topics/visible-flexible-closed-surface'
    _,rim=read_rim(source,packet,trace,4096);j=measure(trace,rim)
    ds=np.asarray(n['physical_slope'])-trace['slope'];db=np.asarray(n['physical_second'])-trace['second']
    vv=np.r_[ds[1:],db[1:],ds[0],db[0],np.zeros(32)];L=np.cos(np.linspace(0,np.pi/2,513)[:,None]*2*np.arange(1,33))
    record.update(raw=n['raw_sha256'],physical=n['quintic_sha256'],fixed_peak=n['peak'],turn_caps=n['turn_caps'],meridian_length=n['meridian_length'],angular_source_field=n['angular_source_field'],angular_geometry_file=n['angular_geometry_file'],G=n['axis_support_gap'],
                 actual_coefficients=magnitudes(vv,L,32),slope_coefficient_gap=ds.tolist(),second_coefficient_gap=db.tolist(),actual_4096=j)
    write(trial/'measured.json',record)
    print('TRUE_JOINT_977_PAIR',json.dumps({k:v for k,v in record.items() if k not in ('slope_coefficient_gap','second_coefficient_gap','actual_4096')}),flush=True)


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--root',type=Path,required=True);p.add_argument('--one-shoulder',type=Path)
    p.add_argument('--field',type=Path);p.add_argument('--geometry',type=Path);a=p.parse_args();r=a.root.resolve()
    out=r/'joint-977-return';out.mkdir(exist_ok=True)
    f=unique_file(r/'fine','field-000.npz',FIELD);old=r/'reference/replay/field-021.npz';assert digest(old)==REF
    cut=r/'true-cap/radial-native/independent-cut/boundary.npz';assert digest(cut)==CUT
    seed=source_shoulder(r)
    if a.one_shoulder:
        shoulder_once(r,a.one_shoulder.resolve(),a.field.resolve(),a.geometry.resolve(),seed,f,cut);return
    plan=r/'design/joint-design';design=read(plan/'design.json');assert design['field']==FIELD and design['columns']==PACK
    if not design['linear_decrease']:
        write(out/'handoff.json',dict(selected=None,reason='No guarded linear decrease at this original point'));return
    target=plan/'target.json';spec=read(target);assert digest(target)==design['target_sha256'] and spec['source_macro_columns']==PACK
    baseg=r/'reference/replay/geometry-021.json';port=r/'reference/port32/linear-port.json'
    ring=out/'annuli';args=['timeout','--signal=TERM','--kill-after=30s','195m',sys.executable,'-u',HERE/'affine_macro_solve.py','--field',old,'--geometry',baseg,'--port',port,'--restart',f,'--anchor-field',f,
        '--boundary',cut,'--target',target,'--out',ring,'--node-nullspace','--check-linear','--angles',264,'--tol',2e-9,
        '--step','.25','--min-step',1/4096,'--iterations',12,'--max-attempts',55]
    code=run(args,r)
    earned=read(ring/'history.json') if (ring/'history.json').exists() else []
    earned=[z for z in earned if z['accepted'] and z['fraction']>0]
    handoff=dict(source_977=FIELD,source_cut=CUT,source_outer=OUTER,original_design=digest(target),ring_exit=code,
                 earned_ring_fractions=[z['fraction'] for z in earned],evaluated=[],selected=None)
    write(out/'handoff.json',handoff)
    if not earned:return
    assert run([sys.executable,'-u',TWO/'restore_sources.py','--repo',os.environ['GITHUB_WORKSPACE'],'--out',r/'native-shoulder'],r)==0
    # The full-circle baseline is re-read from the unchanged actual shoulder without solving it again.
    from shoulder_rim import read_rim,measure
    native_outer=r/'true-cap/radial-native/outer/outer-dn.npz';assert digest(native_outer)==OUTER
    with np.load(native_outer) as z:
        original_trace={k:z[k].copy() for k in ('physical_H','slope','second','angles','field','metric')}
    _,rim=read_rim(r/'native-shoulder/bundle/topics/visible-flexible-closed-surface',seed,original_trace,4096)
    benchmark=measure(original_trace,rim)
    handoff['baseline_4096']=dict(slope_gap=benchmark['slope_gap'],second_gap=benchmark['second_gap'])
    # Use distinct true accepted fields; the last is evaluated first even if the intended full step stopped along the way.
    choices=[]
    for desired in (earned[-1]['fraction'],.45*earned[-1]['fraction'],.18*earned[-1]['fraction']):
        row=min(earned,key=lambda z:abs(z['fraction']-desired))
        if row not in choices:choices.append(row)
    best=1.;alpha=np.array([float.fromhex(v) for v in spec['coefficients_hex']]);H=np.array([float.fromhex(v) for v in spec['target_height_hex']])
    with np.load(f) as z:C0=z['coefficients'];H0=z['Hphysical']
    for k,row in enumerate(choices):
        fi=ring/row['field'];geo=ring/row['geometry'];frac=row['fraction'];trial=out/f'trial-{k:02d}';trial.mkdir()
        with np.load(fi) as z:
            ct=alpha if frac==1 else C0+frac*(alpha-C0);ht=H if frac==1 else H0+frac*(H-H0)
            assert np.array_equal(z['coefficients'],ct) and np.array_equal(z['Hphysical'],ht)
        assert row['target_sha256']==digest(target)
        command=[sys.executable,'-u',Path(__file__).resolve(),'--root',r,'--one-shoulder',trial,'--field',fi,'--geometry',geo]
        rv=run(command,r);item=dict(fraction=frac,field=digest(fi),geometry=digest(geo),metric=row['metric'],shoulder_exit=rv)
        if (trial/'measured.json').exists():
            ms=read(trial/'measured.json');actual=ms['actual_coefficients'];original=design['original']
            score=max(actual[g][k]/original[g][k] for g in ('slope','second') for k in ('sampled_all_angle_max','maximum_nonconstant_coefficient'))
            a4096=ms['actual_4096'];shape=ms['sampled_shape']
            score=max(score,a4096['slope_gap']/benchmark['slope_gap'],a4096['second_gap']/benchmark['second_gap'])
            item.update(actual_objective_ratio=score,actual_G=ms['G'],slope_gap=a4096['slope_gap'],second_gap=a4096['second_gap'],sampled_shape=shape,measured=digest(trial/'measured.json'))
            if score<best and shape['maxK'] is not None and shape['maxK']<=3.35 and shape['minS']>0 and ms['G']>=design['Gmin']:
                best=score;handoff['selected']=dict(**item,packet=str((trial/'shoulder/dirichlet-001').relative_to(out)),raw=ms['raw'],physical=ms['physical'],
                    ring='annuli',field_file=fi.name,geometry_file=geo.name,changed_U_is_fresh_native=ms['changed_U_is_fresh_native'])
        handoff['evaluated'].append(item);write(out/'handoff.json',handoff)
    print('ACTUAL_JOINT_977_HANDOFF',json.dumps(handoff),flush=True)


if __name__=='__main__':main()

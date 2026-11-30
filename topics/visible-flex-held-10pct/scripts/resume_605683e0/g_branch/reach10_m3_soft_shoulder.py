"""Continue the actual G=.022277 regular-disk state into an area-preserving softer outward shoulder."""
import argparse
import json
import subprocess
import sys
from fractions import Fraction as Q
from pathlib import Path
import numpy as np

import reach10_m3_native_dn as dn
from reach10_m3_disk_continue import sources,make_model,execute,provider,HERE,SCRIPTS,CONFIG,METRIC_SHA
from reach10_m3_closed_one import prefix_arrays,audit,rings,load_physical

G=.022277467425613054
BASE=HERE/'reach10-m3-profile.json'


def physical_profile(level):
    if not 1024<=level<=1408:raise ValueError('Unrecognized outward stroke range')
    old=dn.read(BASE);L=Q(level,1024);rows=[]
    for left,right,width in old['multistage_flat']['up']:
        a,b,h=map(Q,(left,right,width));c,d,k=a/L,b/L,h*L
        if k*(c+d)!=h*(a+b):raise ValueError('The original radial increment differs')
        rows.append(list(map(str,(c,d,k))))
    old['multistage_flat']['up']=rows
    return old


def breaks(flow):
    a=np.unique(np.r_[0.,flow.breaks,flow.end])
    return np.r_[a[:-1][np.diff(a)>1e-12],a[-1]]


def options(files,prior):
    cmd=prior['command']
    z=[v for k,x in files.items() for v in ('--'+k,str(x))]
    for k in ('amplitude','warp-reference','modes','angular','bc-tol','physical-bc-tol'):
        z+=['--'+k,cmd[cmd.index('--'+k)+1]]
    return z


def geometry(model,sol):
    flow,s,C,z=prefix_arrays(model,sol,512)
    pre=(s,*C)
    report=audit(pre,lambda v:(1.,float(flow.profile(np.array([v]))[0][0])),384,[0.,0.],1)
    pts=rings(pre,np.linspace(s[0],s[-1],145),192).reshape(-1,3)
    diameter_ball=float(2*np.linalg.norm(pts,axis=1).max())
    return dict(prefix=report,origin_ball_diameter_sample=diameter_ball,
        sampled_K_times_ball_diameter=report['max_principal_curvature']*diameter_ball,
        radial_knots=len(s),cut_vertical=z,scope='Sampled finite prefix only; no complete reach certification')


def one(a):
    work=a.work;work.mkdir();events=work/'events';events.mkdir()
    joint=a.joint;disk=a.disk
    acc,prior,dr=sources(joint,disk)
    if (acc['G']!=G or prior['raw_return']['core_summary']['gauge_current']!=G or dr['disk_modes']!=64
            or dr['disk_radial']!=44 or dn.hashfile(BASE)!='7f54c415fd4ef49004d437fb5e9431f32794764f811b3cddd1d6ac1877e94720'):
        raise ValueError('Expected the actual full dense threefold physical design')
    if a.prior==1024:
        if prior['raw_return']['sha256']!='7cc6e08ad0c560ab023264de49885d6be66b64911b46b84408d30de7f172fe3d':
            raise ValueError('Different original G022 anchor')
    elif acc['source']['outward_length_ratio']!=str(Q(a.prior,1024)):
        raise ValueError('Different predecessor shoulder')
    # Compare rational rows numerically as Fractions because the canonical source
    # strings are intentionally left unreduced on the originally published input.
    before=physical_profile(a.prior);oldcfg=dn.read(joint/BASE.name)
    rows=lambda cfg:[[Q(v) for v in row] for row in cfg['multistage_flat']['up']]
    if rows(before)!=rows(oldcfg):raise ValueError('Physical predecessor stroke differs')
    profile=work/BASE.name;newcfg=physical_profile(a.level);dn.dump(profile,newcfg)
    oldfiles={'source-topic':a.physics/'multistage-source',
        'short-bridge':a.physics/'runtime-source/bundle/topics/visible-flex-larger-amplitude/computations/root_short_bridge.py',
        'profile':joint/BASE.name,'chart':joint/'resonant-reference-chart.json','port':joint/'regular-port.json',
        'core-module':SCRIPTS/'resume_f9f458c8_gauge/material_support_factory.py','core-config':joint/'core.json'}
    old=make_model(options(oldfiles,prior));oldsol=load_physical(joint/'physical.npz')
    raw=joint/prior['raw_return']['file']
    with np.load(raw,allow_pickle=False) as v:x,y,p,scales=[v[k].copy() for k in ('x','y','p','pscale')]
    old.initial(p);ob=breaks(old.flow(p[0]));newfiles=dict(oldfiles,profile=profile)
    cut=dn.read(oldfiles['port']);cut['cut']=dict(cut['cut'],_prefix_bridge=newcfg['prefix_bridge'])
    cut['_sha256']=dn.hashfile(oldfiles['port'])
    model=type(old)(newcfg,cut,prior['gauge_q'],prior['modes'],prior['angular'],False,prior['warp_reference'])
    model.bcweights=old.bcweights.copy();inlet=model.initial(p).copy();nb=breaks(model.flow(p[0]))
    if (len(nb)!=len(ob) or not np.array_equal(model.pscale,scales)
            or not np.array_equal(old._core.coefficients,model._core.coefficients)):
        raise ValueError('Different physical knot type, control scale or initial support')
    s=model.chart(x,p[0])[0];mapped=np.interp(s,nb,ob)
    warm=oldsol.sol(mapped);warm[:,0]=inlet;warm[:,-1]=y[:,-1]
    tag=events/'initializer';tag.mkdir();pfile=tag/'initial.npz'
    np.savez_compressed(pfile,x=x,y=warm,p=p,pscale=scales)
    H=(model.bridge.sigma*model.q*warm[model.iz:,-1]).tolist()
    src=dict(G=G,height=H,prior_physical_height=acc['height'],predecessor_full_raw=dn.hashfile(raw),
        predecessor_disk=dr['state_sha256'],new_cap_metric_sha256=METRIC_SHA,
        prior_outward_ratio=str(Q(a.prior,1024)),outward_length_ratio=str(Q(a.level,1024)),
        profile_sha256=dn.hashfile(profile),exact_reference_radial_increments_retained=True,
        delta_is_solved=True,fixed_metric_refinement=False)
    dn.dump(tag/'return.json',dict(source=src,initializer_sha256=dn.hashfile(pfile),accepted=False))
    (tag/profile.name).hardlink_to(profile);dn.publish(tag)
    Disk=provider(disk/'state.npz',src,events,parent_sha=dr['state_sha256'],disk_modes=64,radial=44,parent_shape=(65,44))
    # Reuse the genuine physical affine center if the material heights are literally identical.
    if H==acc['height']:
        with np.load(disk/'state.npz') as v:prev=v['b'].copy()
        import gzip
        path=disk/'packet.json.gz';saved=json.loads(gzip.decompress(path.read_bytes()))
        if saved['request']!=dict(height=H,jacobian=True,audit=True):raise ValueError('Different genuine initial disk')
        class Same(Disk):
            def __init__(self,*args,**kwargs):
                super().__init__(*args,**kwargs)
                self.calls=1;self.key=np.array(H);self.previous=prev;self.value=saved['response']
                self.record_prefix.with_name(self.record_prefix.name+'_0001.json.gz').hardlink_to(path)
                ev=events/'disk-0001-restored';ev.mkdir()
                for f in (path,disk/'state.npz',disk/'return.json'):(ev/f.name).hardlink_to(f)
                dn.publish(ev)
        Disk=Same
    field=work/'prefix';newfiles.update({'raw-restart':pfile,'tail-config':CONFIG,'outdir':field})
    try:execute(dict(prior,physical_profile=newcfg),newfiles,field,Disk,events,src,disk/'state.npz',oldfiles['port'])
    except Exception as exc:
        if (field/'run.json').is_file():
            fail=events/'original-failure';fail.mkdir();rec=dn.read(field/'run.json')
            for f in (field/'run.json',*field.glob('inner-*.npz'),*field.glob('inner-*.json')):
                (fail/f.name).hardlink_to(f)
            dn.dump(fail/'return.json',dict(source=src,error=repr(exc),solver=rec.get('error'),
                    raw=rec.get('raw_return'),actual_boundary=rec.get('actual_outer_checks')));dn.publish(fail)
        raise
    result=events/'joint-design';new=dn.read(result/'run.json');accept=dn.read(result/'return.json')
    if not accept['finite_prefix_and_disk_BC_pass'] or new['raw_return']['core_summary']['gauge_current']!=G:
        raise ValueError('Different real fixed-support acceptance')
    sol=load_physical(result/'physical.npz');model.initial(sol.p)
    geom=geometry(model,sol);ret=events/'measured-shoulder';ret.mkdir()
    dn.dump(ret/'return.json',dict(G=G,ratio=src['outward_length_ratio'],frozen_delta=new['frozen_profile']['delta'],
        true_RMS=new['raw_return']['rms'],actual_field=new['physical_sha256'],source=src,geometry=geom))
    dn.publish(ret)
    print(json.dumps(dict(event='accepted_full_soft_shoulder',G=G,L=src['outward_length_ratio'],
        delta=new['frozen_profile']['delta'],rms=new['raw_return']['rms'],metric=new['prefix_audit']['metric_l1'],
        full_disk=accept['cap_audit']['full_Darboux'],**geom)),flush=True)


def stages(a):
    a.work.mkdir();joint=dn.unique(a.joint,'run.json').parent;disk=dn.unique(a.disk,'state.npz').parent
    current=1024;step=16
    for i in range(55):
        target=min(1408,current+step);stage=a.work/f'stage-{i:03d}'
        r=subprocess.run([sys.executable,'-u',__file__,'--single','--joint',str(joint),'--disk',str(disk),
                          '--physics',str(a.physics),'--work',str(stage),'--prior',str(current),'--level',str(target)])
        if r.returncode:
            if not (stage/'prefix/run.json').is_file():raise RuntimeError('Incomplete physical setup')
            step//=2
            if not step:raise RuntimeError('Smallest shoulder design step failed its original equations')
            continue
        j=stage/'events/joint-design';rec=dn.read(j/'run.json');sha=dn.hashfile(j/rec['tail_seam']['tail_record'])
        matches=[p.parent for p in (stage/'events').glob('disk-*/return.json') if dn.read(p)['packet_sha256']==sha]
        if len(matches)!=1:raise ValueError('No unique genuine matched dense disk')
        sources(j,matches[0])
        meas=dn.read(stage/'events/measured-shoulder/return.json')
        if meas['geometry']['sampled_K_times_ball_diameter']<9.5 or target==1408:return
        current,joint,disk=target,j,matches[0];step=min(64,max(step+1,3*step//2))


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('joint','disk','physics','work'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--single',action='store_true');p.add_argument('--prior',type=int);p.add_argument('--level',type=int)
    a=p.parse_args();one(a) if a.single else stages(a)

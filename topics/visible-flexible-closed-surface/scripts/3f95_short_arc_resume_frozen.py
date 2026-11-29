#!/usr/bin/env python3
"""Resume the exact 65eafe end-anchored target from an identified original checkpoint.

With --legacy-scripts, replay the pinned two-coordinate design only through its
selected 48/22 checkpoint. The fine physical donor, earlier-cap proof and screen
are supplied by the enclosing run. No arrays are uploaded.
"""
import argparse
import importlib.util
from pathlib import Path
import sys
import tempfile


HERE=Path(__file__).resolve().parent
OLD='f920c3fee5dde4d507789152d287bd520b89de10'
TARGET='65eafe1e0bb0d1049422a0219ba2fba53a950d412f4b20541a958663e8877b48'
PACKET='6efb8c9c79da61aab846cfc479ac3602e973eb6758880a0fed4a10a75fee5bb0'
COMMON_G='f3cef05d41c87d4bbc8579ed538f149e11ed572774e1d8875db7b842f1b3e14c'
GRID='df8761914cc062223f833b0f1bfb59f408c9a3dbba7f6b1cc2714760c79b7429'
D=(1.8,1.0075423411771625,-.12955505907606274,.65)
SOURCES=(
    ('frozen-96/step-060.npz',(96,30),'e4b5b9291c9d825f24f366251fa1ce06407e0504054e105a40c5d73ce9852eb9',
     'deb947a1772ecd7e4b3000b28b5c3c3212b3e6aed100080466d0f86544e0ee32'),
    ('frozen-48/step-049.npz',(48,22),'a1ac90e128bb518cce5f8f70163e001ef2fdeac4f6461dd6487724929f5fd3c2',
     'cc9a7079278fdf04316ffe8676fe5de1cb255226ed1d196b515221b7fa03486d'),
)


def driver(scripts):
    name='3f95_short_arc_placed_search'
    spec=importlib.util.spec_from_file_location(name,scripts/(name+'.py'))
    m=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def replay_48(scripts,args,work):
    m=driver(scripts)
    m.proj.FROZEN=((48,22),)
    old_argv=sys.argv
    a=['original-placed','--manifest',str(args.manifest),'--screen',str(args.screen),
       '--early',str(args.early),'--work',str(work),'--data',str(args.data)]
    try:
        sys.argv=a
        m.main()
    finally:
        sys.argv=old_argv
    folders=list(work.glob('placed-arc-*'))
    if len(folders)!=1:
        raise ValueError('Expected one fresh original two-parameter replay folder')
    return folders[0]


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('manifest','screen','early','data','work'):
        p.add_argument('--'+k,type=Path,required=True)
    source=p.add_mutually_exclusive_group(required=True)
    source.add_argument('--prior',type=Path,help='Prior placed-arc directory with the identified target and state')
    source.add_argument('--legacy-scripts',type=Path,help='Scripts from git archive '+OLD)
    p.add_argument('--support-reserve',type=float,default=.125)
    p.add_argument('--allow-new-target',action='store_true',help='If original bytes differ, bind and verify this actual two-parameter replay as a separate metric')
    p.add_argument('--peak-steps',type=int,default=0)
    p.add_argument('--double-finest-steps',type=int,default=0,help='Optional actual same-metric 192/42 descent after the feasible 96/30 selection')
    p.add_argument('--double-peak-steps',type=int,default=0)
    p.add_argument('--steps',type=int,default=60)
    p.add_argument('--top',type=int,default=3)
    a=p.parse_args()
    if not (.113<a.support_reserve<=.14) or min(a.steps,a.top)<1 or a.peak_steps<0:
        p.error('Support reserve must be in (.113,.14] and step counts positive')
    if min(a.double_finest_steps,a.double_peak_steps)<0 or (a.double_peak_steps and not a.double_finest_steps):
        p.error('192/42 peak steps need a positive actual 192/42 stage')
    a.work.mkdir(parents=True,exist_ok=True)
    out=Path(tempfile.mkdtemp(prefix='resume-65eafe-',dir=a.work))
    current=driver(HERE)
    proj,arc,design,geo=current.proj,current.arc,current.design,current.geo
    import json
    import numpy as np
    src=a.prior or replay_48(a.legacy_scripts,a,out/'legacy')
    packet=src/'fixed-target.npz'
    packet_sha=arc.hashfile(packet)
    old_packet=packet_sha==PACKET
    if not old_packet and not a.allow_new_target:
        raise ValueError(('The archived target differs from the strict historical target',packet_sha,PACKET))
    with np.load(packet,allow_pickle=False) as f:
        physical=tuple(map(float,f['physical']))
        rot=int(f['rotation'])
        identified=str(f['target_sha'])
        frozen=(tuple(map(int,f['space'])),f['x'].copy())
        sample=design.arrsha(f['g'])
        if str(f['donor'])!=proj.PAYLOAD or frozen[0]!=(24,14) or rot not in (0,1):
            raise ValueError('Different donor, frozen-field representation, or registration')
        if old_packet and (physical!=D or rot!=0 or identified!=TARGET or sample!=COMMON_G):
            raise ValueError('Historical frozen target metadata disagrees')
    donor=arc.ArcPorts(a.manifest,a.data)
    if (donor.payload_sha,donor.manifest_sha)!=(proj.PAYLOAD,proj.MANIFEST):
        raise ValueError('Physical donor changed')
    ports=current.reg.registered(donor,rot)
    screen=json.loads(a.screen.read_text())
    if screen['early_sha']!=arc.hashfile(a.early) or screen['donor_sha']!=donor.payload_sha:
        raise ValueError('Screen, physical donor and earlier-cap certificate disagree')
    paid=current.cap_boxes(current.reg.cut_data(donor,a.early))
    boxes=[b for b in paid if b['cut']==physical[0] and all(lo<=z<=hi for lo,z,hi
           in zip(b['lower'],physical[1:3],b['upper']))]
    if not boxes:
        raise ValueError('No paid four-corner box covers the actual frozen receiving cap')
    box=max(boxes,key=lambda b:b['parameter_area'])
    geo.LIMITS['support']=a.support_reserve
    proj.D=physical
    base=proj.metric_id
    proj.metric_id=lambda *params:proj.identity(dict(base=base(*params),registration=rot,
                      registration_source=arc.hashfile(HERE/'3f95_short_arc_registrations.py')))
    common=proj.common_grid(ports)
    grid=proj.grid_sha(*common)
    if ((old_packet and grid!=GRID) or proj.metric_id(ports,*frozen,'frozen')!=identified or
        design.arrsha(design.target_frozen(ports,physical,common[0],*frozen))!=sample):
        raise ValueError('Independent frozen metric or common grid reconstruction disagrees')
    if old_packet:
        sources=list(SOURCES)
    else:
        # These rows come from the actual replay's own archived, fixed-target
        # field journal. Select a physical starting vector without refitting g.
        sources=[]
        for n,space in ((96,(96,30)),(48,(48,22))):
            folder=src/('frozen-'+str(n))
            path=folder/'steps.jsonl'
            if not path.exists():
                continue
            rows=[json.loads(line) for line in path.read_text().splitlines()]
            if any(r['target_sha']!=identified or r['common_target_sha']!=sample or
                   r['common_grid']!=grid or tuple(r['space'])!=space for r in rows):
                raise ValueError('Replay warm states changed their actual fixed metric or observer')
            feasible=[r for r in rows if r['feasible']]
            if n==96:
                r=min(feasible,key=lambda v:v['common']['gram']) if feasible else rows[-1]
            elif feasible:
                r=min(feasible,key=lambda v:v['common']['gram'])
            else:
                continue
            sources.append(('frozen-%d/step-%03d.npz'%(n,r['step']),space,r['field_sha'],r['coefficient_sha']))
    for rel,space,sha,coef in sources:
        path=src/rel
        if not path.exists():
            if not old_packet:
                raise FileNotFoundError('Selected actual replay checkpoint absent: '+str(path))
            continue
        if arc.hashfile(path)!=sha:
            raise ValueError(('Present state differs from its stated source',rel,arc.hashfile(path),sha))
        with np.load(path,allow_pickle=False) as f:
            x=f['x'].copy()
            if (design.arrsha(x)!=coef or str(f['target_sha'])!=identified or
                tuple(f['physical'])!=physical or tuple(f['space'])!=space):
                raise ValueError('The source state coefficient identity or target changed')
        break
    else:
        raise FileNotFoundError('No actual 48/22 or 96/30 state for the identified frozen target')
    proj.emit('resume_verified_metric',original_archive_bytes=old_packet,original_logical_metric=identified==TARGET,
              source=rel,source_archive=sha,source_coefficients=coef,frozen_packet=packet_sha,target=identified,
              common_target=sample,common_grid=grid,physical=physical,rotation=rot,original_solver_floor=.14,
              selected_solver_floor=a.support_reserve,physical_reach_radius=.113)
    final=(96,30)
    if space!=final:
        x=design.transfer(x,space,final)
    cap=dict(box['cap'],L=physical[3])
    stage=proj.Stage(ports,cap,final,out/'recovered-96',common,frozen)
    x,r=stage.run(x,a.steps,a.top)
    if not r['feasible'] or r['target_sha']!=identified or r['common_target_sha']!=sample:
        raise ValueError('The selected output failed field or metric acceptance')
    proj.emit('resume_same_target_selected',original_archive_bytes=old_packet,real=r,two_jets=proj.seam(ports,final,x,common[1]))
    if a.peak_steps:
        mm=current.mod('3f95_short_arc_frozen_spectral')
        proj.emit('fixed_spectral_jacobian',**mm.self_test())
        stage=proj.Stage(ports,cap,final,out/'minimax-96',common,frozen)
        x,r=mm.refine(proj,stage,x,a.peak_steps,a.top)
        if r['target_sha']!=identified or r['common_target_sha']!=sample:
            raise ValueError('The minimax search changed the verified frozen target')
        proj.emit('resume_spectral_selected',original_archive_bytes=old_packet,real=r,two_jets=proj.seam(ports,final,x,common[1]))
    if a.double_finest_steps:
        nested=current.mod('3f95_short_arc_nested_level')
        proj.emit('rational_nested_fixture',**nested.self_test())
        nested.continue_level(proj,ports,cap,final,x,common,frozen,out/'same-target-successor',
                              a.double_finest_steps,a.double_peak_steps,a.top)


if __name__=='__main__':
    main()

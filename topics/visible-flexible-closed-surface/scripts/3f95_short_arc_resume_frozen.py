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
    p.add_argument('--steps',type=int,default=60)
    p.add_argument('--top',type=int,default=3)
    a=p.parse_args()
    if not (.113<a.support_reserve<=.14) or min(a.steps,a.top)<1:
        p.error('Support reserve must be in (.113,.14] and step counts positive')
    a.work.mkdir(parents=True,exist_ok=True)
    out=Path(tempfile.mkdtemp(prefix='resume-65eafe-',dir=a.work))
    current=driver(HERE)
    proj,arc,design,geo=current.proj,current.arc,current.design,current.geo
    import json
    import numpy as np
    src=a.prior or replay_48(a.legacy_scripts,a,out/'legacy')
    packet=src/'fixed-target.npz'
    if arc.hashfile(packet)!=PACKET:
        raise ValueError(('The archived frozen metric is not the requested original',arc.hashfile(packet)))
    with np.load(packet,allow_pickle=False) as f:
        physical=tuple(f['physical'])
        if physical!=D or int(f['rotation'])!=0 or str(f['target_sha'])!=TARGET:
            raise ValueError('Placement or original frozen target metadata changed')
        frozen=(tuple(map(int,f['space'])),f['x'].copy())
        if design.arrsha(f['g'])!=COMMON_G:
            raise ValueError('The original fixed-target packet contains a different sampled metric')
    donor=arc.ArcPorts(a.manifest,a.data)
    if (donor.payload_sha,donor.manifest_sha)!=(proj.PAYLOAD,proj.MANIFEST):
        raise ValueError('Physical donor changed')
    ports=current.reg.registered(donor,0)
    screen=json.loads(a.screen.read_text())
    if screen['early_sha']!=arc.hashfile(a.early) or screen['donor_sha']!=donor.payload_sha:
        raise ValueError('Screen/physical donor/earlier-cap certificate identities disagree')
    paid=current.cap_boxes(current.reg.cut_data(donor,a.early))
    box=next(b for b in paid if b['cut']==D[0] and b['lower']==[.985,-.225] and b['upper']==[1.045,-.125])
    geo.LIMITS['support']=a.support_reserve
    proj.D=D
    base=proj.metric_id
    proj.metric_id=lambda *params:proj.identity(dict(base=base(*params),registration=0,
                      registration_source=arc.hashfile(HERE/'3f95_short_arc_registrations.py')))
    common=proj.common_grid(ports)
    if (proj.grid_sha(*common)!=GRID or proj.metric_id(ports,*frozen,'frozen')!=TARGET or
        design.arrsha(design.target_frozen(ports,D,common[0],*frozen))!=COMMON_G):
        raise ValueError('Independent frozen metric or common grid reconstruction disagrees')
    for rel,space,sha,coef in SOURCES:
        path=src/rel
        if not path.exists():
            continue
        if arc.hashfile(path)!=sha:
            raise ValueError(('Present source state differs from the original',rel,arc.hashfile(path)))
        with np.load(path,allow_pickle=False) as f:
            x=f['x'].copy()
            if (design.arrsha(x)!=coef or str(f['target_sha'])!=TARGET or
                tuple(f['physical'])!=D or tuple(f['space'])!=space):
                raise ValueError('The source state coefficient identity or target changed')
        break
    else:
        raise FileNotFoundError('Neither original accepted 48/22 step49 nor 96/30 recovery step60 is present')
    proj.emit('resume_historical_metric',source=rel,source_archive=sha,source_coefficients=coef,
              frozen_packet=PACKET,target=TARGET,common_target=COMMON_G,common_grid=GRID,physical=D,
              original_solver_floor=.14,selected_solver_floor=a.support_reserve,physical_reach_radius=.113)
    final=(96,30)
    if space!=final:
        x=design.transfer(x,space,final)
    stage=proj.Stage(ports,dict(box['cap'],L=D[3]),final,out/'recovered-96',common,frozen)
    x,r=stage.run(x,a.steps,a.top)
    if not r['feasible'] or r['target_sha']!=TARGET or r['common_target_sha']!=COMMON_G:
        raise ValueError('The selected output failed field/metric acceptance')
    proj.emit('historical_same_target_selected',real=r,two_jets=proj.seam(ports,final,x,common[1]))


if __name__=='__main__':
    main()

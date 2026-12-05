"""Read the two archived physical layouts and construct full new fields in a certified nonconcentric diameter budget."""
import argparse
import hashlib
import json
import time
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from flint import arb,ctx
from scipy.interpolate import BPoly

import r938_measure_the_complete_displaced_polar_worlds_after_restoring_the_true_boundary_speed_and_preserving_the_diameter_ball as spatial
import r938_bound_every_pair_of_displaced_polar_caps_and_clip_the_free_spatial_surface_to_a_diameter_controlled_convex_hull as hull


def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):
        ap.add_argument('--'+k,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());out=args.out;out.mkdir(exist_ok=True)
    spec=cfg['diameter_hull'];mark=cfg['donor_difference'];arc=cfg['offset_caps']
    start=time.perf_counter_ns();doc=dict(status='certifying new hard-pair and whole convex hull bounds',bodies=[])
    def write():
        doc['inner_ns']=time.perf_counter_ns()-start
        (out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    def read(slot,k):
        pin=cfg[slot][k];f=args.input/slot/pin['name'];raw=f.read_bytes()
        if len(raw)!=pin['bytes'] or hashlib.sha256(raw).hexdigest()!=pin['sha256']:raise ValueError('Changed physical input')
        if f.suffix=='.json':return json.loads(raw)
        with np.load(f,allow_pickle=False) as z:return {x:z[x] for x in z.files}
    def save(n,**fields):
        f=out/n;np.savez_compressed(f,**fields);b=f.read_bytes()
        return dict(name=n,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
    write()
    try:
        ctx.prec=144
        if not (sum(spec['anchor_sample'])/2<spec['cap_depth']<=sum(arc['sample'])/2 and
                min(spec['anchor_sample'])>0 and spec['anchor_sample'][0]<spec['anchor_sample'][1]):
            raise ValueError('The moving auxiliary cap point must belong to the entire certified extension')
        n=read('native','samples');definition=read('native','definition')
        off=read('displaced_return','summary');previous=read('carry_return','summary')
        ring=cfg['shifted']['ring'];t0=n['t'][ring]
        mesh=n['jets'][:ring+1,:,::13];lower=np.moveaxis(mesh,1,0).reshape(6,-1,3)
        normals,_,_,lower_k,_=spatial.parent.diam.fit.W.geometry(lower)
        belt=lower[0,:mesh.shape[2]].copy();belt[:,2]=0.
        fixed=np.vstack((lower[0],belt)),np.vstack((normals,normals[:len(belt)]))
        for i,choices in enumerate(spec['parents']):
            pre=str(i)+'_';state=read('pose_return',pre+'state')
            cap=state['cap'].tolist();S,H,cut,h,axis,_=cap;L=float(state['L'])
            edges=spatial.parent.previous.ref.build.Edges(definition['controls'],Q(float(t0)),L,S,cut)
            prof=spatial.parent.previous.ref.build.Profiles(edges,state['knots'],10.42)
            law=BPoly(np.array([v@state['metric'][1] for v in prof.B]).T,prof.x)
            radial=spatial.iso.Radial(law,L);rep=dict(cap=cap,coordinate_length=L,parents=[])
            doc['bodies'].append(rep);write()
            for vindex in choices:
                k=pre+str(vindex)+'_';old=previous['bodies'][i]['variants'][vindex]
                full=[read('carry_return',k+'full'+str(j)) for j in (0,1)]
                thin=[read('carry_return',k+'thin'+str(j)) for j in (0,1)]
                g=full[0];beta=float(g['beta']);center=g['center'];section=spatial.beam.Beam(g['beam'],g['speed'],cfg['section_beam'])
                cp=spatial.donor.Cap(cap,state['shift'],g['old_pose'],section,*old['pose'])
                paid=off['bodies'][i]['cap_trials'][old['pose_id']]
                if list(g['displaced_cap'])!=old['pose'] or old['pose']!=arc['poses'][i][old['pose_id']]:
                    raise ValueError('The physical source pose and directed cap certificate must match')
                cf=hull.certify(cp,center,paid,spec)
                rec=dict(parent=vindex,pose=old['pose'],certificate=cf,variants=[])
                rep['parents'].append(rec);write()
                if not cf['strict']:continue
                t,u=np.meshgrid(np.linspace(0.,cut,35),np.arange(129)*2*np.pi/129,indexing='ij')
                X,N=cp.samples(t,u);hard=(np.vstack((fixed[0],X[0].reshape(-1,3))),np.vstack((fixed[1],N.reshape(-1,3))))
                r=float(np.nextafter(float(arb(paid['pole_necessary_radius']).lower()),0.))
                kh=max(float(abs(lower_k).max()),float(np.nextafter(1/float(arb(paid['cap_normal_radius_lower']).lower()),np.inf)))
                sp=[np.meshgrid(z['x']*L,z['v'],indexing='ij') for z in full]
                th=[(z['s'],z['v']) for z in thin]
                basis=[spatial.iso.Basis(z['x'],z['v'],mark['knots'],mark['modes']) for z in full]
                for j,recipe in enumerate(spec['recipes']):
                    def geom(z,s,u):
                        return hull.project(z['W'],s,u,L,beta,cp,center,spec,recipe)
                    near=[geom(z,s,u) for z,(s,u) in zip(thin,th)]
                    row=dict(recipe=j,full=[],thin=[])
                    for it,((w,marking),(s,u)) in enumerate(zip(near,th)):
                        row['thin'].append(dict(peak=spatial.rescue.peak_info(w,s,u),clip=marking,archive=save(
                            f'hull-collar-{i}-{vindex}-{j}-{it}.npz',W=w,s=s,v=u)))
                    for it,(z,(s,u)) in enumerate(zip(full,sp)):
                        w,marking=geom(z,s,u)
                        # physical_readings uses its radius argument divided by five as the design tube radius.
                        obs=spatial.physical_readings([w]+[k1 for k1,_ in near],z,radial,hard,kh,r,
                                                      spec['diameter_goal']/2,basis[it],L)
                        raw=cp.collar(s[-1],u[-1],L,beta,arc['sample'])
                        obs.update(peak=spatial.rescue.peak_info(w,s,u),clip=marking,
                                 hard_error=dict(lower=np.max(abs(w[:,0]-z['W'][:,0]),axis=(1,2)).tolist(),
                                                 upper=np.max(abs(w[:,-1]-raw),axis=(1,2)).tolist()),
                                 archive=save(f'hull-crown-{i}-{vindex}-{j}-{it}.npz',
                                      **dict(z,W=w,hull_recipe=np.array(j),hull_diameter=spec['diameter_goal'])))
                        row['full'].append(obs)
                    rec['variants'].append(row);write()
        doc.update(status='complete',scope='Every accepted construction has a whole spatial diameter enclosure for both reflected caps, both protected native shoulders and the entire free interpolation. The reported first forms, principal curvatures and normal-ball penetrations also use independent material and physical-collar samples.');write()
    except BaseException as exc:
        doc.update(status='partial',issue=repr(exc));write();raise
if __name__=='__main__':main()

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
import r938_bound_the_required_preimage_motion_of_every_nonexpansive_diameter_map_which_fixes_the_two_true_polar_rims as pinned
import r938_fit_a_smooth_ambient_barrier_inside_the_complete_diameter_slabs_of_two_reflected_nonround_polar_caps as proximal
import r938_move_signed_cartesian_coefficients_before_the_fixed_diameter_map_and_differentiate_the_true_transported_two_jet as preimage
import r938_regularize_the_diameter_hull_weights_and_smooth_two_complete_displaced_wide_surfaces_inside_their_certified_convex_hulls as trial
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
        off=read('displaced_return','summary');previous=read('carry_return','summary'); proof=read('hull_return','summary');opt=cfg['spatial_cones']
        ring=cfg['shifted']['ring'];t0=n['t'][ring]
        mesh=n['jets'][:ring+1,:,::13];lower=np.moveaxis(mesh,1,0).reshape(6,-1,3)
        normals,_,_,lower_k,_=spatial.parent.diam.fit.W.geometry(lower)
        belt=lower[0,:mesh.shape[2]].copy();belt[:,2]=0.
        fixed=np.vstack((lower[0],belt)),np.vstack((normals,normals[:len(belt)]))
        lower_rim=[row[0] for row in spatial.donor.ends.lower_rims(n,ring,256)[0]]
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
                same=[x for x in proof['bodies'][i]['parents'] if x['parent']==vindex and x['pose']==old['pose']]
                if len(same)!=1:raise ValueError('A certified cap and its material pose must agree')
                cf=same[0]['certificate']
                if cf['center']!=center.tolist() or not arb(cf['upper'])<hull.a(float(spec['diameter_goal'])):
                    raise ValueError('The previously certified diameter enclosure does not transfer')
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
                original=[f['W'] for f in full]+[f['W'] for f in thin]
                coords=sp+th
                poly=proximal.Polytope(cf,paid,center,spec['free_radius'],spec['padding'],opt['barrier'])
                rec['polytope']=poly.cert
                length=pinned.radial_lower(L,g['knots'].tolist(),g['sigma'],g['nu'])
                rec['preimage_chain']=pinned.audit(original[1],cp,lower_rim,r,length);write()
                rad=opt['barrier']['diameter']/10
                def get_metric(W,j):
                    F,B=spatial.fit.frame(W,L,basis[j],radial,full[j]['locked'],full[j]['knots'].tolist())
                    adj=np.stack((np.exp(-B@(full[j]['sigma']+full[j]['nu'])),np.exp(-B@full[j]['sigma'])),axis=1)
                    return F[0],F[3]*adj[:,:,None],F[4]*adj
                def readings(ws,j):
                    return spatial.physical_readings([ws[j],ws[2],ws[3]],full[j],radial,hard,kh,r,
                                                     opt['barrier']['diameter']/2,basis[j],L)
                def reduced(row):
                    return dict(k=max(row['curvature']),g=row['metric']['relative'],metric_low=row['metric']['extremes'][0],
                                metric_high=row['metric']['extremes'][1],D=row['actual']['finite_diameter'],
                                ball=row['design_penetration'],chain=row['chain'],through=row['through_sample'])
                def merit(v):
                    log=.5*max(-np.log(v['metric_low']),np.log(v['metric_high']))
                    return (max(0.,rad*v['k']-1.)+.85*log+1.35*max(0.,v['ball'])
                            +2.4*max(0.,(v['through']-v['chain'])/L))
                def applymap(op,pre):
                    blocks=[op.apply(w) for w in pre]
                    return [pair[0] for pair in blocks],[pair[1] for pair in blocks]
                run=dict(barriers=[],steps=[])
                rec['variants'].append(run);write()
                candidates=[]
                for power in opt['barrier']['strengths']:
                    op=proximal.Barrier(poly,power)
                    fields,diagnostics=applymap(op,original)
                    current=[reduced(readings(fields,j)) for j in (0,1)]
                    run['barriers'].append(dict(strength=power,measure=current,ambient=diagnostics));write()
                    candidates.append((max(map(merit,current)),op,fields,current))
                _,op,fields,current=min(candidates,key=lambda c:c[0])
                run['selected_strength']=op.alpha
                del candidates
                prefields=[w.copy() for w in original]
                for stage in range(opt['stages']):
                    collocation=[sp[0],th[0]]
                    part,groups,axes,coeff,info=preimage.propose([fields[0],fields[2]],collocation,get_metric(fields[0],0),
                              hard,r,opt['reference_lengths'][i],L,opt,stage,rad,op)
                    info.update(controls_archive=save(f'signed-before-barrier-{i}-{vindex}-{stage}.npz',
                       coefficients=coeff,groups=np.asarray(groups),axes=np.asarray(axes),shift=part.shift,knot_vector=part.k,
                       nang=part.nang,strength=op.alpha),tries=[])
                    unit=[preimage.apply(w,s,u,part,groups,axes,coeff) for w,(s,u) in zip(prefields,coords)]
                    best=None
                    for amp in opt['amplitudes']:
                        vv=[w+amp*(v-w) for w,v in zip(prefields,unit)]
                        # The old and final positions use different ambient maps. Re-evaluate the exact map for each finite step.
                        candidate,log=applymap(op,vv)
                        rows=[reduced(readings(candidate,j)) for j in (0,1)]
                        scores=[merit(v) for v in rows]
                        info['tries'].append(dict(factor=amp,measure=rows,ambient=log))
                        if all(w<merit(pre)-1e-5 for w,pre in zip(scores,current)) and (best is None or max(scores)<best[0]):
                            best=(max(scores),amp,candidate,rows,vv)
                    info['accepted']=0.
                    if best is not None:
                        _,amp,fields,current,prefields=best
                        info['accepted']=amp
                    run['steps'].append(info);write()
                run['full']=[];run['thin']=[]
                for j in (0,1):
                    s,u=sp[j];w=fields[j]
                    fullrec=readings(fields,j)
                    raw=cp.collar(s[-1],u[-1],L,beta,arc['sample'])
                    fullrec.update(peak=spatial.rescue.peak_info(w,s,u),hard_error=dict(
                        lower=np.max(abs(w[:,0]-full[j]['W'][:,0]),axis=(1,2)).tolist(),
                        upper=np.max(abs(w[:,-1]-raw),axis=(1,2)).tolist()),archive=save(
                          f'proximal-crown-{i}-{vindex}-{j}.npz',**dict(full[j],W=w,preimage=prefields[j],hull_diameter=opt['barrier']['diameter'],strength=op.alpha)))
                    run['full'].append(fullrec)
                    s,u=th[j];w=fields[j+2]
                    run['thin'].append(dict(peak=spatial.rescue.peak_info(w,s,u),archive=save(
                        f'proximal-collar-{i}-{vindex}-{j}.npz',W=w,s=s,v=u,preimage=prefields[j+2])))
                write()
        doc.update(status='complete',scope='The exact ambient diffeomorphism sends all signed preimage updates to the same polytope with its newly certified diameter while fixing both hard pieces on open neighborhoods. Its actual singular values and second derivatives are measured separately. Metric, curvature, support balls and both hard jets are reread on two independent full material layouts and thin collar arrays.');write()
    except BaseException as exc:
        doc.update(status='partial',issue=repr(exc));write();raise
if __name__=='__main__':main()

"""Insert a genuinely isometric nonround cylindrical band into two registered hard-donor worlds."""
import argparse
import hashlib
import json
import time
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from flint import arb,ctx
from scipy.interpolate import BPoly
import r938_insert_a_true_constant_speed_nonround_cylinder_between_two_registered_polar_rims_and_compute_its_separation_cost as strut
import r938_select_two_positive_radial_metric_segments_with_an_exact_prismatic_middle_latitude_and_three_shape_mean_anchors as clocks
import r938_bound_the_distances_between_all_marked_hard_rim_pairs_through_an_exact_nonround_cylindrical_band as passage
import r938_fit_a_smooth_ambient_barrier_inside_the_complete_diameter_slabs_of_two_reflected_nonround_polar_caps as proximal
import r938_measure_the_complete_displaced_polar_worlds_after_restoring_the_true_boundary_speed_and_preserving_the_diameter_ball as spatial
import r938_bound_every_pair_of_displaced_polar_caps_and_clip_the_free_spatial_surface_to_a_diameter_controlled_convex_hull as hull


def spectrum(W,s,M):
    v=np.unique(s);p=M.radius(v);rate=M.lapse(v)
    ix=np.searchsorted(v,s);T=W[1]/rate[ix,None];U=W[2]/p[ix,None]
    E=np.sum(T*T,axis=-1);F=np.sum(T*U,axis=-1);G=np.sum(U*U,axis=-1)
    gap=np.hypot(E-G,2*F);hi=(E+G+gap)/2;det=np.sum(np.cross(T,U)**2,axis=-1)
    lo=det/np.maximum(hi,1e-300)
    return dict(low=float(lo.min()),high=float(hi.max()),relative=float(max(hi.max()-1,1-lo.min())),
                mid_relative=float(max(abs(hi[(s>=M.c.s0)&(s<=M.c.s1)]-1).max(),
                                       abs(lo[(s>=M.c.s0)&(s<=M.c.s1)]-1).max())) if np.any((s>=M.c.s0)&(s<=M.c.s1)) else None)


def cap_mean(cp):
    # The two reciprocal principal curvatures are bounded uniformly by the actual sphere latitude.
    A=proximal.a;S,h,cut,eta=map(lambda v:A(float(v)),(cp.S,cp.h,cp.cut,cp.eta))
    t=cut+abs(eta);ratio=(1-h*h*t.sin()**2).sqrt()/(S*h*t.cos())
    if not (0<h and h<=1 and t<arb.pi()/2):raise ValueError('Nonround chart of the true receiving rim')
    bound=(-S*cut.sin()*ratio).lower().union((-S*cut.sin()/(S*S*ratio)).upper())
    detailed,_=spatial.donor.Exact(cp).mean(float(cp.cut),1024)
    return bound.intersection(detailed) if detailed.is_finite() else bound


def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):
        ap.add_argument('--'+k,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());out=args.out;out.mkdir(exist_ok=True)
    spec=cfg['diameter_hull'];mark=cfg['donor_difference'];arc=cfg['offset_caps']
    start=time.perf_counter_ns();doc=dict(status='constructing a new full cylinder and two curved transitions',bodies=[])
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

                original=[f['W'] for f in full]+[f['W'] for f in thin]
                coords=sp+th
                poly=proximal.Polytope(cf,paid,center,spec['free_radius'],spec['padding'],opt['barrier'])
                rec['polytope']=poly.cert
                config=cfg['strut'];rec['candidates']=[]
                op=proximal.Barrier(poly,config['strength'])
                s,u=sp[0];w0=original[0]
                mm=np.r_[np.arange(0,s.shape[0]-1,2),s.shape[0]-1];nn=np.arange(0,u.shape[1],3)
                ww=w0[:,mm][:,:,nn];ss=s[mm][:,nn];uu=u[mm][:,nn]
                choices=[]
                newpaid=dict(paid,end_shape_mean=str(cap_mean(cp)))
                rec['directed_upper_mean']=newpaid['end_shape_mean']
                for entry in config['shapes'][i]:
                    s0,s1,e,P,v,phase=entry
                    cy=strut.fit(ww,ss,uu,e,P,phase,L*s0,L*s1,v,[0.,0.,0.])
                    cert=cy.certificate(poly,r)
                    row=dict(parameters=entry,central=cert)
                    rec['candidates'].append(row)
                    if not cert['all_slabs_inactive']:
                        write();continue
                    Z=strut.bounded_field(ww,ss,uu,L,cy,config)
                    nm=np.linalg.norm(Z[2],axis=-1).mean(axis=-1)
                    metric=clocks.PortMetric(edges,cy,L,config)
                    gproof=metric.fit(ss[:,0],nm,config['degree'],config['gauss_bound'],config['depth'])
                    row['clock']=gproof
                    if gproof['gauss']:
                        row['shape_mean_transport']=clocks.mean_budget(metric,newpaid,r)
                        gram=spectrum(Z,ss,metric)
                        k0=float(abs(spatial.targets.geom.curvature(Z)[3]).max())
                        row.update(provisional_gram=gram,provisional_curvature=k0)
                        good=not any(z['excluded'] for z in row['shape_mean_transport'])
                        score=np.log(max(1.,gram['high'],1/max(1e-12,gram['low'])))+.45*np.log1p(k0*r)
                        choices.append((not good,score,len(rec['candidates'])-1,cy,metric))
                    write()
                if not choices:
                    rec['status']='No candidate retained both the true cylinder support and the endpoint-clamped curvature budget'
                    write();continue
                _,_,j0,cy,metric=min(choices,key=lambda v:v[:3]);rec['selected']=j0
                total=Q(rec['candidates'][j0]['clock']['physical_total'])
                lo,up=passage.hard_cells(n,ring,cp,config['hard_cover'])
                rec['passage']=passage.full_passage(cy,lo,up,config['middle_cover'],total);write()
                fields=[];rec['ambient']=[]
                for chart,((s,u),w) in enumerate(zip(coords,original)):
                    before=strut.bounded_field(w,s,u,L,cy,config)
                    new,applied=op.apply(before)
                    fields.append(new);rec['ambient'].append(applied)
                rec['full']=[];rec['thin']=[]
                peak=[float(abs(spatial.targets.geom.curvature(w)[3]).max()) for w in fields]
                for j in (0,1):
                    s,u=sp[j];w=fields[j]
                    newgram=spectrum(w,s,metric)
                    target=cp.collar(s[-1],u[-1],L,beta,arc['sample'])
                    geom=spatial.parent.actual(w,hard,kh)
                    radius=opt['barrier']['diameter']/10
                    balls=spatial.cone.bends.contacts(w,hard,radius,18)[0]
                    route=min(spatial.targets.routes(w,r,12),key=lambda p:p[2])
                    cdata={k:np.asarray(v) for k,v in dict(cylinder_center=cy.center,cylinder_quaternion=cy.Q,
                             cylinder=[cy.s0,cy.s1,cy.v,cy.P,cy.e,cy.phase],left_clock=metric.segments[0]['coeff'],
                             right_clock=metric.segments[1]['coeff']).items()}
                    rec['full'].append(dict(metric=newgram,actual=geom,curvature=peak[j],thin_curvature=peak[2:],
                        design_ball_violation=float(balls.max()),finite_route_upper=float(route[2]),
                        hard_error=dict(lower=np.max(abs(w[:,0]-full[j]['W'][:,0]),axis=(1,2)).tolist(),
                                  upper=np.max(abs(w[:,-1]-target),axis=(1,2)).tolist()),
                        peak=spatial.rescue.peak_info(w,s,u),archive=save(f'cylindrical-world-{i}-{j}.npz',
                                   **dict(full[j],W=w,**cdata))))
                    s,u=th[j];w=fields[j+2]
                    rec['thin'].append(dict(metric=spectrum(w,s,metric),peak=spatial.rescue.peak_info(w,s,u),
                        archive=save(f'cylindrical-collars-{i}-{j}.npz',s=s,v=u,W=w)))
                    write()
                rec['status']='Full registered physical world and both independent collar charts measured';write()
        doc.update(status='complete',scope='Selected centerline, common circumferential clock and positive lapse are fixed for each body. All central directions and both entire hard collars have directed diameter certificates. The exact cylinder forces the all-phase length in an embedded separating ring. Gauss and mean boxes use interval arithmetic. Whole-surface metrics, curvatures, ordered normal balls and short routes are independent finite readings.');write()
    except BaseException as exc:
        doc.update(status='partial',issue=repr(exc));write();raise
if __name__=='__main__':main()

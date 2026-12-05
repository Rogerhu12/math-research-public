"""Recover the exact rigid cylinder, certify its two short hard-rim routes, and relocate it under both ball orders."""
import argparse
import hashlib
import json
import time
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from flint import arb,ctx
from scipy.interpolate import BPoly
import r938_select_the_axis_center_length_and_radius_of_a_real_nonround_separating_cylinder_from_the_two_ordered_hard_contacts as select
import r938_test_all_rotational_metrics_against_two_direct_short_hard_rim_routes_through_the_prescribed_nonround_cylinder as routes
import r938_enclose_the_entire_displaced_polar_cap_and_its_reflection_against_both_signed_normal_offsets_of_a_nonround_cylinder as signed
import r938_measure_the_complete_displaced_polar_worlds_after_restoring_the_true_boundary_speed_and_preserving_the_diameter_ball as spatial
import r938_fit_a_smooth_ambient_barrier_inside_the_complete_diameter_slabs_of_two_reflected_nonround_polar_caps as proximal
import r938_bound_every_pair_of_displaced_polar_caps_and_clip_the_free_spatial_surface_to_a_diameter_controlled_convex_hull as hull

def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):
        ap.add_argument('--'+k,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());out=args.out;out.mkdir(exist_ok=True)
    spec=cfg['diameter_hull'];mark=cfg['donor_difference'];arc=cfg['offset_caps']
    start=time.perf_counter_ns();doc=dict(status='constructing a new full cylinder and two curved transitions',bodies=[])
    def encode(z):
        if isinstance(z,(np.ndarray,np.generic)):return z.tolist()
        raise TypeError(type(z).__name__)
    def write():
        doc['inner_ns']=time.perf_counter_ns()-start
        (out/'summary.json').write_text(json.dumps(doc,allow_nan=False,default=encode)+'\n')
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
        off=read('displaced_return','summary');previous=read('carry_return','summary'); proof=read('hull_return','summary'); archives=read('strut_return','summary'); opt=cfg['spatial_cones']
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
                full=[read('carry_return',k+'full0')]
                thin=[]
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
                plan=cfg['hard_strut'];base=archives['bodies'][i]['parents'][0]
                if base['pose']!=old['pose'] or base['parent']!=vindex:raise ValueError('The hard poses differ')
                saved=base['candidates'][base['selected']];c=routes.restore(saved['central'])
                hard_count=plan['hard'];middle_count=plan['central']
                lower0=spatial.donor.ends.lower_rims(n,ring,hard_count)
                half=arb.pi()/hard_count;rows,d2,_=lower0
                lo=[v[0] for v in rows]
                A=routes.gate.covered(lo,[half*v[2]+half**2*d2/2 for v in rows])
                exact=spatial.donor.Exact(cp);cut=proximal.a(float(cp.cut))
                up=[exact.point(cut,2*arb.pi()*j/hard_count) for j in range(hard_count)]
                B=routes.gate.covered(up,[proximal.a(float(cp.S))*cut.sin()*half]*hard_count)
                rec['forced_radius']=r;rec['tests']=[]
                X=np.asarray([[float(z.mid()) for z in p] for p in lo])
                Y=np.asarray([[float(z.mid()) for z in p] for p in up])
                stride=hard_count//plan['coarse']
                if plan['coarse']*stride!=hard_count:raise ValueError('Angular marks mismatch')
                hh=np.concatenate([hard[0][::11],hard[0][::11]*[1,1,-1]])
                nn=np.concatenate([hard[1][::11],hard[1][::11]*[1,1,-1]])
                search=select.Search(c,X[::stride],Y[::stride],(hh,nn),poly,r,plan['coarse'])
                cap_cells=signed.cap_cells(cp,*plan['cover_cap'])
                def inspect(body,proof,radius,target_len,tag):
                    local=body.certificate(poly,radius)
                    prec=routes.gate.full_passage(body,A,B,middle_count,target_len)
                    upper=routes.evaluate(body,lo,up,radius,middle_count,prec,target_len)
                    row=dict(tag=tag,selected=proof,central=local,lower=prec,upper=upper,old_clock=str(target_len))
                    rec['tests'].append(row);write()
                    row['ordered_balls']=signed.balls(body,cap_cells,plan['cover_oval'],radius)
                    write()
                ref_length=Q(saved['clock']['physical_total'])
                seeds=plan['starts']
                if i==0:
                    previous_rows=read('partial_return','summary')['bodies'][0]['parents'][0]
                    if previous_rows['pose']!=old['pose'] or 'ordered_balls' not in previous_rows['tests'][0]:raise ValueError('Incomplete earlier certificate')
                    rec['tests'].extend(previous_rows['tests'][:1]);rec['restored_official_job']=145535853096
                    seeds=seeds[1:]+[[.038,-.175,.044,-.18,.05,.035,-.05]]
                    write()
                else:inspect(c,{},r,ref_length,'original saved complete cylinder')
                for seed in seeds:
                    seed_vector=np.r_[seed[:5],c.P+seed[5],(c.s1-c.s0)*c.v+seed[6]]
                    trial,sol=search.run(seed_vector,plan['evaluations'])
                    inspect(trial,sol,r,ref_length,'new rigid center, orientation, oval size and axial length')
                rec['status']='All proposed finite fields and complete cap pairs measured';write()
        doc.update(status='complete',scope='Conditional on the target reach, BLW short paths use only exact hard rim points and two actual points at rational axial fractions of the same cylinder, joined by its exact product geodesic. The independent all-phase lower bounds apply to all connecting annuli retaining these three hard subsets. Only the original rigid insert has the previously selected complete Cartesian transitions and clock. The new inserts are candidate geometric data; all their signed ball tests cover the entire analytic polar cap and its reflected copy.');write()
    except BaseException as exc:
        doc.update(status='partial',issue=repr(exc));write();raise
if __name__=='__main__':main()

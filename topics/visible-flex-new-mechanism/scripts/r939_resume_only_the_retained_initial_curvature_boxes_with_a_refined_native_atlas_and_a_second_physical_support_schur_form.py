"""Directed cover of the original third receiver at time zero. No shoulder PDE or shape fit."""
import argparse
import types
import r939_enclose_the_rolling_center_curvature_after_combining_each_donor_with_its_actual_mirror_widths_at_fixed_world_normal as world
import r939_bound_the_true_native_center_inverse_by_lifting_straight_physical_paths_inside_certified_material_rectangles as pathbox
import hashlib
import json
import time
from fractions import Fraction as Q
from pathlib import Path

import numpy as np
from flint import ctx
import r939_tighten_the_actual_native_and_spindle_sections_at_their_stopped_heights_and_axes_before_resuming_only_unresolved_schur_cells as sharp
import r939_enclose_the_complete_signed_center_curvature_of_the_initial_wide_bridge_in_a_normalized_planar_section_frame as f

I=f.I;ar=f.ar;yaw=f.donor.yaw


def save(out,name,**data):
    p=out/name;np.savez_compressed(p,**data)
    return f.donor.digest(p)


def build_upper(cap,stop,zr,cfg,out):
    # Z of the upper donor ranges from zr-stop/2 to zr. Both ends are enclosed
    # with a cushion so that interval evaluation of the stopped clock is covered.
    z=np.linspace(ar.DOWN(zr-stop/2-2e-7),ar.UP(zr+2e-7),cfg['upper_height']+1)
    n=cfg['upper_angles'];A=f.Angular(n);ix=np.arange(n);cp,sp=A.trig(ix)
    src=f.upper.ReceiverBounds(cap,cfg['meridian_cells'])
    low=np.empty((len(z)-1,n,6));high=np.empty_like(low)
    for i in range(len(z)-1):
        V=src.section(I(z[i],z[i+1]),cp,sp)
        low[i]=V.l;high[i]=V.h
    if min(low[...,0].min(),low[...,5].min())<=0:raise ArithmeticError('Positive top donor support/radius needs tighter intervals')
    proof=save(out,'upper-six-traces.npz',z_edges=z,lower=low,upper=high)
    return f.Table(z,low,high),dict(member=proof,radius_lowers=src.radii,
        maximum_axial_position_enclosure_width=src.pos_error,min_support=float(low[...,0].min()),min_radius=float(low[...,5].min()))


def main(a,cfg):
    ctx.prec=160;opt=cfg['complete_schur'];start=time.perf_counter();out=a.out
    base=yaw.outer.before.Archive(a.input/'enlarged_return');family=base.summary['families'][2];par=family['parameters']
    first=next(v for v in family['frames'] if v['time']==0.)
    curve=base.member(first['mirror_curve']);r=float(par['r'])
    cap=yaw.receiver.Uniform(1.10,.69,par['H0'],.83,rolling=r)
    zl=float(curve['z'][0]);zr=float(curve['z'][-1]);L=zr-zl
    stop=min(par['stop'],.50*(zr-cap.O),.15*L)
    theta_knots=np.r_[np.zeros(6),[.065,.16,.29,.44,.60,.75,.89],np.ones(6)]
    weights=np.stack([base.member(x['file'])['weights'] for x in family['anchors']])
    mix=yaw.outer.paid.audit.weights(0.)
    weights=np.einsum('i,ijk->jk',mix,weights)
    if np.min(weights)<0 or np.max(abs(weights.sum(axis=1)-1))>2e-14:raise ArithmeticError('Initial meridian support weights must be positive convex coefficients')
    spec=cfg['native_directed']['field'];oldn=np.load(a.input/'native_directed'/spec['name'])
    # The former full native enclosure is kept. A finer physical atlas is
    # constructed once, saved, and intersected on its own closed cells.
    folder=out/'native-refinement';folder.mkdir(exist_ok=True)
    args=types.SimpleNamespace(input=a.input,out=folder)
    ncfg={**cfg,'directed_native':dict(height_cells=128,angle_cells=4096,batch=250,radial_bisections=5,angular_bisections=4)}
    f.donor.main(args,ncfg);n=np.load(folder/'directed-native-center-support.npz')
    if not np.array_equal(oldn['z_edges'],n['z_edges']):raise ArithmeticError('The two native tables have different physical edges')
    hl=np.maximum(n['lower'],oldn['lower']);hh=np.minimum(n['upper'],oldn['upper'])
    if np.any(hl>hh):raise ArithmeticError('The independently enclosed native cells disagree')
    bottom=f.Table(n['z_edges'],hl,hh);rad=f.Radial(curve,weights,theta_knots,stop)
    B=I(500)/299 # Conservative for r0=.30 and outer r_req=.298.
    doc=dict(status='building_upper_donor',requested_outer_radius='.298',center_cut=[zl,zr],stop=stop,
        radial_pieces=len(rad.polys),source_meridian=first['mirror_curve'],old_time_zero_shape_coefficients='the nine-clock family used its unmodified initial support and identity vertical speed',levels=[])
    def write():
        doc['seconds']=time.perf_counter()-start
        (out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    write()
    up_pin=cfg['first_cover']['upper']
    up=np.load(a.input/'first_cover'/up_pin['name']);upper=f.Table(up['z_edges'],up['lower'],up['upper'])
    source=yaw.receiver.op.prior.before.read(a.input/'native',cfg['native']['samples'])
    wide=yaw.receiver.old.ports.world.Wide(source,2)
    pathbox.Lift.cover=bottom.edges[[0,-1]]
    sharp.root.Inverse=pathbox.Lift
    bottom,Ledge,lr=sharp.make(None,bottom,wide,zl,stop,False,opt)
    upper,Redge,ur=sharp.make(cap,upper,wide,zr,stop,True,opt)
    def bank(item,name):
        return save(out,name,frozen_edges=item.frozen.edges,frozen_lo=item.frozen.lo,frozen_hi=item.frozen.hi,
                    axis_edges=item.edges,axis_lo=np.stack([v.l for v in item.axes]),axis_hi=np.stack([v.h for v in item.axes]))
    doc['inverse_tables']=[bank(bottom,'native-inverse-supports.npz'),bank(upper,'upper-inverse-supports.npz')]
    doc['new_native_source']=json.loads((folder/'summary.json').read_bytes())['native_file']
    doc['source_inversions']=[lr,ur];doc['status']='checking_only_prior_unresolved';write()
    h=I(hl,hh);p0,k0,b0,rr=[h[...,j] for j in (1,2,4,5)]
    aa=(I(1)+p0.sq()).sqrt()
    native_margin=B*(aa*aa*aa+b0.sq()/(I(1)/aa+B*rr))-k0
    doc['native_donor_signed_window']=dict(minimum=float(native_margin.l.min()),
        passing=int((native_margin.l>=0).sum()),total=int(native_margin.l.size))
    write()
    # For a query with constant stopped source height, cache the full-angle
    # results at that height without recomputing a physical inversion.
    base_nu=opt['angular_start'];base_nz=opt['radial_start']
    prev=np.load(a.input/'resumed'/cfg['resumed']['remaining']['name']);rows=prev['boxes']
    begin=int(prev['level'])
    if int(prev['initial_angular'])!=base_nu or int(prev['initial_radial'])!=base_nz or not np.array_equal(prev['breaks'],np.array([float(z) for z in rad.bounds])):
        raise ArithmeticError('Different physical partition on resume')
    total_length=rad.bounds[-1]-rad.bounds[0]
    certified_area=Q(cfg['resumed']['certified_fraction'])*total_length
    last=None;worst=None
    for level in range(begin,opt['refinements']+1):
        nz=base_nz*2**level;nu=base_nu*2**level;A=f.Angular(nu)
        bad=[];negative=[];min_cert=np.inf;rlow=np.inf;total=0;rescued=0;counts=[]
        for cell in np.unique(rows[:,0]):
            part=rows[rows[:,0]==cell];prior_count=total
            for startj in range(0,len(part),opt['batch']):
                batch=part[startj:startj+opt['batch']];j=batch[:,1];angle=batch[:,2]
                z,width,w=rad.box(cell,j,nz);cp,sp=A.trig(angle)
                for j0 in range(5):w[j0][0]=I(np.maximum(0,w[j0][0].l),w[j0][0].h)
                F=[f.normalized(bottom,z,cp,sp,zl,1,stop),f.normalized(upper,z,cp,sp,zr,-1,stop)]
                F.extend(f.rounded(cp,sp,v) for v in range(3))
                low,high,rho=f.matrix_margin(width,w,F,cp,sp,B)
                ok=low>=0
                check=~ok
                if np.any(check):
                    W=[[a[check] for a in row] for row in width]
                    WT=[[a[check] for a in row] for row in w]
                    newer,_=world.physical(W,WT,bottom,upper,z[check],cp[check],sp[check],zl,zr,stop,B)
                    # Both tests certify the same sign. Their magnitudes are
                    # in separate frames and are never combined quantitatively.
                    rescued+=int(np.sum(newer.l>=0));ok[check]=newer.l>=0
                    neg=np.zeros(len(check),bool);neg[check]=newer.h<0
                    if np.any(neg):negative.extend(batch[neg].tolist())
                active=~ok;total+=int(ok.sum());rlow=min(rlow,float(rho.min()))
                if np.any(low>=0):min_cert=min(min_cert,float(low[low>=0].min()))
                if np.any(active):
                    bad.append(batch[active]);ii=int(np.argmin(low))
                    if worst is None or low[ii]<worst[0]:worst=(float(low[ii]),float(high[ii]),int(cell),int(j[ii]),int(angle[ii]))
                if np.any(high<0):negative.extend(batch[high<0].tolist())
                certified_area+=int(ok.sum())*(rad.bounds[cell+1]-rad.bounds[cell])/(nz*nu)
            counts.append([int(cell),int(len(part)),total-prior_count]);doc['current_cell_counts']=counts;write()
        rem=np.vstack(bad) if bad else np.empty((0,3),int)
        portion=certified_area/(rad.bounds[-1]-rad.bounds[0])
        p=dict(level=level,rectangles=int(len(rows)),strictly_or_weakly_certified=total,unresolved=len(rem),
               physical_frame_rescues=rescued,by_radial_piece=counts,signed_failure_boxes=len(negative),smallest_certified_schur=None if not np.isfinite(min_cert) else min_cert,
               minimum_normalized_radius=rlow,certified_parameter_area_fraction=str(portion),fraction=float(portion))
        doc['levels'].append(p);doc['last_worst_interval']=worst;write()
        last=rem
        if negative or not len(rem) or level>=opt['refinements']:break
        if 4*len(rem)>opt['max_next_boxes']:doc['refinement_budget_exhausted']=True;break
        rows=np.vstack([np.c_[rem[:,0],2*rem[:,1]+i,2*rem[:,2]+k] for i in (0,1) for k in (0,1)])
        worst=None
    doc['status']='complete_cover' if last is not None and not len(last) else 'remaining_boxes_retained'
    doc['remaining_member']=save(out,'remaining-cover.npz',boxes=last,initial_angular=base_nu,
        initial_radial=base_nz,level=doc['levels'][-1]['level'],breaks=np.array([float(z) for z in rad.bounds]))
    write()


if __name__=='__main__':
    cli=argparse.ArgumentParser()
    for flag in ('config','input','out'):cli.add_argument('--'+flag,type=Path,required=True)
    args=cli.parse_args();args.out.mkdir(exist_ok=True);main(args,json.loads(args.config.read_bytes()))

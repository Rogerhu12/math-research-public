"""Directed cover of the original third receiver at time zero. No shoulder PDE or shape fit."""
import argparse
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
    ctx.prec=128;opt=cfg['complete_schur'];start=time.perf_counter();out=a.out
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
    spec=cfg['native_directed']['field'];n=np.load(a.input/'native_directed'/spec['name'])
    bottom=f.Table(n['z_edges'],n['lower'],n['upper']);rad=f.Radial(curve,weights,theta_knots,stop)
    B=I(500)/299 # Conservative for r0=.30 and outer r_req=.298.
    doc=dict(status='building_upper_donor',requested_outer_radius='.298',center_cut=[zl,zr],stop=stop,
        radial_pieces=len(rad.polys),source_meridian=first['mirror_curve'],old_time_zero_shape_coefficients='the nine-clock family used its unmodified initial support and identity vertical speed',levels=[])
    def write():
        doc['seconds']=time.perf_counter()-start
        (out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    write()
    up_pin=cfg['first_cover']['upper'];cover_pin=cfg['first_cover']['remaining']
    up=np.load(a.input/'first_cover'/up_pin['name']);upper=f.Table(up['z_edges'],up['lower'],up['upper'])
    source=yaw.receiver.op.prior.before.read(a.input/'native',cfg['native']['samples'])
    wide=yaw.receiver.old.ports.world.Wide(source,2)
    bottom,Ledge,lr=sharp.make(None,bottom,wide,zl,stop,False,opt)
    upper,Redge,ur=sharp.make(cap,upper,wide,zr,stop,True,opt)
    sharp.cap_transfer(Ledge,Redge,curve['z'],curve,doc)
    doc['source_inversions']=[lr,ur];doc['status']='checking_only_prior_unresolved';write()
    h=I(n['lower'],n['upper']);p0,k0,b0,rr=[h[...,j] for j in (1,2,4,5)]
    aa=(I(1)+p0.sq()).sqrt()
    native_margin=B*(aa*aa*aa+b0.sq()/(I(1)/aa+B*rr))-k0
    doc['native_donor_signed_window']=dict(minimum=float(native_margin.l.min()),
        passing=int((native_margin.l>=0).sum()),total=int(native_margin.l.size))
    write()
    # For a query with constant stopped source height, cache the full-angle
    # results at that height without recomputing a physical inversion.
    base_nu=opt['angular_start'];base_nz=opt['radial_start']
    prev=np.load(a.input/'first_cover'/cover_pin['name']);rows=prev['boxes']
    begin=int(prev['level'])
    if int(prev['initial_angular'])!=base_nu or int(prev['initial_radial'])!=base_nz or not np.array_equal(prev['breaks'],np.array([float(z) for z in rad.bounds])):
        raise ArithmeticError('Different physical partition on resume')
    total_length=rad.bounds[-1]-rad.bounds[0]
    certified_area=Q(cfg['first_cover']['certified_fraction'])*total_length
    last=None;worst=None
    for level in range(begin,opt['refinements']+1):
        nz=base_nz*2**level;nu=base_nu*2**level;A=f.Angular(nu)
        bad=[];negative=[];min_cert=np.inf;rlow=np.inf;total=0
        for cell in np.unique(rows[:,0]):
            part=rows[rows[:,0]==cell]
            for startj in range(0,len(part),opt['batch']):
                batch=part[startj:startj+opt['batch']];j=batch[:,1];angle=batch[:,2]
                z,width,w=rad.box(cell,j,nz);cp,sp=A.trig(angle)
                for j0 in range(5):w[j0][0]=I(np.maximum(0,w[j0][0].l),w[j0][0].h)
                F=[f.normalized(bottom,z,cp,sp,zl,1,stop),f.normalized(upper,z,cp,sp,zr,-1,stop)]
                F.extend(f.rounded(cp,sp,v) for v in range(3))
                low,high,rho=f.matrix_margin(width,w,F,cp,sp,B)
                ok=low>=0;active=~ok;total+=int(ok.sum());rlow=min(rlow,float(rho.min()))
                if np.any(ok):min_cert=min(min_cert,float(low[ok].min()))
                if np.any(active):
                    bad.append(batch[active]);ii=int(np.argmin(low))
                    if worst is None or low[ii]<worst[0]:worst=(float(low[ii]),float(high[ii]),int(cell),int(j[ii]),int(angle[ii]))
                if np.any(high<0):negative.extend(batch[high<0].tolist())
                certified_area+=int(ok.sum())*(rad.bounds[cell+1]-rad.bounds[cell])/(nz*nu)
        rem=np.vstack(bad) if bad else np.empty((0,3),int)
        portion=certified_area/(rad.bounds[-1]-rad.bounds[0])
        p=dict(level=level,rectangles=int(len(rows)),strictly_or_weakly_certified=total,unresolved=len(rem),
               signed_failure_boxes=len(negative),smallest_certified_schur=None if not np.isfinite(min_cert) else min_cert,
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

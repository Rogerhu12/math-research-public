"""Certify the retained finite native biquintic up to the first true center cut.

Differentiate the original Bernstein control nets before subdivision. The row
along the reflected strip is closed against an exact straight cylinder, with
any actual changed binary endpoint jets recorded separately.
"""
import argparse
import json
import time
from pathlib import Path

import numpy as np
from flint import ctx
import r939_enclose_the_actual_wide_native_biquintic_center_and_its_six_support_traces_on_every_source_cell_meeting_the_initial_bridge as donor

I=donor.I
ar=donor.ar
yaw=donor.yaw
NAMES=('area','horizontal_normal','height_speed','height_longitude_jacobian','oriented_section_numerator',
       'center_horizontal_support','upper_tt','upper_determinant','lower_tt','lower_determinant','outer_radius_gap')


def nets(c,ds,du):
    def radial(x):
        return (len(x.l)-1)*(x[1:]-x[:-1])/ds
    def angular(x):
        return (x.l.shape[1]-1)*(x[:,1:]-x[:,:-1])/du
    t=radial(c);u=angular(c)
    return [c,t,u,radial(t),angular(t),angular(u)]


def measurements(polys,ref,radius,test,size):
    x,t,u,a,m,c=[donor.hull(y) for y in polys];x=x+ref
    raw=ar.cross(u,t);area=ar.length(raw)
    if area.l.min()<=0:
        raise ArithmeticError('A raw native tangent plane needs a finer starting split')
    n=raw/area[...,None]
    hnorm=(n[...,0].sq()+n[...,1].sq()).sqrt()
    if hnorm.l.min()<=0:
        raise ArithmeticError('A raw native horizontal normal needs a finer starting split')
    def normal_derivative(y):return (y-n*ar.dot(n,y)[...,None])/area[...,None]
    nt=normal_derivative(ar.cross(m,t)+ar.cross(u,a))
    nu=normal_derivative(ar.cross(c,t)+ar.cross(u,m))
    center=x-radius*n;ct=t-radius*nt;cu=u-radius*nu
    nx=n[...,0]/hnorm;ny=n[...,1]/hnorm
    def tang(y):return nx*y[...,1]-ny*y[...,0]
    zt=ct[...,2];zu=cu[...,2]
    j=(zt*tang(nu)-zu*tang(nt))/hnorm
    q=zt*tang(cu)-zu*tang(ct)
    h=nx*center[...,0]+ny*center[...,1]
    e=ar.dot(t,t);f=ar.dot(t,u);g=ar.dot(u,u)
    l=-ar.dot(n,a);b=-ar.dot(n,m);s=-ar.dot(n,c)
    def form(v):
        d=e+v*l
        return d,d*(g+v*s)-(f+v*b).sq()
    bend=(*form(-radius),*form(test))
    norm=ar.length(x);weak=x[...,1].absup()
    fields=[area,hnorm,zt,j,q,h,*bend,size-norm]
    return center[...,2],fields,norm,weak


def main(args,cfg):
    ctx.prec=160;tick=time.perf_counter();op=cfg['whole_native']
    src=yaw.receiver.op.prior.before.read(args.input/'native',cfg['native']['samples'])
    w=yaw.receiver.old.ports.world.Wide(src,2)
    archive=yaw.outer.before.Archive(args.input/'enlarged_return');family=archive.summary['families'][2]
    frame=next(row for row in family['frames'] if row['time']==0.)
    zl=float(archive.member(frame['mirror_curve'])['z'][0]);r=I(.30)
    rr=I(29794)/100000;size=I(14895)/10000
    mixes=np.stack([archive.member(a['file'])['weights'] for a in family['anchors']])
    mix=np.einsum('i,ijk->jk',yaw.outer.paid.audit.weights(0.),mixes)
    target=np.zeros((2,3,mix.shape[1]));target[0,:,0]=1.;target[1,:,1]=1.
    ends=np.stack([mix[:3],mix[-3:]]);delta=ends-target
    raw=w.table[0].copy();end=raw.copy()
    end[:,0,:,2]=0.;end[:,0,0,2]=.01
    end[:,1:,:,:]=0.;end[:,1,0,2]=1.
    w.table=w.table.copy();w.table[0]=end
    interval_count=len(w.grid)-1
    report=dict(status='running',shape=[interval_count,w.count],center_cut=zl,
        seam_position_z_range=[float(raw[:,0,0,2].min()),float(raw[:,0,0,2].max())],
        seam_exact_before=np.array_equal(raw,end),seam_max_changed=np.max(abs(raw-end),axis=(0,3)).tolist(),
        seam_exact_after=np.array_equal(w.table[0],end),
        original_anchors_literal=np.array_equal(ends,target),anchor_max_error=float(abs(delta).max()),
        actual_anchor_rows=ends.tolist(),limits=list(NAMES),radius=0.30,test_radius=.29794,radial_rows=[])
    lo=np.full(len(NAMES),np.inf);hi_radius=0.;hi_weak=0.;unresolved=[];fail=[];seen=0;outside=0
    def record():
        report.update(seconds=time.perf_counter()-tick,accepted_leaf_boxes=seen,
            outside_leaf_boxes=outside,complete_upper_outer_radius=hi_radius,
            complete_upper_weak_halfwidth=hi_weak,
            certified_minima=[float(v) if np.isfinite(v) else None for v in lo],
            unresolved_count=len(unresolved),strict_failure_count=len(fail))
        (args.out/'summary.json').write_text(json.dumps(report,allow_nan=False)+'\n')
    def run(i,js,level,rids,aids,polys,ref):
        nonlocal seen,outside,hi_radius,hi_weak,lo
        z,vals,R,Y=measurements(polys,ref,r,rr,size)
        lower=np.stack([a.l for a in vals],axis=1);upper=np.stack([a.h for a in vals],axis=1)
        keep=z.l<=zl;passed=keep&(lower.min(axis=1)>0)
        seen+=int(passed.sum());outside+=int((~keep).sum())
        if passed.any():
            lo=np.minimum(lo,lower[passed].min(axis=0))
            hi_radius=max(hi_radius,float(R.h[passed].max()));hi_weak=max(hi_weak,float(Y[passed].max()))
        no=keep&(~passed);definite=no&(z.h<=zl)&(upper.min(axis=1)<0)
        for k in np.where(definite)[0]:
            ix=int(np.argmin(upper[k]))
            fail.append((i,int(js[k]),level,int(rids[k]),int(aids[k]),ix,float(lower[k,ix]),float(upper[k,ix])))
        pending=np.flatnonzero(no&~definite)
        if not len(pending):return
        if level>=op['max_level']:
            for k in pending:
                ix=int(np.argmin(lower[k]))
                unresolved.append((i,int(js[k]),level,int(rids[k]),int(aids[k]),ix,float(lower[k,ix]),float(upper[k,ix])))
            return
        p=[y[:,:,pending,:] for y in polys]
        for side,pz in enumerate(zip(*[donor.halfway(y) for y in p])):
            for arc,ps in enumerate(zip(*[donor.split_angular(y) for y in pz])):
                run(i,js[pending],level+1,2*rids[pending]+side,2*aids[pending]+arc,ps,ref[pending])
    for i in range(interval_count):
        before=(seen,outside,len(unresolved),len(fail))
        for start in range(0,w.count,op['batch']):
            js=np.arange(start,min(start+op['batch'],w.count))
            c,ref,ds,du=donor.controls2(w,i,js);ids=np.zeros_like(js)
            run(i,js,0,ids,ids,nets(c,ds,du),ref)
        after=(seen,outside,len(unresolved),len(fail))
        report['radial_rows'].append([i,float(w.grid[i]),float(w.grid[i+1]),*[b-a for a,b in zip(before,after)]])
        if i%4==0:record()
    report['status']='complete'
    f=args.out/'native-shoulder-cell-ledger.npz'
    np.savez_compressed(f,radial=np.asarray(report['radial_rows']),unresolved=np.asarray(unresolved).reshape(-1,8),
                        failure=np.asarray(fail).reshape(-1,8),old_seam_max=np.max(abs(raw-end),axis=(0,3)),
                        limits=np.asarray(NAMES))
    report['ledger']=donor.digest(f)
    record()

if __name__=='__main__':
    cli=argparse.ArgumentParser()
    for key in ('config','input','out'):cli.add_argument('--'+key,type=Path,required=True)
    args=cli.parse_args();args.out.mkdir(exist_ok=True);main(args,json.loads(args.config.read_bytes()))

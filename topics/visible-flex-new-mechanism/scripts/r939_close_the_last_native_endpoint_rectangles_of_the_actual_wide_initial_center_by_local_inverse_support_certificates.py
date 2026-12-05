"""Continue only the original two-coordinate enclosure's unresolved cells."""
import argparse
import json
import time
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from flint import ctx
import r939_enclose_the_rolling_center_curvature_after_combining_each_donor_with_its_actual_mirror_widths_at_fixed_world_normal as world
import r939_transport_enclosed_support_values_and_tangents_from_genuine_midangles_using_the_radius_of_each_complete_normalized_section as jets
import r939_bound_stationary_normalized_sections_using_the_ten_degree_bernstein_products_of_each_real_width_and_support_weight as poly

f=world.f;I=f.I;yaw=f.donor.yaw

def bank(data,old):
    axes=[I(lo,hi) for lo,hi in zip(data['axis_lo'],data['axis_hi'])]
    return jets.sharp.Sharp(old,f.Table(data['frozen_edges'],data['frozen_lo'],data['frozen_hi']),data['axis_edges'],axes)

def cell_trig(ids,n):
    from flint import arb
    raw,inv=np.unique(np.r_[ids,ids+1],return_inverse=True);a,b=np.split(inv,2)
    theta=arb.pi()*2/n;ex=(f.ar.arbI(theta)/2).sq()*.5
    out=[]
    for trig in (arb.cos,arb.sin):
        values=jets.pack([f.ar.arbI(trig(theta*int(q))) for q in raw])
        out.append(f.ar.inflate(f.hull(values[a],values[b]),ex))
    return out

def main(args,cfg):
    ctx.prec=256;opt=cfg['stationary'];tic=time.perf_counter();out=args.out
    pin=cfg['two_forms'];files=args.input/'two_forms'
    def paid(key):return np.load(files/pin[key]['name'])
    ledger=json.loads((args.input/'products'/cfg['products']['summary']['name']).read_bytes())
    archive=yaw.outer.before.Archive(args.input/'enlarged_return');family=archive.summary['families'][2];par=family['parameters']
    first=next(row for row in family['frames'] if row['time']==0.)
    curve=archive.member(first['mirror_curve']);zl=float(curve['z'][0]);zr=float(curve['z'][-1])
    cap=yaw.receiver.Uniform(1.10,.69,par['H0'],.83,rolling=float(par['r']))
    stop=min(par['stop'],.5*(zr-cap.O),.15*(zr-zl))
    kn=np.r_[np.zeros(6),[.065,.16,.29,.44,.60,.75,.89],np.ones(6)]
    weight=np.einsum('i,ijk->jk',yaw.outer.paid.audit.weights(0.),np.stack([archive.member(q['file'])['weights'] for q in family['anchors']]))
    radial=f.Radial(curve,weight,kn,stop)
    nat=paid('native');old=np.load(args.input/'native_directed'/cfg['native_directed']['field']['name'])
    lo=np.maximum(nat['lower'],old['lower']);hi=np.minimum(nat['upper'],old['upper'])
    lower=bank(paid('lower_inverse'),f.Table(nat['z_edges'],lo,hi))
    raw=np.load(args.input/'first_cover'/cfg['first_cover']['upper']['name'])
    upper=bank(paid('upper_inverse'),f.Table(raw['z_edges'],raw['lower'],raw['upper']))
    src=yaw.receiver.op.prior.before.read(args.input/'native',cfg['native']['samples'])
    native=jets.TrueNative(yaw.receiver.old.ports.world.Wide(src,2),lower)
    prev=np.load(args.input/'products'/cfg['products']['remaining']['name']);rows=prev['boxes'];level=int(prev['level'])
    if np.any(rows[:,0]!=0):raise ArithmeticError('Unexpected non-native piece in the retained endpoint remainder')
    nr=int(prev['initial_radial']);na=int(prev['initial_angular'])
    if not np.array_equal(prev['breaks'],np.array(list(map(float,radial.bounds)))):raise ArithmeticError('The radial parameter partition changed')
    n=na*2**level;total=radial.bounds[-1]-radial.bounds[0]
    cover=Q(ledger['levels'][-1]['parameter_fraction'])*total
    doc=dict(status='native_endpoint_only',inherited_area_fraction=ledger['levels'][-1]['parameter_fraction'],levels=[])
    def save(name,**val):
        p=out/name;np.savez_compressed(p,**val);return f.donor.digest(p)
    def flush():
        doc['seconds']=time.perf_counter()-tic
        (out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    flush()
    doc['status']='isolating_retained_native_inverse_boxes';flush()
    for stage in range(level,opt['last_level']+1):
        nz=nr*2**stage;nu=na*2**stage
        bad=[];negative=[];counts=[];worst=None;min_cert=None;passed=0
        for cell in np.unique(rows[:,0]):
            use=rows[rows[:,0]==cell];a,b=radial.bounds[cell:cell+2]
            held=a>=f.q(zl)+f.q(stop) and b<=f.q(zr)-f.q(stop)
            if held:raise ArithmeticError('The stationary belt was already certified')
            acc=0
            for ii in range(0,len(use),opt['batch']):
                block=use[ii:ii+opt['batch']];j=block[:,1];u=block[:,2]
                z,m,w=radial.box(cell,j,nz)
                # Only the boundary angles used by the retained cells are needed.
                co,si=cell_trig(u,nu)
                for item in w:item[0]=I(np.maximum(0,item[0].l),item[0].h)
                val,_=world.physical(m,w,native,upper,z,co,si,zl,zr,stop,I(500)/299)
                l,h=val.l,val.h
                if np.any(l>=0):
                    q=float(l[l>=0].min());min_cert=q if min_cert is None else min(min_cert,q)
                check=l>=0;acc+=int(check.sum())
                if np.any(~check):
                    bad.append(block[~check].astype(np.int32));g=int(np.argmin(l))
                    if worst is None or l[g]<worst[0]:worst=[float(l[g]),float(h[g]),int(cell),int(j[g]),int(u[g])]
                if np.any(h<0):negative.append(block[h<0].astype(np.int32))
            counts.append([int(cell),len(use),acc]);passed+=acc
            cover+=acc*(b-a)/(nz*nu);doc['current_piece_counts']=counts;flush()
        remain=np.vstack(bad) if bad else np.empty((0,3),np.int32)
        failed=np.vstack(negative) if negative else np.empty((0,3),np.int32);fraction=cover/total
        rec=dict(level=stage,input=len(rows),certified=passed,unresolved=len(remain),strictly_negative=len(failed),
                 parameter_fraction=str(fraction),fraction=float(fraction),by_piece=counts,worst=worst,minimum_new_positive_margin=min_cert)
        doc['levels'].append(rec);doc['local_native_inverse']=[native.ok,native.calls]
        doc['remaining_member']=save('remaining-native-tip-cover.npz',boxes=remain,breaks=prev['breaks'],level=stage,
                                    initial_radial=nr,initial_angular=na)
        if len(failed):doc['negative_member']=save('negative-native-tip-cover.npz',boxes=failed,level=stage)
        flush()
        if len(failed) or not len(remain) or stage==opt['last_level'] or len(remain)*4>opt['max_children']:break
        rows=np.vstack([np.c_[remain[:,0],remain[:,1]*2+i,remain[:,2]*2+j] for i in (0,1) for j in (0,1)]).astype(np.int32)
    doc['status']='complete' if not len(remain) else 'saved_remainder';flush()

if __name__=='__main__':
    cli=argparse.ArgumentParser()
    for k in ('config','input','out'):cli.add_argument('--'+k,type=Path,required=True)
    args=cli.parse_args();args.out.mkdir(exist_ok=True);main(args,json.loads(args.config.read_bytes()))

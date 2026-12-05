"""Direct the full angular support of the original finite and resealed initial centers.

The upper support is evaluated independently at positive and negative normals.
For a positive sum of convex generators, the maximum horizontal radius follows
from a finite net of enclosing support values multiplied by sec(pi/n).
"""
import argparse
import json
import time
from pathlib import Path
import numpy as np
from flint import arb,ctx
import r939_classify_only_the_remaining_stationary_wide_center_sections_and_the_native_endpoint_by_exact_radial_products_and_certified_midangle_jets as src

f=src.f;I=f.I;yaw=src.yaw;ar=f.ar


def main(args,cfg):
    ctx.prec=192;tic=time.perf_counter();op=cfg['whole_bearings']
    archive=yaw.outer.before.Archive(args.input/'enlarged_return')
    fam=archive.summary['families'][2];row=next(v for v in fam['frames'] if v['time']==0.)
    curve=archive.member(row['mirror_curve']);par=fam['parameters']
    zl,zr=[float(curve['z'][k]) for k in (0,-1)]
    cap=yaw.receiver.Uniform(1.10,.69,par['H0'],.83,rolling=float(par['r']))
    stop=min(par['stop'],.50*(zr-cap.O),.15*(zr-zl));kn=np.r_[np.zeros(6),[.065,.16,.29,.44,.60,.75,.89],np.ones(6)]
    W=np.einsum('i,ijk->jk',yaw.outer.paid.audit.weights(0.),np.stack([archive.member(a['file'])['weights'] for a in fam['anchors']]))
    if W.min()<0:raise ArithmeticError('A negative generator mass invalidates the support combination')
    rad=f.Radial(curve,W,kn,stop);pin=cfg['two_forms']
    def load(name):return np.load(args.input/'two_forms'/pin[name]['name'])
    raw=load('native');native=src.bank(load('lower_inverse'),f.Table(raw['z_edges'],raw['lower'],raw['upper']))
    raw=np.load(args.input/'first_cover'/cfg['first_cover']['upper']['name'])
    upper=src.bank(load('upper_inverse'),f.Table(raw['z_edges'],raw['lower'],raw['upper']))
    n=int(op['normals']);angular=f.Angular(n);nx=angular.sectors.co;ny=angular.sectors.si
    sec=ar.arbI(1/(arb.pi()/n).cos())
    scale=ar.arbI((arb(853)/10**14).exp())
    # Original B-spline control rows have small, exactly known binary mass error.
    from fractions import Fraction as Q
    mass=f.wrap(max(sum(Q(float(v)) for v in w) for w in W))
    doc=dict(status='running',actual_rows=[],radial_subdivisions=op['radial_leaves'],
             normals=n,scale_upper=float(scale.h),upper_mass=float(mass.h))
    peak=-np.inf;weak=-np.inf;bottom=np.inf;smallest_weight=np.inf
    def save():
        doc.update(seconds=time.perf_counter()-tic,upper_outer_radius=peak,upper_weak_halfwidth=weak,
                   minimum_center_support=bottom,minimum_source_weight=smallest_weight)
        (args.out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    du=op['radial_leaves']
    for cell in range(len(rad.bounds)-1):
        j=np.arange(du)
        z,axes,ww=rad.box(cell,j,du)
        weights=[]
        for w in ww:
            smallest_weight=min(smallest_weight,float(w[0].l.min()))
            weights.append(I(np.maximum(0,w[0].l),w[0].h)[:,None])
        all_support=[]
        for source,edge,sg in [(native,zl,1),(upper,zr,-1)]:
            t,_,_=f.step((z-edge)*sg,stop);zz=edge+sg*t
            a=source.tight_axis(zz,0)[...,0];b=source.tight_axis(zz,1)[...,0]
            V=[(axes[0][0]/a)[:,None]*nx[None,:],(axes[1][0]/b)[:,None]*ny[None,:]]
            q=f.length(V);zfield=I(np.broadcast_to(zz.l[:,None],q.l.shape),np.broadcast_to(zz.h[:,None],q.h.shape))
            dat=source(zfield,V[0]/q,V[1]/q)[...,0]
            all_support.append(q*dat)
        tx=axes[0][0][:,None]*nx;ty=axes[1][0][:,None]*ny
        v=f.length([tx,ty])
        for k in range(3):all_support.append(v*f.rounded(tx/v,ty/v,k)[0])
        ref=I(np.min(np.stack([y.l for y in all_support]),axis=0))
        if np.min(ref.l)<=0:raise ArithmeticError('A true section needs a positive lower support certificate')
        upper_h=ref*mass
        low_h=I(np.zeros_like(ref.l))
        for w,h in zip(weights,all_support):
            upper_h=upper_h+w*(h-ref)
            low_h=low_h+w*h
        # A direct homogeneous dilation by at most scale bounds any horizontal norm
        # and each of the two independent y supports of the resealed section.
        bound=I(upper_h.h.max(axis=1))*sec*scale
        radius=(z.sq()+bound.sq()).sqrt()+I(.30)
        side=I(np.maximum(upper_h.h[:,n//4],upper_h.h[:,3*n//4]))*scale+I(.30)
        pi=int(np.argmax(radius.h));wi=int(np.argmax(side.h))
        row=[cell,float(rad.bounds[cell]),float(rad.bounds[cell+1]),float(radius.h[pi]),pi,float(side.h[wi]),wi]
        if not np.isfinite(row).all():raise ArithmeticError('Nonfinite full-bearing enclosure')
        peak=max(peak,row[3]);weak=max(weak,row[5]);bottom=min(bottom,float(low_h.l.min()))
        doc['actual_rows'].append(row);save()
    doc.update(status='complete',diameter_upper=float((2*I(peak)).h))
    save()

if __name__=='__main__':
    cli=argparse.ArgumentParser()
    for key in ('config','input','out'):cli.add_argument('--'+key,type=Path,required=True)
    args=cli.parse_args();args.out.mkdir(exist_ok=True);main(args,json.loads(args.config.read_bytes()))

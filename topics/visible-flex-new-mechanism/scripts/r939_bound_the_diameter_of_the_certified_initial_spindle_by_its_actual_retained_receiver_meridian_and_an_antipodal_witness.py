"""Resolve the upper and lower diameter of the exact initial receiver on one meridian."""
import argparse
import json
import time
from math import comb
from pathlib import Path

import numpy as np
from flint import arb,ctx
import r939_make_all_two_jet_interfaces_of_the_initial_rolling_widths_exactly_common_and_bound_the_new_complete_closed_sphere as stitch

yaw=stitch.yaw
ar=stitch.ar


def main(args,cfg):
    ctx.prec=320;tic=time.perf_counter();op=cfg['receiver_diameter']
    old=yaw.outer.before.Archive(args.input/'enlarged_return');fam=old.summary['families'][2]
    row=next(v for v in fam['frames'] if v['time']==0.)
    zr=arb(float(old.member(row['mirror_curve'])['z'][-1]))
    raw=json.loads((args.input/'junction_return'/'summary.json').read_bytes())
    assert raw['passes']
    s=yaw.receiver.Uniform(1.10,.69,fam['parameters']['H0'],.83,rolling=float(fam['parameters']['r']))
    both=stitch.rx.Points(s)
    S,h,H,v,w,r=map(lambda x:arb(float(x)),(s.S,s.h,s.H,s.v,s.width,s.rolling))
    O=H-S*h;g=h*v.sin();C=(1-g*g).sqrt();B=C-w;A=h*h-1
    den=(A+C*C).sqrt();R=S*C/den;Rp=S*A/den**3;Rpp=-3*S*A*C/den**5
    a0=S*h*v.cos()
    b=(a0-w*(R/2-w*Rp/7+5*w*w*Rpp/168))/(C-w/2)
    P=[arb(0) for _ in range(8)]
    for i,chi in enumerate((0,0,0,10,-15,6)):
        for j,d in enumerate((R-w*Rp+w*w*Rpp/2-b,w*Rp-w*w*Rpp,w*w*Rpp/2)):
            P[i+j]+=chi*d
    coeff=[arb(0) for _ in range(9)]
    for j,p in enumerate(P):
        for k in range(j+1):
            coeff[k+1]+=p*comb(j,k)*(-B)**(j-k)/w**j
    def primitive(y):
        sy,cy=y.sin(),y.cos();mom=[y,sy]
        for j in range(2,len(coeff)):mom.append((cy**(j-1)*sy+(j-1)*mom[j-2])/j)
        return sum(d*q for d,q in zip(coeff,mom))
    ga=g.asin();gb=B.acos();J0=primitive(ga);Xg=S*both.elliptic(v)
    def taper(y):
        c=y.cos();t=(c-B)/w
        a=b*c+w*sum(p*t**(j+1)/(j+1) for j,p in enumerate(P))
        x=Xg+b*(y.sin()-g)+primitive(y)-J0
        return x,a,c
    lower=arb(0);sample={};capupper=arb(0);bulkupper=arb(0)
    lo=lambda q:stitch.lo(q)
    hi=lambda q:stitch.hi(q)
    def witness(x,a,c,name,param):
        nonlocal lower,sample
        z=O+a
        if not z-r*c>zr:return
        d=(x*x+z*z).sqrt()
        if d>lower:
            lower=d;sample=dict(part=name,parameter=hi(param),x=hi(x),outer_z=lo(z),
                center_height_margin=lo(z-r*c-zr),norm_lower=lo(d))
    for i in range(33):
        v0=v*i/32;y=v0.sin()
        witness(S*both.elliptic(v0),S*h*v0.cos(),(1-h*h*y*y).sqrt(),'hard',v0)
    count=op['taper_intervals'];a=taper(ga)
    for j in range(count):
        y=ga+(gb-ga)*(j+1)/count;d=taper(y)
        # x grows and a decreases with y since R_m>0. All lateral
        # directions have maximal squared norm when the radial normal lies
        # in the vertical meridian (O>0).
        if not O+a[1]-r*d[2]<zr:
            capupper=capupper.max((d[0]**2+(O+a[1])**2).sqrt())
        witness(*d,'taper',y)
        a=d
    Xc=a[0]-b*gb.sin()
    if not Xc>0 or not O>0 or not b>r:raise ArithmeticError('Unexpected circular receiver center')
    # On the circular part, center z=O+(b-r)cos(y). Retention bounds y.
    margin=O+(b-r)*B-zr
    if not (margin<0 or margin>0):raise ArithmeticError('Cannot classify the circular joint against the retained cut')
    if margin>0:
        cmin=((zr-O)/(b-r)).max(arb(0)).min(arb(1))
        stop=cmin.acos();crit=(Xc/O).atan()
        if crit<gb:y=gb
        elif crit>stop:y=stop
        elif crit>=gb and crit<=stop:y=crit
        else:y=gb.union(stop)
        x=Xc+b*y.sin();a=b*y.cos();bulkupper=(x*x+(O+a)**2).sqrt()
        witness(x,a,y.cos(),'circle',y)
    hard=arb(float(np.nextafter(raw['analytic_cap']['hard_radius'],np.inf)))
    rmax=capupper.max(bulkupper).max(hard).max(arb('1.473357350924')).max(arb('1.395656565'))
    out=dict(status='complete',passes=bool(lower>0),taper_intervals=count,hard_upper=hi(hard),
        taper_upper=hi(capupper),retained_circular_upper=hi(bulkupper),cap_witness=sample,
        center_cut=hi(zr),diameter_lower=lo(2*lower),diameter_upper=hi(2*rmax),
        required_thickness_lower=lo(lower/5),required_thickness_upper=hi(rmax/5),
        seconds=time.perf_counter()-tic)
    (args.out/'summary.json').write_text(json.dumps(out,allow_nan=False)+'\n')


if __name__=='__main__':
    cli=argparse.ArgumentParser()
    for key in ['input','out','config']:cli.add_argument('--'+key,type=Path,required=True)
    args=cli.parse_args();args.out.mkdir(exist_ok=True);main(args,json.loads(args.config.read_bytes()))

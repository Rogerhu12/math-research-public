"""Sharpen the true R540 kernel by integrating complete material angular cells."""
import argparse
import importlib.util
import json
from pathlib import Path
import numpy as np

def load_file(name, path):
    spec=importlib.util.spec_from_file_location(name,path)
    mod=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

old=load_file("density_jets", Path(__file__).with_name("2026-12-07-e68bc6c3-amplitude-negative-band-density-jets.py"))
Ball=old.Ball
def upper(x):
    return float(np.nextafter(np.max(x.c+x.r),np.inf))
def mag(x):
    return float(np.nextafter(np.max(x.mag()),np.inf))
def lower(x):
    return float(np.nextafter(np.min(x.c-x.r),-np.inf))
def exact(s):
    return Ball(float(s),max(1e-32,abs(float(s))*2e-16))
def fee(x,d):
    return x+Ball(0.,float(d)*(1+1e-14))
def observe(z,rows,N):
    tr,co,si=old.fourier_table(N,len(z.ca.c));m=np.arange(len(z.ca.c));a=Ball(.43)
    jac=(1+a*a)/(1-a*a)+2*a*co/(1-a*a)
    jac_y=-2*a*si/(1-a*a)
    def angular(c,k):
        val=old.dot_matrix(c,tr[0]);first=-(old.dot_matrix(c*Ball(m),tr[1]));second=-(old.dot_matrix(c*Ball(m*m),tr[0])) if k==2 else None
        d=3*jac*first
        dd=9*(jac*jac*second+jac*jac_y*first) if k==2 else None
        return val,d,dd
    ell=exact('2.74');tot=[Ball(0.),Ball(0.)];peak=0.;cs=0
    z0=4.671418214845624; zn=6.230920331077978; sw=5.451767316312726
    if abs(rows[0]['l']-(z0+.000100000001))>2e-14 or abs(rows[-1]['r']-(zn-.000100000001))>2e-14:raise ValueError('wrong trimmed roots')
    last=rows[0]['l']
    for row in rows:
        i,l,r=row['i'],row['l'],row['r']
        if last!=l or not z.times[i]<=l<r<=z.times[i+1]:raise ValueError('material gap')
        last=r
        hit=l>=zn-37/2048-.00000000001 and r<=zn-1/1024+.00000000001
        w,u,kk=[Ball.endpoints(*row[key]) for key in ('w','u','k')]
        vcol,pcol,_=old.field(z,i,l,r)
        v,ang,ang2=angular(vcol,2); p,pang,_=angular(pcol,1)
        w0=w*w; W0=2*v-(p*p+ang*ang)/w0
        b0=1-(ang2+u*p)/w0; M0=(pang-u*ang)/w0
        # Base fields come from the unmodified frozen scalar. The following
        # additive enclosures cover both actual selected fields.
        W=old.clip(fee(W0,2.00e-7 if hit else 7.31e-11),.63,4.42428)
        b=old.clip(fee(b0,1.13e-7 if hit else 1.02e-9),.387,7.54)
        M=fee(M0,3.9e-8 if hit else 1.02e-9)
        P,A=fee(p/w,4.3e-8),fee(ang/w,4.3e-8)
        w=fee(w,1.7e-10 if hit else 0.);u=fee(u,2.9e-8 if hit else 0.);w2=w*w
        k=fee(-kk,8.23e-6 if hit else 0.)
        # The true curvature is at least the endpoint-slope bound near a turn.
        # All trimmed central cells are strictly in the true negative band.
        # All trimmed times have distance greater than 1e-6 from both
        # turns. R535 bounds the base -k below by 2.27346e-6 there.
        # On the only changed support R540 instead gives base -k>.0021
        # and a total perturbation smaller than .000012.
        k=old.clip(k,.00000227,9.544)
        speed=k.sqrt(); F=Ball(0.,.00020518 if hit else .000000021)
        g=-u+2*P*(k-w2*F/W)/(w*b)
        transverse=2*speed*(A-(M/b)*P)/W.sqrt()
        col1=.5*(Ball(np.abs(g.c),g.r)+Ball(np.abs(transverse.c),transverse.r))+ell*speed*exact('1.015781')
        col0=.5*g+(2*speed+3*w2*Ball(F.mag())*W.recip()*speed.recip())/(ell*b)*exact('1.469668')
        h=max(0.,upper(col1),upper(col0))
        side=0 if r<=sw else 1
        tot[side]+=Ball(h)*(Ball(r)-Ball(l))
        peak=max(peak,h);cs+=1
    if cs<2000:raise ValueError('unexpected number of material panels')
    return dict(cells=cs,angular=N,trimmedSouth=upper(tot[0]),trimmedNorth=upper(tot[1]),peak=peak)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('scalar',type=Path);p.add_argument('metric',type=Path);p.add_argument('--angles',type=int,default=256); a=p.parse_args()
    print(json.dumps(observe(old.Scalar(a.scalar/'meta.json',a.scalar/'jets.bin'),json.loads(a.metric.read_text()),a.angles),indent=2))

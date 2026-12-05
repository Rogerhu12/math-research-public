"""Certify the uniformly closed spherical receiver patches and their initial whole-body bounds."""
import hashlib,json,sys,time
from pathlib import Path
from flint import arb,ctx

def A(n,d=1):return arb(n)/d

def values(h):
    v=A(836,1000);S=A(11,10);w=A(45,10000)
    g=h*v.sin();c=(1-g*g).sqrt();a=S*h*v.cos()
    den=(h*v.cos())**2
    R=S*c/den.sqrt();d1=S*(h*h-1)/den**A(3,2)
    d2=-3*S*(h*h-1)*c/den**A(5,2)
    bulk=(a-w*(R/2-w*d1/7+5*d2*w*w/168))/(c-w/2)
    return v,S,g,c,a,bulk

def tangential(v,h,S):
    i2=v/2-(2*v).sin()/4
    i4=3*v/8-(2*v).sin()/4+(4*v).sin()/32
    return S*(v-h*h*i2/2-h**4*i4/8)

def sizes(H,n):
    h=A(69,100);v,S,g,c,a,b=values(h);O=H-S*h
    C=tangential(v,h,S)-b*g
    excess=a-b*c
    C+=excess*c/g
    added=((C*C+(O+excess)**2).sqrt()+b).upper()
    old=A(0)
    for i in range(n):
        x=tangential(v*A(i+1,n),h,S);aa=S*h*(v*A(i,n)).cos()
        old=max(old,(x*x+(O+aa)**2).sqrt().upper())
    return dict(original=float(old),spherical_closure=float(added),complete=float(max(old,added)),
                axial_center=float(C.upper()),transverse_center=float(excess.upper()),initial_bulk=float(b.lower()))

def main():
    inp,out=map(Path,sys.argv[1:3]);cfg=json.loads(inp.read_bytes());out.mkdir(exist_ok=True)
    ctx.prec=144;start=time.perf_counter_ns();n=cfg['cells']
    low=A(3);high=A(0)
    for i in range(n):
        h=A(69,100)+A(31,100)*A(i,n).union(A(i+1,n))
        *_,b=values(h);low=min(low,b.lower());high=max(high,b.upper())
    result=dict(status='complete',uniform_minimum=float(low),uniform_maximum=float(high),cells=n,
                initial=[dict(H=H/1000,**sizes(A(H,1000),cfg['latitude_cells'])) for H in cfg['pole_mm']],
                elapsed_ns=time.perf_counter_ns()-start,scope='Whole genuine receiving bodies. No free waist join is attributed a normal tube by this computation.')
    if low<=A(56,100):raise ArithmeticError('Uniform receiver lower radius did not close')
    b=(json.dumps(result,allow_nan=False)+'\n').encode()
    (out/'summary.json').write_bytes(b)
    print('CONSTANT_MERIDIAN_RADIUS_WIDE_RECEIVER_PROOF '+json.dumps(dict(**result,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())),flush=True)
if __name__=='__main__':main()

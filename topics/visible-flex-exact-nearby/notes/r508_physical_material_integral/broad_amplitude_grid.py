"""A separate closed material grid for the physical amplitude Jacobian."""
import argparse,decimal,hashlib,json,math
from pathlib import Path
import numpy as np
from broad_amplitude_chart import Amplitude,Chart,J,Ball,exp_neg,lo,hi,jet_hull

def physical(z):
    c=Ball(.8505963599276036);r=Ball(.717374442700289);y=(z-c)/r;a,b=lo(y),hi(y)
    if b<=-1 or a>=1:return J(0)
    candidates=[];edge=.995
    if a< -edge or b>edge:
        # At d=1-y²<=.01 the exp(1-1/d) times powers d^-j, j<=6,
        # increase with d up to .01. The stated symmetric fee covers three derivatives.
        candidates.append(J(Ball(0.,1e-35),Ball(0.,1e-29),Ball(0.,1e-23)))
    if a<=edge and b>=-edge:
        y=Ball.endpoints(max(a,-edge),min(b,edge))
        h=(Ball(1.)-y*y).recip();e=exp_neg(Ball(1.)-h)
        l1=-2*y*h*h;l2=-2*(1+3*y*y)*h*h*h;l3=-24*y*(1+y*y)*h*h*h*h
        candidates.append(J(e*l1/r,e*(l2+l1*l1)/(r*r),e*(l3+3*l1*l2+l1*l1*l1)/(2*r*r*r)))
    return jet_hull(candidates)

def rng(x):return [lo(x),hi(x)]
def main():
    p=argparse.ArgumentParser();p.add_argument('meta',type=Path);p.add_argument('data',type=Path);p.add_argument('roots',type=Path);p.add_argument('output',type=Path);a=p.parse_args()
    mt=json.loads(a.meta.read_text());data=json.loads(a.data.read_text());rs=json.loads(a.roots.read_text())
    amp=Amplitude(data);base=Chart(data);roots=[Ball.endpoints(*r['root']) for r in rs]
    eta=Ball(mt['eta']);lm=Ball(mt['lambdaMetric']);left=roots[0].c+1.99e-5;right=roots[1].c-1.99e-5
    z=Ball(left)-roots[0];assert lo(z)>0 and hi(z)<2e-5
    # The first fixed material endpoint is within 2e-5 of the precisely priced w_S.
    w0=Ball.endpoints(1.001970958225816,1.001970958225818)
    lw=(Ball.endpoints(0.0019689,0.0019692)+Ball(0.,2.01e-5))
    ctx=decimal.Context(prec=50)
    assert lo(lw)+2.01e-5<float(ctx.ln(decimal.Decimal.from_float(lo(w0)))) and hi(lw)-2.01e-5>float(ctx.ln(decimal.Decimal.from_float(hi(w0))))
    points=[left,right,5.05,6.]+[v for v in mt['times'] if left<v<right]
    t=1.99e-5
    while t<.15:
        points.extend([roots[0].c+t,roots[1].c-t]);t*=1.05
    points=sorted(set(points));out=a.output.open('w');count=0
    def panel(l,r,i=0):
        nonlocal lw,count
        if r-l>.00037:
            m=(l+r)*.5;panel(l,m,i+1);panel(m,r,i+1);return
        try:
            t=Ball.endpoints(l,r);z=t-amp.t0;column=amp.at(t)
            u=base.at(z)+column*eta+physical(z)*lm
            if lo(u.a[1])<=0:raise ArithmeticError('resolve the strictly negative curvature')
        except (ArithmeticError,decimal.InvalidOperation,OverflowError):
            if i>32:raise
            m=(l+r)*.5;panel(l,m,i+1);panel(m,r,i+1);return
        dt=Ball(r)-Ball(l);dom=lw+Ball.endpoints(0.,hi(dt))*u.a[0];w=exp_neg(dom)
        out.write(json.dumps({'l':l,'r':r,'u':rng(u.a[0]),'k':rng(-u.a[1]),'kp':rng(-2*u.a[2]),'w':rng(w),'eta':[rng(v) for v in [column.a[0],column.a[1],2*column.a[2]]]},separators=(',',':'))+'\n')
        lw=lw+dt*u.a[0];count+=1
    for l,r in zip(points[:-1],points[1:]):panel(l,r)
    out.close();print(json.dumps({'count':count,'northernRadius':rng(exp_neg(lw)),'grid':hashlib.sha256(a.output.read_bytes()).hexdigest()}))
if __name__=='__main__':main()

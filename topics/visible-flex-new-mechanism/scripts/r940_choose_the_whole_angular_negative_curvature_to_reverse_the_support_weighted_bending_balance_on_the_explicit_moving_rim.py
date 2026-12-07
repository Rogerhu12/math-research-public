"""Prescribe the negative intrinsic curvature from the full angular endpoint bending balance."""
from pathlib import Path
import json,sys
import numpy as np
from flint import arb
import area
from area import J,sn,cs,rt,ds,cross,vv,dd
from deep import rat,box,sq
import evolve
Q=rat(27,500);E=1-Q**2;P=32*Q*E;K=1/(256*E**4);out=Path('sleeves');out.mkdir(exist_ok=True)
def rim(t,angle):
    u=J(angle,1);q=Q;l=6-17*t/3;c=l+1/l;e=1-q*q
    x=cs(u)*q;y=sn(u)*q;z=x*x*l+y*y/l;d=1-z*c;w=rt(d)
    F=[32*x*(1-q*q/3-z*l*rat(2,3)),32*y*(1-q*q/3-z/l*rat(2,3)),-z*rat(64,3)*(1+w+d)/(1+w)]
    N=[2*w*x*l/e,2*w*y/(l*e),2*d/e-1];tan=[x/P for x in dd(F)]
    f=vv(F);f[2]-=-rat(112,100)+rat(60,100)*t
    N0=vv(N);Nu=dd(N);V=cross(tan,N0)
    return ds(tan,Nu)/P,ds(V,Nu)/P,ds(f,N0)
def profile(u):return rat(3,200)+rat(3,50)*sq((2*u).sin())
def curvature():
    # The two lowest principal curvatures along the zero-width limit can be
    # bounded without dividing by a small tangential principal component.
    todo=[(0,0,0,0)];count=0;dmax=0;beta=rat(31,20)
    while todo:
        a,i,d,step=todo.pop();count+=1;dmax=max(dmax,step)
        dt=(step+1)//2;du=step//2;t=box(rat(a,1<<dt),rat(a+1,1<<dt))
        w=arb.pi()/(2*(1<<du));u=box(i*w,(i+1)*w)
        k,m,_=rim(t,u);D=profile(u)
        if k>0 and (beta*k-D)*(k+beta)+beta*sq(m)>0:continue
        if step>=40:raise ValueError(('curvature',a,i,step))
        if step%2==0:todo.extend([(2*a,i,0,step+1),(2*a+1,i,0,step+1)])
        else:todo.extend([(a,2*i,0,step+1),(a,2*i+1,0,step+1)])
    return [count,dmax]
def integrals():
    for lev in (9,10,11,12,13,14,15,16):
        h=arb.pi()/(2*(1<<lev));total=[arb(0) for _ in range(4)]
        for i in range(1<<lev):
            u=box(i*h,(i+1)*h);k,m,w=rim(arb(0),u);g,n,h1=rim(arb(1),u)
            A=sq(k-g)/(k*g);B=sq(g*m-k*n)/(k*g);first=-K*A-B;last=profile(u)*A-B
            for j,z in enumerate([first,(w+h1)*first,last,(w+h1)*last]):total[j]+=4*h*P*z
        a,b,c,d=total;strip=[(a+3*c)/2,(b+3*d)/2]
        if c>rat(9,10) and d>rat(17,10) and strip[0]>rat(9,10) and strip[1]>rat(18,10):
            return {'n':1<<lev,'four_line_integrals':list(map(str,total)),'two_scaled_strip_integrals':list(map(str,strip)),
                    'negative_edge_lower':['.9','1.7'],'entire_strip_scaled_lower':['.9','1.8']}
    raise ValueError('angular enclosure')
def main():
    arg=sys.argv[1]
    if arg=='directed':
        report=dict(angular_curvature_cover=curvature(),integrals=integrals())
        print(json.dumps(report,indent=2));(out/'uniform-curvature-and-positive-whole-angle-integral.json').write_text(json.dumps(report));return
    evolve.WIDTH=.0005
    def prescribed(s,u,mode):
        z=np.clip(s/evolve.WIDTH,0,1);a=z*z*(3-2*z);weight=np.sin(2*u)**2
        D=.015+.06*weight
        if mode=='shoulder':
            v=max(0.,s-2*evolve.WIDTH)/.007;smooth=v**2/(1+v**2)
            D=(1-smooth)*D+smooth*(.002+.07*weight)
        return (1-a)/(256*(1-evolve.Q**2)**4)-a*D
    evolve.targets=np.unique(np.r_[0,.000125,.00025,.000375,.0005,.00075,.001,.0015,.002,.003,.004,.006,.008,.01,.015,.02,.025,.03,.04,np.arange(.05,.951,.01)])
    evolve.functionK=prescribed;evolve.main()
if __name__=='__main__':main()

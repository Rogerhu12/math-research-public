"""Measure the continuous strong radial equation between the two polar collars."""
import json
import math
import sys
from pathlib import Path

import numpy as np

from r508_material_scalar import AngleField, Ball, Scalar
from broad_phase_mean import poly

E = Ball.endpoints
def mag(a):
    return float(np.nextafter(np.max(a.mag()), np.inf))
def low(a):
    return float(np.nextafter(np.min(a.hull()[0]), -np.inf))
def ball(c):
    return Ball(float(c))
def zero():
    return Ball(0.)
def horner_int(coeff, x, ell, order):
    a = [ball(c) for c in coeff]
    for _ in range(order):
        a = [zero()] + [z/(j+1) for j,z in enumerate(a)]
    y = poly(a,x)
    for _ in range(order):
        y = y*ell
    return y

def bubble(t,l,r):
    A=[0,0,0,1,-3,3,-1]
    B=[0,0,0,-1,5,-9,7,-2]
    ell=ball(6)-ball(5.05)
    if r<=5.05:
        return [[zero() for _ in range(3)] for _ in range(2)]
    if l>=6.:
        return [[ell*ell/280+(t-6)*ell/140,ell/140,zero()],
                [-ell*ell/2520,zero(),zero()]]
    if l<5.05 or r>6.:
        raise ValueError("unpartitioned central balance")
    x=(t-ball(5.05))/ell
    return [[horner_int(c,x,ell,k) for k in (2,1,0)] for c in (A,B)]

def field(AF,i,l,r):
    times=AF.Z.times
    dt=E(l,r)-ball(times[i]);x=dt/(ball(times[i+1])-ball(times[i]))
    both=bubble(E(l,r),l,r)
    z=[]
    for v,b in zip(AF.base(i),AF.bubbles):
        c=[v.at(j+2) for j in range(6)]
        free=[v.at(0)+dt*(v.at(1)+dt*poly([a/((j+1)*(j+2)) for j,a in enumerate(c)],x)),
              v.at(1)+dt*poly([a/(j+1) for j,a in enumerate(c)],x),poly(c,x)]
        z.append([f+b.at(0)*both[0][k]+b.at(1)*both[1][k] for k,f in enumerate(free)])
    return z

def prove(folder):
    Z=Scalar(folder/'meta.json',folder/'jets.bin')
    AF=AngleField(Z,256,arcs=True)
    metric=json.loads((folder/'middle-metric.json').read_text())
    groups=metric['groups'];out=np.zeros((len(groups)-1,16));nrows=np.zeros(len(out),dtype=int)
    for row in metric['rows']:
        l,r,g=row[:3];i=int(np.searchsorted(Z.times,l,side='right')-1)
        if not Z.times[i]<=l<r<=Z.times[i+1] or not groups[g]<=l<r<=groups[g+1]:
            raise ValueError('different clock')
        w0,u0,k0,c,dc,gain=(E(*v) for v in row[3:])
        (v,p,q),(a,pa,_),(aa,_,_)=field(AF,i,l,r)
        qp=w0*Ball(0.,2.047814e-11)
        p=p+qp;v=v+Ball(0.,2.849424e-12)
        a=a+w0*Ball(0.,2.436719e-12)
        q=q+u0*qp+w0*w0*Ball(0.,1.005470e-9)
        pa=pa+w0*w0*Ball(0.,1.001742e-9)+u0*w0*Ball(0.,2.436719e-12)
        aa=aa-u0*qp+w0*w0*Ball(0.,1.002831e-9)
        # R540 both selected shell sums, including the common fixed smoothing.
        if l<=6.230920331077981-.00097656249 and r>=6.230920331077976-.01806640626:
            amp=5.435e-7;dv=Ball(0.,amp*(7/2048)**2*(1+1e-14))
            du=Ball(0.,amp*7/2048*(1+1e-14));dk=Ball(0.,amp)
            w=w0*(1+Ball(0.,2*mag(dv)));u=u0+du;k=k0+dk
            v=v+2.319475*dv;a=a+.788364*dv;aa=aa+3.131726*dv
            p=p+2.319475*du;pa=pa+.788364*du;q=q+2.319475*dk
        else:
            w,u,k=w0,u0,k0
        w2=w*w;K=k/w2;W=2*v-(p*p+a*a)/w2
        C=(aa+u*p)/w2-1;X=(q-u*p)/w2-1;M=(pa-u*a)/w2
        J=(W*W.sqrt()).recip();D=low(-J*C)
        if D<=0 or low(w)<.18:raise ValueError('unclosed real radial coefficient')
        # The older global bound follows from the original unprojected R540
        # strong certificate; its entire wider pair contains both final points.
        F=Ball(0.,1.e-5);V3=2*K+3*F/W
        # Complete pure metric derivative of the true w²FJ, before a weak integration.
        eta=J*(W*dc/w2+(p*(X-C)+2*a*M)*c/w2
               +gain*(-2*(X+C)-4*K*v+F*(-2-3*(2*v-W)/W)))
        def ratio(z):return mag(z)/D
        vals=[1/D,ratio(J*X),2*ratio(J*M),ratio(J*(u*(X-C)+V3*p)),
              ratio(J*(2*u*M+V3*a)),ratio(J*V3),ratio(eta),mag(w),
              1/low(w),mag(u),ratio(J*(X-C)),mag(J),mag(-C*J),mag(J*M),mag(J*X),mag(K)]
        out[g]=np.maximum(out[g],np.array(vals)*(1+4e-13)+1e-180);nrows[g]+=1
    if not np.all(nrows):raise ValueError('empty interval')
    return {'meta':'27cddce, R540 x,y controls; both actual q_m and integrated bubble',
            'physicalAngularBoxes':256,'groups':groups,'cells':nrows.tolist(),
            'keys':['1/Dmin','XJ/Dmin','2MJ/Dmin','radialLower/Dmin',
                    'angularLower/Dmin','JV3/Dmin','absoluteEtaStrong/Dmin',
                    'wmax','invWmax','absU','J(X-C)/Dmin','Jmax','Dmax','absS','absXJ','absK'],
            'upper':out.tolist()}

if __name__=='__main__':
    z=prove(Path(sys.argv[1]))
    print(json.dumps(z,separators=(',',':')),flush=True)

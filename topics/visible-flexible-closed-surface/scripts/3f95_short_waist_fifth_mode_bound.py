"""Pay the entire resonant fifth angular mode at an exactly selected meridian root."""
from fractions import Fraction as Q
from pathlib import Path
import importlib.util
from math import ceil

from mpmath import iv


def module(n):
    sp=importlib.util.spec_from_file_location(n,Path(__file__).with_name(n+'.py'))
    m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m


F=module('3f95_short_waist_outer_field_bounds')
C,B=F.C,F.B
lo,hi=Q('-0.2597319'),Q('-0.2597317')
delta=Q(9,200)
degree=36
K=24
R=Q(28,25)


def primitive(v):
    if v<=delta:return v**5/delta**3-v**6/delta**4+Q(2,7)*v**7/delta**5
    return v*v-delta*v+2*delta*delta/7


def upper(x):
    return Q(ceil(x*(1<<80)),1<<80)


def variation(size,steps=512):
    iv.dps=42;b=F.ivq(lo,hi);D=C.iq(delta)
    E=Q(0);average=Q(0)
    for l,h in [(Q(0),delta),(delta,Q(1))]:
        dt=(h-l)/steps
        for i in range(steps):
            L=l+i*dt;H=L+dt;v=F.ivq(L,H);w=iv.sqrt(2-v*v);y=v*w
            if not l:
                x=v/D;f=1-x+2*x*x/7;fp=5-6*x+2*x*x;fpp=20-30*x+12*x*x
                al=f*fpp/fp**2;be=v*f/fp
            else:
                f=v*v-D*v+2*D*D/7;fp=2*v-D;al=2*f/fp**2;be=f/fp
            yp=2*(1-v*v)/w;ypp=-4*v/w+2*v*(1-v*v)/w**3
            ry=C.iq(Q(3,4))+6*b*y**5;r=C.iq(R)+C.iq(Q(3,4))*y+b*y**6
            a=K*(ry*yp*al-(ry*ypp+30*b*y**4*yp**2)*be)/r
            da=(K*(6*y**5*yp*al-(30*y**4*yp**2+6*y**5*ypp)*be)-a*y**6)/r
            z=F.bnd(abs(a));dz=F.bnd(abs(da))*(hi-lo)*size
            frac=primitive(L)/primitive(H)
            den=1-dt*z*(1-frac)
            if den<=0:raise ArithmeticError('nonpositive local Volterra safety denominator')
            E=upper((E+dt*(z*frac*average+dz))/den)
            average=upper(frac*average+(1-frac)*E)
    return E


class Bound(F.Bound):
    def __init__(self):
        self.pieces=[]
        left,lr=C.certify(lo,1,R,dg=degree,pieces=self.pieces,order=5)
        right,rr=C.certify(hi,1,R,dg=degree,order=5)
        if not left[1]<0<right[0]:raise ArithmeticError('no certified root')
        pc_end=sum(self.pieces[-1][2]);base=left[1]-pc_end
        size=max(B.norm(pc) for _,_,pc,_ in self.pieces)
        dv=variation(size+base)
        self.error=base+dv
        self.L=[];self.pow=[];self.ff=[]
        for l,h,pc,pm in self.pieces:
            self.L.append(2*sum(i*i*abs(c) for i,c in enumerate(pc))/(h-l))
            self.pow.append(B.to_v(pc));self.ff.append(C.Fpoly(l==0))
        self.diagnostic=dict(bracket=[str(lo),str(hi)],endpoint_negative_upper=float(left[1]),
          endpoint_positive_lower=float(right[0]),base=float(base),variation=float(dv),P_global_error=float(self.error),max_polynomial=float(size))


if __name__=='__main__':
    import json
    q=Bound();print(json.dumps(q.diagnostic),flush=True)

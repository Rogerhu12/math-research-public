"""Enclose the complete outer resonant field at a single rigorously selected shooting root."""
from fractions import Fraction as Q
from pathlib import Path
from math import ceil
import argparse, importlib.util, json
from mpmath import iv
from mpmath.libmp import to_rational
sp=importlib.util.spec_from_file_location('cert',Path(__file__).with_name('3f95_short_waist_held_mode_existence.py'))
C=importlib.util.module_from_spec(sp);sp.loader.exec_module(C)
B=C.B
R=Q(28,25);delta=Q(9,200)
lo=Q(-3883029695,10**10);hi=Q(-3883029692,10**10)
def bnd(z):return Q(*to_rational(z._mpi_[1]))
def ivq(a,b):return iv.mpf([C.iq(a).a,C.iq(b).b])
def budgets():
    iv.dps=42;b=ivq(lo,hi);D=C.iq(delta);g=Q(0);gb=Q(0)
    for l,h in zip([Q(0),delta],[delta,Q(1)]):
        dt=(h-l)/256
        for i in range(256):
            v=ivq(l+dt*i,l+dt*(i+1));w=iv.sqrt(2-v*v);y=v*w
            if not l:
                x=v/D;f=1-x+2*x*x/7;fp=5-6*x+2*x*x;fpp=20-30*x+12*x*x
                a=f*fpp/fp**2;be=v*f/fp
            else:
                F=v*v-D*v+2*D*D/7;fp=2*v-D;a=2*F/fp**2;be=F/fp
            yp=2*(1-v*v)/w;ypp=-4*v/w+2*v*(1-v*v)/w**3
            ry=C.iq(Q(3,4))+6*b*y**5;r=C.iq(R)+C.iq(Q(3,4))*y+b*y**6
            z=8*((ry*yp)*a-(ry*ypp+30*b*y**4*yp**2)*be)/r
            bz=(8*(6*y**5*yp*a-(30*y**4*yp**2+6*y**5*ypp)*be)-z*y**6)/r
            g+=Q(ceil(bnd(abs(z))*(1<<27)),1<<27)*dt;gb+=Q(ceil(bnd(abs(bz))*(1<<27)),1<<27)*dt
    return g,gb
def horner(pol,x):
    y=Q(0)
    for a in reversed(pol):y=a+x*y
    return y
class Bound:
    def __init__(self):
        self.pieces=[];left,lr=C.certify(lo,1,R,pieces=self.pieces);right,rr=C.certify(hi,1,R)
        assert left[1]<0<right[0]
        gain,db=budgets();size=max(B.norm(pc) for _,_,pc,_ in self.pieces)
        # The old exact certificate gives an error E at b_lo. Use a new Volterra comparison for the true solution variation.
        # |P_b-P_lo| <= exp(int |A_b|)*|b-b_lo| *int |dA/db| *sup |P_lo|.
        # Each displayed float is only metadata; get the exact E from the verified endpoint interval itself.
        pc_end=sum(self.pieces[-1][2]);base=left[1]-pc_end
        self.error=base+3**ceil(gain)*(hi-lo)*db*(size+base)
        self.L=[];self.pow=[];self.ff=[]
        for l,h,pc,pm in self.pieces:
            self.L.append(2*sum(i*i*abs(c) for i,c in enumerate(pc))/(h-l))
            self.pow.append(B.to_v(pc));self.ff.append(C.Fpoly(l==0))
        self.diagnostic=dict(bracket=[str(lo),str(hi)],endpoint_negative_upper=float(left[1]),endpoint_positive_lower=float(right[0]),gain=float(gain),parameter_gain=float(db),P_global_error=float(self.error),max_polynomial=float(size))
    def enclose(self,l,h):
        for i,(a,b,pc,pm) in enumerate(self.pieces):
            if a<=l<=h<=b:break
        else:raise ValueError('query must fit in one physical polynomial piece')
        mid=(l+h)/2;x=(mid-a)/(b-a)
        pv=horner(self.pow[i],x);fv=horner(self.ff[i],mid)
        av=horner(pm,x)/fv if fv else Q(1)
        e=self.error+(h-l)*self.L[i]/2
        # For the exact integral of the polynomial approximation, q'_*=F'/F(P_*-q_*).
        # v F'/F <=5 in both explicit pieces, and |P_*-q_*| <=v max_{[0,v]} |P'_*|.
        ae=self.error+(h-l)*5*max(self.L[:i+1])/2
        return (pv-e,pv+e),(av-ae,av+ae)
if __name__=='__main__':
    obj=Bound();print(json.dumps(obj.diagnostic))

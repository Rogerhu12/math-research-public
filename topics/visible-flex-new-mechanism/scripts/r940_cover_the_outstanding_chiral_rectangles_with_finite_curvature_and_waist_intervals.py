"""Diagnose saved actual leaves by separating width, center bias and failure of a specific normal inequality."""
import hashlib
import json
import sys
from pathlib import Path
import numpy as np
import r940_continue_the_saved_nonharmonic_chiral_rectangles_using_a_centered_normal_and_tangent_pencil as c
s=c.s
R=s.R
Z=s.Z
O=s.O
pack=s.pack
P=s.P
H=s.H
clamp01=s.clamp01
pos=s.pos
def trigonometry(u,second):
    # A single cell lies in one closed half of 0 <= u <= pi.
    x=P-u if second else u
    length=R(3,4)*P/(2*(R(14,5)-R(1,4)))
    trans=R(1,25)
    v=(x-length+trans/2)/trans
    z=clamp01(v)
    f=z*z*z*(10-15*z+6*z*z)
    df=30*z*z*(1-z)*(1-z)
    ddf=60*z*(1-z)*(1-2*z)
    jump=R(14,5)-R(1,4)
    a=R(14,5)*x-jump*trans*((z*z)*(z*z)*(R(5,2)-3*z+z*z)+pos(v-1))
    if v>=1:a=R(1,4)*x+jump*length
    if v<=0:a=R(14,5)*x
    if second: a=P-a
    e=clamp01((u-R(1,20))/R(3,10))
    b=e*(1-e);p=1-2*e
    a+=R(32,5)*b*b*b*b
    k=R(14,5)-jump*f+R(32,5)*4*b*b*b*p/R(3,10)
    k1=(1 if second else -1)*jump*df/trans+R(32,5)*(12*b*b*p*p-8*b*b*b)/R(3,10)**2
    k2=-jump*ddf/trans**2+R(32,5)*(24*b*p*p*p-72*b*b*p)/R(3,10)**3
    # Enlarge interval dependency safely by intersecting the two analytic global bounds.
    k=k.intersection(H(R(1,4),R(21,5)))
    return (-a.sin(),a.cos()),k,k1,k2

angle_at=trigonometry
s.angle_at=angle_at



class Stable(s.ModeBank):
    def angular(self,u,mid,second,prim):
        T,k,k1,k2=angle_at(u,second);N=(T[1],-T[0]);wa=prim.waist(u,mid,second)
        e=(u.cos(),u.sin());eu=(-e[1],e[0])
        vec=lambda x,y:(x,y,Z)
        quarter=lambda v:tuple((-y,x,z) for x,y,z in v)
        E=(vec(*e),vec(*eu),vec(-e[0],-e[1]))
        A=(vec(wa[0]-e[0],wa[1]-e[1]),vec(T[0]-eu[0],T[1]-eu[1]),vec(-k*N[0]+e[0],-k*N[1]+e[1]))
        raw=(wa,T,(-k*N[0],-k*N[1]))
        old=[[3*E[d0][i]-R(7,2)*raw[d0][i] if i<2 else Z for i in range(3)] for d0 in range(3)]
        fields=[E,quarter(E),A,quarter(A)]
        for j,sine,ax in self.keys:
            v=(j*u).sin() if sine else (j*u).cos()
            d=j*(j*u).cos() if sine else -j*(j*u).sin()
            xs=(v,d,-j*j*v);axis=[]
            for i,x in enumerate(xs):
                val=[Z,Z,Z];val[ax]=x;axis.append(val)
                old[i][ax]+=sum(c.end for c in self.groups[(j,sine,ax)])*x
            fields.append(axis)
        ik=1/k
        if not ik.is_finite():raise ArithmeticError(("curvature reciprocal",str(u),str(k)))
        wanted=[(N[0]*ik,N[1]*ik),tuple(T[i]-(k1*ik*ik)*N[i] for i in range(2)),
            tuple((-k-k2*ik*ik+2*(k1*ik)*(k1*ik)*ik)*N[i]-(k1*ik)*T[i] for i in range(2))]
        correction=tuple(tuple((self.c*wanted[d][i] if i<2 else Z)-old[d][i] for i in range(3)) for d in range(3))
        fields.extend((((Z,Z,O),(Z,Z,Z),(Z,Z,Z)),correction))
        # [world axis, angular derivative, mode]
        return pack(np.asarray(fields,dtype=object).transpose(2,1,0))


def midpoint_waist(self,u,mid,second):
    i=max(0,min(self.n-1,int(mid*self.n)))
    at=s.P*i/self.n
    d=u-at
    T=s.angle_at(at,i>=self.n//2)[0]
    error=s.arb(0,(s.R(21,10)*abs(d).upper()*abs(d).upper()).upper())
    out=tuple(a-b/2+d*t+error for a,b,t in zip(self.left[i],self.half,T))
    if not all(v.is_finite() for v in out):
        print("actual bad primitive",str(u),i,str(at),str(d),str(T),str(error),flush=True)
        return s.Primitive.waist(self,u,mid,second)
    return out



def checked_pack(seq):
    value=raw_pack(seq)
    if not all(np.isfinite(a).all() for a in value):
        keys=np.argwhere(~np.isfinite(value[0]) | ~np.isfinite(value[1]))
        raise ArithmeticError(("directed factor",keys.tolist()))
    return value


raw_pack=pack
pack=checked_pack
s.pack=checked_pack
s.ModeBank=Stable
c.Primitive.waist=midpoint_waist

if __name__=="__main__":
    cfg=json.loads(Path(sys.argv[1]).read_text())
    out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    c.run(cfg,sys.argv[4],sys.argv[2],sys.argv[5],int(sys.argv[6]),out)

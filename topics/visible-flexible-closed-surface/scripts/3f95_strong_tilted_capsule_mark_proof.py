"""Correlated whole-domain proof for the reciprocal-capsule markings."""
import argparse
import hashlib
import importlib.util
import json
from fractions import Fraction as Q
from pathlib import Path

p=Path(__file__).with_name('3f95_strong_tilted_mast_mark_proof.py')
sp=importlib.util.spec_from_file_location('actuator',p)
A=importlib.util.module_from_spec(sp);sp.loader.exec_module(A)
C,M,G=A.C,A.M,A.G


def evaluate(x,ab,hb,trig,jet):
    def atom(a):
        v,dx,du,dxx,dxu,duu=a
        if jet:return C.Jet(v,dx,du),C.Jet(dx,dxx,dxu),C.Jet(du,dxu,duu)
        return v,dx,du
    f,fx,fu=atom(ab)
    h,hx,hu=atom(hb)
    c,s=trig
    arg=f*(2*M.ELL)
    if jet:
        x=C.Jet(x,1);c,s=C.Jet(c,0,-s),C.Jet(s,0,c)
        ev=M.exponential(arg.v)
        scale=C.Jet(ev,ev*arg.x,ev*arg.u)
        cd=c*(2*h).trig(True)-s*(2*h).trig(False)
    else:
        scale=M.exponential(arg)
        cd=c*C.P.periodic(2*h,True)-s*C.P.periodic(2*h)
    metric=1+A.speed(x+f,jet).square()*(1-cd)/2
    g=1+A.speed(x,jet).square()/2
    v=1+fx;k=fu*(2*M.ELL);q=hx*(A.I(1)/M.ELL);w=1+2*hu
    e=(scale*(metric*v.square()+q.square())-g)/g
    mixed=scale*(metric*v*k+q*w)/g.sqrt()
    angular=scale*(metric*k.square()+w.square())-1
    return (e,mixed,angular),(v,v*w-q*k)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('field',type=Path);ap.add_argument('--radial',type=int,default=768)
    ap.add_argument('--angle',type=int,default=256);o=ap.parse_args()
    M.ELL=G.rat(Q(7,6));M.B=G.rat(Q(21,400));A.evaluate=evaluate
    r=A.main(json.loads(o.field.read_text()),o.radial,o.angle)
    print(json.dumps(dict(field=hashlib.sha256(o.field.read_bytes()).hexdigest(),
        source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        complete_geometry_source='d29dbbe4554fc21c47277d213895d7f335a67c6ea14971da3f196a6bbf0c330e',
        actuator='reciprocal-3/8-7/6-21/400',**r),sort_keys=True))

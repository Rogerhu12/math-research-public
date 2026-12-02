"""Directed two-end-leaf tube for the actual mean-plus-cubic finite field."""
import argparse,sys
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import numpy as np

def calculate(a):
    sys.path.insert(0,str(a.source));import forced_field_tube as T
    from finite_window_tube_interval import I,dyad
    from sharp_meridian_cells import sharpen
    z=np.load(a.field);co=z['coeff'];zero=z['zero'].reshape(2,2)
    sha=lambda v:sha256(v.astype('<f8').tobytes()).hexdigest()
    assert sha(co)=='d74313c4a655c4298120de1aa1c628434dd5f5567c4a4580a8d9f4c4a8c002af'
    assert sha(zero)=='eced88559e772ae30baed4dbf1f3a683eb009fca575a952e8677f9e62294dcb8'
    assert np.array_equal(z['knots'],np.r_[np.zeros(6),np.arange(1,256)/256,np.ones(6)])
    print('cubic',sha(co),'zero controls',sha(zero),'tuple',zero.tolist(),flush=True)
    desc=np.array([(j,c,int(c==1)) for j in (3,9) for c in (0,1,2)]+[(0,0,0),(0,2,0)])
    raw={'coeff':co,'desc':desc};base=T.correction_coefficients;original=T.meridian
    def addon(ar,n,pad=True):
        if not pad:return base(ar,n,pad)
        b=base(z,n,False);y=I(np.arange(n)/n,np.arange(1,n+1)/n);side=(np.arange(n)>=n//2).astype(int)
        u=2*y-side;ur=4*u*(1-u);up=8*(1-2*u);u2=ur.sq();u3=u2*ur;u4=u2.sq()
        V=[u4,4*u3*up,12*u2*up.sq()-128*u3]
        t=y*dyad(F(5,2));t=I(np.maximum(0,np.minimum(1,t.a)),np.maximum(0,np.minimum(1,t.b)));one=1-t
        w=1-one.sq()*one*(1+3*t+6*t.sq());w1=75*t.sq()*one.sq();w2=dyad(F(375))*t*one*(1-2*t)
        w=w[:,None];w1=w1[:,None];w2=w2[:,None];e=[w*b[0],w*b[1]+w1*b[0],w*b[2]+2*w1*b[1]+w2*b[0]]
        labels=I(zero[side]);out=[]
        for d in range(3):
            p=V[d][:,None]*labels;out.append(I(np.column_stack((e[d].a,p.a)),np.column_stack((e[d].b,p.b))))
        return out
    T.correction_coefficients=addon;T.meridian=lambda n:sharpen(original(n),n)
    T.calculate(raw,sha(co),a.meridian,a.angular,a.block,None,None)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--source',type=Path,required=True);p.add_argument('--field',type=Path,required=True);p.add_argument('--meridian',type=int,default=2048);p.add_argument('--angular',type=int,default=192);p.add_argument('--block',type=int,default=4);calculate(p.parse_args())

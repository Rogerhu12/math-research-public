"""Recover and diagnose any unbounded arithmetic on the saved chiral rectangles."""
from pathlib import Path
import sys,json
import numpy as np
import r940_continue_the_saved_nonharmonic_chiral_rectangles_using_a_centered_normal_and_tangent_pencil as c
s=c.s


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


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    oldpack=s.pack
    def pack(seq):
        arr=np.asarray(seq,dtype=object)
        for key in np.ndindex(arr.shape):
            if not arr[key].is_finite():
                raise ArithmeticError(("unbounded Arb input",key,str(arr[key])))
        return oldpack(seq)
    s.pack=pack
    probe=s.Primitive(256)
    src=next(Path(sys.argv[2]).rglob("installed-nonharmonic-physical-cap.npz"))
    w=s.ModeBank(np.load(src),cfg)
    for address in (0,25,87,246,391,763):
        u=s.P*s.H(s.R(address,1024),s.R(address+1,1024))
        try:
            phi=c.Primitive.waist(probe,u,(address+.5)/1024,address>=512)
            print("before",address,[str(v) for v in phi])
        except Exception as er:print("before exception",repr(er))
        phi=midpoint_waist(probe,u,(address+.5)/1024,address>=512)
        print("after",address,[str(v) for v in phi],flush=True)
    original_angular=s.ModeBank.angular
    def angular(self,u,mid,side,prim):
        try:return original_angular(self,u,mid,side,prim)
        except ArithmeticError as er:
            T,k,k1,k2=s.angle_at(u,side)
            print("failed curvature input",str(u),mid,str(T),str(k),str(k1),str(k2),
                  str(k**2),str(k**3),str(k1**2),str(1/k),repr(er),flush=True)
            raise
    s.ModeBank.angular=angular
    c.Primitive.waist=midpoint_waist
    # Original args and actual artifact identity remain binding.
    out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    c.run(cfg,sys.argv[4],sys.argv[2],sys.argv[5],int(sys.argv[6]),out)


if __name__=="__main__":main()

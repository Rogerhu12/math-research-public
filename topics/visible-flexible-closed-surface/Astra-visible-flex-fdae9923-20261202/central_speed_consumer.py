"""Directed original R9009 central speed; no fitted descendants are loaded."""
from fractions import Fraction as F
from pathlib import Path
from mpmath import iv
from finite_window_tube_interval import I,dyad,pack,rot,plus,scale,dot,norm2,vals
from interior_parabolic_rings_interval import coefficients,merid
from interior_target_boxes import check as gauss
from target_gauss_interval import trig_cache,mean,primitive
src=Path(__file__).resolve().parent
y=F('.50006154983'); w=F(1,50000); N=8192
cu=trig_cache(N); dh=pack([iv.pi/(3*N)])[0]
left=gauss(y-w,cu,N); right=gauss(y+w,cu,N); ky=gauss(y,cu,N,w)
assert left[1]<0<right[0] and 0<ky[0]<=ky[1]<59

def moment(width):
    cf=coefficients(y,src,src,width=width,original=True)
    base=merid(y,width)
    def j(d,k):
        out=[base[d][0],I(0.),base[d][1]] if k==0 else [I(0.),I(0.),I(0.)]
        for (m,c,p),b in cf.items():
            v=b[d] if isinstance(b[d],I) else dyad(b[d])
            out[c]=out[c]+v*(cu[m,p] if k==0 else m*(1 if p else -1)*cu[m,1-p])
        return tuple(out)
    V=j(1,0); W=plus(j(0,1),rot(j(0,0))); B=plus(j(1,1),rot(V))
    speed=norm2(W).sqrt(); sy=dot(W,B)/speed; r=mean(speed); ry=mean(sy)
    Uu=speed/r; Uuy=(sy-ry*Uu)/r; t=primitive(Uuy,dh)/Uu
    e=mean(norm2(plus(V,scale(W,-t)))*Uu)
    return r,e,ry/e.sqrt()

r,e,swide=moment(w); _,_,spoint=moment(F(0))
assert float(r.b.max())<.36 and float(e.b.max())<4
h=dyad(F(2)*F(36,100)*59*2*w*w)
s=spoint+I(-h.b,h.b)
print('rho entire belt',vals(r),'point rho_s',vals(spoint),'root rho_s',vals(s),flush=True)
assert F(float(r.a.min()))>F('.35805') and F(float(r.b.max()))<F('.35811')
assert F(float(s.a.min()))>F('1.000020') and F(float(s.b.max()))<F('1.000035')
print('original fixed metric central narrow interval verified',flush=True)

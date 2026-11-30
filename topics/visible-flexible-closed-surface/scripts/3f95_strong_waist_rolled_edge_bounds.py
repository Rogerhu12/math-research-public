"""Directed position and nine angular/radial jet rectangles of the 108-mode shoulder edges."""
import argparse
from fractions import Fraction as Q
import hashlib
import importlib.util
import json
from pathlib import Path
import numpy as np

def load(name):
    s=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
B=load('3f95_strong_waist_cooriented_full_bounds')
S=B.S;I,rat,PI=S.I,S.rat,S.D.PI
r0=Q(51,50);rb=Q(267,250);alpha=Q(1,64)
expected='8f1922a2cd9526e599822677a83f1127a10264f355a454e85ec058b9da371e42'
def wide(x,d):
    d=I.co(d)
    return x+I(-d.h,d.h)
def sup(x):return np.maximum(-x.l,x.h)
def unit(x):return I(np.maximum(-1,x.l),np.minimum(1,x.h))
def pair(q):return q.sin(),q.cos()
class Jet:
    def __init__(self,v,d=0,dd=0):self.v,self.d,self.dd=map(I.co,(v,d,dd))
    @staticmethod
    def of(a):return a if isinstance(a,Jet) else Jet(a)
    def __add__(self,b):
        b=self.of(b);return Jet(self.v+b.v,self.d+b.d,self.dd+b.dd)
    __radd__=__add__
    def __neg__(self):return Jet(-self.v,-self.d,-self.dd)
    def __sub__(self,b):return self+-self.of(b)
    def __rsub__(self,b):return self.of(b)+-self
    def __mul__(self,b):
        b=self.of(b);return Jet(self.v*b.v,self.d*b.v+self.v*b.d,self.dd*b.v+2*self.d*b.d+self.v*b.dd)
    __rmul__=__mul__
    def __truediv__(self,b):
        b=self.of(b);i=I(1)/b.v
        return self*b.compose(i,-i.square(),2*i*i.square())
    def compose(self,v,d,dd):return Jet(v,d*self.d,dd*self.d.square()+d*self.dd)
    def sqrt(self):
        w=self.v.sqrt();i=I(1)/w
        return self.compose(w,i/2,-i*i.square()/4)
    def sin(self):
        s=S.D.small_trig(self.v);c=S.D.small_trig(self.v,True)
        return self.compose(s,c,-s)
    def cos(self):
        s=S.D.small_trig(self.v);c=S.D.small_trig(self.v,True)
        return self.compose(c,-s,-c)
def trig(n,j,k=1,cos=False,width=True):
    # The cell is xi in [2*pi*j/n,2*pi*(j+1)/n]. Midpoint angles are rational turns.
    num=((2*j+1)*k+(n//2 if cos else 0))%(2*n)
    sign=np.where(num>n,-1,1);a=num%n;a=np.minimum(a,n-a)
    center=S.D.small_trig(I(a)*PI/n)*I(sign)
    return unit(wide(center,k*PI/n)) if width else center
def cumulative(x):
    # Prefix of one real integral per cell; all additions receive outward rounding.
    low=[0.];hi=[0.]
    for l,h in zip(x.l,x.h,strict=True):
        low.append(S.D.down(low[-1]+l));hi.append(S.D.up(hi[-1]+h))
    return I(low,hi)
def anyprefix(cells,prefix):
    return prefix[:-1]+I(np.minimum(0,cells.l),np.maximum(0,cells.h))
def toworld(v,c,s):return [v[0]*c-v[1]*s,v[0]*s+v[1]*c,v[2]]
def tolocal(v,c,s):return [v[0]*c+v[1]*s,v[1]*c-v[0]*s,v[2]]
def analytic(n):
    if n%6:raise ValueError('six equal sectors required')
    j=np.arange(n,dtype=np.int64)
    ds=2*PI/n
    f3,g3=trig(n,j,3),trig(n,j,3,True)
    k=rat(Q(1))+rat(2*alpha**2)+S.box(-12*alpha**4,alpha**4/12)
    lam=(k.square()-1).sqrt()
    ell=Jet(f3,3*g3,-9*f3)*rat(alpha);d=Jet(g3,-3*f3,-9*g3)*rat(3*alpha)
    sl,cl=pair(ell);w=(cl*cl+d*d).sqrt()
    # Delta = xi-u. Only the small derivative 1-w/k is integrated.
    dcells=ds*(1-w.v/k)
    delta=anyprefix(dcells,cumulative(dcells))
    sd,cd=pair(Jet(delta,1))
    T=[-cl*sd,cl*cd,sl]
    normal=[(-cl*cd+d*sl*sd)/w,(-cl*sd-d*sl*cd)/w,d*cl/w]
    binormal=S.cross(T,normal)
    e=[(-x+y*lam)/k for x,y in zip(normal,binormal,strict=True)]
    N=S.cross(e,T);U=(cl*cl+2*d*d)*sl-9*cl*ell
    beta=(U*(-k/lam))/(w*w*w);A=[q*(beta*beta)*(lam/rat(r0)) for q in N]
    rate=k/w.v
    def deriv(row):
        return [[a.v for a in row],[a.d*rate for a in row],[(a.dd-a.d*w.d/w.v)*rate.square() for a in row]]
    er=[[1,0,0],[0,1,0],[-1,0,0]]
    e=[[(v-I(ref)) for v,ref in zip(row,er[i],strict=True)] for i,row in enumerate(deriv(e))]
    A=deriv(A)
    # Frame for a general material angle u along this xi interval.
    cx,sx=trig(n,j,cos=True),trig(n,j)
    cu=unit(cx*cd.v+sx*sd.v);su=unit(sx*cd.v-cx*sd.v)
    tu=deriv(T);dg=[rat(r0)*(a-v) for a,v in zip(tu[0],er[1])]
    ddg=[rat(r0)*(a-v) for a,v in zip(tu[1],er[2])]
    integrand=toworld(dg,cu,su)
    blocks=[z*(w.v/k)*ds for z in integrand]
    sums=[cumulative(z) for z in blocks]
    # Reflection in the meridian plane gives y(0)=0. D3 gives
    # G_x(0)=-2*int_0^{2pi/3} G_x'/3; G_z(0)=-int_0^pi G_z'/2.
    start=[-sums[0][n//3]*rat(Q(2,3)),I(0),-sums[2][n//2]/2]
    gamma=tolocal([v+anyprefix(z,p) for v,z,p in zip(start,blocks,sums)],cu,su)
    return [gamma,dg,ddg],e,A,delta,cu,su

def read_edges(path,n):
    if hashlib.sha256(Path(path).read_bytes()).hexdigest()!=expected:raise ValueError('wrong shoulder')
    with np.load(path,allow_pickle=False) as q:c=q['coeff']
    if c.shape!=(97,3,109,3) or np.any(c[0]) or not np.isfinite(c).all():raise ValueError('unexpected finite field')
    gamma,e,A,delta,cu,su=analytic(n);j=np.arange(n)
    M=c.shape[2];p=[[[I(0) for _ in range(3)] for _ in range(3)] for _ in range(3)]
    # Fourier coefficients are world Cartesian. Estimate each finite mode in the
    # actual angular cell without growing a repeated-power interval to degree 108.
    for k in range(M):
        midC=trig(n,j,k,True,False);midS=trig(n,j,k,False,False)
        radius=k*(PI/n+I(sup(delta)))
        C=unit(wide(midC,radius));T=unit(wide(midS,radius))
        for d in range(3):
            a=(1 if k==0 else 2)*(1j*k)**d*c[-1,:,k,:]
            if not np.all(a==0):
                # Multiplication by k^d above is an exact integer times a binary coefficient only
                # when exponent alignment permits. Apply the integer inside the interval instead.
                rot=((I(1),I(0)),(I(0),I(1)),(-I(1),I(0)))[d]
                scale=(1 if k==0 else 2)*k**d
                for i in range(3):
                    for v in range(3):
                        w=c[-1,i,k,v]
                        re=rot[0]*I(w.real)-rot[1]*I(w.imag)
                        im=rot[0]*I(w.imag)+rot[1]*I(w.real)
                        p[i][d][v]=p[i][d][v]+scale*(re*C-im*T)
    for i in range(3):
        for d in range(3):p[i][d]=tolocal(p[i][d],cu,su)
    left=[gamma,e,A];right=[]
    dr=rat(rb-r0)
    for i in range(3):
        tab=[]
        for d in range(3):
            row=[]
            for v in range(3):
                z=[gamma[d][v]+dr*e[d][v]+dr.square()*A[d][v]/2,e[d][v]+dr*A[d][v],A[d][v]][i]
                row.append(z+p[i][d][v])
            tab.append(row)
        right.append(tab)
    # Both sides here are in the instantaneous material cylindrical frame,
    # with angular derivatives still denoting derivatives of Cartesian position.
    C=unit(wide(trig(n,j,3,True,False),3*(PI/n+I(sup(delta)))))
    T=unit(wide(trig(n,j,3,False,False),3*(PI/n+I(sup(delta)))))
    f=S.flat(rat((rb-r0)*10))[9:]
    for i in range(3):
        z=rat(S.eps*10**i)*f[i]
        old=[z*(rat(Q(-707,1000))+rat(Q(1,40))*C),-z*rat(Q(3,40))*T,-z*rat(Q(9,40))*C]
        for d in range(3):
            left[i][d][2]=-left[i][d][2]
            right[i][d][2]=-right[i][d][2]-old[d]
    return left,right,C,T

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('field');ap.add_argument('--angles',default=768,type=int)
    args=ap.parse_args();left,right,_,_=read_edges(args.field,args.angles)
    print(json.dumps([[float(max(np.max(sup(q)) for q in z)) for row in tab for z in row] for tab in (left,right)]))

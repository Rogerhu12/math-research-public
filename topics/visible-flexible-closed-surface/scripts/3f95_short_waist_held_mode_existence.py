"""Certified signed shooting for the actual flat-grip waist and both literal thickness windows."""
import importlib.util
from fractions import Fraction as Q
from pathlib import Path
import json
import numpy as np
from scipy.fft import dct
from mpmath import iv
from mpmath.libmp import to_rational
from math import ceil

def module(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    obj=importlib.util.module_from_spec(spec);spec.loader.exec_module(obj);return obj

H=module('3f95_short_waist_held_positions')
B=module('3f95_short_waist_mode_existence')
add,scale,mul,pow=B.add,B.scale,B.mul,B.power
one=[Q(1)];delta=Q(9,200);flat=Q(3,25)

def product(*p):
    out=one
    for q in p:out=mul(out,q)
    return out

def evalpoly(p,x):
    out=[Q(0)]
    for k in reversed(p):out=add(mul(out,x),[k])
    return out

def deriv(p):return [k*z for k,z in enumerate(p) if k]
def Fpoly(first):
    if first:return [Q(0)]*5+[1/delta**3,-1/delta**4,Q(2,7)/delta**5]
    return [2*delta**2/7,-delta,Q(1)]

def iq(a):return iv.mpf(a.numerator)/a.denominator
def gain(b,side,R,order=3):
    iv.dps=40
    total=Q(0);floor=Q(1);d=iq(delta);bb=iq(b);ri=iq(R)
    for l,h in zip((Q(0),delta),(delta,Q(1))):
        for i in range(512):
            vl=l+(h-l)*i/512;vh=l+(h-l)*(i+1)/512
            v=iv.mpf([iq(vl).a,iq(vh).b]);w=iv.sqrt(2-v*v);y=side*v*w
            yp=side*2*(1-v*v)/w;ypp=side*(-4*v/w+2*v*(1-v*v)/w**3)
            r=ri+iq(Q(3,4))*y+bb*y**6
            ry=iq(Q(3,4))+6*bb*y**5;rv=ry*yp;rvv=ry*ypp+30*bb*y**4*yp**2
            if l==0:
                x=v/d;p5=1-x+2*x*x/7;p4=5-6*x+2*x*x;p3=20-30*x+12*x*x
                al=p5*p3/p4**2;be=v*p5/p4
            else:
                ff=v*v-d*v+2*d*d/7;fp=2*v-d;al=2*ff/fp**2;be=ff/fp
            val=(order*order-1)*(rv*al-rvv*be)/r
            bound=Q(*to_rational(abs(val)._mpi_[1]));lower=Q(*to_rational(r._mpi_[0]))
            total+=Q(ceil(bound*(1<<28)),1<<28)*(vh-vl);floor=min(floor,lower)
    return total,Q(floor.numerator*(1<<32)//floor.denominator,1<<32)

def certify(b,side,R,dg=34,pieces=None,order=3):
    grid=[Q(0),delta,Q(1,10),Q(1,4),Q(1,2),Q(3,4),Q(1)]
    k=Q(order*order-1);a=Q(3,4)
    integrated=Q(0);p0=Q(1);worst=Q(0);g,rmin=gain(b,side,R,order)
    for l,h in zip(grid,grid[1:]):
        hh=h-l;V=add([l],scale(B.V,hh));Y=add([Q(2)],scale(pow(V,2),-1));Y2=pow(Y,2)
        P6=product(pow(V,6),pow(Y,3));D6=B.to_v(P6)
        P6v=scale(B.from_v(deriv(D6)),1/hh);P6vv=scale(B.from_v(deriv(deriv(D6))),1/hh**2)
        vc=(1+np.cos(np.pi*(np.arange(dg)+.5)/dg))/2
        vp=float(l)+float(hh)*vc
        r,rv,rvv,ff,fpv,fppv=H.terms(vp,float(b),side,float(R),float(delta))
        A0=float(k)*(rv*fppv-rvv*fpv)/(r*fpv**2)
        fg,wg=np.polynomial.legendre.leggauss((dg+11)//2)
        xi=vc[:,None]*(1+fg)/2
        tphys=float(l)+float(hh)*xi
        integ=H.F(tphys,float(delta))[1]*wg[None,:]*float(hh)*vc[:,None]/2
        mat=np.zeros((dg+1,dg+1));mat[0]=(-1.)**np.arange(dg+1)
        for k0 in range(dg+1):
            cf=np.polynomial.chebyshev.Chebyshev.basis(k0)
            mat[1:,k0]=2/float(hh)*cf.deriv()(2*vc-1)-A0*np.sum(integ*cf(2*xi-1),axis=1)
        cf=np.linalg.solve(mat,np.r_[float(p0),A0*float(integrated)])
        pc=[Q(float(v)) for v in cf];pc[0]+=p0-sum(v*(-1)**i for i,v in enumerate(pc))
        p0=sum(pc);pv=scale(B.from_v(deriv(B.to_v(pc))),1/hh)
        f=Fpoly(l==0);fp=deriv(f);fpp=deriv(fp)
        prim=B.to_v(product(pc,evalpoly(fp,V)))
        pm=[integrated]+[p*hh/(j+1) for j,p in enumerate(prim)]
        if pieces is not None:
            pieces.append((l,h,pc,pm))
        integrated=sum(pm)
        if l==0:
            assert pm[:5]==[0]*5
            M=scale(B.from_v(pm[5:]),1/hh**5)
            fpc=evalpoly(fp[4:],V);fppc=evalpoly(fpp[3:],V);fac=V
            den=rmin/delta**6
        else:
            M=B.from_v(pm);fpc=evalpoly(fp,V);fppc=evalpoly(fpp,V);fac=one
            den=rmin*(2*l-delta)**2
        # Multiply the differential residual by the positive r*(2-v²)^(3/2)*F'^2.
        # On the first interval the common v^8 is removed algebraically.
        dv=product(pv,pow(fpc,2));fyv=add(one,scale(pow(V,2),-1))
        rvpl=scale(product(fyv,Y),2*a*side);rvro=scale(product(P6v,Y),b)
        rrpl=scale(product(V,add(scale(Y,-4),scale(fyv,2))),a*side)
        rrro=scale(product(P6vv,Y),b)
        couple=lambda x,x2:scale(product(M,add(product(x,fppc),scale(product(x2,fac,fpc),-1))),-k)
        plain=add(scale(product(V,Y2,dv),a*side),couple(rvpl,rrpl))
        radical=add(product(Y,add([R],scale(P6,b)),dv),couple(rvro,rrro))
        sq=B.sqrtq(Q(2))[0];w=[sq];term=Q(1);pw=one;v2=pow(V,2)
        for j in range(1,65):
            term*=-(Q(3,2)-j)/(2*j);pw=mul(pw,v2);w=add(w,scale(pw,term*sq))
        defect=(B.norm(add(plain,mul(radical,w)))+B.norm(radical)/(1<<62))/den
        worst=max(worst,defect)
    err=worst*3**ceil(g)
    if err>=abs(p0)/2:raise ArithmeticError((side,str(b),float(worst),float(g),float(p0),float(err)))
    return (p0-err,p0+err),dict(b=str(b),side=side,gain=float(g),defect=float(worst),error=float(err),endpoint=float(p0))

if __name__=='__main__':
    for side,R,bs in [(1,1+flat,(Q(-389,1000),Q(-387,1000))),(-1,Q(1),(Q(200,1000),Q(204,1000)))]:
        ends=[]
        for b in bs:
            enc,row=certify(b,side,R);ends.append(enc);print(json.dumps(row),flush=True)
        assert ends[0][1]<0<ends[1][0] or ends[1][1]<0<ends[0][0]


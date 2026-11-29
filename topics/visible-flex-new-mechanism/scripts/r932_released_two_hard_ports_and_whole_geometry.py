"""R932 complete physical fields and three independent variations of the marked end geometries."""
from fractions import Fraction as Q
from functools import lru_cache
from math import factorial
import numpy as np

from r859_material_two_jets_with_variations import Jet,lift,variable,positive_inverse
from r912_displaced_circular_meridian_and_folded_sheet import (
    A,C,H,FRONT,T,END,R,RIM,TOP,FOLD,PREFIX,add,connector,fparts,poly,smooth)
from r925_nonrigid_mixed_harmonic_waist_and_asymmetric_cap import (
    IDENT as OLD,DELAY,basis,labels as shape_labels,mixed_support,radial_cells)


IDENT='R932-release-both-end-shapes-and-visible-fixed-cap-v1'
PORTS=(('port','waist'),('port','bend-positive'),('port','bend-ratio'))
D0=A+R


def labels(nr,na):
    return list(PORTS)+shape_labels(nr,na)


def parameters(q,d):
    vals=np.asarray(q,dtype=float);direction=np.asarray(d,dtype=float)
    if vals.shape!=(3,) or direction.shape!=(3,) or not np.isfinite(np.r_[vals,direction]).all():
        raise ValueError('invalid R932 three-port controls')
    t=np.tanh(vals)
    def mapped(i,center,half):
        return Jet(coefficients={(0,0,0):center+half*t[i],
                                 (0,0,1):half*(1-t[i]**2)*direction[i]})
    e=mapped(0,.0125,.0075);plus=mapped(1,.0025,.0015);ratio=mapped(2,.625,.125)
    return e,plus,plus*ratio


def waist(phi,eta):
    angle=variable(np.asarray(phi,dtype=float),(0,1,0))
    def phase(x):
        s2,_=(2*x).sincos();s3,c3=(3*x).sincos()
        return x+eta/D0*(-.75*s2-2./3*(s3+1-c3))
    def speed(x):
        _,c2=(2*x).sincos();s3,c3=(3*x).sincos()
        return 1+(eta/D0)*(-1.5*c2-2*(s3+c3))
    def scalar(x):
        return x+float(eta.value)/D0*(-.75*np.sin(2*x)-2./3*(np.sin(3*x)+1-np.cos(3*x)))
    answer,_=positive_inverse(angle,angle.value-.12,angle.value+.12,phase,speed,scalar_primitive=scalar)
    return answer


@lru_cache(maxsize=128)
def bend_tables(binary_b):
    b=Q.from_float(binary_b);val={};db={}
    for j in range(1,11):
        sign=(-1)**(j//2)
        val[j]=sign*b**j/factorial(j)
        db[j]=sign*b**(j-1)/factorial(j-1)
    def rows(coeff):
        dst=[]
        for a,h,terms in FOLD:
            pc,ps=(Q(0),),(Q(0),)
            for j,z in terms.items():
                row=tuple(coeff[j]*k for k in z)
                if j%2:ps=add(ps,row)
                else:pc=add(pc,row)
            dst.append((a,h,tuple(map(float,pc)),tuple(map(float,ps))))
        ends=[float(sum(coeff[j]*PREFIX[j] for j in coeff if j%2==kind)) for kind in (0,1)]
        return dst,ends
    return rows(val),rows(db)


def fold(x,b):
    # Both Cartesian displacements share the primitive used for their material and design derivatives.
    mag=x.where(x.value>=0,-x)
    def field(tables):
        rows,ends=tables;cx,bz=map(lift,ends)
        for lo,hi,pc,ps in rows:
            use=(mag.value>=lo)&(mag.value<hi)
            if np.any(use):
                u=(mag.where(use,lo)-lo)/(hi-lo)
                cx=poly(pc,u).where(use,cx);bz=poly(ps,u).where(use,bz)
        return cx.where(x.value>=0,-cx),bz.where(x.value>=0,-bz)
    table,derivative=bend_tables(float(b.value))
    x0,z0=field(table)
    if np.any(b.at(0,0,1)):
        dx,dz=field(derivative)
        tangent=Jet(coefficients={(0,0,1):b.at(0,0,1)})
        return x0+tangent*dx,z0+tangent*dz
    return x0,z0


def bend(x,y,z,bp,bm):
    dxp,dzp=fold(x,bp);dxm,dzm=fold(x,bm)
    dx=dxp.where(x.value>=0,dxm);dz=(-dzp).where(x.value>=0,dzm)
    window=smooth((z-.45)/.40)
    return [x+window*dx,y,z+window*dz]


def source(name,t,phi,portq,portv):
    eta,bp,bm=parameters(portq,portv)
    t,p=np.broadcast_arrays(np.asarray(t,float),np.asarray(phi,float))
    u=variable(t,(1,0,0));a=variable(p,(0,1,0))
    if name=='plate':
        if np.any((t<0)|(t>.10000000000001)):raise ValueError('outside registered end plate')
        sn,cs=a.sincos();rho=RIM-u
        Y=bend(rho*cs,rho*sn,lift(TOP),bp,bm)
    elif name=='return':
        if np.any((t<T)|(t>END)):raise ValueError('outside registered return')
        Y=bend(*connector(u,a,0.),bp,bm)
    elif name=='bridge':
        if np.any((t<0)|(t>T)):raise ValueError('outside registered bridge')
        v=u/T;arg=(v-DELAY)/(1-DELAY)
        f,fp=fparts(arg.where(arg.value>0,0.));speed=fp/(T*(1-DELAY))
        intro=waist(p,eta);mix=smooth((v-.15)/.65)
        theta=intro+mix*(a-intro);sn,cs=theta.sincos()
        h,ht=mixed_support(theta)
        support=A+.10*f+(1-f)*(C*cs+eta*h)
        turn=(1-f)*(-C*sn+eta*ht)
        hz=speed*(.10-C*cs-eta*h);ll=(1+hz**2).sqrt()
        Y=bend((support+R/ll)*cs-turn*sn,(support+R/ll)*sn+turn*cs,
               H+FRONT+u-R*hz/ll,bp,bm)
    else:raise ValueError('unknown whole material chart')
    return Y,t.shape


def material_grid(order,independent):
    return radial_cells(OLD,order,independent)


def six_arrays(field,shape,variation=False):
    return np.stack([np.stack([np.broadcast_to(z.at(i,j,int(variation)),shape) for z in field],axis=-1)
                     for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))],axis=-2)


def registered_fields(patch,t,p,labs,q,d):
    if tuple(map(tuple,labs[:3]))!=PORTS or len(q)!=len(d) or len(labs)!=len(q):
        raise ValueError('missing released R932 ports or physical axes')
    field,shape=source(patch,t,p,q[:3],d[:3])
    Y=six_arrays(field,shape);dy=six_arrays(field,shape,True)
    for i in range(3,len(q)):
        if q[i] or d[i]:
            b=basis(labs[i],t,p,patch)
            Y+=q[i]*b;dy+=d[i]*b
    if not np.isfinite(Y).all() or not np.isfinite(dy).all():
        raise ArithmeticError('nonfinite whole R932 physical field')
    return Y,dy

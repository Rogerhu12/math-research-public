"""Correlated interval Gram on the exact material map, including general tilt and centerline profiles."""
import argparse
from fractions import Fraction as Q
import hashlib
import importlib.util
import json
import math
from pathlib import Path

import numpy as np


def load(name):
    p=Path(__file__).with_name(name+'.py')
    s=importlib.util.spec_from_file_location(name,p)
    m=importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


P=load('3f95_strong_tilted_centers_proof')
B=load('3f95_strong_tilted_profile_bvp')
G,I=P.G,P.I


def absmax(v):
    return I(np.maximum(-v.l,v.h))


def widen(c,r):
    return c+I(-r.h,r.h)


def radial_basis(c,n):
    degree=len(c)-1
    ctrl=[Q(0)]*(degree+5)
    for j,val in enumerate(c):
        ctrl[j+1]=Q(float(val))*math.comb(degree,j)/math.comb(degree+4,j+1)
    x=I(2*np.arange(n)+1)/(2*n)
    half=I(1)/(2*n)
    center=[]
    for order in range(4):
        b=[G.rat(z) for z in ctrl]
        while len(b)>1:b=[(1-x)*a+x*c for a,c in zip(b,b[1:])]
        center.append(b[0])
        ctrl=[(len(ctrl)-1)*(y-x) for x,y in zip(ctrl,ctrl[1:])]
    maximum=G.rat(max(map(abs,ctrl)))
    full=[None]*4
    for order in reversed(range(4)):
        full[order]=widen(center[order],half*maximum)
        maximum=absmax(full[order])
    return full,center


class Jet:
    """Value, x derivative, angular derivative over one material rectangle."""
    def __init__(self,v,dx=0,du=0):
        self.v=I.co(v);self.x=I.co(dx);self.u=I.co(du)
    @staticmethod
    def as_jet(z):
        return z if isinstance(z,Jet) else Jet(z)
    def __add__(self,o):
        o=self.as_jet(o)
        return Jet(self.v+o.v,self.x+o.x,self.u+o.u)
    __radd__=__add__
    def __neg__(self):
        return Jet(-self.v,-self.x,-self.u)
    def __sub__(self,o):return self+-self.as_jet(o)
    def __rsub__(self,o):return -self+self.as_jet(o)
    def __mul__(self,o):
        o=self.as_jet(o)
        return Jet(self.v*o.v,self.x*o.v+self.v*o.x,self.u*o.v+self.v*o.u)
    __rmul__=__mul__
    def __truediv__(self,o):
        o=self.as_jet(o);v=self.v/o.v
        return Jet(v,(self.x-v*o.x)/o.v,(self.u-v*o.u)/o.v)
    def square(self):
        return Jet(self.v.square(),2*self.v*self.x,2*self.v*self.u)
    def sqrt(self):
        v=self.v.sqrt()
        return Jet(v,self.x/(2*v),self.u/(2*v))
    def trig(self,cosine):
        val=P.periodic(self.v,cosine)
        dv=-P.periodic(self.v) if cosine else P.periodic(self.v,True)
        return Jet(val,dv*self.x,dv*self.u)


def evaluate(x,ca,ch,angle,phys,jet):
    def trig(z,cosine):
        return z.trig(cosine) if jet else P.periodic(z,cosine)
    def build(table):
        v,dx,du,dxx,dxu,duu=table
        if jet:
            return Jet(v,dx,du),Jet(dx,dxx,dxu),Jet(du,dxu,duu)
        return v,dx,du
    a,ax,au=build(ca)
    h,hx,hu=build(ch)
    co,sn=angle
    if jet:
        x=Jet(x,1)
        co,sn=Jet(co,0,-sn),Jet(sn,0,co)
        par=[Jet(v) for v in phys]
        pi=Jet(G.PI)
    else:
        par=phys
        pi=G.PI
    d=1+a
    pp=a+2*x*ax
    p,l,q=1+pp,1+hu,2*x*hx
    y=x*d.square()
    cv=co*trig(h,True)-sn*trig(h,False)
    _,bx,_,c,_,_,_,_=B.data_at(y,par,pi,lambda t:trig(t,True),lambda t:trig(t,False))
    lam=(c+2*y*bx*cv).square()
    base=(-3*x*(1-x).square()).square()/2
    e=1+base
    E=(2*pp+pp.square()+lam*p.square()+d.square()*q.square()-base)/e
    F=((1+lam)*p*au+d.square()*q*l)/e.sqrt()
    d2=2*a+a.square();l2=2*hu+hu.square()
    gg=(1+lam)*au.square()+d2+l2+d2*l2
    return (E,F,gg),(d,p,p*l-au*q)


def exact_trig_table(m,k,sine):
    phase=I((2*np.arange(m)+1)*k)*G.PI/(2*m)
    arr=P.periodic(phase,not sine)[None,:]
    return widen(arr,G.PI*k/(2*m)),arr


def angular_sum(radial,trig,j,odd,mode):
    terms=[I(0) for _ in range(6)]
    for h,(cover,center) in enumerate(radial,int(odd)):
        k=h
        coeff=(cover,center)[mode]
        s,c=trig[k][0][mode],trig[k][1][mode]
        v,du=(s,k*c) if odd else (c,-k*s)
        p,px,pxx=[z[j,None] for z in coeff[:3]]
        add=(p*v,px*v,p*du,pxx*v,px*du,-k*k*p*v)
        terms=[a+b for a,b in zip(terms,add)]
    return terms


def physical_values(r,params,amp,f):
    b,bx,bxx,a,ax,shift,_,_=B.data_at(r.square(),params,G.PI,lambda x:P.periodic(x,True),P.periodic)
    x=r.square();bp=2*r*bx
    return b,bp,2*bx+4*x*bxx,r*bp,a,2*r*ax,-3*r*(1-x).square()*shift


def physical_parameters(data):
    return [G.rat(Q(data['physical'].get(k,0))) for k in B.KEYS]


def certify(data,n,m):
    assert Q(data['physical']['target'])==Q(1,2)
    degree,k=data['n'],data['m']
    c=np.asarray(data['coefficients'])
    cut=(degree+1)*(k+1)
    ca=[radial_basis(z,n) for z in c[:cut].reshape(degree+1,k+1).T]
    ch=[radial_basis(z,n) for z in c[cut:].reshape(degree+1,k).T]
    trig=[(exact_trig_table(m,j,True),exact_trig_table(m,j,False)) for j in range(k+1)]
    pars=physical_parameters(data)
    hx,hu=I(1)/(2*n),G.PI/(2*m)
    hi=lo=0.;det=[100.]*3;where=None
    for start in range(0,n,12):
        rows=np.arange(start,min(start+12,n))
        full=(I(rows,rows+1)/n)[:,None]
        center=(I(2*rows+1)/(2*n))[:,None]
        pairs=[]
        for mode,x in enumerate((full,center)):
            ab=angular_sum(ca,trig,rows,False,mode)
            hb=angular_sum(ch,trig,rows,True,mode)
            pairs.append(evaluate(x,ab,hb,(trig[1][1][mode],trig[1][0][mode]),pars,mode==0))
        fulls,dets=pairs[0]
        cents,_=pairs[1]
        for j,z in enumerate(dets):
            det[j]=min(det[j],float(np.min(z.v.l)))
        scope=[widen(z,hx*absmax(d.x)+hu*absmax(d.u)) for d,z in zip(fulls,cents)]
        for point,(e,f,g) in enumerate((scope,cents)):
            norm=(P.absolute(e+g)+((e-g).square()+4*f.square()).sqrt())/2
            if point==0:hi=max(hi,float(np.max(norm.h)))
            elif (v:=float(np.max(norm.l)))>lo:
                lo=v;i,j=np.unravel_index(np.argmax(norm.l),norm.l.shape);where=[int(rows[i]),int(j)]
    assert min(det)>0
    return dict(radial=n,angles=m,whole=hi,midpoint_lower=lo,midpoint_cell=where,
                radius_ratio_lower=det[0],radial_derivative_lower=det[1],jacobian_lower=det[2])


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('field',type=Path)
    ap.add_argument('--radial',type=int,default=512);ap.add_argument('--angular',type=int,default=256)
    ap.add_argument('--geometry',action='store_true')
    o=ap.parse_args()
    data=json.loads(o.field.read_text())
    report=dict(field=hashlib.sha256(o.field.read_bytes()).hexdigest(),
                source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),physical=data['physical'])
    if o.geometry:
        # Both hooks carry current literal full profiles into the unchanged geometric argument.
        P.constants=lambda d:(physical_parameters(d),None,None)
        P.physical_values=physical_values
        # At the rim, actual third-order first-harmonic amplitude differs from that of the fixed lower cap.
        upper_rim=sum((Q(data['physical'].get(k,0)) for k in ('beta','tilt1','tilt2')),Q(0))
        assert upper_rim and abs(upper_rim)!=Q(3,25)
        report['geometry']=P.geometry(data,o.radial,o.angular)
    else:
        report['gram']=certify(data,o.radial,o.angular)
    print(json.dumps(report,sort_keys=True))

"""Directed endpoint tangents and conformal densities of a literal corrected c493 six-chart waist.

The material coordinates of the period test have periods one in both variables:
s=(chart+x)/6 and a=(u-h)/(2*pi). The endpoint angle shifts keep the original
stationary material marks, whose physical positions in the rotating chart move.
"""
import argparse
import json
import sys
from fractions import Fraction as Q
from importlib import import_module
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np

N=import_module('3f95_r262_r447_candidate_normal_tube')
D,T,S,I,rat=N.D,N.T,N.S,N.I,N.rat
C493='c493afb3920915cf8ac12add0f7f004e9ab83b4c46a8fe5242f454341a8cba78'
C493_ARCHIVE='257f7a85dd4703ed578de58befd22131323b66064c9579db59c2094ff100f77f'
OLD_METRIC='53d87bcba619a254ca6829d006d8f219a007125dc029d15c9ffa7e2d9eb5854d'
BASE='7f69704561851aedb133dbf4bdbd13be9dbdd7d0aa15d5260f16f4fb72e2d733'

def plus(x,y):
    return tuple(a+b for a,b in zip(x,y,strict=True))

def mul(x,a):
    return tuple(v*a for v in x)

def matrix_apply(a,x):
    e,f,g=a
    return (e*x[0]+f*x[1],f*x[0]+g*x[1])

def quadratic(a,x):
    return S.dot(x,matrix_apply(a,x))

def adj(a):
    return (a[2],-a[1],a[0])

def fractional_chart(j):
    """Original material chart, x at v=0 and dx/dv on each physical piece."""
    return [(0,1,-1),(1,Q(5,6),-Q(5,6)),(2,0,1),
            (3,1,-1),(4,Q(1,6),Q(5,6)),(5,0,1),
            (1,1,-Q(1,6)),(4,0,Q(1,6))][j]

class EndpointShape(N.Shape):
    def __init__(self,factory,field,exterior,reference,arc):
        with TemporaryDirectory(prefix='period-tangents-') as folder:
            args=sys.argv
            try:
                sys.argv=[*args,'--out',folder]
                frozen=N.module('3f95_r262_frozen_discovery_family').load_family(
                    factory,field,reference,exterior,exterior,reference)
            finally:sys.argv=args
        if (frozen.rate!=1 or frozen.space.parent.physical!=BASE
            or D.rank.file_sha(exterior)!=C493_ARCHIVE
            or frozen.space.parent.identity['whitening_coefficients']!=OLD_METRIC):
            raise ValueError('expected the original complete c493 surface and its rate-one controls')
        super().__init__(exterior,arc,frozen.controls)
        if self.c.sha!=C493:raise ValueError('foreign active waist tensor')
        self.physical=frozen.physical
        self.initial=frozen.original.metric_id
        self.field=D.rank.file_sha(field)
        self.float_family=frozen
        controls=np.vectorize(Q,otypes=[object])(frozen.controls)
        self.difference=N.PeriodicSpace(np.array([2*sum(controls[1::2])],dtype=object))

    def raw(self,j,sub,az,cn,sn):
        l,h=sub[0]
        if any(a<S.d<b or (b<=S.d)!=(h<=S.d) for a,b in sub):
            raise ValueError('split at the actual taper boundary')
        v=S.rows([S.box(a,b) for a,b in sub])
        upper=j in (0,1,2,6)
        flat=j in (1,4,6,7)
        active=j in (0,1,4,5)
        if active:
            ph=N.M.parts(self.root,sub,upper,flat,h<=S.d)
        elif flat:
            ph=[1+rat(Q(1,50))*v,rat(Q(1,50)),I(0),rat(S.c*S.fz)*(1 if upper else -1),I(0),I(0)]+[I(0)]*6
        else:
            ph=list(S.physical(v,I(0),I(0),False,h<=S.d))
            if not upper:
                for k in (3,4,5):ph[k]=-ph[k]
        r,rv,_,_,zv,_,b,br,_,c,cr,_=ph
        ep=rat(S.eps)
        v0=(rv-3*ep*br*cn,ep*br*sn,zv+ep*cr*cn)
        u0=(8*ep*b*sn,r,-3*ep*c*sn)
        if active:
            pars=self.c.params(sub,ph,upper,flat)
            ext=T.jets(pars,az)
            v0,u0=plus(v0,ext[1]),plus(u0,ext[2])
            qs=[self.mer.at(j,a,b) for a,b in sub]
        elif not flat:
            qs=[(self.mer.a+self.mer.flat+(self.mer.pick(self.mer.inner,a,b) if upper else
                2*self.mer.b-self.mer.pick(self.mer.inner,a,b)))/self.mer.length for a,b in sub]
        else:
            qs=[(self.mer.a+self.mer.flat+(0 if upper else 2*self.mer.b)+
                rat(Q(-1 if upper else 1,50))*S.box(a,b)+I(-self.mer.padding.h,self.mer.padding.h))
                /self.mer.length for a,b in sub]
        dx=Q(fractional_chart(j)[2])
        # Enclose literal width/root used in the corrected spline chart. The
        # binary-to-rational speed difference is bounded in Meridian.__init__.
        speed=(rv.square()+zv.square()).sqrt()
        if flat:speed=rat(Q(1,50) if j in (6,7) else Q(1,10))
        speed=speed+I(-self.mer.padding.h,self.mer.padding.h)
        qslope=(1 if dx>0 else -1)*speed/self.mer.length
        return v0,u0,qs,qslope

    def marker(self,j,sub,half,n,end,points):
        # Original four distinct radial graph bumps occur only on the inner
        # two flat pieces. A disk of radius .003 about the 1.01 circle
        # lies within .004 radians of its center and r in [1.007,1.013].
        # atan(.003/(1.01-.003))<.004. The angle window below is wider:
        # 1/1000 of a full turn. This also covers the binary phase endpoint.
        if j not in (6,7):return I(0),I(0)
        cs=(0,2,4) if j==6 else (0,)
        mask=np.zeros((len(sub),n),bool)
        for i,(l,h) in enumerate(sub):
            if 1+Q(1,50)*h<Q(1007,1000) or 1+Q(1,50)*l>Q(1013,1000):continue
            for k in range(n):
                a=Q(half,2)+Q(k,2*n)
                b=a if points else a+Q(1,2*n)
                for m in cs:
                    c=Q(m-end,6)
                    if any(a-t<=c+Q(1,1000) and c-Q(1,1000)<=b-t for t in (-1,0,1)):
                        mask[i,k]=True;break
        # |grad_X z| <= 2*10^-7/(.003) * (4/3+6).
        grad=rat(Q(2,10**7)*Q(1000,3)*Q(22,3))
        radius=1+rat(Q(1,50))*S.rows([S.box(a,b) for a,b in sub])
        def sym(v):
            hi=np.where(mask,v.h,0.)
            return I(-hi,hi)
        return sym(grad*rat(Q(1,50))),sym(grad*radius)

    def correction(self,space,subq,qp,angular,which):
        coeff=space.temporal(which,0)
        slots=[space.radial(q,coeff) for q in subq]
        c,dc,_=map(T.stack,zip(*slots))
        a,b=angular[:2];angs=angular[2]
        def cyl(x):
            p,q,z=x
            return (p*a+q*b,-p*b+q*a,z)
        return cyl(T.series(dc*N.expand(qp),angs[0])),cyl(T.series(c,angs[1]))

    def endpoint_forms(self,j,sub,half,n,points=False):
        az,cz,cn,sn=self.angular(n,half,points)
        nv,nu,q,qp=self.raw(j,sub,az,cn,sn)
        cv,cu=self.correction(self.correct,q,qp,cz,0)
        dv,du=self.correction(self.difference,q,qp,cz,0)
        zv0,zu0=self.marker(j,sub,half,n,0,points)
        zv1,zu1=self.marker(j,sub,half,n,1,points)
        vv=list(plus(nv,cv));uu=list(plus(nu,cu))
        vv[2]=vv[2]+zv0;uu[2]=uu[2]+zu0
        dv=list(dv);du=list(du)
        dv[2]=dv[2]+zv1-zv0;du[2]=du[2]+zu1-zu0
        vscale=rat(6/Q(fractional_chart(j)[2]))
        vv,dv=mul(vv,vscale),mul(dv,vscale)
        uu,du=mul(uu,2*S.D.PI),mul(du,2*S.D.PI)
        base=(S.norm2(vv),S.dot(vv,uu),S.norm2(uu))
        delta=(2*S.dot(vv,dv)+S.norm2(dv),
               S.dot(vv,du)+S.dot(uu,dv)+S.dot(dv,du),2*S.dot(uu,du)+S.norm2(du))
        n0=S.cross(vv,uu)
        dn=plus(plus(S.cross(vv,du),S.cross(dv,uu)),S.cross(dv,du))
        a0=S.norm2(n0).sqrt();a1=S.norm2(plus(n0,dn)).sqrt()
        if np.any(a0.l<=0) or np.any(a1.l<=0):raise ArithmeticError('refine the tangent box')
        da=(2*S.dot(n0,dn)+S.norm2(dn))/(a0+a1)
        A=mul(adj(base),I(1)/a0)
        dA=tuple((d-da*v)/a1 for d,v in zip(adj(delta),A,strict=True))
        return A,dA

if __name__=='__main__':
    p=argparse.ArgumentParser()
    for name in ('factory','field','exterior','reference'):
        p.add_argument('--'+name,type=Path,required=True)
    p.add_argument('--arc',type=int,default=4096)
    a=p.parse_args()
    shape=EndpointShape(a.factory,a.field,a.exterior,a.reference,a.arc)
    total=0;worst=0.
    P=import_module('3f95_r262_conformal_period_energies')
    for j in range(8):
        chart,x0,slope=fractional_chart(j)
        v=Q(17,32);x=np.array([float(x0+slope*v)])
        for half in range(2):
            n=72;u=np.pi*(half+np.arange(n)/n)
            A,dA=shape.endpoint_forms(j,[(v,v)],half,n,True)
            ref=P.form(shape.float_family,chart,x,u,0.,0.)
            goal=P.form(shape.float_family,chart,x,u,np.pi/3,np.pi/3)
            for iv,(k,l) in enumerate([(0,0),(0,1),(1,1)]):
                for b,obs in [(A[iv],ref[:,k,l]),(dA[iv],(goal-ref)[:,k,l])]:
                    if np.any(b.l>obs+5e-11) or np.any(b.h<obs-5e-11):
                        raise AssertionError((j,half,iv,float(np.max(b.l-obs)),float(np.max(obs-b.h))))
                    total+=len(obs)
                    worst=max(worst,float(np.max(b.h-b.l)))
    seam_error=np.zeros(4)
    grid=2*np.pi*np.arange(37)/37
    arc=shape.float_family.space.arc
    for j in range(6):
        k=(j+1)%6
        for h in (0.,.163,np.pi/3):
            a0=shape.float_family.six(j,[1.],grid,h)
            a1=shape.float_family.six(k,[0.],grid,h)
            sp0,sp1=float(arc.speed(j,np.array([1.]))[0]),float(arc.speed(k,np.array([0.]))[0])
            errors=[np.max(np.abs(a0[t]-a1[t])) for t in (0,2,5)]
            errors.append(np.max(np.abs(a0[1]/sp0-a1[1]/sp1)))
            seam_error=np.maximum(seam_error,errors)
    if max(seam_error)>5e-10:raise AssertionError(('physical seam',seam_error))
    print(json.dumps(dict(physical=shape.physical,field=shape.field,initial=shape.initial,comparisons=total,
                          binary_observer_tolerance=5e-11,widest_interval=worst,
                          seam_maximum_P_U_UU_signed_arclength=seam_error.tolist(),whole_period_integral=False)))

"""Exact ordered ball bounds and principal-curvature countertests on the three actual elliptic octics."""
import argparse
import json
from collections import deque
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
from time import monotonic_ns
import numpy as np

from r935_all_initial_quartic_normal_balls_by_two_meridian_variables import I
from r935_missing_regular_harmonics_at_the_certified_double_octic import inputs
from r935_bound_the_non_circular_quartic_diameter_and_two_material_handednesses import F


def dyadic(iv):
    d=1<<100
    return I(Q(int((iv.a*d)//1),d),Q(-int((-iv.b*d)//1),d))


def reciprocal(v):
    if v.a<=0:raise ArithmeticError('positive reciprocal expected')
    return dyadic(I(1/v.b,1/v.a))


def abslower(v):return max(Q(0),v.a,-v.b)


def horner(coeff,x):
    y=I(0)
    for c in reversed(coeff):y=y*x+c
    return y


class Meridian:
    def __init__(self,a,b,d,axis2):
        self.a=a;self.b=b;self.d=d;self.ax=axis2
        self.amin=min(v.a for v in axis2);self.amax=max(v.b for v in axis2)
        u=[b,1-b+a-d,-a+3*d,-2*d]
        self.u=u
        coeff=[I(0) for _ in range(9)]
        for j,h in enumerate(u):
            coeff[2*j]+=h;coeff[2*j+2]-=h
        self.coeff=coeff
        self.dp=[j*h for j,h in enumerate(coeff) if j]
        self.dd=[j*h for j,h in enumerate(self.dp) if j]
    def profile(self,z):
        v=z.sq();s=1-v
        # Use the positive parent profile and the exact nonnegative factor at the pole.
        u=horner(self.u,v)
        return s*I(max(Q(0),u.a),u.b)
    def diameter(self,tiles):
        upper=Q(0);lower=Q(1);umin=None
        for j in range(tiles):
            v=I(Q(j,tiles),Q(j+1,tiles));u=horner(self.u,v)
            umin=u.a if umin is None else min(umin,u.a)
            upper=max(upper,(self.amax*(1-v)*u+v).b)
            x=I(Q(j,tiles))
            lower=max(lower,max(v.a for v in self.ax)*(1-x.a)*horner(self.u,x).a+x.a)
        if umin<=0:raise ArithmeticError('whole interval positivity is unresolved')
        return 2*I(lower).sqrt().a,2*I(upper).sqrt().b,umin
    def divided(self,z,w):
        val=self.coeff[-1];der=I(0);first=I(0);second=I(0)
        for c in self.coeff[-2::-1]:
            second,first,der,val=der+w*second,val+w*first,val+z*der,c+z*val
        return first,second,der
    def balls(self,z,w,tau):
        P=self.profile(z);Qw=self.profile(w)
        p,k,dp=self.divided(z,w)
        g=(4/self.amax*P+dp.sq()).sqrt().a
        # Vertical scale is exactly one in the three actual physical models.
        if g<=0:return False
        A=[g*self.amin+sign*2*tau for sign in (-1,1)]
        B=[(g-sign*2*tau*k).a for sign in (-1,1)]
        if min(A)>=0 and min(B)>=0:return True
        r=P.sqrt();s=Qw.sqrt();u=(r-s).sq();v=(r+s).sq();h=(w-z).sq();div=p.sq()
        def good(E,Z,c,b):
            return (c*E+b*Z).a>0
        for c,b in zip(A,B):
            if c>=0 and b>=0:continue
            # Same and opposite meridians. The scaled pair is continuous through a coincident-label limit.
            if not (good(u,h,c,b) or good(div,v,c,b)):return False
            if not (good(v,h,c,b) or good(div,u,c,b)):return False
        return True
    def curvature(self,z,axis):
        P=self.profile(z);dp=horner(self.dp,z);dd=horner(self.dd,z)
        a=self.ax[axis];e=self.ax[1-axis]
        gn=(4*reciprocal(a)*P+dp.sq()).sqrt()
        t=4*P+a*dp.sq()
        # Lower bounds for both principal curvature magnitudes on the indicated meridian.
        ka=2*a.sqrt().a*abslower(2*P*dd-dp.sq())/(t*t.sqrt()).b
        kb=2/(e*gn).b
        return max(ka,kb),('meridian' if ka>=kb else 'parallel')
    def witness(self,Dlo,tiles):
        best=None
        for j in range(tiles+1):
            z=Q(j,tiles)
            for axis in (0,1):
                k,f=self.curvature(I(z),axis)
                if best is None or k>best[0]:best=k,z,axis,f
        k,z,axis,f=best
        return dict(z=str(z),axis=axis,principal=f,curvature_lower=str(k),
                    radius_upper=str(1/k),ratio_upper=str(1/(k*Dlo)),below_required=bool(k*Dlo>10))
    def cover(self,tau,limit):
        queue=deque([(I(0,1),I(-1,1))]);count=0
        while queue and count<limit:
            z,w=queue.popleft();count+=1
            if self.balls(z,w,tau):continue
            if z.b-z.a>=w.b-w.a:queue.extend((v,w) for v in z.split())
            else:queue.extend((z,v) for v in w.split())
        return dict(tau=str(tau),cells=count,covered=not queue,remaining=len(queue),
                    first_open=[[str(t.a),str(t.b)] for t in queue[0]] if queue else None)


def models(old,cfg,ray):
    _,_,sl,su=inputs(old,cfg)[ray];sigma=Q(old['sigma']);a=Q(old['profile_a'])
    q=dyadic(I(sl,su).sqrt());ax=[reciprocal(sigma+q),reciprocal(sigma-q)]
    b,d=[dyadic(I(*map(Q,v))) for v in old['static_proof']['rectangle']]
    yield 'exact isolated root box',Meridian(I(a),b,d,ax)
    b,d=map(Q,old['binary_input']['center']);qb=float(np.sqrt(float((sl+su)/2)))
    aa=[1/np.sqrt(float(sigma)+qb),1/np.sqrt(float(sigma)-qb)]
    yield 'actual frozen H113 binary input',Meridian(I(F(a)),I(F(b)),I(F(d)),[I(F(t)**2) for t in aa])


def run(cfg,old,out):
    begin=monotonic_ns();excluded=0
    doc=dict(identity=cfg['identity'],static=cfg['static'],states=[],status='restoring',time_varying_thickness=False)
    def io(fn):
        nonlocal excluded
        t=monotonic_ns()
        try:return fn()
        finally:excluded+=monotonic_ns()-t
    def save():
        doc['exclusive_science_ns']=monotonic_ns()-begin-excluded
        def write():
            p=out/'summary.tmp';p.write_text(json.dumps(doc,separators=(',',':'))+'\n');p.replace(out/'summary.json')
        io(write)
    io(lambda:out.mkdir(exist_ok=True,parents=True))
    try:
        opt=cfg['cover']
        for ray in range(3):
            for kind,m in models(old,cfg,ray):
                l,h,u=m.diameter(opt['diameter_tiles'])
                st=dict(ray=ray,kind=kind,diameter=[str(l),str(h)],profile_U_lower=str(u),covers=[])
                doc['states'].append(st)
                st['curvature']=m.witness(l,opt['curvature_tiles']);save()
                # Every diameter-normalized lower bound is tied to this specific input rectangle.
                for s in map(Q,opt['ratio_trials']):
                    if Q(st['curvature']['ratio_upper'])<s:continue
                    v=m.cover(s*h,opt['cells']);v['ratio']=str(s)
                    st['covers'].append(v);save()
                    if not v['covered']:continue
                    break
                io(lambda:print('DOUBLE_OCTIC_INITIAL_REACH',ray,kind,st,flush=True))
        doc['status']='all three exact boxes and three physical binary inputs evaluated'
    except Exception as ex:
        doc.update(status='interrupted; prior inputs retained',error=repr(ex));raise
    finally:
        save();io(lambda:print('DOUBLE_OCTIC_INITIAL_REACH_EXCLUSIVE_NS',doc['exclusive_science_ns'],flush=True))


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('config','static','out'):p.add_argument('--'+k,type=Path,required=True)
    v=p.parse_args();run(json.loads(v.config.read_text()),json.loads(v.static.read_text()),v.out)

"""Intrinsic Gauss curvature of the actual eight-angle material, independently of any fitted surface."""
import argparse,json,time
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path
import numpy as np
from r932_enclose_the_actual_r925_cartesian_six_on_a_material_cell import (
    PI,zero,one,J,cut,union,union_jet,fold_part,drift,smooth,hull,interval,wave)
from r932_enclose_the_extended_actual_ports_and_cartesian_shell import angle
from r937_directed_two_open_collars_and_frozen_target import (
    A,START,SPAN,T,END,TOP,D0,R,interval_jets,meridian,window,tensor_data)
from r937_two_real_hard_rim_chords_on_the_original_eight_angle_metric import mesh,FROZEN,PORT,LEFT,RIGHT
from r937_actual_fixed_target_and_whole_shell_principal_steps import target

R2=Q(29097,4000000)


class Angular:
    """A value and its exact radian derivative, both carrying two radial derivatives."""
    def __init__(self,v,p=0):
        self.v=J(v);self.p=J(p)
    def __add__(self,o):
        b=as_angle(o);return Angular(self.v+b.v,self.p+b.p)
    __radd__=__add__
    def __neg__(self):return Angular(-self.v,-self.p)
    def __sub__(self,o):return self+(-as_angle(o))
    def __rsub__(self,o):return as_angle(o)-self
    def __mul__(self,o):
        b=as_angle(o);return Angular(self.v*b.v,self.p*b.v+self.v*b.p)
    __rmul__=__mul__
    def recip(self):
        w=J(1)/self.v;return Angular(w,-self.p*w*w)
    def __truediv__(self,o):return self*as_angle(o).recip()
    def sqrt(self):
        w=self.v.sqrt();return Angular(w,self.p/(2*w))
    def sincos(self):
        s,c=self.v.sincos();return Angular(s,c*self.p),Angular(c,-s*self.p)


def as_angle(x):return x if isinstance(x,Angular) else Angular(x)


def smooth_derivative(x):
    v=x.d[0];q=cut(v,0,1);rows=[]
    if v.lo<=0 or v.hi>=1:rows.append(J(0))
    if q is not None:
        rows.append(x.chain(30*q.sq()*(1-q).sq(),60*q*(1-q)*(1-2*q),60*(1-6*q+6*q.sq())))
    return union_jet(rows)


def fold3(x,s,b):
    # Third horizontal and vertical derivatives of the two primitive displacements.
    cuts=(Q(0),Q(31,100),Q(53,100),Q(11,10),Q(14,10))
    rows=[]
    for i,(a,h) in enumerate(zip(cuts[:-1],cuts[1:],strict=True)):
        q=cut(x,a,h)
        if q is None:continue
        if i in (0,2):
            rows.append((zero,zero));continue
        u=(q-a)/(h-a);y=u if i==1 else 1-u
        f=y*y*y*(10+y*(-15+6*y))
        fp=(1 if i==1 else -1)*30*y.sq()*(1-y).sq()/(h-a)
        fpp=60*y*(1-y)*(1-2*y)/(h-a)**2
        theta=(-s*b*f)/(2*PI);cs,sn=wave(theta.lo,theta.hi,1)
        ap=-b*fp;app=-s*b*fpp
        rows.append((-cs*ap.sq()-sn*app,-sn*ap.sq()+cs*app))
    if x.hi>=cuts[-1]:rows.append((zero,zero))
    return [union(c) for c in zip(*rows,strict=True)]


def folded(x,y,z):
    v=x.v.d[0];pieces=[]
    for side,b in ((1,PORT[1]),(-1,PORT[2])):
        val=v if side==1 else -v
        if val.hi<0:continue
        segment=hull(max(Q(0),val.lo),val.hi)
        pieces.append((*fold_part(segment,side,b),*fold3(segment,side,b)))
    a,b,c,d,e,f,g,h=[union(row) for row in zip(*pieces,strict=True)]
    def primitive(value,first,second,third):
        return Angular(x.v.chain(value,first,second),x.p*x.v.chain(first,second,third))
    v=(z-Q(45,100))/Q(4,10)
    w=Angular(smooth(v.v),smooth_derivative(v.v)*v.p)
    return [x+w*primitive(a,b,c,g),y,z+w*primitive(d,e,f,h)]


def physical(patch,t,phi,label):
    u=(t-START)/SPAN
    if patch=='bridge':
        inv=angle(label,label,PORT[0]);th0=Angular(inv.d[0],inv.d[2])
        theta=th0+(phi-th0)*smooth((t/T-Q(15,100))/Q(65,100))
        f,fp=drift((t/T-Q(1,20))/Q(19,20));fv=fp/(T*Q(19,20))
        def support(th):
            s,c=th.sincos();s2,c2=(2*th).sincos();s3,c3=(3*th).sincos()
            hh=c2/2+(c3+s3)/4;dh=-s2+Q(3,4)*(c3-s3)
            return s,c,Q(11,20)*c+PORT[0]*hh,-Q(11,20)*s+PORT[0]*dh
        s,c,h,hp=support(theta)
        hval=h*(1-f)+f/10+Q(72,100);dtheta=hp*(1-f)
        hz=(Q(1,10)-h)*fv;invnorm=(1+hz*hz).sqrt().recip()
        body=folded((hval+R*invnorm)*c-dtheta*s,(hval+R*invnorm)*s+dtheta*c,
                    Angular(Q(26,100)+t)-R*hz*invnorm)
        if u.d[0].lo>=2*A:return body
        si,co,h,hp=support(th0);side=[(D0+h)*co-hp*si,(D0+h)*si+hp*co,Angular(Q(13,50)+t)]
    else:
        rho,high,u=meridian(t);sn,cs=phi.sincos()
        body=folded(cs*rho,sn*rho,Angular(high))
        if u.d[0].lo>=2*A:return body
        side=folded(cs*rho,sn*rho,Angular(TOP))
    gate=window((u-A)/A)
    return [j+(v-j)*gate for j,v in zip(side,body,strict=True)]


def gauss(patch,a,b):
    t,_=interval_jets((a,b,Q(0),Q(0)));C=J(0)
    for j in range(8):
        p=Q(j,8);phi=Angular(2*PI*p,1);Y=physical(patch,t,phi,p)
        C+=sum((k.p*k.p for k in Y),J(0))/8
    if patch=='return' and b>=END-3*A*(END-T):
        rho,_,w=meridian(t);mix=window((w-2*A)/A);C=rho*rho+mix*(C-rho*rho)
    (_,B,C0),(Et,Bt,Ct),m=tensor_data(FROZEN,patch,a,b)
    def intersect(x,y):
        l=max(x.lo,y.lo);h=min(x.hi,y.hi)
        if l>h:raise AssertionError('independent true angular derivative and original tensor disagree')
        return hull(l,h)
    C0=intersect(C.d[0],C0);Ct=intersect(C.d[1],Ct)
    D=C0.sqrt();Dt=Ct/(2*D);Dtt=(C.d[3]/2-Dt.sq())/D
    mt=(Et-2*B*Bt/C0+B.sq()*Ct/C0.sq())/(2*m)
    return -(Dtt-Dt*mt/m)/(D*m.sq())


def absolute(x):
    return (max(Q(0),x.lo,-x.hi),max(abs(x.lo),abs(x.hi)))


def point_candidates(edges):
    # Numerical ranking is used only to propose exact rational point evaluations.
    rows=[]
    for a,b in zip(edges[:-1],edges[1:],strict=True):
        t=np.linspace(float(a),float(b),65)
        _,m,d=target(t,np.zeros(3))
        with np.errstate(all='ignore'):
            Dp=np.gradient(d,t,edge_order=2)/m;K=-np.gradient(Dp,t,edge_order=2)/(m*d)
        pts=sorted(range(2,63),key=lambda i:abs(K[i]) if np.isfinite(K[i]) else -1,reverse=True)
        for i in pts[:3]:
            rows.append((abs(float(K[i])),a+(b-a)*Q(i,64),'bridge' if b<=T else 'return'))
    return sorted(rows,reverse=True)


def main():
    ap=argparse.ArgumentParser();ap.add_argument('out',type=Path)
    ap.add_argument('--seconds',type=int,default=420);args=ap.parse_args()
    stop=time.monotonic()+args.seconds;root=args.out;root.mkdir(parents=True,exist_ok=True)
    edges=mesh();points=[];accepted=[];unresolved=[];queue=[(a,b,0) for a,b in zip(edges[:-1],edges[1:],strict=True)]
    witness=None;examined=0
    for score,t,patch in point_candidates(edges):
        try:k=gauss(patch,t,t);lo,hi=absolute(k)
        except ArithmeticError as exc:
            points.append(dict(t=str(t),reason=str(exc)));continue
        row=dict(t=str(t),K=[str(k.lo),str(k.hi)],normalized_abs=[str(R2*lo),str(R2*hi)],numerical_rank=score)
        points.append(row)
        if R2*lo>1:
            witness=row;break
    while queue and not witness and time.monotonic()<stop:
        a,b,depth=queue.pop(0);patch='bridge' if b<=T else 'return';examined+=1
        try:
            k=gauss(patch,a,b);lo,hi=absolute(k);rec=dict(a=str(a),b=str(b),lo=str(k.lo),hi=str(k.hi))
            if R2*lo>1:witness=rec;break
            if R2*hi<=1:accepted.append(rec);continue
        except ArithmeticError as exc:
            rec=dict(a=str(a),b=str(b),reason=str(exc))
        if depth>=21:unresolved.append(rec);continue
        h=(a+b)/2;queue.extend(((a,h,depth+1),(h,b,depth+1)))
    upper_complete=not witness and not queue and not unresolved and sum((Q(r['b'])-Q(r['a']) for r in accepted),Q(0))==RIGHT-LEFT
    full=dict(radius_squared_lower=str(R2),hard_chord='(0,+/-.8,+/-47/40); r >= .03 diameter',
              two_registered_open_developable_collars_Gauss_curvature=0,core=[str(LEFT),str(RIGHT)],point_certificates=points,
              cell_certificates=accepted,examined=examined,unresolved=unresolved,
              pending=[[str(a),str(b),n] for a,b,n in queue],witness=witness,
              exact_same_metric_plus_reach_excluded=witness is not None,
              whole_core_satisfies_this_hard_radius_necessary_bound=upper_complete,
              quantitative_near_isometry_excluded=False)
    (root/'summary.json').write_text(json.dumps(full,separators=(',',':'))+'\n')
    print(json.dumps(dict(points=len(points),cells=len(accepted),examined=examined,pending=len(queue),
        unresolved=len(unresolved),witness=witness,exact_excluded=witness is not None,
        whole_upper=upper_complete,near_excluded=False),separators=(',',':')),flush=True)


if __name__=='__main__':main()

#!/usr/bin/env python3
"""Dyadic interval certificate for one archived inverse cap, including its full normal tube.

An optional signed output is read only after its own material identity is checked.
All proof arithmetic uses integer outward rounding and exact rational interval
endpoints. Floating sampled curvature/diameter only proposes the thresholds.
"""
import argparse
from fractions import Fraction as F
import hashlib
import json
from math import isqrt
from pathlib import Path
import time

P=112
S=1<<P
INV='04dc0889067655d7fd3d183d25d0aefb1dd633f15731416a104fdb9261e622a5'
SUPPORTS=((0,1,0),(0,1,1),(0,.61,0),(.15,.83,0),(.40,1,0),(0,.34,0),(.12,.54,0),(.34,.73,0),(.55,.91,0),(.68,1,0))
WAIST=F('.1175')
MACRO=F('.718175')
N=12


class I:
    __slots__=('l','h')
    def __init__(self,l,h):self.l,self.h=l,h
    def __add__(a,b):
        b=iv(b);return I(a.l+b.l,a.h+b.h)
    __radd__=__add__
    def __neg__(a):return I(-a.h,-a.l)
    def __sub__(a,b):return a+-iv(b)
    def __rsub__(a,b):return iv(b)+-a
    def __mul__(a,b):
        b=iv(b);w=(a.l*b.l,a.l*b.h,a.h*b.l,a.h*b.h)
        return I(min(w)//S,-((-max(w))//S))
    __rmul__=__mul__
    def __truediv__(a,b):
        b=iv(b)
        if b.l<=0<=b.h:raise ValueError('interval denominator reaches zero')
        return a*I((S*S)//b.h,-((-S*S)//b.l))
    def __rtruediv__(a,b):return iv(b)/a
    def square(a):
        lo=0 if a.l<=0<=a.h else min(a.l*a.l,a.h*a.h)
        return I(lo//S,-((-max(a.l*a.l,a.h*a.h))//S))
    def root(a):
        if a.l<0:raise ValueError('negative square root')
        h=isqrt(a.h*S)
        return I(isqrt(a.l*S),h+(h*h<a.h*S))
    def absmax(a):return max(abs(a.l),abs(a.h))
    def dump(a):return [str(a.l),str(a.h)]


def iv(x):
    if isinstance(x,I):return x
    if isinstance(x,int):return I(x*S,x*S)
    x=F(x);return I((x.numerator*S)//x.denominator,-((-x.numerator*S)//x.denominator))


ZERO=iv(0);ONE=iv(1);UNIT=I(0,S)


def add(a,b):
    return [(a[i] if i<len(a) else ZERO)+(b[i] if i<len(b) else ZERO) for i in range(max(len(a),len(b)))]


def mul(a,b):
    v=[ZERO]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):v[i+j]=v[i+j]+x*y
    return v


def scale(a,b):return [v*b for v in a]


def compose(coeff,a,b):
    z=[iv(coeff[-1])]
    for c in coeff[-2::-1]:z=add([iv(c)],mul(z,[a,b]))
    return z


def dpoly(p):return [j*p[j] for j in range(1,len(p))]


def polyval(p,x):
    v=p[-1]
    for c in p[-2::-1]:v=v*x+c
    return v


class Canonical:
    def __init__(self,P0,c):
        a,b,c0,i,j,k,h,pl=map(F,P0);width=[F(float(.006)),i,pl,j,k,h]
        lo=[0,0,a,a,b,c0];hi=[0,a,a,b,c0,1]
        self.pieces=[];s=F(0)
        for l,r,h in zip(lo,hi,width):
            self.pieces.append((s,s+h,l,r));s+=h
        self.end=s;low=F(float(.00601));self.bumps=[]
        for val,(l,r,t) in zip(c,SUPPORTS):
            if val:
                p=[0,0,0,64,-192,192,-64]
                if t:p=[-p[0]]+[2*p[i-1]-p[i] for i in range(1,len(p))]+[2*p[-1]]
                self.bumps.append((low+F(l)*(s-low),low+F(r)*(s-low),F(val),dpoly(p),dpoly(dpoly(p))))
        self.edges=sorted(set([F(0),s]+[v for a,b,_,_ in self.pieces for v in (a,b)]+[v for a,b,*_ in self.bumps for v in (a,b)]))

    def local(self,a,b):
        mid=(a+b)/2
        l,r,w0,w1=next(v for v in self.pieces if v[0]<mid<v[1])
        offset=iv((a-l)/(r-l));slope=iv((b-a)/(r-l));dif=w1-w0
        w=compose([w0,0,0,10*dif,-15*dif,6*dif],offset,slope)
        wp=compose([0,0,30*dif,-60*dif,30*dif],offset,slope)
        q=add(mul(w,w),scale(wp,-1/(2*(r-l))))
        fp=[ZERO];fpp=[ZERO]
        for l,r,v,p1,p2 in self.bumps:
            if l<mid<r:
                offset=iv((a-l)/(r-l));slope=iv((b-a)/(r-l))
                fp=add(fp,scale(compose(p1,offset,slope),v/(r-l)))
                fpp=add(fpp,scale(compose(p2,offset,slope),v/(r-l)**2))
        return add(q,add(scale(mul(w,fp),-1),add(scale(fpp,F(1,4)),scale(mul(fp,fp),F(1,4)))))


def flow(profile,a,b,start):
    h=iv(b-a);q=profile.local(a,b);qr=polyval(q,UNIT)
    rate=h*I(0,max(S,qr.absmax()))
    if rate.h>=S//2:raise OverflowError('step too long for the local enclosure')
    ends=[];ranges=[]
    for y,v in ((ONE,ZERO),(ZERO,ONE)):
        Y=[y];V=[v]
        for n in range(N):
            Y.append(h*V[n]/(n+1))
            total=sum((q[j]*Y[n-j] for j in range(min(n,len(q)-1)+1)),ZERO)
            V.append(h*total/(n+1))
        defect_v=0
        for n in range(N,N+len(q)):
            z=sum((q[j]*Y[n-j] for j in range(max(0,n-N),min(n,len(q)-1)+1)),ZERO)
            defect_v+=(h*z).absmax()
        gap=(I(0,max((h*V[-1]).absmax(),defect_v))/(ONE-rate)).h
        err=I(-gap,gap)
        ends.append((sum(Y,ZERO)+err,sum(V,ZERO)+err))
        ranges.append((polyval(Y,UNIT)+err,polyval(V,UNIT)+err))
    def propagate(cols):
        (a,c),(b,d)=cols; y,v,u,w=start
        return (a*y+b*v,c*y+d*v,a*u+b*w,c*u+d*w)
    return propagate(ends),propagate(ranges),qr


def certify(profile,Dguess,depth,halfwidth):
    # The candidate radius is rounded upwards as an input to the proof.
    D=F(Dguess)*(1+F(1,2000));D=F(-((-D*10**8)//1),10**8)
    B=F(10,1)/D*(1-F(1,10000));R=iv(D/2);B2=iv(B).square()
    init=(ONE,ZERO,ZERO,ONE);cells=[]
    def seed(a,b,z):
        try:
            end,span,q=flow(profile,a,b,z)
        except OverflowError:
            c=(a+b)/2;mid=seed(a,c,z);return seed(c,b,mid)
        cells.append((a,b,z,end,span,q));return end
    z=init
    for a,b in zip(profile.edges[:-1],profile.edges[1:]):
        for j in range(12):
            z=seed(a+(b-a)*j/12,a+(b-a)*(j+1)/12,z)
    y,v,u,w=z;d=y.square()-v.square()
    if y.l<=0 or d.l<=0:return dict(passed=False,reason='positive tail not enclosed',D=str(D),D0=d.dump())
    chi=d.root();count=0;worst=0;unresolved=[];pole=iv(halfwidth)+chi*u/y+(ONE-v/y)/chi
    poleok=pole.square().h<=R.square().l and d.h<=B2.l
    def walk(a,b,start,span,q,n):
        nonlocal count,worst
        count+=1;Y,V,U,_=span
        if Y.l>0:
            den=d+V.square();Y2=Y.square()
            rad=ONE/Y2+(iv(halfwidth)+chi*U/Y).square()
            k1=d*Y2/den;k2=d*q.square()*Y2*Y2*Y2/(den*den*den)
            if rad.h<=R.square().l and max(k1.h,k2.h)<=B2.l:
                worst=max(worst,k1.h,k2.h);return
            if rad.l>R.square().h or max(k1.l,k2.l)>B2.h:
                unresolved.append(dict(cell=[str(a),str(b)],reason='entire cell violates the proposed envelope'));return
        if n==0:
            unresolved.append(dict(cell=[str(a),str(b)],reason='interval overlaps envelope'));return
        mid=(a+b)/2;zm,sm,qr=flow(profile,a,mid,start);_,se,qs=flow(profile,mid,b,zm)
        walk(a,mid,start,sm,qr,n-1);walk(mid,b,zm,se,qs,n-1)
    for a,b,start,end,span,q in cells:
        if len(unresolved)>12:break
        walk(a,b,start,span,q,depth)
    belt=iv(1)+iv(halfwidth).square()
    valid=poleok and belt.h<=R.square().l and B>=1 and not unresolved
    return dict(passed=bool(valid),dyadic_shift=P,D_upper=str(D),curvature_upper=str(B),
        verified_D_times_B_below_10=bool(valid and D*B<10),
        verified_conditional_waist_amplitude_above_03=bool(valid and MACRO>D*F(3,10)),
        D0=d.dump(),chi=chi.dump(),round_pole=pole.dump(),tail_and_pole_passed=poleok,
        accepted_core_curvature_squared_upper=str(worst),base_cells=len(cells),visited_cells=count,
        failure_cells=unresolved[:12],maximum_relative_subdivision_depth=depth)


def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--inverse-summary',required=True)
    ap.add_argument('--signed-summary');ap.add_argument('--expected-signed-sha');ap.add_argument('--output',default='r938_inverse_geometric_certificate.json')
    args=ap.parse_args();clock=time.perf_counter_ns();raw=Path(args.inverse_summary).read_bytes()
    if hashlib.sha256(raw).hexdigest()!=INV:raise ValueError('unrecognized actual inverse material')
    doc=json.loads(raw);row=next(v for v in doc['fixed_refinements'] if v['index']==2336)
    ref=row['independent_DOP853']
    candidates=[('actual original 2336',row['parameters'],[0]*10,ref['D_sample'],WAIST)]
    # The old radius and cylindrical envelope only propose a tighter D test
    # after translating both fixed caps. The interval proof recomputes all
    # points of each proposed new closed surface, without transporting a bound.
    for row in doc['fixed_refinements']:
        if row['index'] not in (2336,2326):continue
        r=row['independent_DOP853'];oldR=r['D_sample']/2
        caprad=max(1.,1/r['minimum_Y'],1/r['chi']);cut=float(WAIST-F('.005'))
        z=max(float(WAIST),max(0.,oldR**2-caprad**2)**.5)
        newD=2*min(caprad**2+(z-cut)**2,oldR**2-2*cut*z+cut**2)**.5
        candidates.append(('new .005 halfwidth / '+str(row['index']),row['parameters'],[0]*10,newD,F('.005')))
    if args.signed_summary:
        raw=Path(args.signed_summary).read_bytes()
        if not args.expected_signed_sha or hashlib.sha256(raw).hexdigest()!=args.expected_signed_sha:raise ValueError('different signed material receipt')
        signed=json.loads(raw)
        if signed['input_summary']!=INV:raise ValueError('different lineage')
        for z in signed['branches']:
            if 'final_independent' in z and z['final_independent']['kappa_D_over_10']<1:
                candidates.append((z['name'],z['parameters'],z['fixed_controls'],z['final_independent']['Dsample'],WAIST))
    out=dict(source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),inverse_summary=INV,
        signed_summary=args.expected_signed_sha,inputs_as_exact_binary64=True,original_waist_as_exact_decimal=str(WAIST),certificates=[])
    def save():
        out['elapsed_ns']=time.perf_counter_ns()-clock;Path(args.output).write_text(json.dumps(out,indent=2))
    save()
    for name,row,c,Dguess,halfwidth in candidates:
        item=dict(name=name,exact_physical_cylinder_halfwidth=str(halfwidth),profile_hex=[float(a).hex() for a in row],controls_hex=[float(a).hex() for a in c])
        out['certificates'].append(item);save()
        item['certificate']=certify(Canonical(row,c),Dguess,10,halfwidth);save()
    print(json.dumps(dict(passed=[v['certificate']['passed'] for v in out['certificates']],elapsed_ns=out['elapsed_ns'])),flush=True)


if __name__=='__main__':main()

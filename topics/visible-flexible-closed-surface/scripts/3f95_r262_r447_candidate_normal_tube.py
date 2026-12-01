"""Directed six-chart, all-time geometry on the actual R447 discovery position.

Use the analytic corotating azimuth for the selected rate-one physical
tensor. All accepted boxes satisfy both the actual curvature spectrum and
normal-offset tests. Actual physical scalar lower witnesses disprove a cap.
"""
import argparse
from fractions import Fraction as Q
from functools import lru_cache
from importlib.util import module_from_spec,spec_from_file_location
from math import comb,factorial
from pathlib import Path
import json
import numpy as np


def module(name):
    sp=spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    m=module_from_spec(sp);sp.loader.exec_module(m);return m


D=module('3f95_r262_r447_candidate_diameter')
G,B,M,T,S,I,rat=D.G,D.B,D.M,D.T,D.S,D.I,D.rat
time=module('3f95_r262_frozen_waist_all_phase_comparison')
NATIVE=[0,1,2,3,4,5]
TUBE=Q(367,1000);AXIS=Q(69,80)
SQ=lambda z:S.norm2(z)
def hull(values):
    return I(np.minimum.reduce(np.broadcast_arrays(*[v.l for v in values])),
             np.maximum.reduce(np.broadcast_arrays(*[v.h for v in values])))
def expand(a):
    return I(np.asarray(a.l)[...,None],np.asarray(a.h)[...,None])
def sign_abs(a):
    return I(np.maximum(np.abs(a.l),np.abs(a.h)))
def cardinal(degree,k,t):
    return sum((-1)**i*comb(degree+1,i)*(t+degree-k-i)**degree
               for i in range(degree-k+1))/factorial(degree)


class PeriodicSpace:
    def __init__(self,controls):
        self.degree=len(controls)-1;self.n=controls.shape[1]
        if controls.dtype==object:
            if any(not isinstance(v,Q) for v in controls.flat):
                raise ValueError('expected exact rational Cartesian controls')
            self.exact=controls
        else:
            self.exact=np.vectorize(lambda x:Q(float(x)),otypes=[object])(controls)
        self.ks=np.arange(1,(controls.shape[2]+1)//2,dtype=int)

    @lru_cache(maxsize=16)
    def temporal(self,idx,count):
        # A point has the literal single Legendre(2t-1) vector.
        w=time.bernstein_weights(self.degree,idx,max(1,count)) if count else None
        if count==0:
            tau=Q(idx)
            w=[[sum((-1)**(l-k)*comb(l,k)*comb(l+k,k)*tau**k
                    for k in range(l+1)) for l in range(self.degree+1)]]
        a=np.stack([sum(v*co for v,co in zip(row,self.exact) if v)
                    for row in w])
        allc=[]
        for order in range(4):
            allc.append(I(np.min(D.enclose(a).l,axis=0),np.max(D.enclose(a).h,axis=0)))
            a=self.n*(np.roll(a,-1,axis=1)-a)
        return allc

    def radial(self,q,ctl):
        lo=Q(float(q.l))*self.n;hi=Q(float(q.h))*self.n
        parts=[[],[],[]]
        for j in range(lo.numerator//lo.denominator,hi.numerator//hi.denominator+1):
            l=max(Q(),lo-j);h=min(Q(1),hi-j);t=(l+h)/2
            width=rat((h-l)/(2*self.n))
            for d in range(3):
                deg=5-d;idx=[(j+i)%self.n for i in range(deg+1)]
                coeff=ctl[d][idx]
                ww=[cardinal(deg,i,t) for i in range(deg+1)]
                if any(v<0 for v in ww) or sum(ww)!=1:raise ArithmeticError('cardinal derivative basis')
                center=sum(rat(w)*coeff[i] for i,w in enumerate(ww))
                deriv=ctl[d+1][idx[:-1]]
                mag=np.maximum(np.abs(deriv.l),np.abs(deriv.h)).max(axis=0)
                parts[d].append(center+I(-width.h,width.h)*I(mag))
        return [hull(p) for p in parts]


class Shape:
    def __init__(self,exterior,arc,controls):
        self.mer=D.Meridian(arc);self.correct=PeriodicSpace(controls)
        self.c=T.Coeff(exterior,arc);M.exact_at(self.c.arc)
        self.root=S.F.Bound()

    @lru_cache(maxsize=24)
    def angular(self,n,half,points):
        if points:
            actual=M.table(n*2,self.c.ks);corr=M.table(n*2,self.correct.ks)
            take=slice(half*n,(half+1)*n)
            def subset(table):return table[0][:,take],table[1][:,take],[p[:,take] for p in table[2]]
            return (subset(actual),subset(corr),M.trig(2*n,3,True)[:,take],M.trig(2*n,3,False)[:,take])
        return (T.angle_table(n,self.c.ks,half,0),T.angle_table(n,self.correct.ks,half,0),
                S.D.trig_table(n,3,True)*((-1)**(3*half)),S.D.trig_table(n,3,False)*((-1)**(3*half)))

    def native(self,j,sub,az,cn,sn):
        # j=6,7 are the two complete fixed-width collars before the
        # active flat regions. Their independent variable is local v
        # from r=1 to r=1.02, always increasing outward.
        l,h=sub[0];early=h<=S.d
        v=S.rows([S.box(a,b) for a,b in sub])
        upper=j in (0,1,2,6);out=j in (0,5);active=j in (0,1,4,5)
        flat=j in (1,4,6,7)
        if active:phys=M.parts(self.root,sub,upper,flat,early)
        elif flat:
            phys=[1+rat(Q(1,50))*v,rat(Q(1,50)),I(0),rat(S.c*S.fz)*(1 if upper else -1),I(0),I(0)]+[I(0)]*6
        else:
            phys=list(S.physical(v,I(0),I(0),False,early))
            if not upper:
                for k in (3,4,5):phys[k]=-phys[k]
        r,rv,rvv,z,zv,zvv,b,b1,b2,c,c1,c2=phys;ep=rat(S.eps)
        raw=[(r-3*ep*b*cn,ep*b*sn,z+ep*c*cn),(rv-3*ep*b1*cn,ep*b1*sn,zv+ep*c1*cn),
            (8*ep*b*sn,r,-3*ep*c*sn),(rvv-3*ep*b2*cn,ep*b2*sn,zvv+ep*c2*cn),
            (8*ep*b1*sn,rv,-3*ep*c1*sn),(24*ep*b*cn-r,8*ep*b*sn,-9*ep*c*cn)]
        if active:
            first=B.physical(B.extra(phys,v,flat,h<=Q(21,100),l>=Q(706,1000) and h<=Q(906,1000)),cn,sn)
            second=T.jets(self.c.params(sub,phys,upper,flat),az)
            raw=[B.H.plus(B.H.plus(a,b),c) for a,b,c in zip(raw,first,second)]
        if j in (6,7):
            # Includes every disk, whether its true material azimuth is
            # inside or outside support, after the reporting-frame rotation.
            zero=I(0);J=rat(Q(696,10**6));H=rat(Q(431,1000));p=rat(Q(33,10**7))
            sizes=(p,J*rv,J*r,H*rv.square(),H*r*rv+J*rv,H*r.square()+J*r)
            raw=[[w+I(-size.h,size.h) for w in slot] for slot,size in zip(raw,sizes)]
        # q is the whole normalized meridian arclength at the true labels,
        # not the separate cropped arc used by the native exterior tensor.
        if active:
            qs=[self.mer.at(j,a,b) for a,b in sub]
        elif not flat:
            qs=[((self.mer.a+self.mer.flat+self.mer.pick(self.mer.inner,a,b)) if upper else
                 (self.mer.a+self.mer.flat+2*self.mer.b-self.mer.pick(self.mer.inner,a,b)))/self.mer.length for a,b in sub]
        else:
            qs=[(self.mer.a+self.mer.flat+(rat(-Q(1,50)) if upper else rat(Q(1,50)))*S.box(a,b)
                 +(I(0) if upper else 2*self.mer.b)+I(-self.mer.padding.h,self.mer.padding.h))/self.mer.length for a,b in sub]
        sign=-1 if j in (0,1,3,6) else 1
        # All first and second radial derivatives refer to the above
        # original local v. The signed derivative of q may be negative.
        if flat:
            scale=Q(1,50) if j in (6,7) else Q(1,10)
            qp=(rat(scale)+I(-self.mer.padding.h,self.mer.padding.h))*sign/self.mer.length;qpp=I(0)
        else:
            # Direct canonical speed derivative at literal width and b;
            # use intervals containing both the exact and binary constants.
            width=I(min(float(rat(S.d).l),.045),max(float(rat(S.d).h),.045))
            b0=S.box(S.F.lo,S.F.hi) if out else I(min(.2,float(rat(Q(1,5)).l)),max(.2,float(rat(Q(1,5)).h)))
            side=1 if out else -1;w=(2-v.square()).sqrt();y=side*v*w
            yp=2*side*(1-v.square())/w;ypp=side*(-4*v/w+2*v*(1-v.square())/S.powi(w,3))
            ry=rat(Q(3,4))+6*b0*S.powi(y,5);rp=ry*yp;rpp=ry*ypp+30*b0*S.powi(y,4)*yp.square()
            def fder(early1):
                if not early1:return 2*v-width,I(2)
                t=v/width;return width*S.powi(t,4)*(5-6*t+2*t.square()),S.powi(t,3)*(20-30*t+12*t.square())
            fp,fpp=fder(early)
            if any(a<=S.d<=b for a,b in sub):
                if len(sub)>1:
                    # Only replace rows meeting the branch boundary;
                    # extending the other formula over indices far away
                    # would produce unnecessary enclosure inflation.
                    p2,p22=fder(not early)
                    mask=np.array([a<=S.d<=b for a,b in sub],dtype=bool)[:,None]
                    def combine(a,b):
                        low=np.broadcast_to(a.l,v.l.shape);high=np.broadcast_to(a.h,v.h.shape)
                        return I(np.where(mask,np.minimum(low,b.l),low),np.where(mask,np.maximum(high,b.h),high))
                    fp,fpp=combine(fp,p2),combine(fpp,p22)
                else:fp,fpp=[hull([a,b]) for a,b in zip((fp,fpp),fder(not early))]
            zp=rat(Q(5,4))*fp;zpp=rat(Q(5,4))*fpp
            speed=(rp.square()+zp.square()).sqrt()
            qp=sign*speed/self.mer.length
            qpp=sign*(rp*rpp+zp*zpp)/(speed*self.mer.length)
        return raw,qs,qp,qpp,sign

    def evaluate(self,j,sub,half,n,kt,nt,points=False):
        az,caz,cn,sn=self.angular(n,half,points)
        raw,qs,qp,qpp,sign=self.native(j,sub,az,cn,sn)
        controls=self.correct.temporal(kt,nt)
        slot=[self.correct.radial(q,controls) for q in qs]
        c,cs,css=[T.stack(s) for s in zip(*slot)]
        qp,qpp=expand(qp),expand(qpp)
        correction=T.jets((c,cs*qp,css*qp.square()+cs*qpp),caz)
        six=[B.H.plus(a,b) for a,b in zip(raw,correction)]
        return six,sign


def actual(six,sign,radius=TUBE):
    p,v,u,a,m,l=six
    # Relative to the increasing global chart x the outward orientation
    # is -X_x cross X_u; sign=d(global x)/d(local v).
    cross=[-sign*x for x in S.cross(v,u)]
    area2=SQ(cross)
    if np.any(area2.l<=0):raise ArithmeticError('degenerate vector interval; refine')
    area=area2.sqrt();normal=[x/area for x in cross]
    e,f,g=SQ(v),S.dot(v,u),SQ(u)
    le,lf,lg=[S.dot(x,normal) for x in (a,m,l)]
    rr=rat(radius);gates=[]
    for k in [-1,1]:
        ee=e+k*rr*le;ff=f+k*rr*lf;gg=g+k*rr*lg
        gates.extend((ee,gg,ee*gg-ff.square()))
    cur=np.minimum.reduce([v.l for v in gates])
    # A second exact version of the same determinant computes the
    # terms jointly before the two target signs are introduced.
    det_i=area2
    det_ii=le*lg-lf.square()
    mix=le*g+lg*e-2*lf*f
    tr_syl=(det_i+rr.square()*det_ii-rr*sign_abs(mix))
    diag=np.minimum((e-rr*sign_abs(le)).l,(g-rr*sign_abs(lg)).l)
    cur=np.maximum(cur,np.minimum(diag,tr_syl.l))
    rho=SQ(p[:2]).sqrt()
    support=S.dot(p,normal)-rat(AXIS)*S.dot(p[:2],normal[:2])/rho
    off=rat(AXIS)*(p[0]*normal[1]-p[1]*normal[0]).square()/S.powi(rho-rr,3)
    score=np.minimum.reduce((cur,(support-rr).l,(2-off).l,(rho-rr).l))
    if not np.isfinite(score).all():raise ArithmeticError('nonfinite normal tube predicate')
    return score,[cur,support.l,off.h,rho.l]


def point_check(shape,worst,rad,n,nt,radius=TUBE):
    _,j,half,i,idx,it,_=worst
    v=Q(2*i+1,2*rad)
    at=Q(2*it+1,2*nt)
    alljets,sign=shape.evaluate(j,[(v,v)],half,2*n,at,0,points=True)
    p,vv,uu,aa,mm,ll=[[w[0,2*idx+1] for w in z] for z in alljets]
    co=[-sign*v for v in S.cross(vv,uu)]
    norm=SQ(co).sqrt();no=[v/norm for v in co]
    e,f,g=SQ(vv),S.dot(vv,uu),SQ(uu)
    l,m,k=[S.dot(z,no) for z in (aa,mm,ll)]
    mid=lambda z:float((z.l+z.h)/2)
    J=np.array([[mid(e),mid(f)],[mid(f),mid(g)]])
    K=np.array([[mid(l),mid(m)],[mid(m),mid(k)]])
    tri=np.linalg.inv(np.linalg.cholesky(J))
    vec=np.linalg.eigh(tri@K@tri.T)[1]
    bound=0.
    for col in (0,1):
        a,b=tri.T@vec[:,col]
        ray=(l*a*a+2*m*a*b+k*b*b)/(e*a*a+2*f*a*b+g*b*b)
        bound=max(bound,float(ray.l),-float(ray.h))
    return dict(chart_piece=j,rational_v=str(v),angle_in_pi=str(half+Q(2*idx+1,2*n)),
                time_fraction=str(at),absolute_curvature_lower=bound,
                excludes_requested_radius=Q(bound)*radius>1)


def cover(factory,exterior,reference,candidate,rad0,n0,t0,arc,levels,*,selected=None,radius=TUBE):
    if rad0%1000 or n0<64 or min(t0,arc,levels)<=0:raise ValueError('invalid base partition')
    radius=Q(radius)
    if radius<=0:raise ValueError('expected a positive tube radius')
    frozen=selected if selected is not None else D.load_field(factory,exterior,reference,candidate)
    shape=Shape(exterior,arc,frozen.controls)
    if frozen.rate!=1:raise ValueError('native phase rotation differs')
    # Keys retain every true angle and time fraction, each radial unit is
    # attached first to an entire half circle, and thereafter to its children.
    work={(j,hf,it):{i:None for i in range(rad0)} for j in range(8) for hf in (0,1) for it in range(t0)}
    bounds=[]
    for it in range(t0):
        # Full-time convex controls also give an absolute displacement bound
        # for the global degree-one homotopy from the actual R452 parent.
        weights=time.bernstein_weights(shape.correct.degree,it,t0)
        for row in weights:
            coeff=sum(v*a for v,a in zip(row,shape.correct.exact) if v)
            bounds.append(D.rank.tight_supremum(coeff,0,max(256,8*len(shape.correct.ks)),M))
    c0=max(bounds)
    if c0>=Q('.37999085865'):raise ArithmeticError('unpaid native core and axis homotopy')
    mass=Q();stats=[];cells=0
    for lev in range(levels):
        n=n0*2**lev;rad=rad0*2**lev;nt=t0*2**lev
        nextwork={};miss=0;paid=0;worst=None
        for (j,hf,it),rows in work.items():
            groups={}
            for i in rows:
                l,h=Q(i,rad),Q(i+1,rad)
                groups.setdefault((h<=S.d,h<=Q(21,100),l>=Q(706,1000) and h<=Q(906,1000)),[]).append(i)
            for ids in groups.values():
                for z in range(0,len(ids),8):
                    inds=ids[z:z+8]
                    sub=[(Q(i,rad),Q(i+1,rad)) for i in inds]
                    six,sg=shape.evaluate(j,sub,hf,n,it,nt)
                    score,parts=actual(six,sg,radius)
                    for k,i in enumerate(inds):
                        indices=np.arange(n) if rows[i] is None else np.asarray(rows[i],dtype=int)
                        bad=indices[score[k,indices]<=0];ok=len(indices)-len(bad)
                        cells+=len(indices);paid+=ok;miss+=len(bad)
                        mass+=Q(ok,rad*n*nt)
                        if len(bad)>0:
                            idx=int(bad[np.argmin(score[k,bad])]);v=float(score[k,idx])
                            if worst is None or v<worst[0]:worst=[v,j,hf,i,idx,it,[float(a[k,idx]) for a in parts]]
                            child=np.sort(np.r_[2*bad,2*bad+1]).tolist()
                            for kt in (2*it,2*it+1):
                                nxt=nextwork.setdefault((j,hf,kt),{})
                                for ri in (2*i,2*i+1):nxt[ri]=child
        if mass+Q(miss,rad*n*nt)!=16:raise ArithmeticError('all-six-chart 3D partition mismatch')
        row=dict(level=lev,radial=rad,angle_half=n,temporal=nt,paid_new=paid,unresolved=miss,
                 paid_mass=str(mass),worst=worst)
        if worst is not None:row['actual_point']=point_check(shape,worst,rad,n,nt,radius)
        stats.append(row);print(json.dumps(row,allow_nan=False),flush=True)
        work=nextwork
        if not work or row.get('actual_point',{}).get('excludes_requested_radius'):break
    return dict(all_six_charts=not work,complete_time=not work,curvature_radius=str(radius),axis=str(AXIS),
        field=frozen.original.definition['full_c_sha256'],physical=frozen.physical,metric=frozen.original.metric_id,
        archive=D.rank.file_sha(candidate),source=D.rank.file_sha(__file__),native=D.BASE,
        tests=cells,paid_mass=str(mass),whole_degree_displacement=D.rank.decimal(c0,True),history=stats)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for name in ('factory','exterior','reference','candidate'):p.add_argument('--'+name,required=True,type=Path)
    for name,default in [('rad',1000),('angles',192),('time',4),('arc',16000),('levels',5)]:
        p.add_argument('--'+name,type=int,default=default)
    a=p.parse_args()
    o=cover(a.factory,a.exterior,a.reference,a.candidate,a.rad,a.angles,a.time,a.arc,a.levels)
    print(json.dumps(o,allow_nan=False),flush=True)
    if not o['all_six_charts']:raise SystemExit(1)

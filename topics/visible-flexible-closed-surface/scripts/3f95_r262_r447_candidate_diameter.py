"""Directed initial size of a selected R447 discovery field on its fitted native surface."""
import argparse
from fractions import Fraction as Q
from hashlib import sha256
from importlib.util import module_from_spec,spec_from_file_location
import json
from math import comb,factorial
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import numpy as np


def local(name):
    path=Path(__file__).with_name(name+'.py')
    spec=spec_from_file_location(name,path)
    obj=module_from_spec(spec)
    spec.loader.exec_module(obj)
    return obj


G=local('3f95_r262_actual_r447_exterior_geometry')
rank=local('3f95_r262_frozen_waist_metric_rank')
primitives=local('3f95_short_waist_rolled_exact_arc_cells')
B,M,T,S,I,rat=G.B,G.M,G.T,G.S,G.I,G.rat
OUTER='8ac9e49a0b6ce3a146817e7a418dd76bacf3f397897d4b31f7d9825e51a65e4a'
BASE='0d57aa078722ddc8b0f5c5e89859d3dfbf16a02efdbdd091d932ac515743f0ad'


def enclose(array):
    x=np.array(array,dtype=float)
    return I(np.nextafter(x,-np.inf),np.nextafter(x,np.inf))


def scalar(a):
    return I(a.l,a.h)


class Periodic:
    """Literal time-zero coefficients with the periodic cardinal quintic convention."""
    def __init__(self,controls):
        if controls.dtype==object:
            # Exact common-space additions need not be representable as binary64.
            if any(not isinstance(v,Q) for v in controls.flat):
                raise ValueError('expected exact rational Cartesian controls')
            self.exact=sum((-1)**l*a for l,a in enumerate(controls))
        else:
            self.exact=rank.phase_zero(controls)
        self.n=len(self.exact)
        self.c=enclose(self.exact)
        self.dc=enclose(self.n*(np.roll(self.exact,-1,axis=0)-self.exact))
        self.ks=np.arange(1,(self.c.l.shape[1]+1)//2,dtype=int)

    def at(self,q):
        result=None
        for j in range(int(np.floor(float(q.l)*self.n))-1,int(np.floor(float(q.h)*self.n))+2):
            l=max(Q(float(q.l))*self.n-j,Q())
            h=min(Q(float(q.h))*self.n-j,Q(1))
            if h<l:continue
            t=(l+h)/2
            weights=[]
            for k in range(6):
                a=t+5-k
                weights.append(sum((-1)**z*comb(6,z)*(a-z)**5
                                   for z in range(6-k))/factorial(5))
            if min(weights)<0 or sum(weights)!=1:
                raise ArithmeticError('cardinal quintic partition failed')
            ix=np.asarray([(j+k)%self.n for k in range(6)])
            center=sum(rat(w)*self.c[p] for w,p in zip(weights,ix))
            # B5' is the difference of two translates of B4. Its five
            # active derivative controls on this span use adjacent pairs.
            d=self.dc[ix[:5]]
            bound=I(np.minimum(0,np.min(d.l,axis=0)),np.maximum(0,np.max(d.h,axis=0)))
            window=rat((h-l)/(2*self.n))
            error=I(-window.h,window.h)*bound
            v=center+error
            result=v if result is None else I(np.minimum(v.l,result.l),np.maximum(v.h,result.h))
        if result is None:raise ArithmeticError('empty periodic meridian cell')
        return result


class Meridian:
    def __init__(self,count):
        self.outer=primitives.Arc(True,count)
        self.inner=primitives.Arc(False,count)
        # Include the bare exact arcs and the rooted binary-constant
        # canonical correction parameter. The difference in 0.045 and
        # 0.2 is bounded on the entire [0,1] below, including the splice.
        # At fixed v the early F_v=d z^4(5-6z+2z^2), z=v/d,
        # has |partial_d F_v|<=15+24+10=49 for 0<=z<=1; the
        # late derivative has modulus one. They match at v=d.
        # The radial derivative depends on b by 12 v^5(2-v^2)^2(1-v^2),
        # of modulus <=48. The speed's Lipschitz constant in its two
        # components is one, and integration length is at most one.
        pad=Q(1,10**12)
        if (Q(5,4)*49*abs(Q(.045)-Q(9,200))+48*abs(Q(.2)-Q(1,5))>=pad
                or abs(Q(.12)-Q(3,25))+abs(Q(1.12)-Q(28,25))+abs(Q(1.02)-Q(51,50))>=pad):
            raise ArithmeticError('literal-to-rational primitive allowance')
        self.padding=rat(pad)
        self.flat=rat(Q(3,25))+I(-self.padding.h,self.padding.h)
        self.a,self.b=self.pick(self.outer,Q(1),Q(1)),self.pick(self.inner,Q(1),Q(1))
        self.length=2*(self.a+self.b+self.flat)

    def pick(self,arc,l,h):
        return scalar(arc.primitive(l,h))+I(-self.padding.h,self.padding.h)

    def at(self,j,l,h):
        if j in (0,5):
            p=self.pick(self.outer,l,h)
            s=self.a-p if j==0 else self.a+2*(self.flat+self.b)+p
        else:
            # These two charts use the physical active flat coordinate
            # r=1.02+v/10. An extra 1e-12 also covers the literal widths.
            v=S.box(l,h)
            s=(self.a+rat(Q(1,10))*(1-v) if j==1 else
               self.a+self.flat+2*self.b+rat(Q(1,50))+rat(Q(1,10))*v)
            s=s+I(-self.padding.h,self.padding.h)
        return s/self.length


def load_field(factory,exterior,reference,candidate):
    original=sys.argv
    with TemporaryDirectory(prefix='r447-initial-size-') as td:
        try:
            if '--out' not in original:sys.argv=[*original,'--out',td]
            f=local('3f95_r262_frozen_discovery_family').load_family(factory,candidate,reference,exterior,exterior,reference)
        finally:sys.argv=original
    if f.space.parent.physical!=BASE or f.space.parent.identity['outer']!=OUTER:
        raise ValueError('R452 native field identity required for whole static bounds')
    return f


def diameter(factory,exterior,reference,candidate,cap,rad0=1000,n0=192,arc=16000,levels=6,*,selected=None):
    cap=Q(cap)
    if rad0%1000 or n0%2 or min(arc,levels)<=0:raise ValueError('invalid directed mesh')
    f=selected if selected is not None else load_field(factory,exterior,reference,candidate)
    periodic=Periodic(f.controls);meridian=Meridian(arc)
    co=T.Coeff(exterior,arc);M.exact_at(co.arc)
    if co.sha!=OUTER:raise ValueError('different fitted exterior')
    native_root=S.F.Bound()
    c0=rank.tight_supremum(periodic.exact,0,max(256,8*len(periodic.ks)),M)
    inactive=rank.sqrt_bounds(Q(251,100))[1]+c0
    target=(cap/2)**2
    threshold=float(rat(target).l)
    rows={(j,half):list(range(rad0)) for j in (0,1,4,5) for half in (0,1)}
    mass=Q();summary=[];accepted=0.;evaluations=0
    for lev in range(levels):
        rad=rad0*2**lev;n=n0*2**lev
        remaining={};paid=0
        for (j,half),ids in rows.items():
            up=j in (0,1);flat=j in (1,4)
            angles=T.angle_table(n,co.ks,half,0)
            pa=T.angle_table(n,periodic.ks,half,0)
            cs,sn=[S.D.trig_table(n,3,cos)*((-1)**(3*half)) for cos in (True,False)]
            groups={}
            for i in ids:
                l,h=Q(i,rad),Q(i+1,rad)
                groups.setdefault((h<=S.d,h<=Q(21,100),l>=Q(706,1000) and h<=Q(906,1000)),[]).append(i)
            for (early,low,bump),seq in groups.items():
                for at in range(0,len(seq),8):
                    batch=seq[at:at+8];sub=[(Q(i,rad),Q(i+1,rad)) for i in batch]
                    v=S.rows([S.box(l,h) for l,h in sub])
                    phys=M.parts(native_root,sub,up,flat,early)
                    patch=T.jets(co.params(sub,phys,up,flat),angles,position=True)[0]
                    bare=(phys[0]-rat(3*S.eps)*phys[6]*cs,rat(S.eps)*phys[6]*sn,
                          phys[3]+rat(S.eps)*phys[9]*cs)
                    old=B.physical(B.extra(phys,v,flat,low,bump),cs,sn)[0]
                    coeff=T.stack([periodic.at(meridian.at(j,l,h)) for l,h in sub])
                    delta=T.jets([coeff],pa,position=True)[0]
                    p=B.H.plus(B.H.plus(bare,patch),B.H.plus(old,delta))
                    upper=np.max(S.norm2(p).h,axis=1)
                    evaluations+=len(batch)*n
                    for idx,bound in zip(batch,upper):
                        if not np.isfinite(bound):raise ArithmeticError('nonfinite radius bound')
                        if bound<threshold:
                            mass+=Q(1,rad);paid+=1;accepted=max(accepted,float(bound))
                        else:remaining.setdefault((j,half),[]).extend((2*idx,2*idx+1))
        bad=sum(map(len,remaining.values()))//2
        if mass+Q(bad,rad)!=8:raise ArithmeticError('diameter cover lost part of the exterior')
        summary.append(dict(level=lev,rad=rad,per_half=n,paid=paid,unresolved=bad,paid_mass=str(mass)))
        print(json.dumps(summary[-1]),flush=True)
        rows=remaining
        if not rows:break
    whole=not rows and inactive<cap/2
    diam=max(2*inactive,2*rank.sqrt_bounds(Q(accepted))[1])
    return dict(complete=whole,cap=str(cap),diameter_upper=rank.decimal(diam,True) if whole else None,
        native_physical=BASE,native_coefficient=OUTER,physical=f.physical,metric=f.original.metric_id,
        candidate_archive=rank.file_sha(candidate),field=f.original.definition['full_c_sha256'],
        reference=rank.file_sha(reference),source=rank.file_sha(__file__),static_radius_upper=rank.decimal(inactive,True),
        active_squared_radius_upper=accepted,tests=evaluations,history=summary)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for name in ('factory','exterior','reference','candidate'):p.add_argument('--'+name,required=True,type=Path)
    p.add_argument('--cap',default='3.67')
    p.add_argument('--rad',type=int,default=1000);p.add_argument('--angles',type=int,default=192)
    p.add_argument('--arc',type=int,default=16000);p.add_argument('--levels',type=int,default=6)
    a=p.parse_args();report=diameter(a.factory,a.exterior,a.reference,a.candidate,a.cap,a.rad,a.angles,a.arc,a.levels)
    print(json.dumps(report,sort_keys=True,allow_nan=False),flush=True)
    if not report['complete']:raise SystemExit(1)

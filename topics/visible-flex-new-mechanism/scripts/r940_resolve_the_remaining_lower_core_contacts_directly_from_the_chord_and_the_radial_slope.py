"""Resolve only the remaining lower/self boxes using the lower edge itself.
The horizontal chord, edge tangent and radial divided differences determine all
terms. No separate antiderivative, upper edge, or absolute height is needed."""
import collections
import hashlib
import json
import sys
import time
import traceback
from fractions import Fraction as Q
from pathlib import Path
from functools import lru_cache
from flint import arb,ctx
from r940_finish_the_lower_edge_self_pairs_with_a_correlated_bound_on_the_actual_raised_sine_slope import Correlated
from r940_resume_only_the_remaining_lower_edge_self_pairs_using_integrated_radial_divided_differences import intersect,coalesce
from r940_enclose_all_four_ordered_pairs_of_raised_core_rim_curves_and_their_entire_outward_normal_cones import Wide,angles,ar,root,lower,dot,finite


def square(x):
    if not finite(x):
        raise Wide("square: nonfinite input")
    lo,hi=x.lower(),x.upper()
    a=lo*lo;b=hi*hi
    return (arb(0) if lo<=0<=hi else a.min(b)).union(a.max(b))


class LowerOnly(Correlated):
    def position(self,u):
        c,s,c3,s3=u.cos(),u.sin(),(3*u).cos(),(3*u).sin()
        p=[self.ax*c-self.b*c3,self.ay*s+self.b*s3]
        level=root(square(p[0])+square(p[1]))
        level=intersect(level,ar(".1547").union(ar("1.58")))
        return p,level,(c,s,c3,s3)

    @lru_cache(maxsize=8192)
    def start_row(self,i,d):
        lo,hi=angles(i,d);u=self.pi/2*ar(lo).union(ar(hi))
        p,rho,tr=self.position(u)
        c,s,c3,s3=tr
        v=[-self.ax*s+3*self.b*s3,self.ay*c+3*self.b*c3]
        speed=root(square(v[0])+square(v[1]))
        if not speed>0:raise Wide("source planar speed")
        wall=[v[1]/speed,-v[0]/speed,arb(0)]
        y,cc,fp,_=self.raised(rho)
        floor=[y*p[0]/rho,y*p[1]/rho,-cc]
        co=intersect(dot(wall,floor),(-ar(".9")).union(ar(".9")))
        si=root(1-square(co))
        if not si>ar(".4"):raise Wide("sine of actual normal wedge")
        tangent=[(floor[k]-co*wall[k])/si for k in range(3)]
        return u,p,rho,v,dot(p,v)/rho,fp,(wall,tangent,floor,si,co),tr

    @staticmethod
    def proj(w,fr):
        left,t,right,s,c=fr
        a=dot(w,left);b=dot(w,t);end=dot(w,right)
        if b<=0 or -a*s+b*c>=0:return a.max(end).upper()
        return root(square(a)+square(b)).upper()

    def bounds(self,i,d,j,e,n):
        u,p,rho,v,rp,fp,fr,tr=self.start_row(i,d)
        h,modes=self.differences(j,e);c,s,c3,s3=tr
        k1=self.delta(c,s,1,h,modes[0]);k3=self.delta(c3,s3,3,h,modes[2])
        dp=[self.ax*k1[0]-self.b*k3[0],self.ay*k1[1]+self.b*k3[1]]
        ep=[self.ax*k1[2]-self.b*k3[2],self.ay*k1[3]+self.b*k3[3]]
        target,r2,_=self.position(u+h)
        ch=[intersect(t-z,h*a) for t,z,a in zip(target,p,dp)]
        dh=square(dp[0])+square(dp[1])
        dv=(2*dot(p,dp)+h*dh)/(rho+r2)
        dr=intersect(r2-rho,h*dv)
        er=(2*dot(p,ep)+dh-rp*dv)/(rho+r2)
        # E[(f(r2)-f(r1))/dr] and quadratic Taylor integral; both
        # interval sums act on the scalar segment between the true radii.
        af,at=arb(0),arb(0)
        for k in range(n):
            x=(rho+ar(Q(k,n))*dr).union(rho+ar(Q(k+1,n))*dr)
            x=intersect(x,rho.union(r2))
            _,_,slope,bend=self.raised(x)
            af+=slope/n
            at+=ar(Q(2*n-2*k-1,2*n*n))*bend
        dz=dr*af;vz=dv*af;ez=fp*er+at*square(dv)
        raw=square(ch[0])+square(ch[1])+square(dz)-2*self.S*self.proj(ch+[dz],fr)
        div=dh+square(vz)-2*self.S*self.proj(ep+[ez],fr)
        if not(finite(raw) and finite(div)):raise Wide("nonfinite final direct lower bound")
        return (lower(raw),"chord") if raw>0 else (lower(div),"divided")


def main(c,file,out):
    ctx.prec=c['precision'];obj=LowerOnly(c)
    buf=Path(file).read_bytes();assert hashlib.sha256(buf).hexdigest()==c['parent_member_sha256']
    old=json.loads(buf); required=Q(old['summary']['remaining_area'])
    cells=coalesce(tuple(r[:4]) for r in old['pending']+old['unresolved'])
    def area(rows):return sum((Q(1,1<<(r[1]+r[3])) for r in rows),Q(0))
    assert area(cells)==required
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    issues=[]
    samples=old['unresolved'][::max(1,len(old['unresolved'])//12)][:12]
    for row in samples:
        key=tuple(row[:4])
        item={'key':key}
        for name,fn in [('previous',lambda:obj.new_bound(*key,8)),('direct',lambda:obj.bounds(*key,8))]:
            try:item[name]=fn()
            except Exception as error:item[name]=[str(error), traceback.format_exc().splitlines()[-10:]]
        issues.append(item)
    print('RETAINED_SOURCE_DIAG',json.dumps(issues),flush=True)
    start=time.monotonic();queue=collections.deque(cells)
    yes=[];left=[];nrows=0
    def save():
        aa=area(yes);rr=area(left)+area(queue);assert aa+rr==required
        summary=dict(accepted=len(yes),tested=nrows,unresolved=len(left),pending=len(queue),remaining_area=str(rr),new_area=str(aa),
                     complete_four_area=str(4-rr),modes=dict(collections.Counter(row[-1] for row in left)),elapsed=time.monotonic()-start)
        (out/'lower-only.json').write_text(json.dumps(dict(summary=summary,accepted=yes,unresolved=left,pending=list(queue),diagnostic=issues),separators=(',',':'),allow_nan=False))
        print('LOWER_ONLY',json.dumps(summary),flush=True)
    while queue and nrows<c['box_budget'] and time.monotonic()-start<c['seconds']:
        i,d,j,e=queue.popleft();nrows+=1;gap=None;mode='initial'
        try:
            for n in (1,4,16):
                gap,mode=obj.bounds(i,d,j,e,n)
                if gap>0:break
        except Wide as error:mode=str(error)
        if gap is not None and gap>0:yes.append([i,d,j,e,gap,mode])
        elif min(d,e)>=c['depth_stop']:left.append([i,d,j,e,gap,mode])
        elif e<=d+1:queue.extend([(i,d,2*j,e+1),(i,d,2*j+1,e+1)])
        else:queue.extend([(2*i,d+1,j,e),(2*i+1,d+1,j,e)])
        if nrows%50000==0:save()
    save()
    print('LOWER_ONLY_SHA',hashlib.sha256((out/'lower-only.json').read_bytes()).hexdigest())


if __name__=='__main__':
    main(json.loads(Path(sys.argv[1]).read_text()),sys.argv[2],sys.argv[3])

"""Recover only unproved lower-edge/self sectors from the original certificate."""
import collections
import hashlib
import json
import sys
import time
from pathlib import Path
from fractions import Fraction as Q
from flint import arb, ctx
from r940_enclose_all_four_ordered_pairs_of_raised_core_rim_curves_and_their_entire_outward_normal_cones import (
    Edges, Wide, angles, ar, finite, length_sq, dot, lower, upper, root, sqr,
)


def intersect(x,y):
    if not x.overlaps(y):
        raise ArithmeticError("Disjoint enclosures of an identical actual quantity")
    return x.intersection(y)


class Integrated(Edges):
    def new_bound(self,i,d,j,e,n):
        lu,ru=angles(i,d)
        U=self.pi/2*ar(lu).union(ar(ru))
        P,V,r1,fp,rp,Z,fr,tr=self.source(i,d)
        h,mo=self.differences(j,e)
        c,s,c2,s2,c3,s3=tr
        x1=self.delta(c,s,1,h,mo[0]);x3=self.delta(c3,s3,3,h,mo[2])
        DP=[self.ax*x1[0]-self.b*x3[0],self.ay*x1[1]+self.b*x3[1]]
        EP=[self.ax*x1[2]-self.b*x3[2],self.ay*x1[3]+self.b*x3[3]]
        r2,zt=self.target(U+h)
        dp2=length_sq(DP)
        dv=(2*dot(P,DP)+h*dp2)/(r1+r2)
        er=(2*dot(P,EP)+dp2-rp*dv)/(r1+r2)
        dr=intersect(r2-r1,h*dv)
        af,acf=arb(0),arb(0)
        for a in range(n):
            l=ar(Q(a,n));r=ar(Q(a+1,n))
            rr=(r1+l*dr).union(r1+r*dr)
            _,_,p,pp=self.raised(rr)
            af+=p/n
            acf+=ar(Q(2*n-2*a-1,2*n*n))*pp
        vz=dv*af; ez=fp*er+acf*sqr(dv)
        div=dp2+sqr(vz)-2*self.S*self.max_projection(EP+[ez],fr[1])
        dz=intersect(h*vz,zt[1]-Z[1])
        if r1.upper()<=self.outer.lower() and r2.upper()<=self.outer.lower():
            y1=(self.a_eff-r1)/self.T0;y2=(self.a_eff-r2)/self.T0
            original=dr*(y1+y2)/(root(1-sqr(y1))+root(1-sqr(y2)))
            dx=r1.union(r2)
            if dx.upper()<=self.start.lower():
                increment=arb(0)
            else:
                increment=self.primitive_endpoint(r2.lower()).union(self.primitive_endpoint(r2.upper()))-self.primitive_endpoint(r1.lower()).union(self.primitive_endpoint(r1.upper()))
            dz=intersect(dz,original+increment)
        W=[h*x for x in DP]+[dz]
        raw=length_sq(W)-2*self.S*self.max_projection(W,fr[1])
        if not finite(div) or not finite(raw):
            raise Wide("nonfinite improved bound")
        return (lower(div),"integrated-divided") if div>0 else (lower(raw),"integrated-ordinary")

    def point(self,i,d,j,e):
        l,r=angles(i,d);v,w=angles(j,e)
        u=self.pi*ar((l+r)/4);h=self.pi*ar(v+w-1)
        P,_,_,_,_,z,fr,_=self.formula(u)
        T,_,_,_,_,zz,_,_=self.formula(u+h)
        W=[b-a for b,a in zip(T,P)]+[zz[1]-z[1]]
        n0,t,n1,sn,cs=fr[1]
        a,b=dot(W,n0),dot(W,t);end=dot(W,n1)
        projection=a.max(end)
        if b>0 and -a*sn+b*cs<0:
            projection=root(sqr(a)+sqr(b))
        gap=length_sq(W)-2*self.S*projection
        return [lower(gap),upper(gap)]


def coalesce(keys):
    cells=set(keys)
    while True:
        old=len(cells)
        for axis in (0,1):
            changes=[]
            for i,d,j,e in cells:
                if axis==0 and i%2==0 and d>0 and (i+1,d,j,e) in cells:
                    changes.append(((i,d,j,e),(i+1,d,j,e),(i//2,d-1,j,e)))
                if axis==1 and j%2==0 and e>0 and (i,d,j+1,e) in cells:
                    changes.append(((i,d,j,e),(i,d,j+1,e),(i,d,j//2,e-1)))
            for a,b,k in changes:
                cells.remove(a);cells.remove(b);cells.add(k)
        if len(cells)==old:
            return sorted(cells)


def main(config,oldfile,out):
    start=time.monotonic()
    oldbytes=Path(oldfile).read_bytes()
    assert hashlib.sha256(oldbytes).hexdigest()==config["parent_member_sha256"]
    old=json.loads(oldbytes)
    assert old["summary"]["proved_by_pair"][:3]==["1","1","1"]
    left=old["unresolved"]+old["pending"]
    assert all(row[0]==3 for row in left)
    source=old["unresolved"]
    modes=collections.Counter(str(row[-1]) for row in source)
    nums=[row for row in source if row[5] is not None]
    ordered=sorted(nums,key=lambda row:row[5])
    init=coalesce(tuple(row[1:5]) for row in left)
    def area(cells):
        return sum((Q(1,1<<(i[1]+i[3])) for i in cells),Q(0))
    required=Q(old["summary"]["unresolved_normalized_area"])
    assert area(init)==required
    ctx.prec=config["precision"]
    obj=Integrated(config)
    diag=[]
    for row in (ordered[::max(1,len(ordered)//12)][:12] if ordered else source[:12]):
        _,i,d,j,e,*_=row
        try:
            samp=obj.point(i,d,j,e); new=obj.new_bound(i,d,j,e,8)
            key=[i,d,j,e,row[5],row[6],samp,new]
        except Wide as exc:
            key=[i,d,j,e,row[5],row[6],str(exc)]
        diag.append(key)
    print("EXACT_PARENT_DIAGNOSTIC",json.dumps(dict(modes=modes,merged=len(init),probes=diag)),flush=True)
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    todo=collections.deque(init); passed=[]; remaining=[];rows=0;witness=None
    for v in diag:
        if len(v)==8 and v[6][1]<0:
            witness=v[:4]+[v[6]];break
    # Never repeat any of the original certified cells. Breadth-first keeps
    # narrow singular corners from preventing coverage on the rest of the domain.
    def checkpoint():
        certarea=area(passed);unproved=area(remaining)+area(todo)
        assert certarea+unproved==required
        r=dict(tested=rows,parents=len(init),accepted=len(passed),unresolved=len(remaining),
               pending=len(todo),new_success_area=str(certarea),unproved=str(unproved),
               total_success=str(4-unproved),elapsed=time.monotonic()-start,witness=witness)
        (out/"remainder.json").write_text(json.dumps(dict(summary=r,accepted=passed,
            unresolved=remaining,pending=list(todo),parent_sha=config["parent_member_sha256"],
            diagnostic=diag),separators=(",",":"),allow_nan=False))
        print("RETAINED_EDGE_REFINEMENT",json.dumps(r),flush=True)
    while todo and rows<config["box_budget"] and time.monotonic()-start<config["seconds"] and witness is None:
        i,d,j,e=todo.popleft();gap=None;mode="wide";rows+=1
        try:
            gap,mode=obj.compute(3,i,d,j,e)
            if gap<=0 and min(d,e)>=5:
                for n in [1,4,16]:
                    gap,mode=obj.new_bound(i,d,j,e,n)
                    if gap>0:break
        except Wide as exc:
            gap=None;mode=str(exc)
        if gap is not None and gap>0:
            passed.append([i,d,j,e,gap,mode])
        elif d>=config["depth_stop"] and e>=config["depth_stop"]:
            remaining.append([i,d,j,e,gap,mode])
            try:
                p=obj.point(i,d,j,e)
                if p[1]<0:
                    witness=[i,d,j,e,p]
            except Wide:
                pass
        elif e<=d+1:
            todo.extend([(i,d,2*j,e+1),(i,d,2*j+1,e+1)])
        else:
            todo.extend([(2*i,d+1,j,e),(2*i+1,d+1,j,e)])
        if rows%20000==0:checkpoint()
    checkpoint()
    print("NEW_MEMBER_SHA",hashlib.sha256((out/"remainder.json").read_bytes()).hexdigest())


if __name__=="__main__":
    main(json.loads(Path(sys.argv[1]).read_text()),sys.argv[2],sys.argv[3])

"""Continue the certified lower/self remainder with the true correlated slope bound."""
import collections
import hashlib
import json
import sys
import time
from fractions import Fraction as Q
from pathlib import Path
from flint import arb,ctx
from r940_enclose_all_four_ordered_pairs_of_raised_core_rim_curves_and_their_entire_outward_normal_cones import Wide,ar,root,lower,sqr,step
from r940_resume_only_the_remaining_lower_edge_self_pairs_using_integrated_radial_divided_differences import Integrated,coalesce,intersect


class Correlated(Integrated):
    def raised(self,rho):
        # Every true endpoint radius exceeds .1547, and all interpolated
        # scalar radii lie between such endpoints or on the integral [.55,1.15].
        # At rho<=.55 the raise vanishes; otherwise y0 <= (a-.55)/T0.
        rr=intersect(rho,ar(".14").union(ar("1.6")))
        y0,dp=self.sine(rr)
        st,ds=step((rr-self.start)/self.width)
        y=intersect(y0+self.height*st,arb(0).union(ar(".9")))
        cc2=1-sqr(y);cc=root(cc2)
        if not cc>0:raise Wide("correlated raised cosine")
        return y,cc,y/cc,(dp+self.height*ds/self.width)/(cc*cc2)


def main(cfg,base,out):
    ctx.prec=cfg["precision"];obj=Correlated(cfg)
    assert (obj.a-ar(".14"))/obj.T0<ar(".9")
    assert (obj.a-ar(".55"))/obj.T0+obj.height<ar(".9")
    data=Path(base).read_bytes()
    assert hashlib.sha256(data).hexdigest()==cfg["parent_member_sha256"]
    old=json.loads(data);fail=old["unresolved"];pend=old["pending"]
    init=coalesce(tuple(row[:4]) for row in fail+pend)
    def area(ll):
        return sum((Q(1,1<<(r[1]+r[3])) for r in ll),Q(0))
    required=Q(old["summary"]["unproved"])
    assert area(init)==required
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    start=time.monotonic();todo=collections.deque(init);yes=[];no=[];rows=0;hit=None
    print("CORRELATED_REMAINDER_START",len(init),str(required),collections.Counter(r[-1] for r in fail),flush=True)
    def save():
        newarea=area(yes);openarea=area(no)+area(todo)
        assert newarea+openarea==required
        res=dict(tested=rows,accepted=len(yes),unresolved=len(no),pending=len(todo),new_area=str(newarea),
                 remaining_area=str(openarea),complete_four_area=str(4-openarea),witness=hit,elapsed=time.monotonic()-start,
                 unresolved_modes=dict(collections.Counter(r[-1] for r in no)))
        (out/"correlated.json").write_text(json.dumps(dict(summary=res,parent=cfg["parent_member_sha256"],
            accepted=yes,unresolved=no,pending=list(todo)),separators=(",",":"),allow_nan=False))
        print("CORRELATED_RIM",json.dumps(res),flush=True)
    while todo and rows<cfg["box_budget"] and time.monotonic()-start<cfg["seconds"] and hit is None:
        i,d,j,e=todo.popleft();rows+=1
        gap=None;mode="not-evaluated"
        try:
            gap,mode=obj.compute(3,i,d,j,e)
        except Wide as error:
            mode=str(error)
        if (gap is None or gap<=0) and min(d,e)>=4:
            for n in (1,4,16,64):
                try:gap,mode=obj.new_bound(i,d,j,e,n)
                except Wide as error:
                    mode=str(error);break
                if gap>0:break
        if gap is not None and gap>0:
            yes.append([i,d,j,e,gap,mode])
        elif min(d,e)>=cfg["depth_stop"]:
            no.append([i,d,j,e,gap,mode])
            try:
                g=obj.point(i,d,j,e)
                if g[1]<0:hit=[i,d,j,e,g]
            except Wide:
                pass
        elif e<=d+1:
            todo.extend([(i,d,2*j,e+1),(i,d,2*j+1,e+1)])
        else:
            todo.extend([(2*i,d+1,j,e),(2*i+1,d+1,j,e)])
        if rows%40000==0:save()
    save()
    print("CORRELATED_FILE_SHA",hashlib.sha256((out/"correlated.json").read_bytes()).hexdigest())


if __name__=="__main__":
    main(json.loads(Path(sys.argv[1]).read_text()),sys.argv[2],sys.argv[3])

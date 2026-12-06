"""Use the exact four-edge comparison with the new smaller raised body only."""
import argparse
from collections import Counter, deque
from fractions import Fraction as Q
import json
from pathlib import Path
import time

from flint import arb, ctx
from r940_cover_the_residual_edge_domains_by_short_space_curves_of_bounded_total_normal_curvature import Near
from r940_enclose_all_four_ordered_pairs_of_raised_core_rim_curves_and_their_entire_outward_normal_cones import (
    Wide, angles, ar, dot, lower, quarter_start, root,
)


class SmallEdges(Near):
    def __init__(self, c):
        self.cfg=c
        self.q,self.R,r,self.H,self.a,self.rs,self.tau=(
            ar(c[k]) for k in ("q","R","r","H","hole","roll","ramp"))
        self.S=self.R+r
        self.T0=self.R+self.rs
        self.pi=arb.pi()
        self.j=2*self.R*self.q/(1+self.q**2)
        self.b=self.q**3/3
        self.ax,self.ay=self.q+self.j,self.q-self.j
        self.nz=(1-self.q**2)/(1+self.q**2)
        self.w0,self.y_start=quarter_start(c)
        self.cos0=(self.tau/(2*self.rs)).cos()
        self.d0=arb(0).union((self.tau*self.y_start).upper())
        self.g=self.w0+self.d0+self.rs*(self.cos0-self.y_start)
        self.a_eff=self.a-self.w0+self.rs*self.y_start
        self.outer=self.a-self.w0-self.R*self.y_start
        self.start,self.width,self.height=(
            ar(c[k]) for k in ("raise_start","raise_width","raise_amount"))
        self.cells=c["integral_cells"]
        self.step_size=self.width/self.cells
        self.prefix=[arb(0)]
        for i in range(self.cells):
            x=self.start+i*self.step_size
            self.prefix.append(self.prefix[-1]+self.step_size*self.increment(x.union(x+self.step_size)))
        self.flat_slope=self.height/root(1-self.height**2)
        # Prove every geometric clip inherited from the exact lower-edge kernels.
        assert self.q-self.j-self.b>ar(".1547") and self.q+self.j+self.b<ar("1.58")
        assert (self.a-ar(".14"))/self.T0<ar(".9")
        assert (self.a-self.start)/self.T0+self.height<ar(".9")
        assert (self.ax+3*self.b)/root(ar(".19"))<5*self.S
        assert self.S<2*self.R

    def endpoint(self,k,key):
        i,d,j,e=key
        ua,ub=angles(i,d)
        u=self.pi/2*ar(ua).union(ar(ub))
        delta,_=self.differences(j,e)
        p,_,_,_,_,zp,frames,_=self.source(i,d)
        q,rho,_=self.position(u+delta)
        target_z=self.H+self.q*self.q*(2*(u+delta)).cos()-self.R*self.nz if k%2==0 else self.floor_z(rho)
        chord=[b-a for a,b in zip(p,q)]+[target_z-zp[k//2]]
        n0,t,n1,sine,cosine=frames[k//2]
        b=dot(chord,t)
        return b<=0 or -dot(chord,n0)*sine+b*cosine>=0


def run(c,out,previous):
    ctx.prec=c["precision"]
    obj=SmallEdges(c)
    out.mkdir(exist_ok=True,parents=True)
    if previous is None:
        depth=3
        todo=deque((k,i,depth,j,depth) for k in range(4)
                   for i in range(1<<depth) for j in range(1<<depth))
        base=Q(0)
    else:
        parent=json.loads(previous.read_text())
        assert parent["input"]==c["geometry_id"]
        assert not parent["witness"]
        todo=deque([tuple(x[:5]) for x in parent["pending"]+parent["unresolved"]])
        base=Q(parent["certified_cumulative_area"])
    area=lambda rows:sum((Q(1,1<<(x[2]+x[4])) for x in rows),Q(0))
    assert base+area(todo)==4
    good=[]
    unresolved=[]
    checked=0
    witness=[]
    calls=Counter()
    start=time.monotonic()
    def save():
        pa=area(good)
        remaining=area(todo)+area(unresolved)
        assert base+pa+remaining==4
        row=dict(input=c["geometry_id"],checked=checked,source_area=str(4-base),
             certified_cumulative_area=str(base+pa),remaining_area=str(remaining),
             accepted=len(good),pending=len(todo),unresolved=len(unresolved),
             witness=witness,methods=dict(calls),elapsed=time.monotonic()-start)
        (out/"summary.json").write_text(json.dumps(row,indent=2)+"\n")
        row.update(accepted=good,pending=list(todo),unresolved=unresolved)
        (out/"cover.json").write_text(json.dumps(row,separators=(",",":"),allow_nan=False)+"\n")
        print("SMALLER_FOUR_EDGE_DOMAINS",json.dumps(
            {k:v for k,v in row.items() if k not in ("accepted","pending","unresolved")}),flush=True)
    while todo and checked<c["edge_budget"] and time.monotonic()-start<c["edge_seconds"]:
        k,i,d,j,e=todo.popleft()
        key=(i,d,j,e)
        checked+=1
        mode=None
        gap=None
        try:
            if obj.endpoint(k,key):
                mode="previously-proved-smooth-normal"
            else:
                gap,method=obj.compute(k,*key)
                if gap>0:
                    mode=method
        except Wide:
            pass
        if mode is None and k==3 and min(d,e)>=5:
            for fn in (lambda:obj.bounds(*key,1),lambda:obj.angular(key,1)):
                try:
                    candidate,method=fn()
                    if candidate>0:
                        gap=candidate
                        mode=method
                        break
                except Wide:
                    continue
            if mode is None and min(d,e)>=6:
                for resolution in (9,12):
                    try:
                        yes,method=obj.test(key,resolution)
                        if yes is not None:
                            mode=method
                            break
                    except Wide:
                        pass
        if mode is not None:
            calls[mode]+=1
            good.append([k,*key,mode])
        elif min(d,e)>=c["edge_stop_depth"]:
            unresolved.append([k,*key,gap])
            try:
                hit=obj.witness(k,*key)
            except Wide:
                hit=None
            if hit:
                witness.append(hit)
                break
        elif e<=d+1:
            todo.extend([(k,i,d,2*j,e+1),(k,i,d,2*j+1,e+1)])
        else:
            todo.extend([(k,2*i,d+1,j,e),(k,2*i+1,d+1,j,e)])
    save()


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("config",type=Path)
    ap.add_argument("out",type=Path)
    ap.add_argument("--previous",type=Path)
    args=ap.parse_args()
    run(json.loads(args.config.read_text()),args.out,args.previous)

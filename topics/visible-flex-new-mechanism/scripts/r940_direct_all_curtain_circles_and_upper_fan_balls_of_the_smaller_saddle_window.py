"""Only new planarity and upper-edge clearance tests of the smaller raised core."""
import argparse
import json
from pathlib import Path
from flint import arb, ctx
from r940_prove_the_whole_raised_core_height_order_and_every_outward_curtain_circle_after_removing_the_secant_diagonal import (
    Cover, box, run_cover,
)
from r940_enclose_every_angle_and_both_complete_normal_fans_of_the_actual_raised_radial_core import (
    Wide, ar, finite, lower, root, unit,
)


class Smaller(Cover):
    def top_lower(self, desc):
        i,d,j,e=desc
        p=self.p
        u=self.pi*box(i,d)/2
        weight=box(j,e)
        co,si=u.cos(),u.sin()
        c3,s3=(3*u).cos(),(3*u).sin()
        q,R=p["q"],p["R"]
        px,py=self.a*co-self.B*c3,self.b*si+self.B*s3
        dx,dy=-self.a*si+3*self.B*s3,self.b*co+3*self.B*c3
        wall=unit([dy,-dx,arb(0)])
        nz=(1-q*q)/(1+q*q)
        cap=[-2*q*co/(1+q*q),2*q*si/(1+q*q),nz]
        n=unit([(1-weight)*a+weight*b for a,b in zip(wall,cap)])
        S=R+p["r"]
        bz=p["H"]+q*q*(2*u).cos()-R*nz+S*n[2]
        br=root((px+S*n[0])**2+(py+S*n[1])**2)
        high=p["roll"]+p["ramp"]
        neck=p["hole"]-p["roll"]+p["r"]
        gap=(bz-high-S).max((bz-high).min(br-neck))
        if not finite(gap):
            raise Wide("nonfinite displaced upper-edge ball")
        return bool(gap>ar(".015")),[lower(gap)]


def prove(c,out):
    out.mkdir(exist_ok=True,parents=True)
    ctx.prec=c["precision"]
    geom=Smaller(c)
    reports={}
    for kind in ("planar","top_lower"):
        reports[kind]=run_cover(kind,geom,c,out)
    assert all(r["complete"] for r in reports.values())
    (out/"summary.json").write_text(json.dumps(reports,indent=2)+"\n")
    print("SMALLER_EXTERIOR_PLANAR_AND_LOWER",json.dumps(reports),flush=True)


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("config",type=Path)
    ap.add_argument("out",type=Path)
    args=ap.parse_args()
    prove(json.loads(args.config.read_text()),args.out)

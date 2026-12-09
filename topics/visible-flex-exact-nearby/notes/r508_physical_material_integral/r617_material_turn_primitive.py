"""Integrate the true additional acceleration and its two characteristic primitives at both turns."""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
from r607_signed_action_mass import Box, ROOT, box

FLOOR, CEILING = box(".7369748"), box("1.216867")
PI = box("3.141592653589794")
SHIFT = box(".00000000000301")
INNER = box(".000019")
OUTER = box(".0008")
FAR = (4.67218, 6.23017)
SECT = ((0,20.35,".0000003264"),(1,2.1964,".0000011"))


def member(data, name, expected):
    path,=data.rglob(name)
    if hashlib.sha256(path.read_bytes()).hexdigest()!=expected:
        raise ValueError(f"changed original input {name}")
    return path


def inv_root_integral(l,r):
    if r.hi<=0:return box(0)
    a=box(max(0,l.lo));b=box(r.hi)
    if a.hi==0:return 2*b.sqrt()
    return 2*(b-a)/(a.sqrt()+b.sqrt())


def singular_power(l,r):
    """Upper integrals of t^-1/2 and t^-3/2 on a closed punctured interval."""
    a,b=box(l.lo),box(r.hi)
    if a.lo<=0:raise ValueError("punctured interval meets a turn")
    f=inv_root_integral(a,b)
    return f,f/(a.sqrt()*b.sqrt())


def price(data, notes, out):
    record=json.loads((notes/"2026-12-08-e68bc6c3-R617-reflected-ad-receipt.json").read_text())
    clock=json.loads(member(data,"r607-wave-clock.json",record["metricSHA256"]).read_text())
    with np.load(member(data,"actual-r607-bivariate-jets.npz",record["fieldSHA256"])) as jets:
        nodes,reg,sleeve,sl,sr,grid,low=[jets[k] for k in ("nodes","regular","sleeve","sl","sr","lowGrid","low")]
    cuts=np.unique(np.r_[nodes,sl,sr,grid])
    result=[]
    for side,muf,h3 in SECT:
        mu=box(str(muf));sgn=1-2*side
        rt=box(float(ROOT[side]));far=sgn*(box(FAR[side])-rt)
        total=[box(0) for _ in range(7)];face=box(0);covered=[False,False]
        real_extent=0
        for cell in clock:
            if cell["side"]!=side:continue
            lo,hi=cell["l"],cell["r"]
            if min(sgn*(lo-float(ROOT[side])),sgn*(hi-float(ROOT[side])))>.000801:continue
            w=box(cell["w"][0]);ap=box("1.515")/(box(".6299")*w)
            qp=box(max(abs(v) for v in cell["qt"]))
            mesh=np.r_[lo,cuts[np.searchsorted(cuts,lo,"right"):np.searchsorted(cuts,hi,"left")],hi]
            for left,right in zip(mesh,mesh[1:]):
                a,b=(box(float(left))-rt,box(float(right))-rt) if not side else (rt-box(float(right)),rt-box(float(left)))
                if a.lo>(OUTER+SHIFT).hi or b.hi<(-SHIFT).lo:continue
                ni=np.searchsorted(nodes,left,"right")-1;gi=np.searchsorted(grid,left,"right")-1
                if right>nodes[ni+1] or right>grid[gi+1]:raise ValueError("left original patch")
                e=reg[ni]+low[gi]
                if left<sl[ni]:e=e+sleeve[ni,0]
                if right>sr[ni]:e=e+sleeve[ni,1]
                e=e*1.0000001+1e-130
                h2,h2a,h3raw=(box(float(e[k])) for k in ((2,0),(2,1),(3,0)))
                # Worst moving root for the positive t^-1/2 weight is clamped
                # to the left endpoint. A fixed physical .0008 hull covers
                # even the split leaf when the actual root moves by SHIFT.
                aa=box(max(a.lo,(-SHIFT).lo));bb=box(min(b.hi,(OUTER+SHIFT).hi))
                at=box(min(max(aa.lo,(-SHIFT).lo),SHIFT.hi))
                if bb.hi>aa.lo:
                    total[0]+=ap*h3raw*inv_root_integral(aa-at,bb-at)/(FLOOR*mu.sqrt())
                    real_extent+=1
                # From the true root to the fixed inner face the smooth R612
                # third-jet bound holds on the entire material interval.
                if a.lo<=INNER.hi<=b.hi:
                    covered[0]=True
                    face=box(max(face.hi,(ap*h2/((INNER-SHIFT)*mu).sqrt()).hi))
                if a.lo<=far.hi and b.hi>=far.lo:covered[1]=True
                l=box(max(a.lo,INNER.lo));r=box(min(b.hi,far.hi))
                if r.hi<=l.lo:continue
                t,s=singular_power(l-SHIFT,r-SHIFT)
                dt=r-l
                # |D_sigma p|<49, |D_sigma W|<148, |H|<.03, |u|<1.003;
                # w>.89, |p|<2.65, W>.6299 give |A_sigma|<1500.
                main=h2*(box(1500)*t+ap*qp*s/(2*mu))/mu.sqrt()
                angle=h2a*ap*4*t/mu.sqrt()
                carrier=h2*ap*CEILING
                env=carrier*3*PI*s/(4*FLOOR*mu.sqrt())
                for j,v in enumerate((main,angle,carrier*dt,env),2):total[j]+=v
        if not all(covered):raise ValueError("actual metric omitted an inner or outer face")
        # Independent R612 inner third bound, for all angles and both moving roots.
        total[1]=box("1.515")*box(h3)*2*(INNER+SHIFT).sqrt()/(box(".6299")*box(".89")*FLOOR*mu.sqrt())
        total[6]=face
        result.append([str(x.hi) for x in total])
        print("TRUE_TURN_PRIMITIVE",side,real_extent,result[-1],flush=True)
    out.mkdir(parents=True,exist_ok=True)
    (out/"turn-costs.json").write_text(json.dumps(dict(rows=result,
        slots=["whole .0008 pure material and each ray","remaining .000019 pure mass","regular derivative",
               "angular derivative","carrier","envelope","new inner physical face"]))+"\n")


if __name__=="__main__":
    price(*map(Path,sys.argv[1:]))

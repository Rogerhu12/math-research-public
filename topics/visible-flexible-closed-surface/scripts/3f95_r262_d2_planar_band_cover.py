"""Whole periodic D2 band checks on the exact field encoded by one coefficient packet."""
import argparse
import hashlib
import importlib.util
import json
from fractions import Fraction as Q
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("r395_front", HERE / "3f95_short_waist_equator_front_gram_cover.py")
G = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(G)
I, rat = G.I, G.rat
KNOWN = {
    "smooth": "01a51e9d45326f9b5deae00a984eea848531a488433ad5324ca933eba9bd70d5",
    "reserve": "ccad0a1cc38285798b0d2e7184c8625475e0450eac3f16c8bd0c345ad0474edb",
    "eight": "85355eef44acbdb28aef2aaaf594719531673e26cabb80fc1b529c7b3887aa3f",
}
TARGET = "R395-original-angular-mean-and-original-inner-marks"


def packet(directory, expected=None):
    header = json.loads((directory / "identity.json").read_text())
    data = (directory / "pva.f64le").read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    n, panels = header["n"], header["panels"]
    if (header["schema"] != "R395-D2-world-P-Pv-Pvv-at-fixed-radial-knots-v1"
            or header["target"] != TARGET or header["registration"] != "constant speed material u"
            or header["equator"] != {"vertical_speed": "391/160", "vertical_acceleration": "5/2"}
            or header["sha256"] != digest or (expected is not None and digest != expected)
            or n % 4 or n < 16 or panels < 2):
        raise ValueError("wrong physical packet")
    v = [Q(x) for x in reversed(header["knots"])]
    rows = np.frombuffer(data, dtype="<f8").reshape(panels + 1, 3, 3, n // 2 + 1)[::-1]
    expected_low = Q(.54)
    if header["case"] == "material-margin-prefix-216":
        # Use the original 224-piece producer's literal operation order.
        # Its position table retains modes 0..40 from the 96-angle solve.
        expected_knots = [Q(1 + (.54 - 1) * j / 224) for j in range(217)]
        if (n != 80 or panels != 216 or header["source_angular_samples"] != 96
                or header["source_angular_cutoff"] != 40
                or header["source_panels"] != 224 or v != expected_knots[::-1]
                or header["amplitudes"] != [.29073, .20, -.01435, .00008]
                or len(data) != 8 * 80073):
            raise ValueError("different material-margin polynomial restriction")
        expected_low = expected_knots[-1]
    if (not np.isfinite(rows).all() or len(v) != len(rows) or v[-1] != 1
            or v[0] != expected_low or any(a >= b for a, b in zip(v,v[1:]))):
        raise ValueError("wrong radial partition or nonfinite frame")
    k = n // 2
    # Exact Fourier mask enforces both reflections and the half-period rotation.
    if np.any(rows[:, :2, :, ::2]) or np.any(rows[:, 2, :, 1::2]) or np.any(rows[:, 1, :, -1]):
        raise ValueError("D2 mode")
    seam = rows[-1]
    if (np.any(seam[2, 0]) or np.any(seam[:2, 1]) or np.any(seam[2, 1:, 1:])
            or seam[2, 1, 0] != 391/160 or seam[2, 2, 0] != 2.5):
        raise ValueError("mirror seam")
    # At angles 0 and pi/2 all allowed coefficients enter with exact signs.
    radius_x = sum(map(Q, seam[0, 0]))
    radius_y = sum((-1)**((j-1)//2) * Q(seam[1, 0, j]) for j in range(1, k+1, 2))
    material = abs(abs(radius_x) - abs(radius_y))
    return header, v, rows, material


def packed(row, equator):
    k = row.shape[-1]-1
    values = np.zeros((3, 2*k+1, 3))
    values[:, :k+1, 0] = row[0]
    values[:, :k+1, 2] = row[2]
    values[:, k+1:, 1] = row[1, :, 1:]
    p = I(values)
    if equator:
        p = I(p.l.copy(),p.h.copy())
        for j, exact in ((1,Q(391,160)), (2,Q(5,2))):
            value = rat(exact)
            p.l[j,0,2], p.h[j,0,2] = value.l,value.h
    return p


def angle_range(z, norm):
    # Apply the second derivative Bernstein inequality to the scalar polynomial
    # minus a literal constant. One bound works for every radial point in the box.
    low, high = float(np.min(z.l)),float(np.max(z.h))
    center = I((low+high)/2)
    r = max(float((center-I(low)).h), float((I(high)-center).h))
    radius = I(r)/norm
    return I((center-radius).l,(center+radius).h)


def cross(a,b):
    return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]


def dot(a,b):
    return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]


class Proof:
    def __init__(self,o,degree):
        self.nodes=G.Nodes(o.angles,degree)
        self.index=np.r_[0,np.arange(1,degree+1),np.arange(1,degree+1)]
        self.norm={}
        for order in (2,3,4,6):
            self.norm[order]=1-(G.N.M.E.PI*(order*degree)/o.angles).square()/2
            if self.norm[order].l <= .5:
                raise ValueError("angular grid too small for this field")
        self.bound=G.S.F.Bound() if o.mode in ("both","gram") else None
        self.critical=({q for a,b,*_ in self.bound.pieces for q in (a,b)}
                       if self.bound is not None else set())
        self.kappa=rat(o.curvature_limit)
        self.mode=o.mode

    def prepare(self,a,b,left,right):
        z=G.hermite(a,b,left,right)
        scale=rat(b-a)
        def radial(c):
            return [(j+1)*v/scale for j,v in enumerate(c[1:])]
        def angular(c,order):
            if order==2:
                c=[-I(self.index[:,None]**2)*v for v in c]
            return [self.nodes.eval(v,1 if order==1 else 0) for v in c]
        v=radial(z)
        pos,vel,tan=angular(z,0),angular(v,0),angular(z,1)
        geom=gram=None
        if self.mode in ("both","geometry"):
            geom=(pos,vel,tan,angular(radial(v),0),angular(v,1),angular(z,2))
        if self.bound is not None:
            e,f,g=G.product(vel,vel),G.product(vel,tan),G.product(tan,tan)
            gram=e,f,g,radial(e),radial(g)
        return geom,gram

    def geometry(self,table,t):
        p,v,u,a,b,c=[G.at(poly,t) for poly in table]
        e,f,g=dot(v,v),dot(v,u),dot(u,u)
        w=cross(v,u)
        area2=dot(w,w)
        area=angle_range(area2,self.norm[4]).l
        if area<=0:
            return 0.,0.,float("inf")
        # One literal lower bound for |V cross U| on the entire angular
        # circle makes both test matrices trigonometric polynomials.
        scale=self.kappa*I(float(I(float(area)).sqrt().l))
        aa,bb,cc=dot(w,a),dot(w,b),dot(w,c)
        minors=[]
        for sign in (-1,1):
            h11=scale*e+sign*aa
            h12=scale*f+sign*bb
            h22=scale*g+sign*cc
            minors.append(float(angle_range(h11,self.norm[3]).l))
            minors.append(float(angle_range(h11*h22-h12.square(),self.norm[6]).l))
        diam=float((2*angle_range(dot(p,p),self.norm[2]).sqrt()).h)
        return float(area),min(minors),diam

    def gram(self,table,a,b,l,r):
        mid=(l+r)/2
        t=rat((mid-a)/(b-a))
        x=G.S.box((l-a)/(b-a),(r-a)/(b-a))
        dv=G.S.box(l-mid,r-mid)
        e0,g0,_,_=G.target(self.bound,mid,mid)
        e,g,ep,gp=G.target(self.bound,l,r)
        E,F,GG,Ed,Gd=table
        ee=(G.at(E,t)-e0+dv*(G.at(Ed,x)-ep))/e
        gg=(G.at(GG,t)-g0+dv*(G.at(Gd,x)-gp))/g
        ff=G.at(F,x)/(e*g).sqrt()
        z=((ee+gg).square().sqrt()+((ee-gg).square()+4*ff.square()).sqrt())/(2*self.norm[2])
        return float(z.h.max())


def prove(o):
    h,knots,rows,material=packet(o.packet,o.expected)
    last=min(len(knots)-1,o.last)
    if not (0<=o.first<last and o.split>=1 and o.depth>=0 and o.angles%2==0):
        raise ValueError("bad proof partition")
    proof=Proof(o,h["n"]//2)
    kcap,dcap,goal=o.curvature_limit,o.diameter_limit,o.goal
    if kcap*dcap>=10 or material<=dcap/20:
        raise ValueError("requested bounds cannot meet the two ratios")
    failed=[]; paid=Q(); leaves=0;tests=0
    upper=diameter=0.; positive=float("inf"); minarea=float("inf")
    earlier=None; selected=None
    if o.resume is not None:
        earlier=json.loads(o.resume.read_text())
        expected=(h["sha256"],o.mode,str(kcap),str(dcap),str(goal),o.first,last,
                  [G.digest(__file__),G.digest(G.__file__)])
        actual=tuple(earlier[key] for key in ("identity","mode","kappa_limit","diameter_limit",
                                              "goal","first","last","sources"))
        if actual!=expected:
            raise ValueError("different refinement problem")
        selected={}
        for i,l,r,*_ in earlier["failed"]:
            l,r=Q(l),Q(r)
            if not (o.first<=i<last and knots[i]<=l<r<=knots[i+1]):
                raise ValueError("foreign predecessor leaf")
            selected.setdefault(i,[]).append((l,r))
        for intervals in selected.values():
            intervals.sort()
            if any(r>a for (_,r),(a,_) in zip(intervals,intervals[1:])):
                raise ValueError("overlapping predecessor leaves")
        paid=Q(earlier["paid"])
        if (paid+sum((r-l for intervals in selected.values() for l,r in intervals),Q())
                !=knots[last]-knots[o.first]):
            raise ValueError("incomplete predecessor")
        leaves=earlier["leaves"]-len(earlier["failed"]);tests=earlier["tests"]
        upper=earlier["max_paid_gram"];diameter=earlier["max_paid_diameter"]
        if paid:
            positive=earlier["min_paid_sylvester"];minarea=earlier["min_paid_area2"]
    for i in range(o.first,last):
        if selected is not None and i not in selected:
            continue
        a,b=knots[i:i+2]
        geom,gram=proof.prepare(a,b,packed(rows[i],False),packed(rows[i+1],i+1==len(rows)-1))
        cuts=sorted({a,b}|{q for q in proof.critical if a<q<b}
                    |{a+(b-a)*j/o.split for j in range(1,o.split)})
        intervals=zip(cuts,cuts[1:]) if selected is None else selected[i]
        pending=[(l,r,0) for l,r in intervals]
        while pending:
            l,r,dep=pending.pop()
            x=G.S.box((l-a)/(b-a),(r-a)/(b-a))
            aa,mm,dd=proof.geometry(geom,x) if geom is not None else (1.,1.,0.)
            gg=proof.gram(gram,a,b,l,r) if gram is not None else 0.
            tests+=1
            if not np.isfinite([aa,mm,dd,gg]).all():
                raise ArithmeticError("nonfinite whole-cell bound")
            ok=aa>0 and mm>0 and Q(dd)<dcap and Q(gg)<goal
            if not ok and dep<o.depth:
                mid=(l+r)/2
                pending.extend(((l,mid,dep+1),(mid,r,dep+1)))
                continue
            leaves+=1
            if ok:
                paid+=r-l;upper=max(upper,gg);diameter=max(diameter,dd)
                positive=min(positive,mm);minarea=min(minarea,aa)
            else:
                failed.append([i,str(l),str(r),aa,mm,dd,gg])
    total=knots[last]-knots[o.first]
    if paid+sum((Q(z[2])-Q(z[1]) for z in failed),Q())!=total:
        raise ArithmeticError("radial width accounting")
    report={"schema":"D2 fixed band proof v1","identity":h["sha256"],"case":h["case"],
            "mode":o.mode,"target":TARGET,"sources":[G.digest(__file__),G.digest(G.__file__)],
            "historical_coefficient_match":h["sha256"]==KNOWN.get(h["case"]),
            "kappa_limit":str(kcap),"diameter_limit":str(dcap),"goal":str(goal),
            "first":o.first,"last":last,"angles":o.angles,"split":o.split,"depth":o.depth,
            "whole":not failed and o.first==0 and last==len(knots)-1,
            "tests":tests,"leaves":leaves,"width":str(total),"paid":str(paid),
            "material_lower":str(material),"max_paid_gram":upper,"max_paid_diameter":diameter,
            "min_paid_area2":minarea if paid else None,"min_paid_sylvester":positive if paid else None,
            "parent_receipt":G.digest(o.resume) if earlier is not None else None,"failed":failed}
    o.out.write_text(json.dumps(report)+"\n")
    print(json.dumps({**report,"failed":len(failed)}),flush=True)
    return int(bool(failed))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("packet",type=Path);p.add_argument("out",type=Path)
    p.add_argument("--expected");p.add_argument("--mode",choices=("geometry","gram","both"),default="both")
    p.add_argument("--curvature-limit",type=Q,default=Q("2.641"))
    p.add_argument("--diameter-limit",type=Q,default=Q("3.785"))
    p.add_argument("--goal",type=Q,default=Q("0.000001"))
    p.add_argument("--angles",type=int,default=6144);p.add_argument("--split",type=int,default=8)
    p.add_argument("--depth",type=int,default=2);p.add_argument("--first",type=int,default=0)
    p.add_argument("--last",type=int,default=2**20)
    p.add_argument("--resume",type=Path)
    raise SystemExit(prove(p.parse_args()))

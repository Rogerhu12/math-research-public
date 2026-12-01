"""Certify the D2 band's cylindrical registration and its open normal segments."""
import argparse
import hashlib
import importlib.util
import json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np

HERE=Path(__file__).resolve().parent
def module(name):
    spec=importlib.util.spec_from_file_location(name,HERE/(name+".py"))
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m

P=module("3f95_r262_d2_planar_band_cover")
G=P.G; I,rat=P.I,P.rat
RADIUS=Q(757,2000)
AXIS=Q(69,80)
# Reuse the angular enclosure formula on the same interval module as the Gram proof.
class AngularBoxes:
    def __init__(self,n,k):
        self.nodes=G.Nodes(n,k)
        self.step=G.N.M.E.PI/n
        self.order=np.r_[0,np.arange(1,k+1),np.arange(1,k+1)]
        cos,sin,*_=G.N.exact_nodes(n,np.array([1]))
        self.cos=I(np.nextafter(cos.l-self.step.h,-np.inf),np.nextafter(cos.h+self.step.h,np.inf))
        self.sin=I(np.nextafter(sin.l-self.step.h,-np.inf),np.nextafter(sin.h+self.step.h,np.inf))

    def eval(self,c,d):
        f=-I(self.order[:,None]**2)*c if d==2 else c
        val=self.nodes.eval(f,int(d==1))
        absolute=np.maximum(abs(c.l),abs(c.h))
        loss=np.nextafter(self.order**(d+1)@absolute*(1+8*len(c.l)*2.**-52)+1e-300,np.inf)
        rad=(self.step*I(loss)).h[:,None]
        return I(np.nextafter(val.l-rad,-np.inf),np.nextafter(val.h+rad,np.inf))


def det(x,y):
    return x[0]*y[1]-x[1]*y[0]


def dot2(x,y):
    return x[0]*y[0]+x[1]*y[1]


def integrate(o):
    head,knots,rows,material=P.packet(o.packet,o.expected)
    bank=AngularBoxes(o.angles,head["n"]//2)
    inf=float("inf")
    minima={k:inf for k in ("radial","winding","material_angle","z_v",
                             "meridian_jacobian","support","offset_clearance","rim_angle",
                             "edge_top_clearance","edge_monotonicity")}
    def lower(k,q):
        val=float(np.min(q.l))
        if not np.isfinite(val):raise ArithmeticError("nonfinite signed bound for "+k)
        minima[k]=min(minima[k],val)
    rad=rat(RADIUS)
    for i,(l,r) in enumerate(zip(knots,knots[1:])):
        poly=G.hermite(l,r,P.packed(rows[i],False),P.packed(rows[i+1],r==1))
        h=rat(r-l)
        velocity=[j*x/h for j,x in enumerate(poly) if j]
        pos=[bank.eval(x,0) for x in poly]
        vel=[bank.eval(x,0) for x in velocity]
        tang=[bank.eval(x,1) for x in poly]
        for step in range(o.split):
            t=G.S.box(Q(step,o.split),Q(step+1,o.split))
            p,v,u=(G.at(tab,t) for tab in (pos,vel,tang))
            w=[-x for x in P.cross(v,u)]
            area=P.dot(w,w).sqrt()
            if np.min(area.l)<=0:raise ArithmeticError("nonpositive area")
            n=[x/area for x in w]
            rho=dot2(p,p).sqrt()
            lower("radial",rho-rad)
            lower("winding",p[0]*bank.cos+p[1]*bank.sin)
            lower("material_angle",det(p,u))
            lower("z_v",v[2])
            radial_n=dot2(p,n)
            # For every normal offset the new radial normal dot product is
            # radial_n + tau*(n_x^2+n_y^2), bounded below by radial_n-r.
            lower("meridian_jacobian",radial_n-rad)
            support=P.dot(p,n)-rat(AXIS)*radial_n/rho
            lower("support",support-rad)
            clearance=1-rat(AXIS)*det(p,n).square()/((rho-rad).square()*(rho-rad))
            lower("offset_clearance",clearance)
        if i not in (0,len(rows)-2):
            continue
        t=rat(Q(0 if i==0 else 1))
        p,v,u=(G.at(tab,t) for tab in (pos,vel,tang))
        vu=G.at([bank.eval(x,1) for x in velocity],t)
        uu=G.at([bank.eval(x,2) for x in poly],t)
        w=[-x for x in P.cross(v,u)]
        wu=[-a-b for a,b in zip(P.cross(vu,u),P.cross(v,uu))]
        length=P.dot(w,w).sqrt()
        n=[x/length for x in w]
        tangent=P.dot(wu,n)
        nu=[(x-y*tangent)/length for x,y in zip(wu,n)]
        for j in range(o.tau):
            t=G.S.box(-RADIUS+2*RADIUS*j/o.tau,-RADIUS+2*RADIUS*(j+1)/o.tau)
            q=[x+t*y for x,y in zip(p,n)]
            qu=[x+t*y for x,y in zip(u,nu)]
            angle=det(q,qu)
            lower("rim_angle",angle)
            if i==0:
                lower("edge_top_clearance",-q[2])
                lower("edge_monotonicity",qu[2]*det(q,n)-n[2]*angle)
    norm_proof=None
    if o.use_r440:
        if head["sha256"]!="bee1c044cb35078b57ba952377308f6a259f870e02d08288ad357f6e359ba8fa":
            raise ValueError("R440 did not cover these coefficients")
        norm_proof="57bd5f0da499296d23406891b8dd96029000e0a954c90bdbebbb91d4679ca5fa"
        assert Q(2641,1000)*RADIUS<1 and Q(3.7830798429126995)<10*RADIUS
    if o.geometry:
        previous=json.loads(o.geometry.read_text())
        if (previous["identity"]!=head["sha256"] or previous["mode"]!="geometry" or not previous["whole"]
                or previous["failed"] or previous["sources"]!=[G.digest(P.__file__),G.digest(G.__file__)]
                or Q(previous["kappa_limit"])*RADIUS>=1
                or Q(previous["max_paid_diameter"])>=10*RADIUS):
            raise ValueError("different or insufficient focal or size proof")
        norm_proof=hashlib.sha256(o.geometry.read_bytes()).hexdigest()
    ok=min(minima.values())>0
    ans=dict(identity=head["sha256"],source=G.digest(__file__),case=head["case"],angles=o.angles,
             radial_cells=(len(rows)-1)*o.split,full_angle_cells=o.angles*(len(rows)-1)*o.split,
             rim_offset_pieces=o.tau,radius=str(RADIUS),axis=str(AXIS),verified=ok,
             cylindrical_embedding=ok,injective_two_sided_normal_segments=ok and norm_proof is not None,
             focal_proof=norm_proof,closed_surface=False,minima=minima)
    o.out.write_text(json.dumps(ans)+"\n")
    print(json.dumps(ans),flush=True)
    return int(not ok)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("packet",type=Path);p.add_argument("out",type=Path);p.add_argument("--expected")
    p.add_argument("--use-r440",action="store_true")
    p.add_argument("--geometry",type=Path);p.add_argument("--angles",type=int,default=1024)
    p.add_argument("--radius",type=Q,default=RADIUS)
    p.add_argument("--split",type=int,default=4);p.add_argument("--tau",type=int,default=32)
    a=p.parse_args()
    if a.angles<64 or a.angles%4 or a.split<1 or a.tau<1:raise ValueError("invalid full grid")
    if a.radius<=0:raise ValueError("positive offset radius required")
    RADIUS=a.radius
    raise SystemExit(integrate(a))

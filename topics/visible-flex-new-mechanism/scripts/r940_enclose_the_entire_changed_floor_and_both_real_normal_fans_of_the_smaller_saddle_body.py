"""Bound both fan curvatures and the new raised floor using real rim jets.

The previous smaller-disk hard diameter and all hard ball pairs are read
from their certificate; none is evaluated again.
"""
import argparse
import hashlib
import importlib.util
import json
from fractions import Fraction
from pathlib import Path

from flint import arb, ctx

REFERENCE = "r940_certify_a_thinner_eccentric_lid_with_a_wider_actual_core_and_keep_the_original_motion_witnesses.py"


def load_reference(expected):
    path = Path(__file__).with_name(REFERENCE)
    data = path.read_bytes()
    blob = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
    assert blob == expected
    spec = importlib.util.spec_from_file_location("r940_arb_geometry", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def step(x):
    if x <= 0:
        return arb(0)
    if x >= 1:
        return arb(1)
    return x**4 * (35+x*(-84+x*(70-20*x)))


def primitive(x):
    if x <= 0:
        return arb(0)
    if x >= 1:
        return x-arb(1)/2
    return x**5 * (7+x*(-14+x*(10-arb(5)*x/2)))


def monotone(fun, x):
    return fun(x.lower()).union(fun(x.upper()))


def dot(a, b):
    return sum(x*y for x,y in zip(a,b))


def cross(a,b):
    return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2],
            a[0]*b[1]-a[1]*b[0])


def fan_bound(m, tangent, acceleration, normal, wall, lower):
    speed2 = dot(tangent,tangent)
    if not speed2 > 0:
        return None
    speed = m.root(speed2)
    t = [x/speed for x in tangent]
    n1 = cross(t,normal)
    if lower:
        n1 = [-x for x in n1]
    sine = dot(wall,n1)
    if not sine > 0:
        return None
    cosine = dot(wall,normal)
    first = dot(acceleration,normal)
    second = dot(acceleration,n1)
    at_wall = dot(acceleration,wall)
    derivative_at_wall = -first*sine+second*cosine
    if second <= 0 or derivative_at_wall >= 0:
        return first.max(at_wall)/speed2
    return m.root(first*first+second*second)/speed2


class Upper:
    def __init__(self, c, m):
        self.m = m
        self.q = m.rat(c["marked_radius"])
        self.cover = m.rat(c["q"])
        self.R = m.rat(c["R"])
        self.rs = m.rat(c["roll"])
        self.ramp = m.rat(c["ramp"])
        self.a = m.rat(c["hole"])
        self.H = m.rat(c["H"])
        self.start = m.rat(c["lift_start"])
        self.width = m.rat(c["lift_width"])
        self.lift = m.rat(c["lift_amplitude"])
        self.inverse_bound = m.rat(c["slope_derivative_bound"])
        self.T = self.rs+self.R
        y_bound = (self.a-self.start)/self.T+self.lift
        assert y_bound < 1 and self.inverse_bound**2*(1-y_bound*y_bound)**3 > 1

    def rim(self, i, depth):
        m=self.m
        u=arb.pi()*m.box(i,depth)/2
        q,R=self.q,self.R
        co,si=u.cos(),u.sin()
        c3,s3=(3*u).cos(),(3*u).sin()
        h=2*R*q/(1+q*q)
        b=q**3/3
        px,py=(q+h)*co-b*c3,(q-h)*si+b*s3
        dx,dy=-(q+h)*si+3*b*s3,(q-h)*co+3*b*c3
        ddx,ddy=-(q+h)*co+9*b*c3,-(q-h)*si-9*b*s3
        rho=m.root(px*px+py*py)
        planar_speed=m.root(dx*dx+dy*dy)
        if not (rho > 0 and planar_speed > 0):
            return None
        rho_1=(px*dx+py*dy)/rho
        rho_2=(dx*dx+dy*dy+px*ddx+py*ddy-rho_1*rho_1)/rho
        wall=(dy/planar_speed,-dx/planar_speed,arb(0))
        normal=(-2*q*co/(1+q*q),2*q*si/(1+q*q),(1-q*q)/(1+q*q))
        upper=fan_bound(m,(dx,dy,-2*q*q*(2*u).sin()),
            (ddx,ddy,-4*q*q*(2*u).cos()),normal,wall,False)
        raw=(rho-self.start)/self.width
        clipped=raw.max(arb(0)).min(arb(1))
        dy_add=self.lift*140*clipped**3*(1-clipped)**3/self.width
        # A lower interval endpoint for the old sine derivative suffices.
        # Every normal on the lower fan has nonpositive vertical component.
        dbase=arb(0) if rho >= self.a else -1/self.T
        y_lo=m.pp((self.a-rho-self.ramp)/self.T)
        y_hi=m.pp((self.a-rho)/self.T)
        y=y_lo.union(y_hi)+self.lift*monotone(step,raw)
        if not (y < 1 and y > -1):
            return None
        nz=m.root(1-y*y)
        slope=y/nz
        second=(dbase+dy_add)/(nz**3)
        bottom_normal=(y*px/rho,y*py/rho,-nz)
        bottom=fan_bound(m,(dx,dy,slope*rho_1),
            (ddx,ddy,second*rho_1*rho_1+slope*rho_2),bottom_normal,wall,True)
        if upper is None or bottom is None or not(m.finite(upper) and m.finite(bottom)):
            return None
        return upper,bottom

    def height(self, row):
        i,d,j,e=row
        m=self.m
        p=self.cover*m.box(i,d)
        v=2*m.box(j,e)-1
        x=p-p**3/3
        A=p+p**3/3
        h=2*self.R*p/(1+p*p)
        rho=m.root((h+x*v)**2+A**2*m.pp(1-v*v))
        top=self.H+p*p*v-self.R*(1-p*p)/(1+p*p)
        base=self.rs+2*self.ramp+m.root(self.T**2-m.pp(self.a-rho-self.ramp)**2)
        extra=self.inverse_bound*self.lift*self.width*monotone(
            primitive,(rho-self.start)/self.width)
        return top-base-extra


def main(c, previous, out):
    m=load_reference(c["root_source_board"])
    ctx.prec=c["precision"]
    geo=Upper(c,m)
    kmax=m.rat(c["fan_core_ceiling"])
    min_gap=m.rat(c["core_gap_floor"])
    cache=json.loads((previous/"complete-partition.json").read_text())
    assert not cache["unresolved"] and len(cache["leaves"]) == c["previous_leaves"]
    todo=[tuple(d[:4]) for d in cache["leaves"]]
    heights=[]
    while todo:
        row=todo.pop()
        gap=geo.height(row)
        if m.finite(gap) and gap>min_gap:
            heights.append((*row,m.lower(gap)))
            continue
        i,d,j,e=row
        assert max(d,e)<30, row
        if d<=e:
            todo.extend([(2*i,d+1,j,e),(2*i+1,d+1,j,e)])
        else:
            todo.extend([(i,d,2*j,e+1),(i,d,2*j+1,e+1)])
    assert sum(Fraction(1,1<<(d[1]+d[3])) for d in heights)==1
    todo=[(i,5) for i in range(32)]
    rim=[]
    while todo:
        i,d=todo.pop()
        bound=geo.rim(i,d)
        if bound is not None and all(a<kmax for a in bound):
            rim.append((i,d,m.upper(bound[0]),m.upper(bound[1])))
            continue
        assert d<24, (i,d,repr(bound))
        todo.extend([(2*i,d+1),(2*i+1,d+1)])
    assert sum(Fraction(1,1<<d[1]) for d in rim)==1
    out.mkdir(parents=True,exist_ok=True)
    (out/"full-interval-covers.json").write_text(json.dumps(
        {"height":heights,"two_fans":rim},separators=(",",":"))+"\n")
    report=dict(parent_leaves=c["previous_leaves"],hard_pair_recomputations=0,
          height_leaves=len(heights),one_angle_leaves=len(rim),unresolved=0,
          height_gap_lower=min(d[4] for d in heights),
          upper_k=max(d[2] for d in rim),lower_k=max(d[3] for d in rim),
          area="1",angle="1",fan_core_ceiling=c["fan_core_ceiling"])
    (out/"result.json").write_text(json.dumps(report,indent=2)+"\n")
    print("SMALLER_WINDOW_ALL_LOCAL_CURVATURES",json.dumps(report),flush=True)


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("config",type=Path)
    ap.add_argument("previous",type=Path)
    ap.add_argument("out",type=Path)
    args=ap.parse_args()
    main(json.loads(args.config.read_text()),args.previous,args.out)

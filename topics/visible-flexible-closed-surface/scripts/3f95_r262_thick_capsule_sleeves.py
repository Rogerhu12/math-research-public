"""A closed thick torus with two moving open flat-metric sleeves and a single mirrored shoulder BVP."""
import argparse
import hashlib
import importlib.util
import json
from fractions import Fraction as Q
from pathlib import Path
from math import cos, pi, sin

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq

src = Path(__file__).with_name('3f95_r262_thick_constant_width_tube.py')
if hashlib.sha256(src.read_bytes()).hexdigest() != '58b36f04c1482be53a74c0b9e5f2075e1e2e26841f63f4d72c121400d6149295':
    raise ValueError('Different planar spine')
spec = importlib.util.spec_from_file_location('constant_width', src)
spine = importlib.util.module_from_spec(spec)
spec.loader.exec_module(spine)

D = Q(3,20)
C = Q(3,10)
E = Q(1,50)
R = Q(31,100)

def exact_geometry():
    m = Q(spine.certificate()['maximum_absolute_radius_change_per_unit']['exact'])
    lo_pi, hi_pi = Q(333,106), Q(355,113)
    slope = hi_pi/(1-E)
    deviation = hi_pi*E/(2*(1-E))
    width = 1/lo_pi
    height = width+deviation/2
    diameter_sq = 4*((1+width)**2+(C+height)**2)
    diameter = Q(293,100)
    spine_r = 1-D*m
    support = D*(Q(1,2)-spine.evaluate(spine.basis(spine.H),Q(1,2)))/Q(3,2)
    assert R*slope<1 and spine_r>width+R
    assert diameter_sq<diameter**2 and 2*C>diameter/5 and D>diameter/20
    assert R>diameter/10 and support/diameter>Q(13,1000)
    return {k:str(v) for k,v in dict(spine_r=spine_r,meridian_curvature_upper=slope,
        half_width_upper=width,cap_height_upper=height,diameter_sq_upper=diameter_sq,
        diameter_upper=diameter,normal_tube_lower=R,reach_ratio_lower=R/diameter,
        held_ratio_lower=D/diameter,material_held_diameter=2*C,
        euclidean_quotient_ratio_lower=support/diameter,each_exact_sleeve_length=2*C).items()}

def s5_primitive(y):
    return y**4*(2.5-3*y+y*y)

def angle(y):
    e=float(E)
    if y>.5:
        return pi-angle(1-y)
    integral=e*s5_primitive(y/e) if y<e else y-e/2
    return pi*integral/(1-e)

def cap_int(fun,y):
    if y==0:return 0.
    return quad(lambda s:fun(angle(s)),0,y,points=[z for z in (float(E),.5,1-float(E)) if 0<z<y],epsabs=8e-15,epsrel=2e-14)[0]

class Capsule:
    def __init__(self):
        self.planar=spine.Tube()
        self.width=cap_int(sin,.5)
        self.height=cap_int(cos,.5)
        self.period=2+4*float(C)

    def meridian(self,s):
        # Start at the lower end of the outer flat wall and travel upwards.
        s=s%self.period;c=float(C);a=self.width
        if s<=2*c:return a,-c+s,0.,1.
        if s<=2*c+1:
            y=s-2*c;return a-cap_int(sin,y),c+cap_int(cos,y),-sin(angle(y)),cos(angle(y))
        if s<=4*c+1:return -a,c-(s-2*c-1),0.,-1.
        y=s-4*c-1
        return -a+cap_int(sin,y),-c-cap_int(cos,y),sin(angle(y)),-cos(angle(y))

    def position(self,u,s,t):
        q,z,qs,zs=self.meridian(s);phase=t*float(D/spine.AMPLITUDE)
        origin=self.planar.th0;coord=u%(2*pi)
        def rule(theta):
            return (self.planar.arclength(theta,phase)+q*(theta-origin))/(1+q)-coord
        theta=origin if coord==0 else brentq(rule,origin,self.planar.end,xtol=6e-15,rtol=9e-16)
        n=np.array([cos(theta),sin(theta),0.]);tan=np.array([-n[1],n[0],0.]);ez=np.array([0.,0.,1.])
        f,fp,_=spine.curve_functions(theta)
        pos=(1+t*float(D)*f+q)*n+t*float(D)*fp*tan+z*ez
        shear=qs*(coord-(theta-origin))
        return pos,(1+q)*tan,qs*n+zs*ez+shear*tan,shear

def fixtures(body):
    worst=0.;held=0.;sleeve=0.;seam=0.
    for u in (.013, .51,1.173,2.8,4.3,6.0):
        for t in (0.,.35,1.):
            for s in (.13,.45,.609,.86,1.098,1.5,1.78,2.11,2.58):
                p,v,b,w=body.position(u,s,t);q=body.meridian(s)[0]
                h=4e-6
                for idx,expect in enumerate((v,b)):
                    plus=body.position(u+(h if idx==0 else 0),s+(h if idx==1 else 0),t)[0]
                    minus=body.position(u-(h if idx==0 else 0),s-(h if idx==1 else 0),t)[0]
                    worst=max(worst,float(np.linalg.norm((plus-minus)/(2*h)-expect)))
                gram=np.array([[v@v/(1+q)**2,v@b/(1+q)],[v@b/(1+q),b@b]])
                assert np.max(abs(gram-np.array([[1,w],[w,1+w*w]])))<4e-13
                if u==.013:held=max(held,float(np.linalg.norm(p-body.position(u,s,0.)[0])))
                if s<.6 or 1.6<s<2.2:sleeve=max(sleeve,abs(w))
            for s in (0.,.6,1.6,2.2):
                p,v,b,w=body.position(u,s,t);seam=max(seam,abs(w),abs(abs(b[2])-1))
    assert max(held,sleeve,seam)<1e-12 and worst<2e-8
    return dict(halfwidth=body.width,capheight=body.height,physical_first_jet_fd_max=worst,
                actual_held_max=held,sleeve_shear=sleeve,seam_shear_and_vertical=seam)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--fixture',action='store_true');args=p.parse_args()
    print(json.dumps(exact_geometry()))
    if args.fixture:print(json.dumps(fixtures(Capsule())))

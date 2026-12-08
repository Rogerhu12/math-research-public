"""Directed physical points from free toroidal wings and the registered true core."""
from pathlib import Path
import numpy as np
import separator as s
import star
from mounted import rat,arb,sc,un,v,dot,n2,cross,box
from points import point
E=rat(0);one=rat(1);R=rat(49,100);B=2*R
up=(E,E,one);down=sc(up,-1);O=(rat(8,100),rat(-1965,1000),rat(525,1000))
near=(rat(11,1000),rat(11,1000),E)
near_b=v(near,down,R)
root=Path("physical");root.mkdir(exist_ok=True)
def write(name,rows):
    np.savetxt(root/(name+".txt"),np.asarray(rows,dtype=np.int64),fmt="%d")
def make():
    true=[];outward=[];wing=[];rounds=[];counts={}
    def add(p,n):
        true.append(point(v(p,n,-R)));outward.append(point(v(p,n,R)))
    for chart,ss,ts in [('wide',range(-1350000,755001,12500),range(-50000,50001,10000)),('narrow',range(730000,806001,2000),range(-3000,3001,1000))]:
        before=len(true)
        for l in ss:
            for t in ts:
                p,n=star.actual((10000000,10000000,l,l,t,t));add(p,n)
        counts[chart]=len(true)-before
    for k in ('plane','rounding','first','arc'):
        before=len(true)
        for l in range(161):
            for t in ([0] if k=='arc' else range(-3,4)):
                if k=='arc':
                    ang=rat(l,160)*s.ang;V=cross(un(cross(s.D,s.W)),s.D)
                    n=v(sc(s.D,ang.cos()),V,ang.sin());p=v(s.C,n,s.a)
                else:p,n=s.material(k,rat(l,160),rat(t,1000))
                add(p,n)
        counts[k]=len(true)-before
    for x in star.DATA['centers']:
        true.append(point(tuple(rat(int(w),10**8) for w in x)))
    # Include radial samples of the whole disk of true inward centers.
    e1=un(cross(s.normal,up));e2=cross(s.normal,e1)
    for i in range(65):
        a=2*arb.pi()*rat(i,65);ei=v(sc(e1,a.cos()),e2,a.sin())
        for j in range(17):true.append(point(v(s.O,ei,s.radius*rat(j,16))))
    ph=s.phi0-rat(3,1000);er=(ph.cos(),ph.sin(),E);ea=(-ph.sin(),ph.cos(),E)
    angle_span=s.phi0+box(rat(-3,1000),rat(3,1000))
    eap=(-angle_span.sin(),angle_span.cos(),E)
    A=v(v(s.C,er,s.r),up,s.he)
    nedge=sc(v(A,s.C,-1),1/s.B);maxangle=dot(nedge,down).acos()
    bedge=v(A,down,B);line=v(bedge,near_b,-1);line2=n2(line)
    assert dot(v(O,s.C,-1),eap)<0 and dot(v(O,near,-1),eap)<0
    for j in range(1024):
        aa=maxangle*box(rat(j,1024),rat(j+1,1024));n=v(sc(down,aa.cos()),er,aa.sin())
        rounds.append(point(v(A,n,B)))
    stages=[(i,maxangle*rat(i,320)) for i in range(321)]
    accepted=0
    for ih in range(3,970,3):
        h=-rat(ih,1000);k=B-(B*B-h*h).sqrt()
        for j,theta in stages:
            n=v(sc(down,theta.cos()),er,theta.sin());p=v(v(A,ea,h),n,k)
            if not (dot(v(p,s.C,-1),eap)<0 and dot(v(p,near,-1),eap)<0):continue
            seg=v(p,O,-1)
            if not (dot(v(near_b,p,-1),seg)>0 and dot(v(bedge,p,-1),seg)>0):continue
            # Full projected plane support at the actual side, including its exact tangency.
            gain=dot(v(p,bedge,-1),line)
            if not (gain>=0 or 2*B*k*(one-theta.cos())*line2>gain*gain):continue
            wing.append([ih,j,*point(p)]);accepted+=1
    write("hard-inner",true);write("hard-outer-samples",outward);write("meridian-slices",rounds);write("possible-wing",wing)
    print('actual_hard_inner_centers',len(true),'actual_outer_samples',len(outward),'material_sides',counts,'free_wing_points_passing_the_entire_plane',accepted,flush=True)
if __name__=="__main__":make()

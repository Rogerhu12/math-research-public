"""Certify a genuine rolling-radius obstruction using a rounding-side contact and an entire finite-width spherical arc."""
from pathlib import Path
import json
import sys
import numpy as np
from flint import ctx
ctx.prec=160
import separator as s
from mounted import rat,sq,n2,dot,v,sc,un,cross,box
R=rat(49,100);B=2*R;L=rat(96,100);zero=rat(0);one=rat(1)
O=tuple(rat(a,1000) for a in (80,-1965,525))
M=tuple(rat(a,10**7) for a in (-672071,-15809357,13798040))
phi=s.phi0-rat(3,1000)
er=(phi.cos(),phi.sin(),zero);eq=(-phi.sin(),phi.cos(),zero);up=(zero,zero,one);down=sc(up,-1)
A=v(v(s.C,er,s.r),up,s.he);h=rat(-62,100);k=B-(sq(B)-sq(h)).sqrt()
normal=un(cross(s.D,s.W));V=cross(normal,s.D);eta=rat(557,10**6)
assert eta**2>3*(rat(12,100000)*(s.a+R))**2
lo=rat(108,100);hi=rat(109,100);fra=rat(69,100)
def nr(t):return v(sc(down,t.cos()),er,t.sin())
def pos(t):return v(v(A,eq,h),nr(t),k)
def b0(u):
    angle=u*s.ang
    return v(s.C,v(sc(s.D,angle.cos()),V,angle.sin()),s.a+R)
def clamped(x):
    return max(zero,min(one,x.lower())).union(max(zero,min(one,x.upper())))
def seg2(p,b):
    d=v(p,O,-1);q=v(b,O,-1);t=clamped(dot(d,q)/n2(d));return n2(v(q,d,-t))
def split(l,u,i,num):return box(l+(u-l)*rat(i,num),l+(u-l)*rat(i+1,num))
def full_initial_other(p,source):
    # The recorded builder appended the six charts in this immutable order.
    pts=np.loadtxt(source,skiprows=1,dtype=np.int64)
    counts=[20117,16,16,1500,4,512]
    assert pts.shape==(sum(counts),4) and max(pts[:,3])==84995
    c=tuple(rat(x,10000) for x in (6590,-1413,3868));pad=rat(22,10000)
    assert n2(v(p,c,-1))<pad**2
    origin=[800000,-19650000,5250000];cc=[6590000,-1413000,3868000]
    u=[x-y for x,y in zip(cc,origin)];l2=sum(x*x for x in u);records=[];offset=0
    for chart,count in zip(('wide','narrow','plane','rounding','first','arc'),counts):
        array=pts[offset:offset+count];offset+=count
        if chart in ('rounding','arc'):continue
        low=2**100
        for X,Y,Z,E in array.tolist():
            d=[x-y for x,y in zip((X,Y,Z),origin)]
            t=min(l2,max(0,sum(a*b for a,b in zip(u,d))))
            # Exact numerator of distance^2 minus the requested squared lower bound.
            # Hausdorff displacement of the segments is at most pad.
            num=sum((l2*d[j]-t*u[j])**2 for j in range(3))
            rhs=(9800000+22000+E)**2*l2**2
            assert num>rhs,(chart,X,Y,Z,E)
            low=min(low,(num-rhs)//(l2**2))
        records.append([chart,count,low])
    return records
def rounding(p):
    # Every center's radial coefficient is positive. For c in [O,p], its
    # distance to the center at a fixed meridian angle increases with azimuth.
    ph=box(phi,s.phi0+rat(3,1000));ea=(-ph.sin(),ph.cos(),zero)
    assert dot(v(p,s.C,-1),ea)<0 and dot(v(O,s.C,-1),ea)<0
    ns=sc(v(A,s.C,-1),1/s.B);theta1=dot(down,ns).acos()
    assert theta1<rat(19,10)
    best=one
    for j in range(512):
        f=split(zero,rat(19,10),j,512)
        bb=v(A,nr(f),B)
        val=dot(v(bb,p,-1),v(p,O,-1));assert val>0,(j,val);best=min(best,val.lower())
    return str(best)
def two_contact(p,n1):
    starts=[(zero,one,0)];status=[0,0];marg=one;cn=one
    while starts:
        a,b,d=starts.pop();bmid=b0(box(a,b))
        if seg2(p,bmid)>(B+eta)**2:status[0]+=1;continue
        widen=rat(12,100000)*(s.a+R)
        center=tuple(x+box(-widen,widen) for x in bmid)
        n2v=sc(v(center,p,-1),1/B)
        comb=v(sc(n1,fra),n2v,1-fra);w=n2(comb)
        if w.lower()>0 and dot(v(center,p,-1),v(p,O,-1))>0 and B*B*w>rat(70,100)**2:
            vv=sc(comb,1/w.sqrt());q=v(A,p,-1)
            price=2*L*dot(vv,q)-n2(q)
            if price>rat(1,1000):
                status[1]+=1;marg=min(marg,price.lower());cn=min(cn,w.lower());continue
        assert d<21,('joint contact',a,b,price if 'price' in locals() else w)
        mid=(a+b)/2;starts.extend(((a,mid,d+1),(mid,b,d+1)))
    return status,marg,cn
def left():
    p=pos(lo);st=[(zero,one,0)];leaves=0;gap=one
    while st:
        a,b,d=st.pop();bmid=b0(box(a,b));z=seg2(p,bmid)
        if z>(B+eta+rat(1,100000))**2:
            leaves+=1;gap=min(gap,z.sqrt().lower()-eta-B);continue
        assert d<24,(a,b,z)
        c=(a+b)/2;st.extend(((a,c,d+1),(c,b,d+1)))
    return [leaves,str(gap)]
def main():
    from flint import arb
    pbox=pos(box(lo,hi))
    assert n2(v(pbox,M,-1))<rat(192,100)**2
    # Bound p over short monotone subintervals to avoid interval dependency.
    others=full_initial_other(pbox,sys.argv[1])
    fend=n2(v(pos(hi),b0(rat(129,1000)),-1))
    assert fend<(B-rat(1,2000))**2
    leftprice=left();rd=rounding(pbox)
    total=[0,0];mm=one;cc=one
    for j in range(32):
        ang=split(lo,hi,j,32);p=pos(ang);n1=sc(v(v(A,nr(ang),B),p,-1),1/B)
        result,gap,cn=two_contact(p,n1)
        for k0 in (0,1):total[k0]+=result[k0]
        mm=min(mm,gap);cc=min(cc,cn)
    number=dict(target="exterior reach(boundary(Omega+.49B)) strictly below .47",
        angular_interval=["1.08","1.09"],source_meridian_coordinate="-.62",arc_sign_left=leftprice,
        fixed_centerline_endpoint_distance=str(fend.sqrt()),rounding_end_projection=rd,
        full_other_hard=others,arc_branch_leaves=total,strict_upper_ball_squared_slack=str(mm),
        guaranteed_initial_empty_ball_radius=str(B*cc.sqrt()),world=[str(x) for x in pbox])
    print(json.dumps(number))
    Path('proof').mkdir(exist_ok=True);Path('proof/one-actual-free-contact.json').write_text(json.dumps(number,indent=2))
if __name__=='__main__':main()

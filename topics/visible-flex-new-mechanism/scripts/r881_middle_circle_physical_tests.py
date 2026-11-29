"""Point proposals and continuous angular cells. The directed evaluator decides each gate."""
from fractions import Fraction as Q
from functools import lru_cache
import numpy as np
from r881_exact_finite_fourier_middle_cauchy_circles import (
    DEN, I, val, union, raw, dot, n2, trig_box, evaluate, cauchy,
    canonical_hard_point, normal_residual, real_series, explicit_series)

CAP=Q(9,4)
TAU_MAX=Q(3,100)*CAP
DIAM_MIN=Q(274,125)
CORE_C=Q(57,64)**2
ZTOP=Q.from_float(-.61)
RIM=Q.from_float(1.02+.001)
STATIC_LO=val(ZTOP)-2*val(Q.from_float(.070))-val(Q.from_float(.003))*union(Q(2385,1000),Q(2507,1000))
MIN_Z=STATIC_LO-val(Q.from_float(.000025))
CENTER=[val(Q(39,64)),val(0),val(Q(9,16))]
FACTOR=val(Q(3,100))


def lower(x):return Q(x.lo,DEN)
def upper(x):return Q(x.hi,DEN)
def fp(x):return (x.lo+x.hi)/(2*DEN)
def upper_abs(x):return max(abs(lower(x)),abs(upper(x)))
def lower_abs(x):return Q(0) if x.lo<=0<=x.hi else min(abs(lower(x)),abs(upper(x)))
def pack(x):
    if isinstance(x,I):return x.pack()
    if isinstance(x,list):return [pack(v) for v in x]
    if isinstance(x,dict):return {k:pack(v) for k,v in x.items()}
    return x


def label(i,n):return int(i)//int(n),Q(int(i)%int(n),int(n))


class Shape:
    def __init__(self,cut,tag,stored):
        self.cut=cut;self.tag=tag
        self.series={name:[{int(k):(raw(x),raw(y)) for k,x,y in row} for row in axes]
                     for name,axes in stored.items()}
        self.nmax=max(k for rows in self.series.values() for axis in rows for k in axis)

    @lru_cache(maxsize=16384)
    def cell(self,quadrant,a,b):
        tr=trig_box(quadrant,a,b,self.nmax)
        fields={k:evaluate(v,tr) for k,v in self.series.items()}
        row=cauchy(self.cut,fields)
        row["tangent"]=fields["S"]
        row["tangent_prime"]=fields["S1"]
        return row

    def scout(self,n,centers):
        # Only proposes actual rational point labels; all subsequent exclusions use directed boxes.
        u=np.arange(n)/float(n)
        ang=(np.arange(4)[:,None]*np.pi/2+2*np.arctan(u)[None,:]).ravel()
        C=np.cos(ang[:,None]*np.arange(self.nmax+1))
        S=np.sin(ang[:,None]*np.arange(self.nmax+1))
        fields={}
        for key,axis in self.series.items():
            ca=np.zeros((self.nmax+1,3));sa=np.zeros_like(ca)
            for j,row in enumerate(axis):
                for k,(x,y) in row.items():ca[k,j]=fp(x);sa[k,j]=fp(y)
            fields[key]=C@ca+S@sa
        t,h,z,G,dh=[fields[k] for k in ("S","S1","S2","G","hard_relative")]
        kk=(h*h).sum(axis=1)
        c=np.sqrt(np.maximum(kk-1,1e-18))
        q=((h*z).sum(axis=1)/c-(np.cross(t,h)*z).sum(axis=1))/np.maximum(kk,1e-18)
        d=fp(raw(self.cut["D"]));B=fp(raw(self.cut["B"]))
        a=(q*q+B)/c
        kmax=(a+c+np.sqrt((a-c)**2+4*q*q))/(2*d)
        N=(c[:,None]*h+np.cross(t,h))/np.maximum(kk[:,None],1e-18)
        pair=G[:,None,:]-G[None,:,:]
        ds=(pair*pair).sum(axis=2)
        lo=np.unravel_index(np.argmax(ds),ds.shape)
        tau=.03*max(float(DIAM_MIN),float(ds[lo])**.5)
        ball=ds-2*tau*np.abs((pair*N[:,None,:]).sum(axis=2))
        np.fill_diagonal(ball,np.inf)
        sb=np.unravel_index(np.argmin(ball),ball.shape)
        # Sample real core positions and normals, including the outer edge; retain only labels.
        radii=np.linspace(0.,.75,13)
        r=radii[:,None];e=np.exp(1j*ang)[None,:]
        U=r*e-r**3*np.conjugate(e)**3/3
        hard=np.stack((U.real,U.imag,r*r*np.cos(2*ang)),axis=-1).reshape((-1,3))
        normal=np.stack((-2*r*e.real/(1+r*r),2*r*e.imag/(1+r*r),
                         np.broadcast_to((1-r*r)/(1+r*r),U.shape)),axis=-1).reshape((-1,3))
        out={}
        for text_z in centers:
            shift=np.array([0.,0.,float(Q(text_z))]);moved=G+shift
            dh_shift=dh+shift
            cd=moved[:,None,:]-hard[None,:,:]
            cc=(cd*cd).sum(axis=2)
            both=np.minimum(cc-2*tau*np.abs((cd*N[:,None,:]).sum(axis=2)),
                            cc-2*tau*np.abs((cd*normal[None,:,:]).sum(axis=2)))
            ci,cj=np.unravel_index(np.argmin(both),both.shape)
            cr,ch=divmod(int(cj),len(ang))
            out[text_z]=dict(k2=int(np.argmin(kk)),curvature=int(np.argmax(kmax)),
                    hard=int(np.argmax((dh_shift*dh_shift).sum(axis=1))),bottom=int(np.argmin(moved[:,2])),
                    diameter=list(map(int,lo)),self_pair=list(map(int,sb)),
                    core_pair=[int(ci),cr,ch],n=n,numerical_proposals_only=True)
        return out


def stored_coefficients(cut,base):
    fields=explicit_series(cut,[*base,"0"])
    return {name:[[[int(k),x.pack(),y.pack()] for k,(x,y) in axis.items()] for axis in real_series(axes)]
            for name,axes in fields.items()}


class Shift:
    def __init__(self,model,z):
        self.base=model; self.z=val(Q(z)); self.cut=model.cut

    def cell(self,quadrant,a,b):
        old=self.base.cell(quadrant,a,b)
        row=dict(old)
        for name in ("point","hard_displacement"):
            p=old[name];row[name]=[p[0],p[1],p[2]+self.z]
        if "six" in old:row["six"]=[row["point"],*old["six"][1:]]
        return row



def point(shape,i,n):
    q,u=label(i,n)
    return shape.cell(q,u,u)


def core_point(ir,i,n):
    q,u=label(i,n)
    return canonical_hard_point(Q(3,4)*Q(ir,12),trig_box(q,u,u,3))


def complementary_ball_residual(p,np_,q,nq,tau):
    delta=[b-a for a,b in zip(p,q,strict=True)]
    normal_sum=[a+b for a,b in zip(np_,nq,strict=True)]
    normal_difference=[a-b for a,b in zip(np_,nq,strict=True)]
    base=n2(delta)-tau.sq()*n2(normal_difference)
    lin=2*tau*dot(delta,normal_sum)
    return [base-lin,base+lin]


def quick(shape,offers):
    n=offers["n"]
    def pt(i):return point(shape,i,n)
    lo0,lo1=[pt(i)["point"] for i in offers["diameter"]]
    chord=n2([u-v for u,v in zip(lo0,lo1,strict=True)]).sqrt()
    dl=max(DIAM_MIN,lower(chord));tau=FACTOR*dl
    out={"proposed_labels":offers,"actual_diameter_lower":str(dl),"strict":False}
    def fail(why,value):
        return dict(out,strict=True,reason=why,strict_signed_data=pack(value))
    row=pt(offers["k2"])
    if row["k2"].hi<DEN:return fail("unit-speed curvature split is impossible",row["k2"])
    row=pt(offers["curvature"])
    if "kappa" in row and (tau*row["kappa"]).lo>DEN:return fail("principal curvature times required reach exceeds one",row)
    row=pt(offers["hard"]);h=n2(row["hard_displacement"])-raw(shape.cut["s"]).sq()
    if h.lo>0:return fail("actual marked meridian chord exceeds its length",h)
    row=pt(offers["bottom"]);p=row["point"];r2=n2(p[:2])
    gap=p[-1]-STATIC_LO
    if r2.lo>val(Q(1,4)**2).hi and r2.hi<val(RIM**2).lo and gap.lo>0 and (gap-2*tau).hi<0:
        return fail("inside the fixed bottom inward sphere",gap-2*tau)
    if "N" in row and gap.lo>0:
        rho=n2(p[:2]).sqrt()
        if lower(rho)-upper(tau)>Q(1,4) and upper(rho)+upper(tau)<RIM:
            pair_bottom=gap-tau*(3-upper_abs(row["N"][2]))
            if pair_bottom.hi<0:
                return fail("opposite connected-solid normal balls meet at the true flat bottom",pair_bottom)
    # One of the two real meridian directions initially points downward.
    # Its best possible vertical braking loses tau*(1-|horizontal tangent|).
    for j in (offers["bottom"],offers["hard"],offers["curvature"]):
        v=pt(j)
        if "P" not in v:continue
        radius=n2(v["point"][:2]).sqrt()
        lateral=upper(tau)*Q(355,226)
        if lower(radius)-lateral<=Q(1,4) or upper(radius)+lateral>=RIM:continue
        if upper(tau)*Q(355,226)>=lower(raw(shape.cut["s"])):continue
        if upper(tau)*Q(355,226)>=Q(2,5):continue
        height=v["point"][2]-STATIC_LO
        braking=tau*(1-n2(v["P"][:2]).sqrt())
        if height.lo>0 and (height-2*tau-braking).hi<0:
            return fail("a true material meridian must enter a fixed bottom normal ball",height-2*tau-braking)
    i,j=offers["self_pair"];v,w=pt(i),pt(j)
    if "N" in v:
        rr=normal_residual(v["point"],v["N"],w["point"],tau)
        if min(x.hi for x in rr)<0:return fail("two distinct actual circle points violate a normal ball",list(rr))
    if i!=j and "N" in v and "N" in w:
        cc=complementary_ball_residual(v["point"],v["N"],w["point"],w["N"],tau)
        if min(x.hi for x in cc)<0:return fail("opposite complementary balls meet for two marked ring points",cc)
    i,ir,j=offers["core_pair"];v=pt(i);x,nc=core_point(ir,j,n)
    rr=list(normal_residual(x,nc,v["point"],tau))
    if "N" in v:rr.extend(normal_residual(v["point"],v["N"],x,tau))
    if min(x.hi for x in rr)<0:return fail("actual hard disk or new circle violates a mixed normal ball",rr)
    if "N" in v:
        rr=complementary_ball_residual(v["point"],v["N"],x,nc,tau)
        if min(x.hi for x in rr)<0:return fail("opposite complementary balls meet between hard disk and marked ring",rr)
    return out


def continuous_cell(shape,quad,l,r):
    a=shape.cell(quad,l,r);p=a["point"]
    h=n2(a["hard_displacement"]);hi=raw(shape.cut["s"]).sq()
    R=n2(p[:2]).sqrt();G=a["k2"]-1
    k=a.get("kappa")
    # Static body: bottom at all radii, stationary rim/top outside the real hard radius.
    bg=p[2]-STATIC_LO
    dx=max(Q(0),Q.from_float(1.02)-upper(R))
    dz=max(Q(0),lower(p[2])-ZTOP,lower(MIN_Z)-upper(p[2]))
    static_pass=bg.lo>val(2*TAU_MAX).hi and dx*dx+dz*dz>(2*TAU_MAX)**2
    # The opposite phase is the quarter turn of this whole actual curve.
    ob=n2([-p[1]-CENTER[0],p[0],p[2]-CENTER[2]])
    good=(k is not None and (k*TAU_MAX).hi<DEN and G.lo>0 and h.hi<hi.lo
          and static_pass and ob.lo>val((Q(3,10)*CAP)**2).hi)
    return {"passed":good,"radius":R,"z":p[2],"tangent_rate":n2(a["tangent_prime"]).sqrt(),
            "kappa":k,"k2_minus_one":G,"hard_length2":hi,"hard_chord2":h,
            "bottom_gap":bg,"rim_distance2_lower":str(dx*dx+dz*dz),"opposite_distance2":ob}


def diameter_cover(zr):
    # Product of closed solid cylinders at all relative azimuths. The convex hull
    # of this union is also a permissible envelope of exactly the same diameter.
    bins=[(Q(-76,100),Q(-609,1000),Q(1098,1000)),(Q(-611,1000),Q(-209,1000),Q(1021,1000))]
    for k in range(24):
        l=Q(-9,16)+Q(9*k,192);r=l+Q(9,192)
        minz=max(Q(0),l,-r)
        rr=val(CORE_C-Q(4,3)*minz**2).sqrt()
        bins.append((l,r,upper(rr)))
    # A wide z interval enters every intersected bin. No phase or axis labels are dropped.
    group={}
    for row in zr:
        a,b=lower(raw(row["z"])),upper(raw(row["z"]))
        for j in range(int(a*32//1),int(b*32//1)+1):
            group[j]=max(group.get(j,Q(0)),upper(raw(row["radius"])))
    bins.extend((Q(j,32),Q(j+1,32),radius) for j,radius in sorted(group.items()))
    size=max((a[2]+b[2])**2+max(abs(a[1]-b[0]),abs(b[1]-a[0]))**2 for a in bins for b in bins)
    return {"diameter2_upper":str(size),"strictly_below_assumed_ceiling":size<CAP*CAP,
            "cylinders":[[str(x) for x in row] for row in bins],"future_connector_must_stay_in_convex_hull":True}

"""Directed weak-Codazzi certificate, on finite integer tests and all
angular and radial points. The bounded-vector operations use IEEE binary64
outward neighbours, with Arb for all geometry, physical quadrature endpoints,
trigonometric intervals, and accumulation between radial cells.
"""
import json, math, os
from pathlib import Path
import numpy as np
from flint import arb,ctx
import fixed_width_arb as original

ctx.prec=112
A=arb
TEST=json.loads('{"scale":1000,"chart_scale":10000000,"chart":[0,30000,60000,1144804,2205385,3225896,4200000,4229984,4260000,4481405,4730937,5268169,6445826,9062636,14211860,22610985,37921710,69567566],"moments":[0,2,4,6,8,10],"phi":[[-594,1308,-18,196,18,37],[-595,1307,-21,195,17,36],[-595,1304,-21,193,17,36],[-602,1199,-41,138,8,20],[-606,1113,-62,103,0,12],[-609,1044,-86,83,-7,9],[-608,987,-110,71,-14,9],[-608,985,-111,71,-14,9],[-608,984,-112,71,-15,9],[-331,546,78,2,18,-3],[-327,529,71,4,14,-3],[-319,496,58,6,9,-1],[-302,432,39,6,3,0],[-250,310,17,4,1,0],[-142,130,3,1,-1,-1],[-75,50,3,1,1,1],[-83,65,3,1,0,-1],[0,0,0,0,0,0]],"psi":[[0,941,48,185,20,38],[0,937,48,183,19,37],[0,932,48,181,19,36],[0,776,56,120,13,19],[0,631,69,76,10,9],[0,496,87,41,12,2],[0,370,112,11,17,-4],[0,366,113,10,17,-4],[0,362,114,10,17,-4],[0,371,86,19,11,-2],[0,354,80,18,9,-1],[0,320,70,17,6,-1],[0,254,54,14,3,-1],[0,147,33,10,2,-1],[0,20,10,5,3,1],[0,-51,-10,-6,-4,-2],[0,-72,-1,2,3,1],[0,0,0,0,0,0]]}')
def rat(i,j=1):return A(int(i))/int(j)
def hull(x,y):return x.union(y)
def up(x):return np.nextafter(x,np.inf)
def down(x):return np.nextafter(x,-np.inf)
def flo(x):
    if not x.is_finite():raise ValueError("indeterminate real enclosure")
    return down(float(x.lower()))
def fhi(x):
    if not x.is_finite():raise ValueError("indeterminate real enclosure")
    return up(float(x.upper()))
def interval(x):
    return flo(x),fhi(x)
def strict_sum(values):
    if not np.all(np.isfinite(values)):raise ValueError("non-finite vector support")
    # Every reduction tree on n leaves has at most n-1 additions per leaf.
    # The code runs at n<=8192, all intermediate magnitudes remain below 1e7.
    n=len(values);mx=np.max(abs(values))
    if mx>1e7:raise ValueError("finite-sum absolute envelope")
    return up(np.sum(values)/n+8*n*np.finfo(float).eps*(1+mx))
def obj_addmul(coeff,trig):
    n=len(trig[0][0])
    lo,hi=np.zeros(n),np.zeros(n)
    for a,(c,d) in zip(coeff,trig):
        al,ah=interval(a)
        left=np.minimum.reduce((al*c,al*d,ah*c,ah*d))
        right=np.maximum.reduce((al*c,al*d,ah*c,ah*d))
        lo=down(lo+down(left));hi=up(hi+up(right))
    return lo,hi


def angle_table(n):
    base=A.pi()/(2*n)
    half=hull(A(0),A(1));mom=TEST["moments"]
    co=[];si=[]
    for j in mom:
        crow,srow=[],[]
        for i in range(n):
            q=(i+half)*base*j
            crow.append(interval(q.cos()));srow.append(interval(q.sin()))
        co.append(tuple(np.array(crow).T));si.append(tuple(np.array(srow).T))
    return co,si


def boundary(n):
    pi=A.pi();delta=rat(1,20);span=pi/(2*n);D=delta**2
    def root(a):
        cs=a.cos();return (D+cs*cs).sqrt()
    # The square root decreases on the first quadrant. Use point values
    # at both sides instead of interval-trigonometric squaring near zero.
    vals=[root(i*span) for i in range(n+1)]
    mean=hull(sum(x.lower() for x in vals[1:])/n,sum(x.upper() for x in vals[:-1])/n)
    lam=rat(2,3)/mean
    rad=[rat(1,3)+lam*D*(1+D)/v**3 for v in vals]
    q=A(0);total=A(0)
    for i in range(n):
        s=hull(rad[i],rad[i+1])
        qnext=q+span*s
        roll=hull(q,qnext)
        val=sum(rat(h,TEST["scale"])*(j*roll).cos() for j,h in zip(TEST["moments"],TEST["phi"][0]))
        total+=val/n
        q=qnext
    if not q.contains(pi/2):raise ValueError("waist angular-period crosscheck")
    return total


J=hull(A("0.9355635038850075128"),A("0.9355635038850075130"))
parts,exit_pair=original.setup(J)
re,ve=exit_pair[0]
xe=-ve/(re*J.sqrt())
R=re/(1-xe*xe).sqrt()
H0=1/(J.sqrt()*(1-xe*xe))
we=xe.atanh()
U,E=rat(42,100),rat(6,1000)
END=U+E
C=rat(364,100)
# The diameter contains the two diametrically opposite points of the
# central-symmetric full surface at the fixed ellipse latitude x=1/2.
# The smallest height there occurs at the largest scale 1.8.
z_lower=(rat(105,1000)+END+H0*(rat(1,2)-xe))/rat(18,10)
if not 2*(rat(3,4)*R**2+z_lower*z_lower).sqrt()>10/C:
    raise ValueError("whole diameter does not supply this C")

def monotone_ease(u):return 3*u*u-2*u*u*u
def mother(segment,vl,vr,k):
    t=hull(vl,vr)
    if segment<=7:
        if segment<=1:region=0;base=A(0);length=E
        elif segment<=5:region=1;base=E;length=U-E
        else:region=2;base=U;length=E
        fn=parts[region][1]
        # Taylor enclosures may dependreduce poorly on whole intervals;
        # short cells in x are intentional.
        r,ry=fn(t-base)[0]
        if region==1:Q=A(1)
        else:
            v0=(vl-base)/length;v1=(vr-base)/length
            q=hull(monotone_ease(v0),monotone_ease(v1))
            Q=q if region==0 else 1-(1+J)*q
        v=(1+(k*ry)**2).sqrt()
        if not v>0:raise ValueError("inner slope speed")
        rate=v/(k*r)
        return r,k*ry/v,-k*k*Q/v**4,rate
    w=we+t-END
    x=w.tanh();sech=1/w.cosh()
    H=H0/k
    # 1+(H/R)^2 terms written in a strictly positive separated form;
    # the interval square can straddle zero but the summed speed stays positive.
    speed=(x*x+(H*sech/R)**2).sqrt()
    if not speed>0:raise ValueError("ellipse slope speed")
    return R*sech,-x/speed,H**2/(R*speed)**4,speed


def upper_support(a0,a1,b0,b1,c0,c1,K):
    bm=np.maximum(abs(b0),abs(b1));cm=np.maximum(abs(c0),abs(c1))
    d=up(np.sqrt(up(up(bm*bm)+up(cm*cm))))
    k0,k1=interval(K)
    cap=fhi((C+K/C)/2)
    bcap=fhi((C-K/C)/2)
    absolute=np.maximum(abs(a0),abs(a1))
    if k0<=0:
        # Uniform box is valid even when this one radial cell crosses K=0.
        return up(up(cap*absolute)+up(bcap*d))
    # Relax positive K to its lower bound and the upper H wall to its upper
    # dyadic value. For this larger cone, evaluate the one-variable support
    # max_{sqrt(k0)<=h<=cap} a1*h+d*sqrt(h^2-k0).
    bmin=down(np.sqrt(max(0.,down(down(cap*cap)-k0))))
    bmax=up(np.sqrt(max(0.,up(up(cap*cap)-k0))))
    derivlo=down(down(a1*np.where(a1<0,bmax,bmin))+down(d*cap))
    end=up(up(a1*cap)+up(d*bmax))
    lowroot=down(math.sqrt(k0))
    box=up(up(a1*np.where(a1<0,lowroot,cap))+up(d*bmax))
    # The unconstrained Lorentz support is also an upper bound when -a>d.
    diff=down(down(a1*a1)-up(d*d))
    lor=up(-down(lowroot*down(np.sqrt(np.maximum(0.,diff)))))
    relaxed=np.where(a1 < -d,np.minimum(box,lor),box)
    return np.where(derivlo>=0,end,relaxed)


def cover(klo,khi,ng,density,proof_target):
    k=hull(klo,khi);cs,sn=angle_table(ng)
    total=A(0);jv=TEST["moments"];qscale=TEST["chart_scale"]
    cols=list(zip(TEST["phi"],TEST["psi"]))
    for idx,(left,right) in enumerate(zip(TEST["chart"],TEST["chart"][1:])):
        v0,v1=rat(left,qscale),rat(right,qscale);width=v1-v0
        sub=max(5,int(math.ceil((right-left)*density/qscale)))
        step=width/sub
        pa,sa=cols[idx];pb,sb=cols[idx+1]
        p0=[rat(x,TEST["scale"]) for x in pa];s0=[rat(x,TEST["scale"]) for x in sa]
        pd=[rat(b-a,TEST["scale"]) for a,b in zip(pa,pb)]
        sd=[rat(b-a,TEST["scale"]) for a,b in zip(sa,sb)]
        for z in range(sub):
            vl=v0+step*z;vr=v0+step*(z+1)
            r,p,K,rate=mother(idx,vl,vr,k)
            f=hull(rat(z,sub),rat(z+1,sub))
            phi=[a+b*f for a,b in zip(p0,pd)]
            psi=[a+b*f for a,b in zip(s0,sd)]
            den=width*rate
            ac=[j*v-du/den-2*p*u for j,v,du,u in zip(jv,psi,pd,phi)]
            bc=[j*v+du/den for j,v,du in zip(jv,psi,pd)]
            cc=[-j*u-dv/den for j,u,dv in zip(jv,phi,sd)]
            al,ah=obj_addmul(ac,cs);bl,bh=obj_addmul(bc,cs);cl,ch=obj_addmul(cc,sn)
            val=strict_sum(upper_support(al,ah,bl,bh,cl,ch,K))
            total+=r*r*rate*step*A(float(val))
    return dict(lower_scale=str(klo),upper_scale=str(khi),angular=ng,radial_density=density,
                upper=str(total.upper()),boundary_lower=str(proof_target),verified=bool(total<proof_target))


def main():
    index=int(os.environ["SCIENCE_INPUT"])
    # Six nonoverlapping rational intervals exactly cover [1.65,1.8].
    low=rat(66+index,40);high=low+rat(1,40)
    target=boundary(16384).lower()
    records=[]
    for ng,density,nscale in ((256,45,1),(640,110,2),(1280,240,4),(2560,480,8)):
        level=[]
        for m in range(nscale):
            result=cover(low+(high-low)*m/nscale,low+(high-low)*(m+1)/nscale,ng,density,target)
            level.append(result)
            print("TRUE_CAP_DUAL",index,m,json.dumps(result),flush=True)
        records.append(level)
        Path("cert.json").write_text(json.dumps(records)+"\n")
        if all(row["verified"] for row in level):break
if __name__=="__main__":main()

"""Regular physical angular integrand on a single verified scalar/metric cell."""
import numpy as np
from r508_material_scalar import Ball, EPS, TINY
from r508_material_taylor import Taylor, poly, addcost

# A primitive of x^3(1-x)^3 and of (2x-1)x^3(1-x)^3.
def centered(l,r,a):
    length=Ball(r)-Ball(l)
    return Taylor.affine(((Ball(l)-a)+(Ball(r)-a))/2,length/2)

def bubble_primitives(l,r,regime):
    width=Ball(6.)-Ball(5.05)
    if regime=="before":
        z=Taylor.const(0.);return [(z,z),(z,z)]
    if regime=="after":
        z=Taylor.const(0.)
        return [(Taylor.const(width/140),Taylor.const(width*width/280)+centered(l,r,Ball(6.))*width/140),
                (z,Taylor.const(-width*width/2520))]
    x=centered(l,r,Ball(5.05))/width
    out=[]
    for b in ((0,0,0,1,-3,3,-1),(0,0,0,-1,5,-9,7,-2)):
        first=poly([Ball(0.)]+[Ball(z)/(i+1) for i,z in enumerate(b)],x)*width
        second=poly([Ball(0.),Ball(0.)]+[Ball(z)/((i+1)*(i+2)) for i,z in enumerate(b)],x)*width*width
        out.append((first,second))
    return out

def scalar_fields(AF,i,l,r,regime):
    Z=AF.Z;h=Ball(Z.times[i+1])-Ball(Z.times[i])
    X=centered(l,r,Ball(Z.times[i]));x=X/h
    moments=bubble_primitives(l,r,regime)
    v=[];p=[]
    for f,z in enumerate(AF.base(i)):
        c=[z.at(j+2) for j in range(6)]
        ap=poly([a/(j+1) for j,a in enumerate(c)],x)
        av=poly([a/((j+1)*(j+2)) for j,a in enumerate(c)],x)
        V=(av*X+z.at(1))*X+z.at(0)
        P=ap*X+z.at(1)
        for ind,(first,second) in enumerate(moments):
            b=AF.bubbles[f].at(ind)
            V=V+second*b;P=P+first*b
        v.append(V);p.append(P)
    return v,p

def radial_fields(row,l,r):
    # A row carries power series on its own centered unit interval and
    # independent outward uniform remainder, including the flat cutoff tail.
    length=Ball(row["r"])-Ball(row["l"])
    mid=((Ball(l)-Ball(row["l"]))+(Ball(r)-Ball(row["r"])))/length
    rad=(Ball(r)-Ball(l))/length
    z=Taylor.affine(mid,rad)
    vals=[]
    for j,key in enumerate(("u","k","kp","lw")):
        p=poly([Ball.endpoints(float(a),float(b)) for a,b in row[key]],z)
        p.e=addcost(p.e,row["remainder"][j]);vals.append(p)
    return vals[0],vals[1],vals[2],vals[3].exp()

def check_complex_modals(AF,i,regime):
    # On |Im y|<=.035, all 97 trigonometric functions have modulus <=32.
    # |dy/dtheta|<8 and |d²y/dtheta²|<100 on that same strip.
    # Validate generous upper bounds for the field, rather than recycling a
    # real angular point estimate as a complex-strip estimate.
    Z=AF.Z
    v,p,h,q=Z.data(i);av=v.mag()+h.mag()*p.mag()
    ap=p.mag().copy()
    for j,a in enumerate(q):
        av=addcost(av,h.mag()**2*a.mag()/((j+1)*(j+2)))
        ap=addcost(ap,h.mag()*a.mag()/(j+1))
    # The compact central corrections and their first two primitives are
    # bounded on the entire cut annulus, including both outer affine pieces.
    av=addcost(av,addcost(Z.ca.mag(),Z.cb.mag())*500)
    ap=addcost(ap,addcost(Z.ca.mag(),Z.cb.mag())*500)
    n=np.arange(len(ap))
    bs=[32*np.sum(av),32*np.sum(ap),256*np.sum(n*av),
        32*np.sum((64*n*n+100*n)*av),256*np.sum(n*ap)]
    if any(x*(1+10000*EPS)>b for x,b in zip(bs,[1000,1000,2000,100000,10000])):
        raise ArithmeticError("reprice complex angular interpolation: "+str(bs))

def price(AF,i,row,l,r,root,epsilon,regime,d0,d1):
    L=Ball(r)-Ball(l);t=centered(l,r,root)*epsilon
    u,k,kp,w=radial_fields(row,l,r)
    kap=-k/t;zk=kap.sqrt();R=(t*kp/k)*.5
    (v,a,aa),(p,pa,_)=scalar_fields(AF,i,l,r,regime)
    ww=w*w;W=v*2-(p*p+a*a)/ww;rt=W.sqrt()
    C=(aa+u*p)/ww-1;M=(pa-u*a)/ww
    Q=(-C/rt)*w
    g=(p*k*2)/(ww*C)-u
    term=R+t*g
    D=(Q*term*term)/(zk*8)-(t*t*w*k)/(zk*rt)
    ell=(p*M+a*C)*(-2)/W
    D=D-(t*t*t*zk*ell*ell)/(Q*8)
    dm=(D/AF.jac).mean(AF.N)
    out=((dm-d0-t*d1)/(t*t*t.sqrt())).integral(L)

    # On-shell replacement error only on this separated interval.
    # F and all quantities in this estimate are real physical fields, and
    # their continuous full-circle global bounds have been independently paid.
    # The average of the corresponding real sampled error is not used.
    # q<36, |p|<5, W>.63, -C>.38, w<1.722 on the actual main negative band.
    FF=1.884828e-9
    gg=2*5*FF/(.63*.38)
    # Physical pointwise upper bound on g0; metric k is a true interval here.
    kmax=k.rng().mag();g0=1.+2*5*kmax/(.995**2*.38)
    tr=t.rng();T=float(tr.mag());tm=float(np.nextafter(tr.c-tr.r,-np.inf))
    if tm<=0:raise ArithmeticError("time interval touches the turn")
    kr=zk.rng();zlo=float(np.nextafter(kr.c-kr.r,-np.inf))
    if zlo<=0:raise ArithmeticError("missing root derivative bound")
    rr=float(R.rng().mag())
    model=36*T*gg*(2*(rr+T*g0)+T*gg)/(8*zlo)+T*T*1.722**3*3*FF/(2*zlo*.63**1.5)
    # 2048 nodes on |Im y|=.035 give 2/(exp(.035N)-1)<2e-31.
    # Bound the trapezoid error of D only, without the subtracted constants.
    # Re W>.568, -Re C>.243 on the strip. The upper modal bounds above and
    # w>.995 imply |Q|<240000, |Q^-1|<11000, |g0|<1+8500|k|,
    # The following estimates use the independently enclosed complex modals.
    invw2=1/.995**2;absC=1+(100000+1000)*invw2
    absM=(10000+2000)*invw2
    ellM=2*(1000*absM+2000*absC)/.568
    maxW=2000+(1000**2+2000**2)*invw2
    qM=1.722*absC/.568**.5
    qi=maxW**.5/(.995*.243);gM=1+2000*kmax/(.995**2*.243)
    Dabs=qM*(rr+T*gM)**2/(8*zlo)+T*T*1.722*kmax/(zlo*.568**.5)+T**3*kr.mag()*ellM**2*qi/8
    # The same strip has |1/jac|<3. Every operation in these positive
    # majorants is padded below; no cancellation enters a lower denominator.
    if AF.N<2048:raise ValueError("directed full angular mean needs at least 2048 nodes")
    total=(model+3*2e-31*Dabs)*L.mag()/tm**2.5
    return Ball(out.c,addcost(out.r,total*(1+200*EPS)+TINY))

"""Angular Taylor enclosures of the *combined* two scalar conical tests.

The three finite Laurent polynomials are built from the archived raw tangent
before taking any interval over the curve label. No position fit, differential
equation or earlier Darboux position reading is performed.
"""
from fractions import Fraction as Q
from math import factorial

from flint import arb, acb, acb_poly, arb_series, ctx

import r938_the_exact_developable_of_the_returned_nonround_cone_entrance as original

bd=original.bd


def scalar_invariants(data):
    """G=P.P, J=(P cross P').(P cross P'), D=det(P,P',P'')."""
    C=data["cosine"];S=data["sine"];K=len(C)-1
    fields=[]
    for derivative in range(3):
        vec=[]
        for a in range(3):
            positive=[acb(arb(float(C[k,a])),-arb(float(S[k,a])))/2 for k in range(K+1)]
            positive[0]*=2
            modes=[(positive[k] if k>=0 else positive[-k].conjugate())*acb(0,k)**derivative
                   if derivative else (positive[k] if k>=0 else positive[-k].conjugate())
                   for k in range(-K,K+1)]
            vec.append(acb_poly(modes))
        fields.append(vec)
    p,p1,p2=fields;area=original.cross(p,p1)
    products=[(original.dot(p,p),2*K),(original.dot(area,area),4*K),(original.dot(area,p2),3*K)]
    return [(list(c[i+shift] for i in range(-shift,shift+1)),shift) for c,shift in products]


def scalar_tables(products,q,order,remainder_order):
    N=4*q
    if any(2*k>=N for _,k in products):
        raise ValueError("Laurent invariants exceed the directed angular transform grid")
    tables=[]
    for row,shift in products:
        coeff=list(row);values=[];sup=[]
        for r in range(order+remainder_order+3):
            if r<order+remainder_order+2:
                spec=[acb(0)]*N
                for k,z in enumerate(coeff,-shift):spec[k%N]=N*z
                values.append([z.real for z in acb.dft(spec,inverse=True)[:q+1]])
            sup.append(sum((abs(z).upper() for z in coeff),arb(0)).upper())
            coeff=[z*acb(0,k) for k,z in enumerate(coeff,-shift)]
        tables.append((values,sup))
    return tables


def quotient(a,b):
    if not b[0]>0:raise ArithmeticError("Unresolved positive Taylor denominator")
    c=a/b
    # A broad midpoint interval division may include zero even for two
    # positive input intervals. Replace only the constant coefficient.
    vals=[x/y for x in (a[0].lower(),a[0].upper()) for y in (b[0].lower(),b[0].upper())]
    c[0]=bd.joined(min(v.lower() for v in vals),max(v.upper() for v in vals))
    return c


def sq(s):
    r=s*s;r[0]=original.square(s[0]);return r


def root(s):
    if not s[0]>0:raise ArithmeticError("Unresolved positive Taylor square root")
    r=s.sqrt()
    r[0]=bd.joined(s[0].lower().sqrt(),s[0].upper().sqrt())
    return r


def basic(series,v,p0):
    (G,G1,G2),(J,J1,J2),(D,D1,_)=series
    a2=quotient(J,sq(G));L=root(a2-v*v)
    g=quotient(G1,G);j=quotient(J1,J);alpha=j/2-g
    alphap=(quotient(J2,J)-sq(j))/2-quotient(G2,G)+sq(g)
    Ghalf=root(G);divisor=quotient(Ghalf,J)
    torsion=divisor*D
    torsion1=divisor*D1+(g/2-j)*torsion
    Lp=quotient(a2*alpha,L)
    tau=v*quotient(alpha,L)-torsion
    tau1=v*quotient(alphap-alpha*quotient(Lp,L),L)-torsion1
    den=sq(L)+sq(tau);c=quotient(L,root(den))
    turn=v+quotient(tau*Lp-tau1*L,den)
    return (p0*c,c,L,turn)


def endpoint(b,ds,v,p0):
    j0,c,L,turn=b;advance=v*ds
    if ds==0:j=j0
    else:
        rho=root(sq(j0)+advance*(2*p0+advance))
        length=quotient(arb_series([ds*(2*p0+advance)],prec=ctx.cap),rho+j0)
        j=j0+length*turn
    return j,quotient(c*j,L)


def series_at(tables,i,h,order,k):
    """Exact jets at the grid label and uniform jets at every point of its cell."""
    at=[];every=[];window=bd.joined(-h,h)
    for vals,maj in tables:
        centers=[row[i] for row in vals]
        cover=[]
        for r in range(order+3):
            z=arb(0)
            for n in range(k-1,-1,-1):z=centers[r+n]/factorial(n)+window*z
            tail=maj[r+k]*h**k/factorial(k)
            cover.append(z+bd.joined(-tail,tail))
        for target,raw in ((at,centers),(every,cover)):
            jets=[]
            for j in range(3):
                jets.append(arb_series([h**r*raw[r+j]/factorial(r) for r in range(order+1)],prec=order+1))
            target.append(jets)
    return at,every


def enclosed(z,allz,order):
    # x=(label-center)/h lies in [-1,1]. The final Taylor coefficient
    # is evaluated at every possible expansion center, as Taylor requires.
    rem=abs(allz[order]).upper()
    for i in range(1,order):rem+=abs(z[i]).upper()
    ans=z[0]+bd.joined(-rem,rem)
    if not ans.is_finite():raise ArithmeticError("Nonfinite final combined angular Taylor enclosure")
    return ans


def certify(data,widths,settings,previous,on_prefix=None):
    q=settings["quarter_cells"];order=settings["angular_order"];k=settings["raw_remainder_order"]
    old=ctx.prec,ctx.cap;ctx.prec=settings["bits"];ctx.cap=order+1
    try:
        if min(order,k)<2:raise ValueError("Insufficient Taylor order")
        p0,v=original.physical_constants(data["controls"],settings["material_panels"])
        products=scalar_invariants(data);table=scalar_tables(products,q,order,k)
        h=arb.pi()/(4*q);ss=[bd.aq(Q(*w)) for w in widths]
        lower=[None]*len(ss);radius=[None]*len(ss);worst=[None]*len(ss)
        unavailable=[];sig=None
        for i in range(q+1):
            try:
                at,over=series_at(table,i,h,order,k);bp=basic(at,v,p0);bw=basic(over,v,p0)
                for j,s in enumerate(ss):
                    endpoints=endpoint(bp,s,v,p0);whole=endpoint(bw,s,v,p0)
                    a,b=[enclosed(z,y,order).lower() for z,y in zip(endpoints,whole,strict=True)]
                    if lower[j] is None or a<lower[j]:lower[j]=a
                    if radius[j] is None or b<radius[j]:radius[j]=b;worst[j]=i
            except (ValueError,ArithmeticError,ZeroDivisionError) as exc:
                unavailable.append(i)
                if sig is None:sig=dict(first_sector=i,error=repr(exc))
            if on_prefix and (i+1)%1024==0:on_prefix(i+1,len(unavailable),sig)
        if unavailable:
            return dict(all_combined_angular_models_finite=False,unresolved_count=len(unavailable),first=sig,
                        quarter_cells=q,angle_order=order)
        if widths[0]!=[0,1]:raise ValueError("The entrance radius must be compared for every positive width")
        out=[]
        for j,w in enumerate(widths):
            # j and c*j/L are affine in the increasing ruling length lambda.
            lo=lower[j].min(lower[0]);lr=radius[j].min(radius[0])
            eligible=[oldrow for oldrow in previous["widths"] if Q(*oldrow["width"])>=Q(*w) and
                      all(int(oldrow[name].get("numerator","0"))>0 for name in
                          ("star_lower","radial_normal_lower","azimuth_degree_lower"))]
            immersed=bool(lo>0)
            out.append(dict(width=w,whole_j_lower=original.encode_lower(lo),
                            whole_principal_radius_lower=original.encode_lower(lr),
                            worst_far_radius_sector=worst[j],immersed=immersed,
                            embedded=immersed and bool(eligible),
                            inherited_angular_and_height_width=eligible[0]["width"] if eligible else None,
                            exact_first_form=immersed,global_normal_reach=False))
        return dict(all_combined_angular_models_finite=True,quarter_cells=q,order=order,
                    tangent_polynomial_degree=len(data["cosine"])-1,widths=out)
    finally:
        ctx.prec,ctx.cap=old

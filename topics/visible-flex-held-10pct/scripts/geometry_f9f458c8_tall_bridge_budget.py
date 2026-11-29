"""True-integral R59 bridge, radius after the .568 column, split into radial zones."""
from fractions import Fraction as Q
import json
from mpmath import iv

from geometry_f9f458c8_circle_chord import box, bounds, join, outward


def main():
    iv.dps=55
    R=box(Q(5404319552844595,18014398509481984))
    w=box(Q(2882303761517127,36028797018963968))
    wr=box(Q(-4203359652212477,2251799813685248))
    pt=iv.atan2(box(1),w)
    peak=pt+(iv.pi/2-pt)/5
    eps=peak-pt
    L1=3*peak/8
    L3=2*eps*(-(1+w*w)**box(Q(3,2))/wr)
    # Physical xi in [0,L1] and in [L1+L2,L].  The middle is straight.
    def panels(count,length,last=False):
        acc_s=box(0)
        acc_c=box(0)
        rows=[]
        for j in range(count):
            l,t=box(Q(j,count)),box(Q(j+1,count))
            if last:
                ang=join(peak-eps*t*t,peak-eps*l*l)
            else:
                ang=join(peak*l*l*(3-2*l),peak*t*t*(3-2*t))
            d=length/count
            us,uc=d*iv.sin(ang),d*iv.cos(ang)
            rows.append((length*l,length*t,acc_s,acc_s+us,acc_c,acc_c+uc))
            acc_s+=us
            acc_c+=uc
        return rows,acc_s,acc_c
    turn,drop1,h1=panels(2048,L1)
    final,drop3,h3=panels(256,L3,True)
    L2=(1-R-drop1-drop3)/iv.sin(peak)
    if not L2.a>0:
        raise ArithmeticError('Nonpositive plateau length')
    a1=1-drop1
    a2=a1-L2*iv.sin(peak)
    h2=h1+L2*iv.cos(peak)
    z0=box(Q(505,1000))
    boost=box(Q(71,250))
    bounds2=[Q(0),Q(0),Q(0)]
    counts=[0,0,0]
    def pay(lo,hi,a,h):
        norm2=a*a+(z0+h+boost)**2
        l,t=bounds(lo)[0],bounds(hi)[1]
        for i,(lower,upper) in enumerate(((Q(0),Q(1,5)),(Q(1,5),Q(11,25)),(Q(11,25),Q(2)))):
            if t>=lower and l<=upper:
                bounds2[i]=max(bounds2[i],bounds(norm2)[1])
                counts[i]+=1
    for l,t,ds0,ds1,dh0,dh1 in turn:
        pay(l,t,1-ds0,dh1)
    # Entire plateau is in the final zone, and squared norm there is convex.
    if not L1.a>box(Q(11,25)).b:
        raise ValueError('Plateau intersects a zone boundary')
    pay(L1,L1,a1,h1)
    pay(L1+L2,L1+L2,a2,h2)
    for l,t,ds0,ds1,dh0,dh1 in final:
        pay(L1+L2+l,L1+L2+t,a2-ds0,h2+dh1)
    envelopes=[iv.sqrt(box(z)) for z in bounds2]
    # Tolerances are read off the computed strict 1.41 minus reference radius.
    remaining=[outward(box(Q(141,100))-r) for r in envelopes]
    errors=[Q(279,10000),Q(75,10000),Q(315,10000)]
    if not all(env.b+box(err).b<box(Q(141,100)).a for env,err in zip(envelopes,errors)):
        raise ArithmeticError("Boosted bridge radius gate failed")
    # R59/R23 use reference-unit first-derivative and covariant Hessian norms.
    # These are conditional geometry margins, independent of the sampled run.
    KB=(Q(4001,1000)+Q(38,10))/(1-Q(18,100))**2
    KT=(8+Q(3))/(1-Q(3,100))**2
    SB=Q(74,100)-Q(121,100)*Q(99,70)*Q(18,100)-max(errors)
    ST=Q(65,100)/Q(109,100)-Q(11,10)*Q(99,70)*Q(3,100)-Q(4,100)
    if min(SB,ST)<=Q(87,1000) or max(KB,KT)>=Q(5000,423):
        raise ArithmeticError("Unlengthened support/curvature gate failed")
    print(json.dumps(dict(fixed_port=[str(x) for x in (Q(5404319552844595,18014398509481984),
        Q(2882303761517127,36028797018963968),Q(-4203359652212477,2251799813685248))],
        z0_upper='101/200',column_half='71/250',reference_profile='R59 true integrals',
        radius_budget='141/100',zone_edges=['0','1/5','11/25','end'],
        total_length=outward(L1+L2+L3),zone_cover_count=counts,
        reference_upper_radii=[outward(r) for r in envelopes],
        admissible_C0_perturbations_at_each_zone=remaining,
        selected_zone_C0=[str(x) for x in errors],
        bridge_if_eta1_le_p18_eta2_le_3p8_K_upper=str(KB),bridge_support_lower=str(SB),
        tail_if_eta1_le_p03_eta2_le_3pz_b_ge_p65_K_upper=str(KT),tail_support_lower=str(ST),
        actual_new_perturbations_measured=False),indent=2))


if __name__=='__main__':
    main()


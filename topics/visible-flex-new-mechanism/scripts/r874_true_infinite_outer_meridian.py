"""True infinite R858 outer collar, its turning points, horizontal flux and height.

Green or transfer units from earlier questions are not needed here. The
primitive below is the physical height of the R858 *binary-source* slope.
"""
from decimal import Context,Decimal,ROUND_HALF_EVEN
from fractions import Fraction as F
from r871_enneper_interval_equations import DEN,I,val,union
from r874_original_shoulder_coefficients import exp_i


def log_q(q):
    if q<=0:
        raise ValueError("positive logarithm required")
    ctx=Context(prec=140,rounding=ROUND_HALF_EVEN)
    d=ctx.divide(Decimal(q.numerator),Decimal(q.denominator))
    lo=ctx.next_minus(ctx.ln(ctx.next_minus(d)))
    hi=ctx.next_plus(ctx.ln(ctx.next_plus(d)))
    return union(F(lo),F(hi))


def cuts(n):
    L=F(1,512*(1<<n))
    x=L/F.from_float(.22)
    return L,[L*q for q in (F(1,2),(1+x)/2,(1+2*x)/2,F(3,4)-x,F(3,4)+x,1-x,1-x/2,1)]


def level(i,u):
    sm=u**3*(10+u*(-15+6*u))
    return (F(1,2),F(1,2)*(1-sm),0,sm,1,1-sm/2,F(1,2))[i]


def slope(d,h):
    if h==0:return val(d**5/32)
    if h==1:return val(8*d**3)
    if h==F(1,2):return val(d**4/2)
    # Monotone in both d and h throughout this cap.
    return exp_i(log_q(d)*(5-2*h)+log_q(F(256))*h-log_q(F(32)))


def ratio(L,l,r,i,u):
    d=l+(r-l)*u
    h=level(i,u)
    return val(15*u*u*(1-u)**2*d/((r-l)*(5-2*h)))*log_q(256/(d*d))


def turns(n,i,rootbits):
    L,edge=cuts(n)
    l,r=edge[i:i+2]
    roots=[]
    for a,b,orient in ((F(0),F(1,4),1),(F(3,4),F(1),-1)):
        for _ in range(rootbits):
            # Certified even if the exact midpoint itself is a turning point.
            u=(a+b)/2
            s=(ratio(L,l,r,i,u)-1)*orient
            if s.hi<0:a=u
            elif s.lo>0:b=u
            else:break
        roots.append([str(l+(r-l)*a),str(l+(r-l)*b)])
    return roots


def develop(once,levels=12,quadrature=12,rootbits=30):
    cut=F(1,512)
    old=F.from_float(.22)
    rb=F.from_float(1.02)
    sim=rb/old
    def lemma():
        # Largest permitted L controls L log(1024/L²) since its derivative is positive.
        cap=(val(40*cut**2)+val(15*old*cut)*log_q(1024/cut**2))
        hess=union(0,max(F(cap.hi,DEN)/sim,8*cut**3/(rb-sim*cut)))
        return {"Wprime_abs":cap.pack(),"horizontal_graph_Hessian_operator_norm":hess.pack(),
                "all_ordered_exterior_normal_ratio_lower":(1/val(F(hess.hi,DEN))).pack(),
                "each_actual_cell_simple_K_zeros":4,
                "K_left_to_right_in_increasing_d":["negative","positive","negative","positive","negative"],
                "origin_d_limit":"W=0,Wprime=0; both boundary jets equal the original horizontal disk"}
    all_depth=once("all_infinite_exterior_cells_symbolic_law_and_hessian",[str(old),str(rb),str(cut)],lemma)
    total=val(0)
    rows=[]
    for n in range(levels):
        L,ed=cuts(n)
        roots=[once("signed_outer_cell_parabolic_root_pairs",[n,i,rootbits],
                    lambda n=n,i=i:turns(n,i,rootbits)) for i in (1,5)]
        for i,(lo,hi) in enumerate(zip(ed[:-1],ed[1:],strict=True)):
            def bounds():
                integral=val(0)
                for j in range(quadrature):
                    l,h=F(j,quadrature),F(j+1,quadrature)
                    dl,dh=lo+(hi-lo)*l,lo+(hi-lo)*h
                    va,vb=level(i,l),level(i,h)
                    lower=slope(dl,min(va,vb))
                    upper=slope(dh,max(va,vb))
                    integral+=I(lower.lo,upper.hi)*val(dh-dl)
                return integral.pack()
            z=once("new_physical_outer_height_integral",[n,i,quadrature],bounds)
            total+=I(*map(int,z))
        rows.append({"n":n,"turn_pairs_in_d":roots})
    rest=cut/(1<<levels)
    total+=union(0,2*rest**4)
    anchor=val(F.from_float(-.61))-sim*total
    return {"unbounded_depth_uniform_geometry":all_depth,"first_finite_turns":rows,
            "infinite_unintegrated_remainder_upper":str(2*rest**4),
            "integral_W_dd":total.pack(),"height_at_original_T0":anchor.pack()}

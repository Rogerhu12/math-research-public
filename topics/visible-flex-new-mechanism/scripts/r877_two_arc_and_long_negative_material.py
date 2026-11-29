"""Strict hard-rim triangular test and a separately specified extended negative material."""
from fractions import Fraction as F
from math import factorial
from r871_enneper_interval_equations import DEN,I,val,union
from r874_original_shoulder_coefficients import TEN
from r874_certified_first_parabolic_circle import raw


def cosine(q):
    if abs(q)>3:raise ValueError("configured cosine argument exceeds three")
    mid=sum((-1)**j*q**(2*j)/factorial(2*j) for j in range(18))
    rad=abs(q)**36/factorial(36)
    return union(mid-rad,mid+rad)


def strict_test(arc,V,h,M):
    T=F(3,4)
    n=1+T*T
    f=[-2*T*T/n,(1-T*T)*T*T/n,2*T**4/(3*n)]
    p=[-2*T/n**2,2*T*(1-T*T)/n**2,2*T**3/n**2]
    B=val(0)
    for i,(a,b) in enumerate(zip(f,p,strict=True),1):
        B+=2*(1-cosine(i*h))*(val(a)+arc*b-V*(b/(i*i)))
    magnitude=I(0,max(abs(V.lo),abs(V.hi))) if V.lo<=0<=V.hi else V if V.lo>0 else -V
    denom=2*arc.sq()+magnitude*arc*h*h
    gap=B-denom*M
    angle=arc*M+val(2*T/n)*h
    return {"h":str(h),"M":str(M),"normal_angle":angle.pack(),"pi_over_two_strict_lower":"157/100",
            "hemisphere_certified":angle.hi*100<157*DEN,"hard_budget":B.pack(),
            "positive_error_denominator":denom.pack(),"required_curvature_if_hemisphere":(B/denom).pack(),
            "excess_over_proposed_budget":gap.pack(),
            "strict_exact_C2_rejection":angle.hi*100<157*DEN and gap.lo>0}


def native_test(read_unit,doc,central,once,angles):
    root=doc["unique_first_zero"]
    if not root or doc["unresolved"]:raise ValueError("original first complete sign bracket is unavailable")
    left,right=map(F,root["bracket"])
    if not root["right"]["positive_K"]:raise ValueError("missing positive endpoint")
    src=doc["strict_negative_prefix"]+[root["bracket"]]
    first=[(F(a),F(b)) for a,b in src]
    if first[0][0]!=0 or first[-1][1]!=right or any(a[1]!=b[0] for a,b in zip(first,first[1:])):
        raise ValueError("original meridian-speed coverage is discontinuous")
    cen=sorted((F(a),F(b)) for a,b,_ in central if F(a)<right)
    check=F(0)
    for a,b in cen:
        if a!=check:raise ValueError("central original coverage is discontinuous")
        check=b
    if check<right:raise ValueError("central coverage stops early")
    arc=val(0)
    disjoint=[]
    for a,b in first:
        for c,d in cen:
            l,r=max(a,c),min(b,d)
            if l>=r:continue
            k=[str(v) for v in (a,b,c,d,l,r)]
            def pay():
                first_key=[TEN,str(a),str(b)]
                central_key=[TEN,str(c),str(d)]
                one,id1=read_unit("real_original_coefficient_cell",first_key)
                two,id2=read_unit("central_joint_interval_jet",central_key)
                if not one["ok"] or not two["ok"]:raise ValueError("missing original signed speed on overlap")
                m=raw(one["values"]["m_D_and_four_ell_derivatives"][0]).meet(raw(two["jets"][0]))
                if m.lo<=0:raise ValueError("unverified original meridian speed")
                return {"true_speed":m.pack(),"length_increment":(m*(r-l)).pack(),"old_units":[id1,id2]}
            value=once("actual_meridian_overlap_length",k,pay)
            disjoint.append([str(l),str(r),value])
            arc+=raw(value["length_increment"])
    if not disjoint or disjoint[0][0]!="0" or disjoint[-1][1]!=str(right) or any(a[1]!=b[0] for a,b in zip(disjoint,disjoint[1:])):
        raise ValueError("intersection did not tile the complete arclength")
    endpoint,uid=read_unit("real_original_coefficient_cell",[TEN,str(right),str(right)])
    if endpoint["values"]!=root["right"] or raw(endpoint["values"]["curvature"]).lo<=0:
        raise ValueError("wrong original fixed positive circumference")
    m,D,U,*rest=map(raw,endpoint["values"]["m_D_and_four_ell_derivatives"])
    V=D*U
    radius=F.from_float(1.02+.001)+F.from_float(.070)+2*F.from_float(.003)
    if 2*radius<=F(2192,1000):raise ValueError("original static pair diameter differs")
    tests={}
    for label,M in (("requested_point_pair",1/(F(3,100)*F(2192,1000))),("fixed_radius_0.068",1/F(68,1000))):
        values=[once("signed_normal_meridian_triangle_budget",[uid,str(l),str(M),arc.pack(),V.pack()],
                     lambda l=l,M=M:strict_test(arc,V,l,M)) for l in map(F,angles)]
        tests[label]={"rows":values,"strict_original_marked_C2_rejection":any(x["strict_exact_C2_rejection"] for x in values)}
    return {"first_positive_true_t":str(right),"first_root_lower":str(left),"positive_K":endpoint["values"]["curvature"],
            "true_ell":arc.pack(),"true_D_U_at_positive_endpoint":V.pack(),"overlap_segments":disjoint,
            "static_actual_chord_exact":str(2*radius),"static_lower":"274/125","tests":tests}


def rho(s):
    T=F(3,4)
    if not 0<=s<=F(7,25):raise ValueError("outside the prescribed new central law")
    k=T+T**3/3+s
    a,b=T,F(1)
    for _ in range(86):
        u=(a+b)/2
        if u+u**3/3<=k:a=u
        else:b=u
    return union(a,b)


def atan_small(x):
    x=val(x)
    if x.lo<0 or x.hi*2>DEN:raise ValueError("atan reduced operand too large")
    power=x
    total=val(0)
    for j in range(52):
        total+=((-1)**j)*power/(2*j+1)
        power=power*x.sq()
    return total+union(0,power/105)


def right_angle_kernel(A):
    m0=F(-3,4)
    d=F(2,5)
    pi=16*atan_small(F(1,5))-4*atan_small(F(1,239))
    r=val(7).sqrt()/3
    theta0=pi-2*atan_small(r/(1+(1+r.sq()).sqrt()))
    w=F(1,512)**4/2
    end=atan_small(w)
    endprime=-A*val(1+w*w).sqrt()/w
    return m0,d,theta0,end,endprime


def right_speed(a,b,kernel):
    m0,d,zero,end,p=kernel
    def at(y):
        H=y*y*(3-2*y)
        return zero+(end-zero)*H+p*(d*y*y*(y-1))
    # theta is strictly decreasing as proved in section 3.
    angle=union(at(b),at(a))
    middle=F(angle.lo+angle.hi,2*DEN)
    err=F(angle.hi-angle.lo,2*DEN)
    return cosine(middle)+union(-err,err)


def first_design(once,read_old,N):
    a,w=F(1,25),F(6,25)
    T=F(3,4)
    r0=val(T*(1+T*T))
    u0=val((1+3*T*T)/(1+T*T))
    stop=a+w
    cuts=[F(i,N)*stop for i in range(N+1)]
    cuts=sorted(set(cuts+[a,a+w/2]))
    def env(u):
        x=max(F(0),min(F(1),(u-a)/w))
        return 1-2*x**3*(10-15*x+6*x*x)
    def accel(r):
        return 4*r/((1+r.sq())*(1+r.sq()).sq())
    lift=val(0)
    moment=val(0)
    middle=None
    for lo,hi in zip(cuts,cuts[1:]):
        def new_cell():
            rl,rh=rho(lo),rho(hi)
            ae=union(accel(rh),accel(rl))
            A=ae*union(env(hi),env(lo))
            return {"radial_rho":union(rl,rh).pack(),"actual_second_derivative":A.pack(),
                    "slope_increment":(A*(hi-lo)).pack(),
                    "radius_moment_increment":(A*((stop-lo)**2-(stop-hi)**2)/2).pack()}
        z=once("independent_long_material_cell",[str(lo),str(hi)],new_cell)
        lift+=raw(z["slope_increment"])
        moment+=raw(z["radius_moment_increment"])
        if hi==a+w/2:middle=u0+lift
    endR=r0+u0*stop+moment
    endU=u0+lift
    endA=-accel(rho(stop))
    cut,key=read_old("central_sided_exact_point",[TEN,str(F.from_float(.82))])
    m,R,U,A=map(raw,cut[:4])
    m0=F(-3,4)
    dl=F(3,20)
    k=right_angle_kernel(A)
    _,dr,theta0,theta1,qp=k
    left=dl*(endU+m0)/2+endA*(dl*dl/12)
    ir=val(0)
    for j in range(N):
        def pay():
            v=right_speed(F(j,N),F(j+1,N),k)
            return (v*(dr/N)).pack()
        ir+=raw(once("fixed_right_turn_signed_radius_increment",[key,j,N],pay))
    B=(endR-R+left+ir)/(-m0)
    minD=R-dr
    kmer=(theta0-theta1)*F(3,2)/dr+union(0,-qp)
    if B.lo*100<=19*DEN or minD.lo*10<=6*DEN or kmer.hi*10>=92*DEN:
        raise ValueError("outward central bridge lacks its declared geometric or material margin")
    budget=val(2*F(15,8)/w)*accel(rho(a+w/2))/middle
    return {"new_material":"R877-a1over25-w6over25-fixed-two-angle-shoulder-v1",
            "original_ten_reused_as_new_design_parameters":False,"original_outer_cut_unit":key,
            "complete_Enneper_collar_arclength":str(a),"Enneper_outer_material_radius":rho(a).pack(),
            "first_K_zero_arclength":str(a+w/2),"U_at_only_first_turn":middle.pack(),
            "Kx_over_U_at_first_turn":budget.pack(),"starting_radius_and_derivatives":[x.pack() for x in (endR,endU,endA)],
            "outer_cut_radius_and_derivatives":[x.pack() for x in (R,U,A)],
            "left_ramp_length":str(dl),"right_turn_length":str(dr),"flat_cone_speed":str(m0),
            "actual_signed_right_radius_integral":ir.pack(),"exactly_determined_flat_length":B.pack(),
            "radius_lower_on_cone_and_right":minD.pack(),"meridian_curvature_upper_on_cone_and_right":kmer.pack(),
            "circumferential_curvature_upper_on_cone_and_right":(1/minD).pack(),
            "new_central_length":(val(a+w+dl+dr)+B).pack(),"independent_signed_law":"R877 section 3",
            "exact_nonaxisymmetric_world_matched_across_first_zero":False}

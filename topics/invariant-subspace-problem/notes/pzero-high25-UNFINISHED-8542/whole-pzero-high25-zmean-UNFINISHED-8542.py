# Whole p=0, full 25 actual sources: exact three-mean input.
# INCOMPLETE STATIC DRAFT. NOT REGISTERED. DO NOT IMPORT OR EXECUTE.

def build_three_mean_input(runtime, arithmetic):
    tick = runtime["tick"]
    remember = runtime["remember"]
    emit = runtime["emit"]
    fmpq = runtime["fmpq"]
    fmpq_poly = runtime["fmpq_poly"]
    CTX = runtime["fmpq_mpoly_ctx"].get(("z", "e"), "lex")
    z, e = CTX.gens()
    zero, one = CTX.constant(0), CTX.constant(1)
    r, g, k, h = 1-z, 2-z, 3-4*z, 4-3*z
    f = z/2-e*r
    Db = r*g+e*(2-3*z+2*z*z)
    H = g+2*e*h
    Lb = r+e*(3-2*z)
    B0 = 1-H/2
    b_beta = e*(2*z-1)-g
    Sn = 2*Db+z*k*e
    Wn = z*k*e+(3*z-2)*Db
    Deltan = Sn*Sn-4*z*r*H*Db
    An = (H-k*e)*Sn-2*H*Db
    A0n = 2*e*(z*k*e-2*r*Db)
    Mn = (H-k*e)*B0+e*H
    Tn = (H-k*e)*B0*B0+2*e*B0*H+e*e*g*H
    PE = (H*(4*f*f-4*f)-z*(H-k*e)/2-Tn+
          (4-2*f)*Mn+2*e*(1-e)*Sn+2*e*H*Db)
    Wbeta = H*(z+2*b_beta+b_beta*b_beta)+k*e*(3*z+2*b_beta)
    PG = (-z*r*Db*H*H*Lb*b_beta*b_beta/2+
          z*r*H*Db*Db*(-2*e+2*e*e)-
          r*(z*k*e*Db*Db+2*B0*Db**3)+
          4*e*e*Wn*Deltan+4*e*Wn*(B0+1)*Db*Db+
          4*z*k*e*e*Wn*Db)
    tick()
    PEq, PEr = divmod(PE, H)
    PGq, PGr = divmod(PG, H)
    assert not PEr and not PGr
    assert H*PEq == PE and H*PGq == PG
    E = Db*PEq+z*Lb*Wbeta/4
    G = PGq
    C = (H*Lb*Db*(Db*(z*z+2*z*b_beta)+z*r*H*b_beta*b_beta)/2+
         A0n*(-2*e*Deltan+(2-2*B0)*Db*Db-2*e*Sn*Db)+
         Db**3*(-2*B0-2*B0*B0+4*f*B0)+z*r*k*e*Db*Db-
         z*r*H*(2*e-2*e*e)*Db*Db+4*z*r*e*(e-1)*An*Db)
    assert Db == r*H-k*e*g
    assert all(int(v)<=bound for v,bound in zip(E.degrees(),(5,4)))
    assert all(int(v)<=bound for v,bound in zip(G.degrees(),(8,5)))
    assert all(int(v)<=bound for v,bound in zip(C.degrees(),(9,6)))

    def zcoefficients(poly):
        data = poly.to_dict()
        degree_e = max((int(p[1]) for p in data), default=-1)
        out = []
        for j in range(degree_e+1):
            degree_z = max((int(p[0]) for p in data if int(p[1])==j),default=-1)
            a = [fmpq(0) for _ in range(degree_z+1)]
            for powers, coefficient in data.items():
                if int(powers[1]) == j:
                    a[int(powers[0])] += coefficient
            out.append(fmpq_poly(a))
        return out

    def from_zcoefficients(coefficients):
        data = {}
        for j, p in enumerate(coefficients):
            for i in range(int(p.degree())+1):
                if p[i]:
                    data[(i,j)] = p[i]
        return CTX.from_dict(data)

    Ec, Gc, Cc = map(zcoefficients,(E,G,C))
    assert from_zcoefficients(Ec)==E
    assert from_zcoefficients(Gc)==G
    assert from_zcoefficients(Cc)==C
    assert CTX.from_dict({(i,0):Ec[0][i] for i in range(int(Ec[0].degree())+1)
                          if Ec[0][i]}) == r*g*z*(z*z-2)/4
    assert CTX.from_dict({(i,0):Gc[0][i] for i in range(int(Gc[0].degree())+1)
                          if Gc[0][i]}) == -z*r**3*g*g*(z*z-6*z+6)/2
    assert ((3*z-14)*(z*z-2)-(3*z+4)*(z*z-6*z+6)) == 4
    remember("THREE_ACTUAL_MEAN_POLYNOMIALS",
             dict(context=("z","e"),z=z,e=e,r=r,g=g,k=k,h=h,f=f,Db=Db,H=H,Lb=Lb,
                  B0=B0,b_beta=b_beta,Sn=Sn,Wn=Wn,Deltan=Deltan,
                  An=An,A0n=A0n,Mn=Mn,Tn=Tn,PE=PE,PG=PG,
                  PEquotient=PEq,PGquotient=PGq,E=E,G=G,C=C,
                  E_coefficients=Ec,G_coefficients=Gc,C_coefficients=Cc,
                  parent="89d6f9d2843039bef675c99b21471d79f34e57ab",
                  parentEquations=(13,15,17,23,35,40)))
    UP0 = arithmetic["UP0"]
    columns = []
    for shift in range(6):
        columns.append([(Gc[row-shift] if 0<=row-shift<len(Gc) else UP0,UP0)
                        for row in range(11)])
    for shift in range(5):
        columns.append([(Ec[row-shift] if 0<=row-shift<len(Ec) else UP0,
                         Cc[row-shift] if 0<=row-shift<len(Cc) else UP0)
                        for row in range(11)])
    matrix = [[columns[j][i] for j in range(11)] for i in range(11)]
    determinant, adj = arithmetic["det_adjugate_dual"](
        matrix,"fixed-eleven-columns-s-linear")
    R = determinant[1]
    assert R and int(R.degree()) <= 77
    A1 = from_zcoefficients([adj[i][0][1] for i in range(6)])
    B1 = from_zcoefficients([adj[6+i][0][1] for i in range(5)])
    Bzero = from_zcoefficients([adj[6+i][0][0] for i in range(5)])
    Rcp = from_zcoefficients([R])
    assert Rcp == A1*G+B1*E+Bzero*C
    ordinary = dict(R=R,Rcp=Rcp,E=E,G=G,C=C,A1=A1,B1=B1,B0=Bzero,
                    columns=columns,actualReturn=A1*G+B1*E+Bzero*C)
    remember("PURE_Z_NECESSARY_POLYNOMIAL_ORDINARY",ordinary)
    emit("NEW_THREE_MEAN_R_AND_ADJUGATE_COMPLETE",
         R=runtime["uprofile"](R),
         E=runtime["mprofile"](E),G=runtime["mprofile"](G),C=runtime["mprofile"](C),
         elevenColumns=11,exactOrdinaryAdjugate=True,
         formerSevenSourceEntryCalled=False,formerTwentyMinorEntryCalled=False)
    factor_content, factor_pairs = R.factor(monic=True)
    factors = [(phi,int(exponent)) for phi,exponent in factor_pairs]
    product = fmpq_poly([factor_content])
    assert factor_content
    for phi, exponent in factors:
        assert phi and int(phi.degree())>=1 and exponent>=1
        assert phi[int(phi.degree())]==1
        product = product*phi**exponent
    assert product==R
    remember("ALL_QQ_FACTORS_ORIGINAL_MULTIPLICITIES",
             dict(R=R,content=factor_content,factors=factors,product=product))
    emit("NEW_R_ALL_QQ_FACTORS_COMPLETE",
         content=str(factor_content),
         factors=[dict(index=i,originalMultiplicity=exponent,
                       **runtime["uprofile"](phi))
                  for i,(phi,exponent) in enumerate(factors)],
         completeOriginalProduct=True)
    pure_z_support = [fmpq_poly([0,1]),fmpq_poly([1,-1]),
                      fmpq_poly([2,-1]),fmpq_poly([3,-4])]
    return dict(context=CTX,zero=zero,one=one,z=z,e=e,
                E=E,G=G,C=C,Ec=Ec,Gc=Gc,Cc=Cc,
                R=R,content=factor_content,factors=factors,
                originalAdjugate=ordinary,
                pureZSupport=pure_z_support,
                from_zcoefficients=from_zcoefficients,
                zcoefficients=zcoefficients)

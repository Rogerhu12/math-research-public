# Ordinary W, Q_BC and Phi using the four actual first polar entries and
# a five-row physical determinant. All inputs to the finite cross products
# include their previously constructed positive numerator/denominator errors.
def make_lower_position_supports(runtime,ordinary,adapter,book,pay,ops,germ,low,
              targets,scales,transport,p,data,gram,nodes,description,W,QBC,Phi,chart):
    zero,one,sm=ordinary["zero"],ordinary["one"],ordinary["sumx"]
    C=ordinary["Certificate"];rows,labels=adapter["rows"],adapter["labels"]
    def fixed(v,w,h,detail):
        return book["fixed"](v,w,h,dict(chart=chart,physicalDerivation=detail))
    def image(v):return transport["transport"]((v,))[0]["raw"]
    def finite_unit(v,wi,name):
        o=p["m"]**0
        h=-book["compare"](v*wi,o,(chart,"positive-model-unit-with-prescribed-inverse",name))
        return fixed(image(v),image(wi),h,dict(operand=v,witness=wi,
                  positiveDenominatorErrors=(pay["denominator"](v),pay["denominator"](wi)),
                  fullCrossProduct=(v.n*wi.n-v.d*wi.d),role=name))
    def right_unit(u,difference,v,origin):
        # difference = original left minus new right.
        return fixed(v,u["witness"],u["error"]+difference.scale(u["witness"]),origin)
    def model_replacement(name,unit,pair):
        h=pair.difference.scale(one)
        h.bind(pair.left-pair.right,(chart,name,"two-position-polynomial-values"),
               "successive products on both recovered and physical B,C",dict(positionPair=pair))
        return book["transfer"](unit,pair.left,h,dict(actualPhysical=unit,position=pair))
    def det(mat,zero0,one0):
        # Dynamic row expansion, in which a new selected column is inserted
        # after all previous columns. Its inversion count fixes the sign.
        layer={0:one0}
        for row in mat:
            nxt={}
            for used,v in layer.items():
                for j,a in enumerate(row):
                    if used & (1<<j):continue
                    term=v*a
                    if (used>>(j+1)).bit_count()%2:term=-term
                    mask=used|(1<<j)
                    nxt[mask]=nxt.get(mask,zero0)+term
            layer=nxt
        return layer[(1<<len(mat))-1]
    unit={}
    m,t=p["m"],p["t"]
    yp=1-m*p["F"]*p["inverse:V"]
    yi=p["z"]*p["inverse:e"]*p["inverse:r"]/2
    unit["Y_F"]=finite_unit(yp,yi,"Y=2er/z")
    eh_inverse=-m*p["inverse:c"]*p["inverse:t"]*p["inverse:tminus1"]*p["inverse:mathsfA"]
    unit["mminus1"]=finite_unit(m-1,(2*m-1)*eh_inverse,"4247(24), (m-1)(2m-1)")
    unit["twomminus1"]=finite_unit(2*m-1,(m-1)*eh_inverse,"4247(24), (m-1)(2m-1)")
    indexed=dict(zip(description["names"],description["fractions"]))
    jinv=-2*p["e"]*p["r"]*p["inverse:qstar"]**2*p["inverse:g"]
    unit["J_N"]=finite_unit(indexed["J_N"],jinv,
        "J(F-V/m)=(m-V/m)qstar squared, complete N2 and normalization")
    dpinv=-4*p["V"]*p["inverse:b"]*p["inverse:c"]*p["inverse:L"]/3
    unit["d_P"]=finite_unit(indexed["d_P"],dpinv,
        "4202 (10)-(11), ordinary P0 Hessian determinant with its full low return")
    ell_f=p["ell"]
    ell_i=-p["inverse:m"]*p["inverse:e"]*p["inverse:Delta"]/2
    eu=finite_unit(ell_f,ell_i,"ell=-2meDelta in current actual edge")
    g=targets["right"]["rows"];ps=targets["right"]["parameters"]
    eu=right_unit(eu,low["fees"]["ell"],ps["ell"],dict(origin=eu,low=low["fees"]["ell"]))
    kA=targets["selectedK"];dk=targets["translatedKernelDifference"];ar=targets["originalAParent"]
    xb,yc=(x.right for x in nodes["points"])
    lb,lc=(targets["nodes"][k]["lambda"] for k in ("HB","HC"))
    b,c=(targets["right"][key] for key in ("vB","vC"))
    actual=targets["right"]["Q"]
    q0=-kA[0][3];r0=-kA[0][5];b3=kA[1][3]
    d=lambda x:-q0*x*x+5*x-r0
    e=lambda x:q0*x**3+b3*x*x+5*r0*x-1
    delta0=low["deltaTrue"]
    orgdu=right_unit(germ["deltaUnit"],low["deltaFee"],delta0,dict(old=low["deltaFee"]))
    # A polar determinant removes the beta_g shear exactly. The unnormalised
    # B0 correction is still present since the actual edge witness is partial.
    B0,B1,C0,C1=actual[0][3],actual[1][3],actual[0][4],actual[1][4]
    def rowfee(i,v):return ar.scale(sm(dk[i][j]*v[j] for j in range(6)))
    h=((low["B0"].scale(g[1][4])+rowfee(0,b).scale(C1)
        +rowfee(1,c).scale(lb*d(xb))-rowfee(0,c).scale(B1)
        -rowfee(1,b).scale(lc*d(yc))))
    factor=lb*lc*(yc-xb)
    h.bind(delta0-factor*W.right,(chart,"W-cleared"),
           "true g14-g04*g13, the first polar determinant and 4254(13)",
           dict(actualGram=g,actualPolars=actual,branch=ar,dividedKernel=dk,
                rawScales=(lb,lc),orderedDifference=yc-xb,polynomials=(d(xb),e(xb),d(yc),e(yc))))
    w=orgdu["witness"]
    uw=fixed(W.right,w*factor,orgdu["error"]+h.scale(w),dict(delta=orgdu,positive=h))
    unit["W"]=model_replacement("W",uw,W)
    gu=pay["multiply"](germ["trueG"],eu)
    fac=lb*lc*(xb-yc)**2
    rh=targets["parents"]["Rell"].scale(one)
    rh.bind(ps["G"]*ps["ell"]-fac*QBC.right,(chart,"actual-QBC-clearing"),
            "4257(6), the direct fixed-K polynomial in the two true homogeneous columns",
            dict(actualParent=targets["parents"]["Rell"],points=(xb,yc),K=kA,amplitudes=(lb,lc)))
    w=gu["witness"]
    uq=fixed(QBC.right,w*fac,gu["error"]+rh.scale(w),dict(Gell=gu,positive=rh))
    unit["Q-BC"]=model_replacement("Q-BC",uq,QBC)
    # First pay the raw physical Gram determinant from the complete 25 Gram
    # differences. Its model witness uses no position normal or BC support.
    mg=data["model"]["rows"];of=m**0;zf=0*of
    det_m=det(mg,zf,of)
    delta2=p["delta"]*p["delta"]
    di=of.divide(delta2,runtime["unit_origin"]("whole_p0_delta_squared",delta2))
    wi=-p["kappa"]**2*m**2*di*p["inverse:V"]*p["inverse:L"]*yi/4
    dm=finite_unit(det_m,wi,"4247(27)-(31) whole physical five-Gram")
    dg=det(gram,ops["pair"](0),ops["pair"](1))
    dt=det(g,zero,one)
    dh=dg.difference.scale(one)
    dh.bind(image(det_m)-dt,(chart,"actual-five-Gram-determinant"),
            "same determinant expansion on each paid physical Gram pair",dict(rows=gram,det=dg))
    ud=right_unit(dm,dh,dt,dict(model=dm,physical=dh))
    fr=scales["data"]["raw"]["frame"]
    f,prim=fr["parameters"],fr["primitiveUnits"]
    bb,cc=(f["Gamma_"+s]*prim["gamma"] for s in targets["geometry"]["edge"])
    v=((one,zero,zero,zero,zero,zero),(f["beta_g"],one,zero,zero,zero,zero),
       (f["delta_g"],f["alpha_g"],one,zero,zero,zero),
       tuple(bb*xb**(5-i) for i in range(6)),tuple(cc*yc**(5-i) for i in range(6)))
    G=ps["G"]
    def form(K):
        return tuple(tuple(G*sm(v[i][a]*v[j][b]*K[a][b] for a in range(6) for b in range(6))
                           for j in range(5)) for i in range(5))
    ga,divg=form(kA),form(dk)
    quotient=sm(det(ga[:i]+(divg[i],)+g[i+1:],zero,one) for i in range(5))
    phicoef=-25600*G**5*(bb*cc*(xb-yc))**2
    dh=ar.scale(quotient)
    dh.bind(dt-phicoef*Phi.right,(chart,"physical-Phi-determinant"),
            "five row differences then the squared signed 5-minors and fixed K inverse",
            dict(physicalRows=g,fixedRows=ga,dividedRows=divg,AParent=ar,complementaryNormal=(1,-(xb+yc),xb*yc),
                 fullActualVectors=v,detK=-25600,physicalScale=G,physicalSimpleRatios=(bb,cc)))
    w=ud["witness"]
    up=fixed(Phi.right,w*phicoef,ud["error"]+dh.scale(w),dict(physicalDet=ud,positive=dh))
    unit["Phi"]=model_replacement("Phi",up,Phi)
    runtime["remember"]("CONCRETE_TWO_POSITION_SUPPORTS_AND_FIVE_GRAM_NORMAL",unit)
    return unit

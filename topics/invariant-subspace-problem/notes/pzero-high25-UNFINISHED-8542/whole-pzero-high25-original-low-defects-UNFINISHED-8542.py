# Actual low-defect family for 4212/4267/4276 and the selected physical
# position. All rows refer to real trace/Gram/germ operands in the old basis.
def make_original_low_defects(runtime,ordinary,scales,adapter,targets,ra,named,basepos,chart,actual_trace):
    C,X=ordinary["Certificate"],ordinary["X"]
    one,zero,expr=ordinary["one"],ordinary["zero"],ordinary["expr"]
    rows,labels=adapter["rows"],adapter["labels"]
    ph=scales["data"]["raw"];f=ph["frame"]["parameters"]
    right=targets["right"];g=right["rows"];trace=right["parameters"]
    k0,G0=trace["kappa"],trace["G"]
    A=targets["geometry"]["A"]
    K=targets["selectedK"];D=targets["translatedKernelDifference"]
    abr=targets["originalAParent"]
    q0,s0,r0,b3=-K[0][3],K[2][2],-K[0][5],K[1][3]
    val=lambda k:named[k].raw
    d0=ra["actualDelta"]
    assert d0.i==(g[1][4]-g[0][4]*g[1][3]).i
    original={k:adapter["embed"](v) for k,v in ra["oldParents"].items()}
    frame=dict(actualOriginal33=ph["basis"],originalFrame=ph["frame"],rawMap=ra["physicalMap"],
             actualAll15=ph["low15"],oldDelta=d0,trueG=G0,trueKappa=k0,
             namedPhysical={k:v.raw for k,v in named.items()},scope=chart,geometry=targets,
             allOriginalParents=original,oldEdges=scales["data"]["uPayment"],
             trueN3Source=adapter["embed"](ra["EN"]),trueN4Source=adapter["embed"](ra["FN"]))
    pure="428115a338a0b0eb39d0277273c24230d171082d"
    pos="b88b5c59d67fe56b6a19c07b4d8f59f9e99a7bcd"
    order="2e513363ec757436e02faba8b38d9cea00fec87a"
    requested={
        "ell":(val("ell")-g[3][4],pure,"(29)-(34); actual u=1 value is m times ellbar"),
        "rD":(k0*d0**2-val("Dcal"),order,"(9)-(11),(24), true P2 and compensated theta/base scale"),
        "rq":(k0*g[1][2]-val("qstar")*d0,pos,"section 8 r_q, original P1 and true odd/trace weights"),
        "rw":(g[1][3]-val("beta")*d0,pos,"section 8 r_w, E1/P1 and current ordered B"),
        "rB":(k0*g[2][3]-val("HB"),pos,"section 8 r_B, unchanged whole d=D1 and B coordinate"),
        "rC":(k0*g[2][4]-val("HC"),pos,"section 8 r_C, unchanged whole d=D1 and C coordinate"),
        "rS":(k0**2*g[2][2]-val("SA"),pos,"section 8 r_S, true second epsilon Gram and full F")}
    paid={key:adapter["unscope"](actual_trace[key],val(key)-trace[key],("true-trace",key))
          for key in ("a","b","c")}
    paid["t"]=adapter["unscope"](actual_trace["t"],val("t")-g[0][4],"true-other-edge")
    for name,(target,canonical,section) in requested.items():
        rec=dict(canonical=canonical,section=section,actualOperands=frame,
                 MoneToUone="4276 (7)-(11),(23)-(26), including ell_actual=m ellbar",
                 sourceLabels=tuple(original),sourceImages=original,target=target)
        idx=len(ordinary["external"]);ordinary["external"].append(rec)
        h=C(rows,labels);coeff={}
        for k,parent in original.items():
            c=X(ordinary["node"](("published_certificate_tag",idx,k)))
            h=h+parent.scale(c);coeff[k]=c
        rec["cofactorDefinitions"]={k:dict(canonical=canonical,section=section,
                       physicalMap=frame,sourceLabel=k,part="old ordinary coefficient") for k in coeff}
        rec["actualCofactors"]=coeff
        h.bind(target,(chart,name),"fixed old positive ordinary row on all actual operands",rec)
        paid[name]=h
    # Gram(1,2) and (2,2) take the selected values only after the actual A row.
    shapes=((one,zero,zero),(f["beta_g"],one,zero),(f["delta_g"],f["alpha_g"],one))
    kfees={}
    for i in range(3):
        for j in range(3):
            selected=ordinary["sumx"](shapes[i][s]*shapes[j][t]*K[s][t]
                         for s in range(3) for t in range(3) if K[s][t])
            div=ordinary["sumx"](shapes[i][s]*shapes[j][t]*D[s][t]
                         for s in range(3) for t in range(3))
            h=abr.scale(G0*div)
            h.bind(g[i][j]-G0*selected,(chart,"true-K-jet",i,j),
                   "both lower physical jet operands in the translated symmetric-power kernel",
                   dict(original=frame,selectedK=K,dividedKernel=D,axisShapes=shapes,
                        originalA=abr,actualG=G0,physicalGramEntry=g[i][j]))
            kfees[i,j]=h
    # A physical x may be 0. Only d(x), never x, appears as the base-edge inverse.
    x=basepos["actualPoint"];leftx=basepos["rawx"];lam=targets["nodes"]["HB"]["lambda"]
    xu=basepos["xDifference"]
    def pd(coeff):
        return ordinary["sumx"](expr(c)*ordinary["sumx"](leftx**(i-1-h)*x**h for h in range(i))
                                        for i,c in enumerate(coeff))
    eu=xu.scale(lam*pd((-1,5*r0,b3,q0)))
    eu.bind(basepos["rawU"]-ra["rawU"],(chart,"two-true-u-representatives"),
            "same physical amplitude, only x replaced by j+(x-j)",
            dict(base=basepos,lowerRA=ra,dividedE=pd((-1,5*r0,b3,q0))))
    ev=xu.scale(lam*pd((0,5,-4*r0,s0,q0)))
    ev.bind(basepos["rawVPhysical"]-ra["rawV"],(chart,"two-physical-second-polar-representatives"),
           "same true f polynomial before the N4 quadratic substitution",dict(base=basepos,RA=ra))
    delta=(basepos["rawU"]-val("u0"))*val("inverse:ThetaB")
    dfee=adapter["unscope"](ra["delta"],ra["rawDelta"]-d0,"lower-true-delta")+eu.scale(val("inverse:ThetaB"))
    dfee.bind(delta-d0,(chart,"original-delta-operand"),
              "same true theta inverse, current u positive substitution",dict(lower=ra,base=basepos,eu=eu))
    u=basepos["rawU"]
    v=val("a2")*u*u+val("a1")*u+val("a0")
    vv=adapter["unscope"](ra["v2"],ra["recoveredV"]-ra["rawV"],"lower-N4-v2")
    vfee=vv+eu.scale(val("a2")*(u+ra["rawU"])+val("a1"))-ev+basepos["vPhysical"]
    vfee.bind(v-right["Q"][2][3],(chart,"full-N4-second-B"),
             "transport both true u polars and the full second B query",
             dict(ra=ra,base=basepos,firstPolar=eu,secondPolar=ev,lower=vv))
    result=dict(fees=paid,geometryK=kfees,delta=delta,deltaTrue=d0,deltaFee=dfee,
                v=v,vFee=vfee,u=u,uFee=basepos["u"],B0=basepos["B0"],frame=frame)
    runtime["remember"]("ALL_CONCRETE_LOW_AND_POLAR_DEFECTS_FOR_ACTUAL_GERMS",result)
    return result

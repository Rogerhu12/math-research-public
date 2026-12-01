# Whole p=0 ordinary N3,N4 -> delta, second B polar, and all seven RA
# coefficients, before attaching the position-six tower. Static unregistered.
def make_original_RA_payment(runtime,ordinary,models,scales,pure,scope,subst,named,
                             A,j,swapped,make_true_targets):
    X,C=ordinary["X"],ordinary["Certificate"]
    one,zero=ordinary["one"],ordinary["zero"]
    sm,expr=ordinary["sumx"],ordinary["expr"]
    K=scope.kernel;E=scope.E
    rows,labels=scope.idem_error.generators,scope.idem_error.labels
    table=dict(physicalAndModelRows=rows,labels=labels)
    tar=make_true_targets(runtime,ordinary,models,scales,table,A,swapped)
    geom=tar["geometry"]
    right=tar["right"]
    sd=scales["data"];ph=sd["raw"]
    def imb(c):
        assert c.labels==tuple(labels[:len(c.labels)])
        return C(rows,labels,tuple(c.c)+(zero,)*(len(rows)-len(c.c)),c.value)
    def val(k):return named[k].raw
    def invfee(k):
        a,b=named[k],named["inverse:"+k]
        v=K.lift(a.finite);w=K.lift(b.finite)
        h=scope.ordinary_zero(K.field_model**0-v*w,(K.label,"true-inverse",k))
        err=h-a.fee.scale(b.raw)-b.fee.scale(a.canonical)
        err.bind(E*(one-a.raw*b.raw),(K.label,"scoped-product-inverse",k),
                 "positive lower normal form and both actual operand differences",
                 dict(a=a,b=b,completePositiveReturn=h,scope=scope.origin))
        return err
    x=subst["selection"]["physicalReciprocalPosition"]
    lam=tar["nodes"]["HB"]["lambda"]
    mat=tar["selectedK"];q0,s0,r0,b3=-mat[0][3],mat[2][2],-mat[0][5],mat[1][3]
    d=-q0*x**2+5*x-r0
    ep=q0*x**3+b3*x**2+5*r0*x-1
    fp=q0*x**4+s0*x**3-4*r0*x**2+5*x
    u,v=ep*lam,fp*lam
    dg=right["rows"][1][4]-right["rows"][0][4]*right["rows"][1][3]
    co=tar["right"]["vB"]
    wedge=imb(tar["edgePayment"]["error"])+tar["originalAParent"].scale(
             sm(tar["translatedKernelDifference"][0][i]*co[i] for i in range(6)))
    wedge.bind(one-lam*d,(K.label,"true-dA-old-unit"),
         "original base edge and divided A-translation of its homogenous column",dict(target=tar))
    D,chi,theta=(val(k) for k in ("Dcal","chi","ThetaB"))
    iD,ichi,it=(val("inverse:"+k) for k in ("Dcal","chi","ThetaB"))
    u0=val("u0")
    EN=D*chi*(2*u-2*u0)+dg*(val("Gamma")-chi*val("Hdiff"))
    poly0=-u*u+(val("lambdaA")+val("LN")*dg)*u+val("muA")+val("mu1")*dg+val("mu2")*dg**2
    FN=chi*(poly0-v)+dg**2*val("ZN")
    sources={"raw:"+k:imb(h) for k,h in zip(ph["frame"]["labels"],ph["basis"])}
    sources.update({"rawLow:"+k:imb(h) for k,h in zip(ph["lowLabels"],ph["low15"])})
    sources.update({"curve:"+k:h for k,h in tar["parents"].items()})
    sources.update({"pure:"+k:imb(h) for k,h in pure["sourceFrame"]["allPureLow"].items()})
    sources["actual-A-branch"]=tar["originalAParent"]
    sources["actual-edge-witness"]=imb(tar["edgePayment"]["error"])
    sources["physical-edge-dA"]=wedge
    maps=dict(actualChart=tar,physicalX=x,actualD=d,actualE=ep,actualF=fp,u=u,v2=v,
        actualDelta=dg,actualFiveGerms={k:ph["frame"]["parameters"][k] for k in
              ("gamma","lambda_g","beta_g","alpha_g","delta_g")},
        physicalWeights=right["parameters"],actualFullGram=right["rows"],physicalQueries=right["Q"],
        actualNamed={k:t.raw for k,t in named.items()},allNamedInverseProvenance=named,
        actualTrueTrace=ph["frame"]["physicalTrace"],scaledTrace=geom["trace"],
        physicalOrderedPoints=tar["nodes"],pureMOneFrame=pure["sourceFrame"],
        old4212="b88b5c59d67fe56b6a19c07b4d8f59f9e99a7bcd",
        pure4267="428115a338a0b0eb39d0277273c24230d171082d",
        pure4271="89d6f9d2843039bef675c99b21471d79f34e57ab",
        scale4276="2e513363ec757436e02faba8b38d9cea00fec87a",
        everyIncomingLabel=sources,oldChi="03416df27746baeb03ce999e26dbb28aa8c796fc")
    def old_row(name,target,which):
        # These two fixed equations are free of the selected Theta/evaluation
        # inverses. True delta is used until the actual N3 fee has been paid.
        role={"EN":"4212 (11),(12),(20),(23) normalised physical N3, restored 4276 (12)-(13)",
              "FN":"4212 (15)-(19),(20)-(23), true N4 minus (u+eta+jmath-beta*delta)*N3"}[name]
        record=dict(canonical=maps["old4212"],role=role,physicalOperands=maps,
                actualSourceLabel=which,allPhysicalSources=sources,target=target,
                requiredLowErrors=("r_D","r_q","r_w","r_B","r_C","r_S","e_k","R_N"),
                includes_aGq0_P3=True,bothFOperands=True)
        ix=len(ordinary["external"]);ordinary["external"].append(record)
        h=C(rows,labels);tags={}
        for key,par in sources.items():
            tag=X(ordinary["node"](("published_certificate_tag",ix,key)))
            tags[key]=tag
            h=h+par.scale(tag)
        record["cofactorDefinitions"]={k:dict(part="cofactor of fixed equation",role=role,
                 fullMap=maps,source=k,canonical=maps["old4212"]) for k in tags}
        record["cofactors"]=tags
        h.bind(target,(K.label,name),"positive pullback of the fixed original high-row consequence",record)
        return h.scale(E)
    ec,fc=old_row("EN",EN,"N3"),old_row("FN",FN,"N4")
    fiD,fic,fit=invfee("Dcal"),invfee("chi"),invfee("ThetaB")
    inverse_product=fiD+fic.scale(D*iD)
    drecover=(u-u0)*it
    dur=(ec.scale(iD*ichi/2)+inverse_product.scale(u-u0)).scale(it)-fit.scale(dg)
    dur.bind(E*(drecover-dg),(K.label,"actual-delta-N3"),
       "clear D*chi and Theta using the three ordinary witness errors",
       dict(ordinaryEN=ec,DchiInverse=inverse_product,thetaInverse=fit,actualDelta=dg,
            selectedDelta=drecover,theta=theta,selectedInverse=it))
    recovered=val("a2")*u*u+val("a1")*u+val("a0")
    slope=val("LN")*u+val("mu1")+val("MN")*(drecover+dg)
    vfee=fc.scale(ichi)+fic.scale(poly0-v)+dur.scale(slope)
    vfee.bind(E*(recovered-v),(K.label,"actual-v2-N4"),
       "F_N/chi with its full old inverse error and the quadratic delta difference",
       dict(actualFN=fc,chiInverseFee=fic,deltaPayment=dur,actualSlope=slope,
            actualDegreeTwoWeights=(val("a2"),val("a1"),val("a0")),truePolar=v))
    correction=fp*d-val("a2")*ep**2*(one+lam*d)-val("a1")*ep*d
    ra=vfee.scale(-d**2)+wedge.scale(E*correction)
    coef_fees=[]
    for i in range(7):
        c=named["RAcoef:"+str(i)]
        assert c.canonical.i==subst["selection"]["polynomialCoefficients"][i].i
        ra=ra-c.fee.scale(x**i)
        coef_fees.append(c.fee)
    ra.bind(E*subst["selection"]["physicalRA"],(K.label,"ordinary-physical-RA"),
       "d squared times the true second polar with the original amplitude and seven coefficient fees",
       dict(completeV2=vfee,positiveEdgeInverse=wedge,edgeCorrection=correction,
            coefficientParents=coef_fees,physicalPoint=x,coefficients=named,substitution=subst["selection"]))
    runtime["remember"]("SCOPED_ACTUAL_N3_N4_RA_WITH_ALL_LOWER_FEES",
            dict(lower=scope.origin,A=A,j=j,position=ra,actualN3=ec,actualN4=fc,
                 delta=dur,v2=vfee,allPhysicalMaps=maps))
    return dict(RA=ra,delta=dur,v2=vfee,actualDelta=dg,rawDelta=drecover,rawU=u,
                rawV=v,recoveredV=recovered,actualBEdge=wedge,physical=tar,
                EN=ec,FN=fc,physicalMap=maps,oldParents=sources)

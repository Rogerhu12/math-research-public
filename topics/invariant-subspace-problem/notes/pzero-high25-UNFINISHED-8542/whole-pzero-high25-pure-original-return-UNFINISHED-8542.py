# Whole p=0: original three mean parents, adjugate R and phi/gcd return.
# Static component. Published coefficient images denote the particular
# ordinary equations (39)-(40) of 4271 with the listed operations/rows.
# No historical numerical entry, determinant or factorization is called.

def make_pure_original_return(runtime,ordinary,models,scales,mean_input,pure_record,lookup):
    C,expr=ordinary["Certificate"],ordinary["expr"]
    zero,one=ordinary["zero"],ordinary["one"]
    remember=runtime["remember"]
    scale=scales["data"]
    phys=scale["raw"]
    frame=phys["frame"]
    rows,labels=frame["original33"],frame["labels"]
    z,e=scale["pure_z"],scale["pure_e"]
    mi=scale["mPayment"]["witness"]
    def UP(q):
        result=zero
        for i in reversed(range(int(q.degree())+1)):
            result=result*z+expr(q[i])
        return result
    def ZE(q):
        poly=mean_input["zcoefficients"](q)
        result=zero
        for term in reversed(poly):
            result=result*e+UP(term)
        return result
    original_mean=frame["model"]["mean"]
    bar_gram=tuple(tuple(mi*x for x in row) for row in frame["actualGram"])
    bar_query=tuple(tuple(mi*x for x in row) for row in frame["actualQuery"])
    bar_model=models["frobenius_model"](frame["physicalTrace"],bar_gram,zero,one,
                      "raw-M-one-mean-model")
    branches={}
    for i,(name,source) in enumerate(zip(phys["lowLabels"],phys["low15"])):
        k=i%5
        if i<5:
            target=bar_model["lowP"][k]
        elif i<10:
            target=bar_model["lowN"][k]
        else:
            target=bar_model["mean"][k]
        weight=mi**(3 if i<10 else 2)
        cert=source.scale(weight)
        cert.bind(target,("whole-pure-actual-source",name),
                   "same full trace model, actual common Gram/curve scaling",
                   dict(rawSource=source,rawGram=frame["actualGram"],scaledGram=bar_gram,
                        rawD=frame["model"]["dvec"],D=bar_model["dvec"],
                        rawF=frame["model"]["Factual"],F=bar_model["Factual"],
                        rawMean=original_mean,scaledMean=bar_model["mean"],weight=weight))
        branches[name]=cert
    branches["p"]=phys["basis"][32].scale(mi)
    pure_operands={k:ZE(v) for k,v in pure_record.items() if hasattr(v,"to_dict")}
    pure_frame=dict(actualPhysical=phys,allRawOperands=scales["data"]["originalOperands"],
                    originalFirstMoment=phys["physical"]["m"],physicalF=phys["physical"]["F"],
                    physical_p=phys["physical"]["p"],literalMInverse=mi,
                    actualMUnit=scale["mPayment"],actualRUnit=scale["rPayment"],
                    fullMOneGram=bar_gram,fullMOneQuery=bar_query,
                    fullMOneD=bar_model["dvec"],fullMOneF=bar_model["Factual"],
                    fullMOneTrace=frame["physicalTrace"],allPureLow=branches,
                    actualOriginal33=rows,originalRawSourceImages=phys["basis"],
                    actualPureZ=z,actualPureE=e,actualPureF=scale["pure_f"],
                    orderedXi=scale["physicalXi"],orderedEta=scale["physicalEta"],
                    pureDefinitions=pure_record,allLiteralPureValues=pure_operands,
                    weightBasis="raw gamma/lambda retained; M=1 only in pure parent",
                    originalGamma=frame["parameters"]["gamma"],
                    originalLambda=frame["parameters"]["lambda_g"],
                    originalOmega=frame["parameters"]["omega"])
    def published_three(name,exact_section):
        target=ZE(mean_input[name])
        # Define each tag by literal application of the cited published
        # coefficient to the complete actual operands. Neither the target
        # nor a residue test is used to select any coefficient.
        ix=len(ordinary["external"])
        rec=dict(kind="published_ordinary_consequence",canonical="89d6f9d2843039bef675c99b21471d79f34e57ab",
                 role=exact_section,actualTarget=target,allOperands=pure_frame,
                 allSourceValues={k:c.value for k,c in branches.items()},
                 wholeOrdinarySourceImages=branches,
                 sourceErrorParent="428115a338a0b0eb39d0277273c24230d171082d")
        ordinary["external"].append(rec)
        tags={k:ordinary["X"](ordinary["node"](("published_certificate_tag",ix,k)))
              for k in branches}
        rec["definitions"]={k:dict(part="ordinary cofactor",sourceLabel=k,
              exactPublishedEquation=exact_section,canonical=rec["canonical"],
              exactOperandMap=pure_frame,allSourceImages=branches) for k in branches}
        rec["allTagImages"]=tags
        cert=scales["pull"](tags,branches)
        cert.bind(target,("actual-pure-parent",name),
                  "literal pullback of the fixed published ordinary coefficient",
                  dict(external=rec,published=exact_section,pure=mean_input[name]))
        return cert
    E=published_three("E","4271 (13),(39),(40), D*(kappa*barE2/2-R_E2)")
    G=published_three("G","4271 (15),(39),(40), r*D^3*(barEB-barEC-RB+RC)/(k*e*(xi-eta))")
    H=published_three("C","4271 (17),(39),(40), D^3*(barEB-RB-xi*(barEB-barEC-RB+RC)/(xi-eta))")
    adj=mean_input["originalAdjugate"]
    R=G.scale(ZE(adj["A1"]))+E.scale(ZE(adj["B1"]))+H.scale(ZE(adj["B0"]))
    R.bind(UP(mean_input["R"]),"eleven-column-original-R",
           "actual complete three-mean adjugate over QQ[z,e]",
           dict(pureRows=(E,G,H),actualAdjugate=adj,fullPhysicalFrame=pure_frame))
    def extend(cert,phi):
        erows,elabels=tuple(rows)+(UP(phi),),tuple(labels)+("actual-z-factor",)
        return C(erows,elabels,tuple(cert.c)+(zero,),cert.value)
    def phi_parent(phi):
        return ordinary["basis_certificate"](tuple(rows)+(UP(phi),),
                                             tuple(labels)+("actual-z-factor",),33)
    def gcd_return(index,origin):
        kind,record=lookup(origin)
        assert kind=="COMPLETE_EG_MODEL_WITH_ACTUAL_PHI_ERROR" and record["field"]==index
        phi=record["phi"]
        assert record["E"]==mean_input["E"] and record["G"]==mean_input["G"]
        ep,gp=extend(E,phi),extend(G,phi)
        field_term=phi_parent(phi).scale(ZE(record["actualPhiCofactor"]))
        cert=(ep.scale(ZE(record["actualULift"]))+
              gp.scale(ZE(record["actualVLift"]))+field_term)
        cert.bind(ZE(record["actualGcdLift"]),("original-e-gcd",index),
                  "exact lifted U*E+V*G+phi*Rq including actual QQ quotient",
                  dict(gcdRecord=record,originalE=E,originalG=G,actualPhiTerm=field_term))
        return cert
    def support_whole_phi(phi,support,quotient,unit):
        assert support==phi*quotient
        assert unit["operand"].i==UP(support).i
        fee=extend(unit["error"],phi)
        cert=fee+phi_parent(phi).scale(unit["witness"]*UP(quotient))
        cert.bind(one,"original-pure-support-whole-field",
            "actual paid support is exactly phi times the supplied quotient",
            dict(support=support,phi=phi,quotient=quotient,physicalUnit=unit,
                 originalSupport=UP(support),physicalZ=z))
        return cert
    remember("TRUE_ORIGINAL_THREE_MEAN_AND_R_PARENTS",
         dict(fullActualFrame=pure_frame,E=E,G=G,C=H,R=R))
    return dict(E=E,G=G,C=H,R=R,sourceFrame=pure_frame,UP=UP,ZE=ZE,
                extend=extend,phi_parent=phi_parent,gcd_return=gcd_return,
                support_whole_phi=support_whole_phi)

# Exact named old source maps for the original pure and ordered weight units.
# Every tag denotes a specifically cited published cofactor under the listed
# physical homomorphism; the target alone does not define any inverse.
def make_original_weight_payments(runtime,ordinary,scales,pure):
    sd=scales["data"];ph=sd["raw"];frame=ph["frame"]
    one,zero,expr=ordinary["one"],ordinary["zero"],ordinary["expr"]
    src=pure["sourceFrame"]
    raw=ph["physical"]
    parents={"original:"+k:h for k,h in sd["originalSources"].items()}
    parents.update({"rawLow:"+k:h for k,h in zip(ph["lowLabels"],ph["low15"])})
    parents.update({"Mone:"+k:h for k,h in src["allPureLow"].items()})
    parents.update({"uone:"+k:h for k,h in sd["scaledLow"].items()})
    parents.update({"rawM-witness":sd["mPayment"]["error"],
                    "rawU-witness":sd["uPayment"]["error"],"pureR-witness":sd["rPayment"]["error"]})
    purebook="89d6f9d2843039bef675c99b21471d79f34e57ab"
    lowbook="428115a338a0b0eb39d0277273c24230d171082d"
    orderbook="2e513363ec757436e02faba8b38d9cea00fec87a"
    nbook="3944b1d7d1faa8ebd9185d5c031dd24bb1c1d92a"
    chibook="03416df27746baeb03ce999e26dbb28aa8c796fc"
    roles={
       "z":(purebook,"(4), (36), (39)-(40), raw V and original m normalization"),
       "r":(purebook,"(4), (36) and section 10, r=1-z with raw m scale"),
       "g":(purebook,"(4), (36) and section 10, g=2-z; total second moment"),
       "k":(lowbook,"(25) whole 4z-3 exclusion with sign reversed and original m scale"),
       "e":(purebook,"(4) e=(z-2f)/(2r), parent 4267 section 8, z,e,r old units"),
       "Db":(purebook,"(5), D_f=2rD; 4267 (27)-(29) ordinary paid D_f"),
       "H":(purebook,"(5), H_f=-rH; 4267 (29)-(30) transferred pi unit"),
       "Lb":(purebook,"(5) L_K=-2rL; 4267 sections 9-10, old kappa theta squared"),
       "f":(lowbook,"section 10, 4264 entire normalized F zero exclusion, f=F/m"),
       "n":(nbook,"whole normalised n=b+c excluding zero, with 4267 (31)-(32) low errors"),
       "fminus1":(lowbook,"section 10, f-1=(F-m)/m and full 4195 ordinary unit"),
       "Delta":(lowbook,"(29)-(32), section 10; (xi-eta)^2 and its ordered finite difference"),
       "Uminus1":(lowbook,"(29)-(32), section 10, (t+1-3m)/m with R_f and P0"),
       "b":(orderbook,"(7)-(8), primitive original b transported by 4267 (30)-(32)"),
       "c":(orderbook,"(7)-(8), primitive original c transported by 4267 (30)-(32)"),
       "chi":(chibook,"whole raw-chi ordinary exclusion, 4212 (1)-(3),(20) trace/Gram pullback")}
    def base_record():
        return dict(wholeOriginal=sd["originalOperands"],all33=frame["original33"],
             originalLabels=frame["labels"],uOne=sd["scale"],MOne=src,
             allParents=parents,primitiveUnits=frame["primitiveUnits"],
             z=sd["pure_z"],e=sd["pure_e"],f=sd["pure_f"],
             xi=sd["physicalXi"],eta=sd["physicalEta"],m=raw["m"],
             originalP=ph["basis"][32],publishedPure=purebook,
             publishedLow=lowbook,publishedOrdering=orderbook)
    def Rf(U,Df,z,k,v,pure_frame):
        assert pure_frame is src
        J=-2*U+3*(U+1)*z-2*(U+2)*z**2
        target=U*Df-z*k*v
        family=dict(base=base_record(),physicalU=U,Df=Df,z=z,k=k,v=v,
                    originalJ=J,normalizedTrueF=sd["pure_f"],actualN2=parents["Mone:N2"],
                    originalN2IncludesNofT1=True,oldErrors=src["allPureLow"])
        # 4267 (27) is Rf=2J*eps_f. Its eps_f is the fixed six-low/N2
        # remainder (5), before introducing or inverting Df.
        ix=len(ordinary["external"])
        rec=dict(kind="fixed-positive-ordinary-consequence",canonical=lowbook,
               role="(2),(5),(27), Rf=2J*eps_f; actual six-low N2 return",operands=family,
               sourceValues={k:h.value for k,h in parents.items()},sourceImages=parents)
        ordinary["external"].append(rec)
        coeff={k:ordinary["X"](ordinary["node"](("published_certificate_tag",ix,k))) for k in parents}
        rec["definitions"]={k:dict(canonical=lowbook,part="coefficient of 2J*eps_f",
                    equation="4267 (5),(27)",label=k,map=family) for k in parents}
        rec["cofactors"]=coeff
        h=scales["pull"](coeff,parents)
        h.bind(target,"positive-4267-Rf","fixed original six-low/N2 pullback",rec)
        return h
    def original(name,operand,role,values):
        canonical,section=roles[name]
        binding=dict(context=base_record(),originalRole=role,completeFormula=section,
             roleName=name,particularOperand=operand,
             currentOrdinaryValues={k:v.raw for k,v in values.items()},
             allPriorLifts=values,normalizedTrueD=sd["scaledModel"]["dvec"],
             normalizedTrueF=sd["scaledModel"]["Factual"],allSourceImages=parents)
        return scales["parent_unit"](canonical,section,operand,binding,parents)
    def Db(operand,polynomial,frame0):
        assert frame0 is src
        return original("Db",operand,dict(polynomial=polynomial,
                     role="literal four-variable positive 2r*Db=Df in (5)"),{})
    def scoped(name,operand,role,scope,currentValues):
        if name in ("b","c"):
            traced=make_actual_trace_coefficients(runtime,ordinary,scales,pure,scope,currentValues,False)
            true=frame["parameters"][name]
            witness=frame["primitiveUnits"][name]
            fee=-traced[name].scale(witness)
            fee.bind(scope.E*(one-witness*operand),(scope.kernel.label,"physical-trace-unit",name),
                   "two actual moment differences and the original primitive trace inverse",
                   dict(physicalTrace=true,primitive=witness,twoMomentFee=traced[name]))
            return witness,fee,dict(kind="actual-native-trace",physical=true,moments=traced)
        pay=original(name,operand,role,currentValues)
        h=scope.idem_error
        entries=[zero for g in h.generators]
        assert h.labels[:33]==pay["error"].labels
        entries[:33]=pay["error"].c
        embedded=ordinary["Certificate"](h.generators,h.labels,entries,pay["error"].value)
        fee=embedded.scale(scope.E)
        fee.bind(scope.E*(one-pay["witness"]*operand),(scope.kernel.label,name),
                 "restrict the whole original ordinary weight inverse to this projector",
                 dict(original=pay,scope=scope.origin,selected=scope.E))
        return pay["witness"],fee,pay
    return dict(original=original,scoped=scoped,Rf=Rf,Db=Db,allSourceImages=parents,
                physicalMap=base_record(),roles=roles)

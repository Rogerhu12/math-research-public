# Full physical support table: both restored simple coordinates, old-branch
# geometry, lower selected-only inverses and all 25 positive denominators.
def make_true_support_lookup(runtime,ordinary,adapter,book,ops,germ,base,nodes,
                             low,targets,scales,transport,description,p,data,gram,pay,chart):
    one,zero=ordinary["one"],ordinary["zero"]
    C=ordinary["Certificate"];rows,labels=adapter["rows"],adapter["labels"]
    original=dict(low["frame"]["allOriginalParents"])
    original.update({"true:"+k:par for k,par in targets["parents"].items()})
    original["actual-selected-A"]=targets["originalAParent"]
    original["true-base-edge"]=adapter["embed"](targets["edgePayment"]["error"])
    original.update({"old-position:"+k:v["error"] for k,v in nodes["units"].items()})
    # All members of the supplied original map must belong to this local frame.
    original={k:(v if v.labels==labels else adapter["embed"](v)) for k,v in original.items()}
    whole_map=dict(physicalGram=targets["right"]["rows"],actualQuery=targets["right"]["Q"],
             oldFrame=low["frame"],allLowOrdinaryParents=low["fees"],originalSources=original,
             columnsAndPositions=nodes["points"],wholeOriginalRaw=scales["data"]["raw"]["frame"],
             completeOldGerm=germ["positiveGermFees"],trueCoordinates=targets["nodes"],
             bothCompleteFiniteColumns=(data["vB"],data["vC"]),pureWeightFractions=p)
    by=dict(nodes["units"])
    by.update({"position-Z":base["Z"],"physical-dA":base["dA"],"delta":germ["deltaUnit"],
             "kappa":germ["kappaUnit"],"G":germ["GUnit"],"C-derivative":germ["Chead"],
             "N-triangular-head":germ["Nhead"],"ThetaB-current":germ["oldNamed"]("ThetaB"),
             "RA-evaluation":germ["oldNamed"]("RAevaluation")})
    x,y=nodes["points"]
    S=x+y;pi=x*y
    q0=p["q0"];b3=p["b3"];r0=p["r0"]
    W=(-q0*q0*pi**2+5*q0*S*pi-q0*r0*S**2+(5*b3+6*q0*r0)*pi
       -(b3*r0+q0)*S+5*(1-r0*r0))
    Q=((b3-q0*S)*pi**2+(5*S**2+6*r0*S+5)*pi-r0*S**3-S**2)
    f=(ops["pair"](0),ops["pair"](0),ops["pair"](0),ops["pair"](1),-S,pi)
    phi=ops["pair"](0)
    for i in range(3,6):
        for j in range(3,6):phi=phi+f[i]*f[j]*data["Kinv"][i][j]
    by.update(make_lower_position_supports(runtime,ordinary,adapter,book,pay,ops,germ,low,
                targets,scales,transport,p,data,gram,nodes,description,W,Q,phi,chart))
    def lookup(name,actualRaw,denominator,description,scope,frameRows,labels):
        assert tuple(labels)==adapter["labels"] and tuple(a.i for a in frameRows)==tuple(a.i for a in rows)
        unit=by[name] if name in by else germ["oldNamed"](name)
        # The finite support spells the same polynomial in a fixed operation
        # order; Dd and the discriminant in particular are multiplicative
        # consequences of the already paid actual d's and x-y.
        fee=unit["error"].scale(one)
        return book["fixed"](actualRaw,unit["witness"],fee,dict(
             originalPayment=unit,operationName=name,positiveFraction=denominator,
             actualSource=description["context"].label,supportScope=scope,
             arithmeticOperand=unit["operand"],trueFullMap=whole_map,
             discriminantIdentity=(S,pi,x-y) if name=="position-discriminant" else None))
    return lookup

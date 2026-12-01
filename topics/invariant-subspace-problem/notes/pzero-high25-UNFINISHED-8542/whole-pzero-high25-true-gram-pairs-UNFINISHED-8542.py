# Ordinary all 25 Gram coordinates, initial B0/B1/B2 and C0, before any
# high-column recurrence. Zero self rows are paid by original polar geometry.
def make_true_gram_pairs(runtime,ordinary,transport,adapter,book,pay,ops,targets,
                         scales,low,germ,p,data,chart):
    one,zero=ordinary["one"],ordinary["zero"]
    rows,labels=adapter["rows"],adapter["labels"]
    empty=lambda:ordinary["Certificate"](rows,labels)
    ff=lambda a:transport["transport"]((a,))[0]["raw"]
    compare=book["compare"];actual=ops["actual"]
    gt=targets["right"]["rows"];query=targets["right"]["Q"]
    g=data["model"]["rows"];a=germ["parameters"]
    d,dt,df=low["delta"],low["deltaTrue"],low["deltaFee"]
    kw=low["fees"];kd=germ["positiveGermFees"]["kappa"];ko=germ["trueKappa"]
    k=ff(p["kappa"])
    k2=pay["multiply"](ko,ko)
    def rowdivide(name,slot,source):
        i,j=slot;true=gt[i][j]
        q=ff(p[name])
        if name=="q":
            t=compare(p["kappa"]*p[name],p["qstar"]*p["delta"],(chart,"canonical-q"))
            weighted=t+df.scale(ff(p["qstar"]))-kw["rq"]-kd.scale(q)
        elif name in ("hjet","jjet"):
            which="HB" if name=="hjet" else "HC"
            rn="rB" if name=="hjet" else "rC"
            t=compare(p["kappa"]*p[name],p[which],(chart,"canonical",which))
            weighted=t-kw[rn]-kd.scale(q)
        elif name=="s":
            t=compare(p["kappa"]**2*p[name],p["SA"],(chart,"canonical-s"))
            weighted=t-kw["rS"]-kd.scale((k+ko["operand"])*q)
        else:raise KeyError(name)
        return germ["remove"](weighted,source,q-true,dict(name=name,physical=low,
                              fullModelDifference=t,actualGramEntry=true,kappaDifference=kd))
    wf=df.scale(ff(p["beta"]))-kw["rw"]
    wf.bind(ff(p["w"])-gt[1][3],(chart,"canonical-w"),"w=beta*delta with old complete rw",
            dict(actualDelta=df,oldW=kw["rw"]))
    rj=df+kw["t"].scale(ff(p["w"]))+wf.scale(gt[0][4])
    rj.bind(ff(p["rjet"])-gt[1][4],(chart,"canonical-r"),
            "r=delta+t*w, with both changed factors in t*w",
            dict(actualDelta=df,oldT=kw["t"],oldW=wf,actualGram=gt))
    known={(0,3):low["B0"],(0,4):kw["t"],(1,3):wf,(1,4):rj,(3,4):kw["ell"]}
    for key,i,j in (("q",1,2),("s",2,2),("hjet",2,3),("jjet",2,4)):
        known[i,j]=rowdivide(key,(i,j),k2 if key=="s" else ko)
    orig=scales["data"]["raw"]["basis"][32]
    w=targets["edgePayment"]["witness"];li=targets["geometry"]["axis"][1]
    pfee=adapter["embed"](orig).scale(-w*li**2)
    pfee.bind(-gt[0][2],(chart,"original-curvature-row"),"scaled original p as a positive generator",
              dict(rawP=orig,scale=w,germInverse=li,actualGram=gt))
    known[0,2]=pfee
    for i,j in ((0,0),(0,1),(1,1)):
        known[i,j]=-low["geometryK"][i,j]
    for i in (3,4):
        h=empty()
        h.bind(-gt[i][i],(chart,"simple-self",i),"original bihomogeneous -(z-t)^2 q(z,t) at equal nodes",
               dict(rawK=scales["data"]["raw"]["frame"]["K"],actualNode=targets["nodes"]["HB" if i==3 else "HC"],
                    rawGram=gt,allRightCoordinates=targets["right"]))
        known[i,i]=h
    gram=[]
    for i in range(5):
        line=[]
        for j in range(5):
            key=(min(i,j),max(i,j))
            h=known[key].scale(one)
            left=ff(g[i][j]);right=gt[i][j]
            h.bind(left-right,(chart,"both-Gram-operands",i,j),"symmetry of the full fixed K",
                   dict(source=known[key],symmetricKey=key,physicalGram=gt,finalActual=right))
            line.append(actual(g[i][j],right,h,dict(actualK=targets["geometry"],ordinary=h)))
        gram.append(tuple(line))
    first=list(zip(data["YB"][:3],(low["B0"],low["uFee"],low["vFee"])))
    b=[]
    for i,(fraction,fee) in enumerate(first):
        b.append(actual(fraction,query[i][3],fee,dict(physical=low,degree=i)))
    cf=kw["t"].scale(one)
    cf.bind(ff(data["YC"][0])-query[0][4],(chart,"actual-C-constant"),
            "same actual base query and Gram edge",dict(originalT=kw["t"],actualQuery=query))
    c=actual(data["YC"][0],query[0][4],cf,dict(orderedT=kw["t"],zeroDegreeQuery=query[0][4]))
    result=dict(gram=tuple(gram),firstB=tuple(b),firstC=c)
    runtime["remember"]("ALL_25_TRUE_GRAM_OPERANDS_AND_INITIAL_SIMPLE_POLARS",result)
    return result

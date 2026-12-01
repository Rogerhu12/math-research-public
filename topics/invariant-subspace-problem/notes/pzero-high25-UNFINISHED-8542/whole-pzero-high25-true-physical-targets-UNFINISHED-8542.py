# Whole p=0 ordinary physical targets, on either ordered edge and either A.
# Static incomplete component. Its source has not been invoked.
def make_true_25_targets(runtime,ordinary,models,scales,transport,A,swapped):
    assert A in (2,-6) and type(swapped) is bool
    expr,zero,one=ordinary["expr"],ordinary["zero"],ordinary["one"]
    sm,C=ordinary["sumx"],ordinary["Certificate"]
    sd=scales["data"]
    ph=sd["raw"]
    frame=ph["frame"]
    f,inv=frame["parameters"],frame["primitiveUnits"]
    rho=ph["physical"]
    rows,labels=transport["physicalAndModelRows"],transport["labels"]
    assert tuple(g.i for g in rows[:33])==tuple(g.i for g in frame["original33"])
    assert tuple(labels[:33])==frame["labels"]
    abr=ordinary["basis_certificate"](rows,labels,len(labels)-1)
    assert abr.value.i==(f["A"]-A).i
    def lifted(h):
        assert h.labels==tuple(labels[:33])
        return C(rows,labels,h.c+(zero,)*(len(rows)-33),h.value)
    def choose(n,k):
        if k>n:return 0
        v=1
        for h in range(1,k+1):v=v*(n+1-h)//h
        return v
    perm=(0,1,2,4,3) if swapped else (0,1,2,3,4)
    edge=("C","B") if swapped else ("B","C")
    x,y=(f["y"],f["x"]) if swapped else (f["x"],f["y"])
    b,c=(f["c"],f["b"]) if swapped else (f["b"],f["c"])
    low=dict(zip(ph["lowLabels"],ph["low15"]))
    flipped={"PB":"PC","PC":"PB","NB":"NC","NC":"NB","EB":"EC","EC":"EB"}
    parents={k:low[flipped.get(k,k) if swapped else k] for k in low}
    if swapped:
        pay=scales["parent_unit"]("cadcf741678f3892c24068e3ea01a919e959e3b8",
            "one base edge zero, simple labels permuted; actual C edge inverse",rho["v"],
            dict(B=edge[0],C=edge[1],b=b,c=c,u=rho["v"],v=rho["u"],
                 actualPermutation=perm,rawP=rho["p"],trueGram=frame["actualGram"]),parents)
    else:
        pay=sd["uPayment"]
    w=pay["witness"]
    axis=sd["scale"]["axis"]
    orig=frame["actualGram"]
    g=tuple(tuple(w*axis[i]*axis[j]*orig[perm[i]][perm[j]] for j in range(5))
            for i in range(5))
    shifted=sd["scale"]["shiftedPhysicalQuery"]
    Q=tuple(tuple(w*axis[i]*shifted[k][perm[i]] for i in range(5)) for k in range(6))
    loc=["Gamma_"+k for k in edge]
    lb,lc=tuple(w*f["gamma"]*f[k]*inv["omega"] for k in loc)
    vB=tuple(lb*x**(5-i) for i in range(6))
    vC=tuple(lc*y**(5-i) for i in range(6))
    p=dict(a=frame["physicalTrace"]["a"],b=b,c=c,kappa=f["lambda_g"]**2*f["kappa"],
           G=w*inv["omega"]*f["gamma"]**2,ell=g[3][4])
    m=models["frobenius_model"](p,g,zero,one,("physical-right-targets",A,edge))
    P=models["P_coefficients"](m,Q)
    N=models["N_coefficients"](m,Q)
    branch_record=dict(A=A,originalA=f["A"],original33=ph["basis"],permutation=perm,
          edge=edge,oldEdgePayment=pay,axis=axis,allRawGram=orig,allActualGram=g,
          allActualQuery=Q,allRawQuery=frame["actualQuery"],shiftedQuery=shifted,
          trace=p,germLambda=f["lambda_g"],wholeMeans=m["mean"],wholeF=m["Factual"],
          physicalScale=w,primitiveUnits=inv)
    output={}
    def parent(name,fee,target,rule,extra):
        fee.bind(target,(A,edge,name),rule,dict(frame=branch_record,derivation=extra))
        output[name]=fee
    for kind in ("P","N"):
        for j,tag in ((3,"B"),(4,"C")):
            key=kind+tag
            h=lifted(parents[key]).scale(w**3)
            parent(key,h,m["low"+kind][j],"homogeneous physical node and swapped axis",
                   dict(source=parents[key],weight=w**3,component=j))
    for j,key in ((2,"kappaE2"),(3,"EB"),(4,"EC")):
        multiplier=w**2*(f["kappa"] if j==2 else one)
        old=ph["basis"][27+perm[j]]
        target=p["kappa"]*m["mean"][j] if j==2 else m["mean"][j]
        parent(key,lifted(old).scale(multiplier),target,"scaled original mean component",
               dict(old=old,component=j,weight=multiplier,rawTrace=frame["physicalTrace"]))
    for degree,off,coeff,indices in ((15,0,P,range(16)),(10,16,N,range(11))):
        for k in indices:
            h=C(rows,labels)
            factors=[]
            for j in range(k,degree+1):
                factor=expr(choose(j,k))*f["A"]**(j-k)*w**3
                factors.append(factor)
                h=h+lifted(ph["basis"][off+j]).scale(factor)
            key=("P" if off==0 else "N")+str(k)
            parent(key,h,coeff[k],"coefficient pullback of a translated physical curve",
                   dict(raw=ph["basis"][off:off+degree+1],shift=f["A"],factors=factors))
    K,_=models["fixed_K"](A)
    rawK=frame["K"]
    def pdiff(n):
        return sm(f["A"]**(n-1-i)*expr(A)**i for i in range(n))
    divided=tuple(tuple(sm(expr(choose(k,i)*rawK[k][l]*choose(l,j))*pdiff(k-i+l-j)
             for k in range(i,6) for l in range(j,6) if rawK[k][l])
             for j in range(6)) for i in range(6))
    bc=sm(vB[i]*vC[j]*K[i][j] for i in range(6) for j in range(6) if K[i][j])
    rfee=abr.scale(sm(vB[i]*vC[j]*divided[i][j] for i in range(6) for j in range(6)))
    parent("Rell",rfee,p["G"]*p["ell"]-bc,"difference of translated symmetric powers",
           dict(actualKernel=rawK,translation=frame["Atranslation"],selectedK=K,
                differenceQuotient=divided,trueSimpleColumns=frame["actualJetAndSimpleColumns"][3:],
                physicalPoints=(x,y),columnAmplitudes=(lb,lc),originalGramEntry=orig[perm[3]][perm[4]],
                positiveOriginalGlobalScale=p["G"],left=vB,right=vC,actualAEquation=abr))
    nodes={}
    for tag,xyz,lam,v in (("HB",x,lb,vB),("HC",y,lc,vC)):
        fees=[]
        for i,val in enumerate(v):
            h=C(rows,labels)
            h.bind(val-lam*xyz**(5-i),(A,edge,tag,i),"identical homogeneous coordinate",
                   dict(physicalPoint=xyz,amplitude=lam,degree=5-i,fullColumn=v))
            fees.append(h)
        nodes[tag]=dict(position=xyz,**{"lambda":lam},coordinateDefects=fees)
    right=dict(parameters=p,rows=g,Q=Q,vB=vB,vC=vC)
    result=dict(right=right,parents=output,nodes=nodes,edgePayment=pay,geometry=branch_record,
         translatedKernelDifference=divided,selectedK=K,originalAParent=abr)
    runtime["remember"]("TRUE_25_PHYSICAL_RIGHT_TARGETS_IN_ONE_ACTUAL_33_CHART",result)
    return result

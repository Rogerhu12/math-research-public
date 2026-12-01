# Whole p=0: original raw coordinate units, straight curve/base/germ scale,
# and pullback of normalized curves to the concrete original 33 sources.
# Static incomplete source. No mathematical use before single registration.

def make_original_scales(runtime, ordinary, models, physical):
    remember=runtime["remember"]
    one,zero=ordinary["one"],ordinary["zero"]
    expr=ordinary["expr"]
    C=ordinary["Certificate"]
    frame=physical["frame"]
    f=frame["parameters"]
    rho=physical["physical"]
    gens,names=frame["original33"],frame["labels"]
    basis=physical["basis"]
    low=dict(zip(physical["lowLabels"],physical["low15"]))
    raw_sources=dict(zip(names,basis))
    original_operands=dict(rawCoordinates=f,actualOriginalVariables=rho,
         actualOriginalLabels=names,actualOriginalRows=gens,
         actualFrobeniusTrace=frame["physicalTrace"],
         originalGram=frame["actualGram"],originalK=frame["K"],truePhysicalJetColumns=frame["actualJetAndSimpleColumns"],
         actualCurve=frame["actualPhysicalCurve"],actualQuery=frame["actualQuery"],
         allLowSourceImages=low,primitiveUnitMaps=frame["primitiveUnits"])
    def empty():
        return C(gens,names)
    def pull(coefficients, parent_sources):
        total=empty()
        assert set(coefficients)==set(parent_sources)
        for k,c in coefficients.items():
            total=total+parent_sources[k].scale(c)
        return total
    old_unit_cache={}
    def parent_unit(canonical,role,x,mapping,parent_sources):
        # The same literal old witness is used in every descendant chart.
        key=(canonical,role,x.i,tuple((str(k),v.value.i,tuple(a.i for a in v.c))
                                       for k,v in parent_sources.items()))
        if key in old_unit_cache:return old_unit_cache[key]
        # Referent is the fixed published ordinary identity in the indicated
        # source frame. Both the target operand and each actual source image
        # are bound before forming its witness, error and cofactor nodes.
        operands=dict(original=original_operands,particular=mapping)
        source_images={k:c.value for k,c in parent_sources.items()}
        w,original_error,tags,index=ordinary["external_certificate"](
            canonical,role,operands,source_images,x)
        pulled=pull(tags,parent_sources)
        provenance=dict(canonical=canonical,exactRole=role,ordinaryExternal=index,
                        allOperands=operands,parentSources=parent_sources,
                        actualSourceImages=source_images,actualOperand=x,witness=w,
                        originalError=original_error,allTagImages=tags)
        pulled.bind(one-w*x,role,"literal published ordinary inverse certificate",provenance)
        out=dict(operand=x,witness=w,error=pulled,binding=provenance)
        old_unit_cache[key]=out
        return out
    def choose(n,k):
        result=1
        for i in range(1,k+1):result=result*(n-i+1)//i
        return result
    u,v=rho["u"],rho["v"]
    unit_u=parent_unit("cadcf741678f3892c24068e3ea01a919e959e3b8",
             "one-base-edge-zero-C40 entire general 311; invert the B base edge",
             u,dict(edge="B",opposite="C",u=u,v=v,rawp=rho["p"]),low)
    w=unit_u["witness"]
    lam=f["lambda_g"]
    li=frame["primitiveUnits"]["lambda_g"]
    axis=(one,li,li**2,one,one)
    A=f["A"]
    gram=frame["actualGram"]
    scaled_gram=tuple(tuple(w*axis[i]*axis[j]*gram[i][j] for j in range(5))
                      for i in range(5))
    shift5=[[expr(choose(j,k))*A**(j-k) if j>=k else zero for j in range(6)]
            for k in range(6)]
    shifted=[tuple(ordinary["sumx"](shift5[k][j]*frame["actualQuery"][j][i]
                          for j in range(k,6)) for i in range(5)) for k in range(6)]
    Q=tuple(tuple(w*axis[i]*shifted[k][i] for i in range(5)) for k in range(6))
    tracing=dict(a=frame["physicalTrace"]["a"],b=f["b"],c=f["c"],kappa=lam**2*f["kappa"])
    mod=models["frobenius_model"](tracing,scaled_gram,zero,one,"actual-u-and-lambda-before-p")
    pco=models["P_coefficients"](mod,Q)
    nco=models["N_coefficients"](mod,Q)
    scaled_rows=tuple(pco+nco+mod["mean"]+[scaled_gram[0][2]])
    scale_record=dict(raw=frame,physicalGermParameter=lam,epsilonNewEqualsLambdaOld=True,
                    primitiveLambdaInverse=li,axis=axis,actualBaseEdge=u,
                    originalBaseEdgeWitness=w,baseEdgeError=unit_u["error"],
                    scaledGram=scaled_gram,actualShift5=shift5,
                    shiftedPhysicalQuery=shifted,scaledPhysicalQuery=Q,
                    scaledTrace=tracing,updatedD=mod["dvec"],updatedF=mod["Factual"])
    def curve_parents(degree,off,actual):
        n=degree
        matrix=[]
        output=[]
        for k in range(n+1):
            row=tuple(expr(choose(j,k))*A**(j-k) if j>=k else zero for j in range(n+1))
            h=empty()
            for j in range(k,n+1):
                h=h+basis[off+j].scale(row[j]*w**3)
            h.bind(actual[k],("true-scaled-curve",n,k),
                "translate all homogeneous coefficients and scale the actual Gram and query",
                dict(ringMap=scale_record,orderedRawRows=basis[off:off+n+1],
                     degree=n,coefficient=k,binomialRow=row,weight=w**3))
            matrix.append(row)
            output.append(h)
        return tuple(output),tuple(matrix)
    scaled_p,Sym15=curve_parents(15,0,pco)
    scaled_n,Sym10=curve_parents(10,16,nco)
    scaled_mean=[]
    for i in range(5):
        h=basis[27+i].scale(w**2*axis[i])
        h.bind(mod["mean"][i],("actual-scaled-mean",i),
               "commuting multiplication/trace under the full epsilon coordinate map",
               dict(ringMap=scale_record,rawMean=frame["model"]["mean"],
                    newMean=mod["mean"],coordinate=i,weight=w**2*axis[i],
                    rawD=frame["model"]["dvec"],rawF=frame["model"]["Factual"]))
        scaled_mean.append(h)
    scaled_pgen=basis[32].scale(w*li**2)
    scaled_pgen.bind(scaled_gram[0][2],"actual-scaled-p",
                     "actual Gram (0,2) entry",scale_record)
    scaled_basis=scaled_p+scaled_n+tuple(scaled_mean)+(scaled_pgen,)
    assert len(scaled_basis)==33
    norm15={}
    for kind,degree in (("P",3),("N",2)):
        lows=mod["low"+kind]
        # For both low P and N the Gram+query total weight is 3. The
        # first and second coefficient conditions have lambda and lambda^2
        # extra, while simple-value sources have no germ-axis factor.
        for i,suffix in enumerate(("0","1","2","B","C")):
            key=kind+suffix
            power=(0,1,2,0,0)[i]
            h=low[key].scale(w**3*li**power)
            h.bind(lows[i],("scaled-true-low",key),"same rows under germ/base scaling",
                   dict(ringMap=scale_record,rawLow=low[key],degree=degree,
                        nodeIndex=i,weight=w**3*li**power))
            norm15[key]=h
    for i,key in enumerate(("E0","E1","E2","EB","EC")):
        norm15[key]=scaled_mean[i]
    raw_low_p=dict(low,p=basis[32])
    unit_m=parent_unit("8a9c6343c202399aaa9ced157dbe74827ca84d4a",
                       "joint first mean and curvature zero, original Jp inverse of m",
                       rho["m"],dict(actualFirstMoment=rho["m"],actualCurvature=rho["p"]),
                       raw_low_p)
    mi=unit_m["witness"]
    S2=f["b"]*u**2+f["c"]*v**2
    # Explicit finite positive representatives for normalized f,z. The m
    # inverse error is retained. No geometric field or new scalar is used.
    pure_z=(2*rho["m"]**2-S2)*mi**2
    pure_f=rho["F"]*mi
    pure_xi=u*mi
    pure_eta=v*mi
    pure_r=one-pure_z
    pure_base=dict(physicalM=rho["m"],physicalF=rho["F"],mPayment=unit_m,
                   z=pure_z,f=pure_f,r=pure_r,xi=pure_xi,eta=pure_eta,
                   rawSecondMoment=S2,physicalKappa=f["kappa"],
                   uNormalization=scale_record,allNormalizedParentRows=norm15)
    unit_r=parent_unit("89d6f9d2843039bef675c99b21471d79f34e57ab",
            "entire p0 old 1-z support in (4), with raw-scale formula in section 10",
            pure_r,pure_base,raw_low_p)
    pure_e=(pure_z-2*pure_f)*unit_r["witness"]/2
    unit_r_record=dict(physicalPureBase=pure_base,pure_e=pure_e,rPayment=unit_r)
    result=dict(raw=physical,scale=scale_record,scaledActualRows=scaled_rows,
                scaledBasis=scaled_basis,scaledLow=norm15,scaledModel=mod,
                pure_z=pure_z,pure_e=pure_e,pure_f=pure_f,
                physicalXi=pure_xi,physicalEta=pure_eta,
                trueSigma=frame["primitiveUnits"]["omega"],
                normalizedSigma=w*frame["primitiveUnits"]["omega"],
                actualG=w*frame["primitiveUnits"]["omega"]*f["gamma"]**2,
                uPayment=unit_u,mPayment=unit_m,rPayment=unit_r,
                originalOperands=original_operands,pureFrame=unit_r_record,
                Sym15=Sym15,Sym10=Sym10,originalSources=raw_sources)
    remember("ALL_ORIGINAL_SCALE_AND_CURVE_PARENT_IMAGES",result)
    return dict(data=result,parent_unit=parent_unit,pull=pull,empty=empty)

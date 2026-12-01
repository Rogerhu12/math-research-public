# Pay the unnormalised true low source at every one of the 15 native labels
# before forming the position equation. Both F and D change with the Gram.
def make_native_low_frame(runtime,ordinary,models,scales,scope,values,named,targets,traced,chart):
    zero,one=ordinary["zero"],ordinary["one"]
    sm,C=ordinary["sumx"],ordinary["Certificate"]
    E=scope.E;rows,labels=scope.idem_error.generators,scope.idem_error.labels
    ph=scales["data"]["raw"];fr=ph["frame"];f=fr["parameters"];prim=fr["primitiveUnits"]
    def blank():return C(rows,labels)
    def sc(h):
        assert h.labels==labels[:33]
        return C(rows,labels,h.c+(zero,)*(len(labels)-33),h.value).scale(E)
    def bind(h,v,name,detail):
        h.bind(E*v,(chart,"native-low",name),"ordinary physical row transformation",detail)
        return h
    st=dict(physicalAndModelRows=rows,labels=labels,zeroCertificate=blank)
    pair_ops=make_25_physical_differences(runtime,ordinary,models,st,chart)
    P,pair=pair_ops["Pair"],pair_ops["pair"]
    right=targets["right"];g=right["rows"];edge=targets["edgePayment"];we=edge["witness"]
    perm=targets["geometry"]["permutation"];axes=targets["geometry"]["axis"]
    a=right["parameters"];G=a["G"];kap=a["kappa"]
    ki=prim["lambda_g"]**2*prim["kappa"]
    tr={key:P(named[key].raw,a[key],traced[key]) for key in ("a","b","c")}
    tr["kappa"]=pair(kap)
    t=named["t"].raw
    dtrue=g[1][4]-g[0][4]*g[1][3]
    coords=(kap,ki,g[1][2],g[1][3],dtrue,g[2][3],g[2][4],g[2][2],g[3][4])
    sp=make_scoped_relative_polynomials(runtime,ordinary,scope,values,coords,chart)
    L=sp["lift"];ev=sp["eval"];row=sp["row"];derive=sp["derive"];remove=sp["remove"]
    kp,kinv,q,w,delta,h,j,s,ell=sp["variables"]
    p={k:L(val) for k,val in named.items()}
    note=dict(physical=fr,fullActual=targets,trace=traced)
    ku=dict(operand=kap,witness=ki,error=bind(blank(),one-ki*kap,"primitive-kappa",note))
    sp["registerInverse"](0,1,ku)
    K=targets["selectedK"];dk=targets["translatedKernelDifference"]
    branch=targets["originalAParent"].scale(E)
    shapes=((one,zero,zero),(f["beta_g"],one,zero),(f["delta_g"],f["alpha_g"],one))
    def gram_difference(i,j):
        cf=G*sm(shapes[i][l]*shapes[j][n]*dk[l][n] for l in range(3) for n in range(3))
        return branch.scale(cf)
    table=models["canonical_rows"](dict(t=p["t"],q=q,w=w,rjet=p["t"]*w+delta,
                     hjet=h,jjet=j,s=s,ell=ell),L(0),L(1))
    data=models["frobenius_model"](dict(a=p["a"],b=p["b"],c=p["c"],kappa=kp),
                     table,L(0),L(1),(chart,"native-relative-low"))
    actual_rows=[]
    for i in range(5):
        line=[]
        for j0 in range(5):
            i1,j1=sorted((i,j0));k=(i1,j1);fee=blank()
            if k in ((0,0),(0,1),(1,1)):fee=-gram_difference(i1,j1)
            elif k==(0,2):fee=sc(ph["basis"][32]).scale(-we*axes[1]**2)
            elif k==(0,3):fee=sc(edge["error"])
            elif k==(0,4):fee=traced["t"].scale(one)
            elif k==(1,4):fee=traced["t"].scale(g[1][3])
            lhs,rhs=ev(table[i][j0]),g[i][j0]
            bind(fee,lhs-rhs,("Gram",i,j0),dict(original=note,A=branch,divided=dk,
                        curvature=ph["basis"][32],fixed=K,shapes=shapes,
                        equalNodeBihomogeneousFactor="-(X-Y)^2 Q(X,Y)"))
            line.append(P(lhs,rhs,fee))
        actual_rows.append(line)
    paired=models["frobenius_model"](tr,actual_rows,pair(0),pair(1),(chart,"both-real-low-Gram-operands"))
    actual={};raw15=dict(zip(ph["lowLabels"],ph["low15"]))
    names=("0","1","2","B","C")
    for typ,key0 in (("P","lowP"),("N","lowN"),("E","mean")):
        for i,tag in enumerate(names):
            tag0=names[perm[i]];key=typ+tag
            coef=we**(2 if typ=="E" else 3)*axes[i]
            if typ=="E":pr=ph["basis"][27+perm[i]]
            else:pr=raw15[typ+tag0]
            rp=paired[key0][i]
            actual[key]=row(data[key0][i],sc(pr).scale(coef)+rp.difference,key,
                    dict(original33=fr["original33"],nativeRow=pr,actualScale=coef,
                         relative=data[key0][i],physicalPair=rp,permutation=perm))
    Fgap=row(data["Factual"]-p["F"],paired["Factual"].difference-traced["F"],"F_s-minus-F",
             dict(realD=paired["dvec"],actualFPair=paired["Factual"],traceF=traced["F"]))
    def named_pay(key):
        v,vi=named[key],named["inverse:"+key]
        no=1-v*vi
        assert not no.finite and no.canonical.i==zero.i
        return dict(operand=v.raw,witness=vi.raw,error=bind(no.fee.scale(one),
                        one-vi.raw*v.raw,("named-unit",key),dict(value=v,inverse=vi)))
    # The actual q entry differs from G*q0 by the original A-branch row.
    q0=-K[0][3];dq=gram_difference(1,2)
    bind(dq,g[1][2]-G*q0,"physical-q",dict(physical=note,divided=dk,actualA=branch))
    inv_G=edge["operand"]*f["omega"]*prim["gamma"]**2
    wq=ki*inv_G/q0
    eg=sc(edge["error"])
    egk=eg-dq.scale(wq*kap)
    qu=dict(operand=kap*g[1][2],witness=wq,error=bind(egk,one-wq*kap*g[1][2],
               "true-kappa-q",dict(originalEdge=edge,q0=q0,A=dq,physicalKappa=ku)))
    rqpoly=kp*q-p["qstar"]*delta
    weighted=derive(p["V"]*rqpoly,((L(1)/3,actual["P1"]),(-w,actual["P0"])),
                        "direct-3059-(25)-full-P1")
    rq=remove(rqpoly,weighted,named_pay("V"),"r_q")
    wd=named["qstar"].raw*wq
    du=dict(operand=dtrue,witness=wd,error=bind(qu["error"]+rq["fee"].scale(wq),
                one-wd*dtrue,"true-delta",dict(kappaQ=qu,rq=rq,fullFirstJet=actual["P1"])))
    result=dict(algebra=sp,relative=data,paired=paired,grid=table,native15=actual,
                named=p,rq=rq,deltaUnit=du,kappaUnit=ku,trueQ=dq,qUnit=qu,
                trueG=dict(operand=G,witness=inv_G,error=bind(eg.scale(one),one-inv_G*G,"true-G",note)),
                physicalTrace=traced,fullF=Fgap,unit=named_pay,formalPoints=coords,
                physicalTargets=targets,physicalD=dtrue,scope=scope)
    runtime["remember"]("ALL_NATIVE_LOW15_WITH_ACTUAL_DELTA_BEFORE_N3",result)
    return result

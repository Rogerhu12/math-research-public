# Whole p=0: actual two-sided query and vhom differences, for each A,edge.
# Static unregistered component. y_pairs are the independently paid N/P
# recovery of both simple-node query columns, in all degrees 0..5.
def make_fixed_A_query_pairs(runtime,ordinary,models,pair_ops,targets,parameters,data,A,chart_label):
    pair,actual=pair_ops["pair"],pair_ops["actual"]
    sm,zero=ordinary["sumx"],ordinary["zero"]
    ftarget=targets["right"]
    K=targets["selectedK"]
    div=targets["translatedKernelDifference"]
    arow=targets["originalAParent"]
    G=ftarget["parameters"]["G"]
    _,(q0,s0,r0,b3)=models["fixed_K"](A)
    base=dict(parameters,q0=q0,s0=s0,r0=r0,b3=b3)
    placeholders=(pair(zero),)*6
    expanded=models["query_coefficients"](base,placeholders,placeholders,pair(zero))
    # The first three shifted true rows are K(Araw)_0 and its two germ jets.
    # Araw-A is a member of this particular chart frame. No evaluation at a
    # root of the selected residue field is used to justify an ordinary row.
    beta=parameters["beta_g"].right
    alpha=parameters["alpha_g"].right
    delta=parameters["delta_g"].right
    qout=[]
    for k in range(6):
        vector=[]
        dvals=(div[0][k],div[1][k]+beta*div[0][k],
               div[2][k]+alpha*div[1][k]+delta*div[0][k])
        for i in range(3):
            prev=expanded[k][i]
            true=ftarget["Q"][k][i]
            h=prev.difference-arow.scale(G*dvals[i])
            origin=dict(kind="true-translated-physical-query",column=k,axis=i,
                        kappaTraceSeparate=parameters["kappa"],
                        preBranch=prev,originalRight=true,wholeD=div,actualG=G,
                        originalTargetGeometry=targets["geometry"],allGerma=(beta,alpha,delta),
                        selectedK=K,AEquation=arow,ordinaryMultiplier=-G*dvals[i])
            h.bind(prev.left-true,(chart_label,"Q",k,i),
                   "two-operand germ difference and polynomial kernel divided difference",origin)
            vector.append(actual(data["Q"][k][i],true,h,origin))
        qout.append(tuple(vector))
    return tuple(qout)

def make_physical_query_pairs(runtime,ordinary,models,transport,pair_ops,targets,
                              parameters,y_pairs,p,data,A,chart_label,first_three):
    pair,actual=pair_ops["pair"],pair_ops["actual"]
    sm,zero=ordinary["sumx"],ordinary["zero"]
    ftarget=targets["right"]
    K=targets["selectedK"]
    KH=data["Kinv"]
    div=targets["translatedKernelDifference"]
    arow=targets["originalAParent"]
    yB,yC=y_pairs
    assert len(yB)==len(yC)==6
    for i in range(6):
        assert yB[i].right.i==ftarget["Q"][i][3].i
        assert yC[i].right.i==ftarget["Q"][i][4].i
    qout=tuple(tuple(first_three[i])+(yB[i],yC[i]) for i in range(6))
    cols={}
    for label,ys,physical in (("vB",yB,ftarget["vB"]),("vC",yC,ftarget["vC"])):
        output=[]
        for i in range(6):
            h=transport["zeroCertificate"]()
            for k in range(6):
                if KH[i][k]:
                    # Qtrue_k = (K(Araw) vtrue)_k. Its difference from the
                    # selected K has the same sign on both simple columns.
                    divided=sm(div[k][j]*physical[j] for j in range(6))
                    h=h+(ys[k].difference+arow.scale(divided)).scale(KH[i][k])
            left=transport["transport"]((data[label][i],))[0]["raw"]
            provenance=dict(kind="two-sided-fixed-K-inverse-on-actual-simple-query",
                 selectedK=K,actualQQInverse=KH,allSimpleQueryDifferences=ys,
                 actualPhysicalColumn=physical,dividedKernel=div,AEquation=arow,
                 allOriginalQuery=ftarget["Q"],coefficient=i,chart=targets["geometry"])
            h.bind(left-physical[i],(chart_label,label,i),
                 "K inverse times six full query differences and the original A parent",provenance)
            output.append(actual(data[label][i],physical[i],h,provenance))
        cols[label]=tuple(output)
    result=dict(Q=tuple(qout),vB=cols["vB"],vC=cols["vC"])
    runtime["remember"]("ALL_30_QUERY_AND_TWO_SIX_COORDINATE_ORDINARY_DIFFERENCES",
                        dict(chart=chart_label,result=result,foldedFiniteParameters=p,
                             paidGermParameters=parameters,allSimpleQueryParents=y_pairs))
    return result

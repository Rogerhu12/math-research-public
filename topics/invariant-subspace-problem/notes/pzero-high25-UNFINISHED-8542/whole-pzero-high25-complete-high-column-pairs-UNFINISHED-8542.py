# Ordinary high-column Hensel comparison. All physical P/N parents belong to
# the original 33 rows. Formal powers are retained before coefficient tests.
# Static, not registered. The five C coefficients have no freely chosen root.
def make_triangular_column_pairs(runtime,ordinary,models,formal,transport,pairs,
              targets,finite_parameters,data,parameters,gram,qa,first_B,first_C,
              c_head_payment,n_head_payment,chart):
    zero=ordinary["zero"]
    lift,val,diff=formal["lift"],formal["value"],formal["difference"]
    var=formal["variables"]
    raw=targets["right"]["Q"]
    assert len(var)==8 and len(first_B)==3
    point=tuple(raw[i][3] for i in (3,4,5))+tuple(raw[i][4] for i in range(1,6))
    assert tuple(x.i for x in point)==tuple(x.i for x in formal["points"])
    ff=lambda z:transport["transport"]((z,))[0]["raw"]
    pair,Pair=pairs["pair"],pairs["Pair"]
    numeric={k:lift(finite_parameters[k]) for k in ("a","b","c","kappa")}
    grow=tuple(tuple(lift(z) for z in row) for row in data["model"]["rows"])
    symbolic=models["frobenius_model"](numeric,grow,lift(0),lift(1),(chart,"formal-B-and-C"))
    geom=models["frobenius_model"](parameters,gram,pair(0),pair(1),(chart,"actual-two-operands"))
    dc=-3*finite_parameters["V"]*finite_parameters["qstar"]
    hd=finite_parameters["chi"]*finite_parameters["qstar"]*finite_parameters["delta"]**2
    assert c_head_payment["operand"].i==ff(dc).i and n_head_payment["operand"].i==ff(hd).i
    def symbolic_query(B,C):
        return [list(lift(x) for x in data["Q"][i][:3])+[B[i],C[i]] for i in range(6)]
    def paired_query(B,C):
        return [list(qa[i])+[B[i],C[i]] for i in range(6)]
    def polynomial(kind,n,B,C):
        return models[kind+"_coefficients"](symbolic,symbolic_query(B,C),n)[n]
    def true_parent(kind,n,B,C,formal_row,symbolic_B,symbolic_C,role):
        raw_pair=models[kind+"_coefficients"](geom,paired_query(B,C),n)[n]
        parent=targets["parents"][kind+str(n)]
        assert raw_pair.right.i==parent.value.i
        result=parent+raw_pair.difference
        result.bind(val(formal_row),role,
            "evaluate the finite-coefficient convolution termwise at the actual high query operands",
            dict(actualOriginalRow=parent,twoOperandRow=raw_pair,formalCoefficientRow=formal_row,
                 allBOperands=B,allCOperands=C,formalB=symbolic_B,formalC=symbolic_C,
                 finiteGram=grow,actualGram=gram,finiteF=symbolic["Factual"],
                 pairedF=geom["Factual"],physicalPoints=formal["points"]))
        return result
    def remove_head(weighted,unit,left,right,role,record):
        d=left-right
        weighted.bind(unit["operand"]*d,(role,"before-division"),
                      "full sparse coefficient difference and the physical row",record)
        positive=weighted.scale(unit["witness"])+unit["error"].scale(d)
        positive.bind(d,role,"multiply the paid head identity and keep its own unit fee",
                      dict(weighted=weighted,oldUnit=unit,headOperand=unit["operand"],detail=record))
        return Pair(left,right,positive)
    Bpaid=list(first_B)
    for j in range(3,7):
        runtime["tick"]()
        B=[lift(z) if i<j else var[i-3] for i,z in enumerate(data["YB"])]
        bp=[Bpaid[i] if i<j else pair(raw[i][3]) for i in range(6)]
        C=[lift(data["YC"][0])]+[lift(0) for i in range(5)]
        cp=[first_C]+[pair(raw[i][4]) for i in range(1,6)]
        for r in range(1,6):
            C0=list(C)
            before=polynomial("P",r,B,C0)
            recovered=(-before).paid_divide(dc,"actual_DP_T0_eC_minus3Vqstar")
            physical=list(C0)
            physical[r]=var[r+2]
            at_physical=polynomial("P",r,B,physical)
            parent=true_parent("P",r,bp,cp,at_physical,B,physical,(chart,j,"P-actual",r))
            C[r]=recovered
            at_recovered=polynomial("P",r,B,C)
            vanishes=formal["ordinaryZero"](at_recovered,(chart,j,"recovered-P",r))
            headrel=diff(at_recovered-at_physical,lift(dc)*(recovered-physical[r]),
                        (chart,j,"entire-affine-C-head",r))
            h=vanishes-parent-headrel
            cp[r]=remove_head(h,c_head_payment,val(recovered),raw[r][4],
                  (chart,j,"physical-C",r),
                  dict(previous=C0,first=B,physicalC=physical[r],recovered=recovered,
                       atPhysical=at_physical,atRecovered=at_recovered,
                       recoveredEquation=vanishes,actualTrueP=parent,completeHeadFee=headrel))
        if j==6:
            final_c=[first_C]
            for r in range(1,6):
                equality=diff(lift(data["YC"][r]),C[r],(chart,"same-original-C-recurrence",r))
                h=equality+cp[r].difference
                z=ff(data["YC"][r])
                detail=dict(final=C[r],actual=data["YC"][r],paid=cp[r],coefficientEquality=equality)
                h.bind(z-raw[r][4],(chart,"final-C",r),
                       "actual input recurrence and ordinary five-step physical comparison",detail)
                final_c.append(pairs["actual"](data["YC"][r],raw[r][4],h,detail))
            result=(tuple(Bpaid),tuple(final_c))
            runtime["remember"]("ORDINARY_COMPLETE_TWO_HIGH_QUERY_COLUMN_RETURNS",dict(
                  chart=chart,result=result,actual33=targets["geometry"],Chead=c_head_payment,
                  Nhead=n_head_payment,formalPoints=formal["points"]))
            return result
        n=j+2
        N=polynomial("N",n,B,C)
        parent=true_parent("N",n,bp,cp,N,B,C,(chart,j,"N-actual",n))
        restored=lift(data["YB"][j])
        headrel=diff(N,lift(hd)*(B[j]-restored),(chart,j,"complete-N-affine-head",n))
        z=ff(data["YB"][j])
        paid=remove_head(headrel-parent,n_head_payment,z,raw[j][3],(chart,"finite-B-high",j),
                 dict(currentDegree=j,entireN=N,originalN=parent,headRelation=headrel,
                      actualB=B[j],recovered=restored,fullC=C,physicalComparison=cp,
                      actualF=symbolic["Factual"],actualD=symbolic["dvec"]))
        Bpaid.append(pairs["actual"](data["YB"][j],raw[j][3],paid.difference,
                  dict(kind="ordinary high N and lower P",degree=j,completeParent=paid)))
    raise AssertionError("unreachable high-column stage")

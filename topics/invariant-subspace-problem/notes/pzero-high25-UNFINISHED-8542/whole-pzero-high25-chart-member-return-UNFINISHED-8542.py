# Whole p=0, full 25: finite S^60 member to positive chart identity.
# Static unexecuted component. The resulting ordinary frame still contains
# the chart-model generators. It is not a whole residual field closure.

def make_chart_member_return(runtime,ordinary,kernel,transport,payments):
    expr=ordinary["expr"]
    zero,one=ordinary["zero"],ordinary["one"]
    rows,labels=transport["physicalAndModelRows"],transport["labels"]
    poly=transport["ordinaryPolynomial"]
    model=transport["modelCertificate"]
    zero_certificate=transport["zeroCertificate"]
    tick,remember=runtime["tick"],runtime["remember"]

    def chart_member(scan,description,source_return):
        assert scan["member"] and scan["finiteMembership"] is not None
        membership=scan["finiteMembership"]
        support=scan["finiteSupports"]
        images=transport["transport"](scan["allSources"])
        assert len(images)==25
        converted=[]
        result=model(membership["allModelTags"])
        for i,(f,image,coef,num) in enumerate(zip(scan["allSources"],images,
                    membership["lifted25Coefficients"],membership["lifted25Numerators"])):
            tick()
            raw_source,source_details=source_return(
                index=i,name=scan["ordered25Labels"][i],actual=image["raw"],
                rows=rows,labels=labels,description=description)
            assert raw_source.labels==labels
            assert tuple(x.i for x in raw_source.generators)==tuple(x.i for x in rows)
            assert raw_source.value.i==image["raw"].i
            assert kernel.lift(f.n)==num and image["n"]==num
            numerator=raw_source.scale(image["den"])-image["error"]
            numerator.bind(image["num"],(scan["chart"],i),"denominator times source less full error",
                           dict(physicalSource=raw_source,actualFraction=image,
                                originalSourceMap=source_details))
            result=result+numerator.scale(poly(coef))
            converted.append(dict(index=i,coefficient=coef,finiteNumerator=num,
                                  physicalSource=raw_source,fraction=image,
                                  numeratorReturn=numerator,sourceParentMap=source_details))
        field_target=poly(membership["targetLift"])
        result.bind(field_target,(scan["chart"],"unscaled"),"complete field column identity",
                    dict(finiteMembership=membership,all25SourceReturns=converted))
        records=support["literalOperands"]
        entries=support["entries"]
        values=[]
        den_factors=[]
        physical_factors=[]
        for rec in records:
            tick()
            assert rec["index"]==len(values)
            can=poly(rec["canonical"])
            if rec["kind"]=="factor":
                k=rec["origin"]
                if k==("chart-projector",):
                    raw=one
                    one_cp=kernel.field_model**0
                    _,tags,projector=kernel.normal_return(one_cp-rec["canonical"],
                            (scan["chart"],"unit-projector-fee"),kernel.ring.zero)
                    error=model(tags)
                    paid=payments["power"](entries[0]["ordinaryPayment"],0)
                    operand=dict(unitChartProjector=projector)
                else:
                    assert k[0]=="fixed-entry"
                    row=entries[k[1]]
                    if row["scope"]=="positive-clearing":
                        raw=row["physicalOperand"]
                        paid=row["ordinaryPayment"]
                        assert raw.i==paid["operand"].i==can.i
                        error=zero_certificate()
                        den_factors.append(raw)
                    else:
                        dpay=row["actualPositiveClearing"]
                        opay=row["physicalPayment"]
                        raw=dpay["operand"]*opay["operand"]
                        paid=payments["multiply"](dpay,opay)
                        assert raw.i==paid["operand"].i
                        assert row["ordinaryPayment"]["operand"].i==can.i
                        error=row["completeFractionError"]
                        den_factors.append(dpay["operand"])
                        physical_factors.append(opay["operand"])
                    operand=dict(supportEntry=row)
            elif rec["kind"]=="multiply":
                a,b=values[rec["left"]],values[rec["right"]]
                raw=a["raw"]*b["raw"]
                paid=payments["multiply"](a["paid"],b["paid"])
                # raw_a*raw_b - L(ab) =
                # (raw_a-L(a))*raw_b + L(a)*(raw_b-L(b)) + L(a)L(b)-L(ab).
                error=(a["error"].scale(b["raw"])+b["error"].scale(a["canonical"])
                       +model(rec["completeOrdinaryTags"]))
                operand=dict(left=rec["left"],right=rec["right"],
                             exactMultiplication=rec["actualProductReturn"])
            else:
                raise ValueError(rec["kind"])
            assert raw.i==paid["operand"].i
            error.bind(raw-can,(scan["chart"],rec["index"]),"complete support monomial lift",
                       dict(operation=rec,actualOperands=operand))
            values.append(dict(raw=raw,canonical=can,paid=paid,error=error))
        last=values[support["targetIndex"]]
        assert last["canonical"].i==field_target.i
        assert len(physical_factors)+25==len(entries)
        U0=ordinary["productx"](den_factors)
        Sraw=ordinary["productx"](physical_factors)
        multiplier=U0**60
        T=multiplier*Sraw**60
        total=result+last["error"]
        order=dict(basePositiveDenominators=tuple(den_factors),
                   actualPhysicalSupports=tuple(physical_factors),
                   fixedPower=60,allMonomialNodes=records,allLifts=values,
                   orderedAlgebraicProduct=last["raw"],commutativeProduct=T)
        total.bind(T,(scan["chart"],"positive"),"same ordered factors regrouped",
                   dict(fieldTarget=result,supportFee=last["error"],positiveOrder=order))
        witness=last["paid"]["witness"]
        raw_payment=last["paid"]["error"]
        # The regrouped T and the raw product have identical ordered
        # factor multiplicities; no chart unit has been promoted to the base.
        error=raw_payment.scale(one)
        error.bind(one-witness*T,(scan["chart"],"all-positive-payment"),
                   "same positive factors in polynomial-ring multiplication",
                   dict(actualPaidProduct=last["paid"],order=order))
        normalized=total.scale(witness)+error
        normalized.bind(one,(scan["chart"],"chart-unit"),
                "ordinary paid positive identity in this chart only",
                dict(positive=total,witness=witness,paidError=error,order=order))
        ret=dict(chart=scan["chart"],Sraw=Sraw,multiplier=multiplier,
                 positiveTarget=T,originalAndModelPositive=total,
                 witness=witness,inverseError=error,localChartUnit=normalized,
                 ordinaryPhysicalAndModelRows=rows,all25=converted,
                 targetConstruction=order,fieldCompositionStillRequired=True)
        remember("ACTUAL_FIXED_POWER_CHART_TO_PHYSICAL_AND_MODEL_ROWS",ret)
        return ret

    return dict(chart_member=chart_member)

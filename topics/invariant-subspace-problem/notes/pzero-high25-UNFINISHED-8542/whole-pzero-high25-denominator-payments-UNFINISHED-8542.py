# Whole p=0 positive denominator payments in one selected residual chart.
# Static unfinished component. A payment denotes 1-w*x in the supplied
# 33-plus-model generator list. It never turns a residue-only inverse into a
# physical unit. Every field and projection fee is present in that list.

def make_denominator_payments(runtime, ordinary, kernel, transport, lookup_record, label):
    remember,tick=runtime["remember"],runtime["tick"]
    zero,one,expr=ordinary["zero"],ordinary["one"],ordinary["expr"]
    poly=transport["ordinaryPolynomial"]
    model=transport["modelCertificate"]
    values=transport["memory"]
    rows,labels=transport["physicalAndModelRows"],transport["labels"]
    ring=kernel.ring
    paid={}

    def unit(x,w,error,rule,operands):
        x,w=expr(x),expr(w)
        assert error.labels==labels
        assert tuple(g.i for g in error.generators)==tuple(g.i for g in rows)
        record=dict(operand=x,witness=w,error=error,rule=rule,allOperands=operands)
        error.bind(one-w*x,(label,rule),rule,operands)
        remember("ACTUAL_ORDINARY_UNIT_WITH_COMPLETE_MODEL_FEES",record)
        return record

    def given(x,w,error,origin):
        assert error.value.i==(one-expr(w)*expr(x)).i
        return unit(x,w,error,"supplied-physical-payment",origin)

    def multiply(a,b):
        x,w=a["operand"]*b["operand"],a["witness"]*b["witness"]
        error=a["error"]+b["error"].scale(a["witness"]*a["operand"])
        return unit(x,w,error,"product-of-two-paid-operands",dict(left=a,right=b))

    def power(a,k):
        assert isinstance(k,int) and k>=0
        product=a["operand"]*a["witness"]
        geometric=ordinary["sumx"](product**j for j in range(k))
        return unit(a["operand"]**k,a["witness"]**k,a["error"].scale(geometric),
                    "power-of-paid-operand",dict(parent=a,exponent=k,sum=geometric))

    def replace_by_difference(a,x,difference,origin):
        # difference is old_operand-new_operand. The witness is unchanged.
        return unit(x,a["witness"],a["error"]+difference.scale(a["witness"]),
                    "transport-paid-operand-by-ordinary-difference",
                    dict(old=a,newOperand=x,ordinaryDifference=difference,origin=origin))

    def numerator_payment(value,denominator,raw_payment):
        assert denominator["operand"].i==value["den"].i
        assert raw_payment["operand"].i==value["raw"].i
        product=multiply(denominator,raw_payment)
        # Den*raw-N is the complete, un-reversed finite fraction error.
        assert value["error"].value.i==(value["den"]*value["raw"]-value["num"]).i
        return replace_by_difference(product,value["num"],value["error"],
                                     dict(kind="paid-positive-numerator",fraction=value))

    def coefficient_unit(value,inverse):
        cp,cq=kernel.lift(value),kernel.lift(inverse)
        assert value*inverse==ring.field.one
        # Field Bezout is retained in the arithmetic module. Verify its exact
        # image in this projector/model frame independently of coefficient gcd.
        p=kernel.ring.field
        assert value.field is p and inverse.field is p
        one_cp=kernel.field_model**0
        _,tags,normal=kernel.normal_return(one_cp-cp*cq,
                  (label,"coefficient-factor-unit"),ring.zero)
        return unit(poly(cp),poly(cq),model(tags),"coefficient-field-unit",
                    dict(value=value,inverse=inverse,modelReturn=normal))

    def parents(kind,rec):
        if kind=="FINITE_FRACTION_LEAF": return ()
        if "parent" in rec: return (rec["parent"],)
        return (rec["left"],rec["right"])

    def process(ix):
        tick()
        value=values[ix]
        kind,rec=lookup_record(ix)
        origin=value["binding"]
        if kind=="FINITE_FRACTION_LEAF":
            # All present named and rational leaves have denominator the unit
            # of their chart, whose lift can be a proper ambient idempotent.
            assert rec["inputDenominator"] is None
            assert value["finiteD"]==ring.one
            one_cp=kernel.field_model**0
            _,tags,normal=kernel.normal_return(one_cp-value["d"],
                      (label,ix,"leaf-denominator-projector"),ring.zero)
            return unit(value["den"],one,model(tags),"chart-identity-denominator",
                        dict(fraction=value,modelReturn=normal))
        ancestors=parents(kind,rec)
        a=paid[ancestors[0]]
        if kind=="FINITE_FRACTION_NEGATE":
            pre=a
        elif kind in ("FINITE_FRACTION_ADD","FINITE_FRACTION_MULTIPLY"):
            pre=multiply(a,paid[ancestors[1]])
        elif kind=="FINITE_FRACTION_POWER":
            pre=power(a,rec["exponent"])
        elif kind=="FINITE_FRACTION_COEFFICIENT_SCALE":
            beta=coefficient_unit(rec["inverse"],rec["scalar"])
            pre=multiply(a,beta)
        elif kind=="FINITE_FRACTION_PAID_DIVISION":
            b=values[ancestors[1]]
            # Transport stores the opposite sign rb*inverse-1. Preserve both
            # the actual upstream witness and its complete coefficient vector.
            w=origin["actualInverse"]
            assert origin["actualDenominatorOperand"].i==b["raw"].i
            supplied=unit(b["raw"],w,-origin["unitError"],
                          "actual-paid-division-operand",
                          dict(ordinaryPayment=origin["completePayment"],
                               completePhysicalError=origin["unitError"]))
            pre=multiply(a,numerator_payment(b,paid[ancestors[1]],supplied))
        else:
            raise ValueError(kind)
        normal=origin["denominatorReturn"]
        assert normal["actualInput"]==origin["unreducedDenominator"]
        assert normal["actualRemainder"]==value["d"]
        tags=normal["allOrdinaryModelTags"]
        difference=model(tags)
        return replace_by_difference(pre,value["den"],difference,
                    dict(fractionNode=ix,sourceOperation=kind,
                         unreducedProduct=origin["unreducedDenominator"],
                         sameLiftedProductExpandedFrom=pre,actualModelReturn=normal))

    def denominator(fraction):
        ix=fraction.node
        assert fraction.ring is ring and ix in values
        stack=[(ix,False)]
        while stack:
            j,finish=stack.pop()
            if j in paid:
                continue
            if finish:
                paid[j]=process(j)
            else:
                kind,rec=lookup_record(j)
                stack.append((j,True))
                stack.extend((p,False) for p in reversed(parents(kind,rec)) if p not in paid)
        return paid[ix]

    def named_numerator(fraction,raw_unit):
        d=denominator(fraction)
        v=values[fraction.node]
        return numerator_payment(v,d,raw_unit)

    return dict(denominator=denominator,namedNumerator=named_numerator,
                multiply=multiply,power=power,given=given,cache=paid)

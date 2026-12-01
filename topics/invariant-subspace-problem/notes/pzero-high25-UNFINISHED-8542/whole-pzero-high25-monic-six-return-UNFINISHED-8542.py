# Whole p=0: positive descent of a six-degree position tower on a scoped
# lower algebra. All lower quotient fees precede the new position equation.
# Static component, no executable entry.

def attach_true_position_tower(runtime,ordinary,lower,child,substitution,actual_RA):
    one,zero,expr=ordinary["one"],ordinary["zero"],ordinary["expr"]
    K=lower.kernel
    physical=substitution["selection"]
    evaluate=substitution["evaluate"]
    E=lower.E
    j=physical["evaluationPoint"]
    x=physical["physicalReciprocalPosition"]
    Z=physical["substitutedZ"]
    iv=physical["evaluationWitness"]
    actual_x=physical["physicalRA"]
    assert actual_RA.value.i==(E*actual_x).i
    top=child.monic[-1]
    assert child.ring.parent is K.ring and top["variable"]=="position_Z"
    assert top["degree"]==6
    # The selected values may have been included in the position tower.
    # Lift the lower ring values from the position-constant coefficients.
    def lower_value(value):
        if hasattr(value,"ring") and value.ring is child.ring:
            assert len(value.coefficients)==6 and not any(value.coefficients[1:])
            return value.coefficients[0]
        return K.ring.coerce(value)
    coeff=[K.lift(lower_value(a)) for a in physical["finiteCoefficients"]]
    p1=K.field_model**0;p0=p1-p1
    eval_cp=sum((v*j**i for i,v in enumerate(coeff)),p0)
    inv_cp=K.lift(lower_value(physical["finiteInverseEvaluation"]))
    unit=lower.ordinary_zero(p1-eval_cp*inv_cp,(child.label,"lower-evaluation-unit"))
    unit.bind(E*(one-physical["physicalEvaluation"]*iv),(child.label,"paid-evaluation"),
              "fixed polynomial evaluation in the lower chart",
              dict(lowerScope=lower.origin,numerators=coeff,actualIndex=j,
                   lowerEvaluation=eval_cp,lowerWitness=inv_cp,fullReturn=unit.value))
    inverse_position=unit+actual_RA.scale(iv)
    inverse_position.bind(E*(one-(x-j)*Z),(child.label,"paid-inverse-x-minus-j"),
        "Z=-D_j R(x)*iv and R(x)-R(j)=(x-j)D_jR(x)",
        dict(selection=physical,scopedRA=actual_RA,scopedEvaluationUnit=unit))
    hc=[p0 for _ in range(7)]
    geom=zero
    from_math=physical["polynomialCoefficients"]
    for i,a in enumerate(coeff):
        choose=1
        for k in range(i+1):
            hc[6-k]=hc[6-k]+a*choose*j**(i-k)
            if k<i:choose=choose*(i-k)//(k+1)
        geom=geom+from_math[i]*Z**(6-i)*ordinary["sumx"](
             (one+j*Z)**(i-1-k)*(x*Z)**k for k in range(i))
    H=ordinary["sumx"](from_math[i]*Z**(6-i)*(one+j*Z)**i for i in range(7))
    positive=actual_RA.scale(Z**6)+inverse_position.scale(geom)
    positive.bind(E*H,(child.label,"complete-binary-RA"),
                  "power difference in 1+j*Z and x*Z",
                  dict(scopedActualRA=actual_RA,scopedPositionFee=inverse_position,
                       actualMixedPowers=geom,actualBinaryPolynomial=H,selection=physical))
    actual_monic=list(top["lowerLifts"])+[p1]
    fees=[]
    result=positive.scale(iv)
    for k,(ck,hk) in enumerate(zip(actual_monic,hc)):
        # Even at degree 6 do this division: 1-iv*R(j) has an actual
        # lower model/phi error. The new position row cannot be used here.
        q=ck-inv_cp*hk
        fee=lower.ordinary_zero(q,(child.label,"lower-only-monic-coefficient",k))
        fees.append(fee)
        result=result+fee.scale(Z**k)
    cost=E*evaluate(top["polynomial"])
    result.bind(cost,(child.label,"entire-physical-monic-6"),
        "seven positive lower-chart coefficient equations and normalized binary RA",
        dict(E=E,selection=physical,allLowerFees=fees,rawBinaryCoefficients=hc,
             actualMonicCoefficients=actual_monic,actualUnitInverse=unit,
             ordinaryBinaryRelation=positive,model=top))
    runtime["remember"]("SCOPED_SIX_POSITION_DIRECT_ORIGINAL_ORDINARY_RETURN",
              dict(physicalSelection=physical,allLowerFees=fees,
                   trueN3N4Parent=actual_RA,positionOrigin=inverse_position,
                   ordinaryMonic=result))
    upper=lower.tower(child,result)
    upper.origin.update(actualPositionPayment=inverse_position,evaluationUnit=unit,
                        originalRA=actual_RA,allLowerCoefficientFees=fees)
    return upper

# Whole p=0 exact physical substitution of QQ[position_Z,xi,e,z].
# Static source component; no execution. All chart errors remain explicit.
# In particular xi is the original quadratic-tower generator, even in a
# ThetaC chart whose *displayed* physical B/C names have been exchanged.

def make_physical_model_substitution(runtime,ordinary,kernel,scales,context,A,j):
    expr,zero,one=ordinary["expr"],ordinary["zero"],ordinary["one"]
    remember,tick=runtime["remember"],runtime["tick"]
    base=scales["data"]
    f=base["raw"]["frame"]["parameters"]
    physical_x=f["y"] if context.swapped else f["x"]
    pure_z,pure_e,raw_xi=base["pure_z"],base["pure_e"],base["physicalXi"]
    lower_vars=(None,raw_xi,pure_e,pure_z)
    cache,lower_cache={},{}
    def horner(items,axis,images):
        if not items: return zero
        if axis==4:
            assert len(items)==1
            return expr(items[0][1])
        groups={}
        for powers,coefficient in items:
            k=int(powers[axis])
            groups.setdefault(k,[]).append((powers,coefficient))
        maximum=max(groups)
        if maximum==0:
            return horner(groups[0],axis+1,images)
        assert images[axis] is not None
        # The z-only case uses precisely the same Horner order as the
        # final original-factor CRT module's evaluate_z.
        out=zero
        for k in range(maximum,-1,-1):
            out=out*images[axis]+horner(groups.get(k,[]),axis+1,images)
        return out
    def evaluate(polynomial,images,bank,scope):
        key=id(polynomial)
        if key in bank:
            previous,answer=bank[key]
            assert previous is polynomial
            return answer
        tick()
        terms=tuple(polynomial.to_dict().items())
        answer=horner(terms,0,images)
        bank[key]=(polynomial,answer)
        remember("LITERAL_PHYSICAL_MODEL_POLYNOMIAL_SUBSTITUTION",
            dict(chart=context.label,scope=scope,actualPolynomial=polynomial,
                 fourOrderedImages=images,physicalResult=answer))
        return answer
    def lower(polynomial):
        return evaluate(polynomial,lower_vars,lower_cache,"lower-e-xi-z")
    raw_coefficients=tuple(context.get("RAcoef:"+str(i)) for i in range(7))
    coefficients=tuple(lower(kernel.lift(v)) for v in raw_coefficients)
    inverse=lower(kernel.lift(context.inv("RAevaluation")))
    evaluation=ordinary["sumx"](a*expr(j)**i for i,a in enumerate(coefficients))
    at_x=ordinary["sumx"](a*physical_x**i for i,a in enumerate(coefficients))
    divided=zero
    for i,a in enumerate(coefficients):
        divided=divided+a*ordinary["sumx"](
            physical_x**(i-1-v)*expr(j)**v for v in range(i))
    Z=-divided*inverse
    images=(Z,raw_xi,pure_e,pure_z)
    def full(polynomial):
        return evaluate(polynomial,images,cache,"full-position-e-xi-z")
    selection=dict(context=context.label,A=A,evaluationPoint=j,
        thetaSwapped=context.swapped,physicalReciprocalPosition=physical_x,
        originalTowerXi=raw_xi,currentDisplayedXi=lower(kernel.lift(context.get("xi"))),
        pure_z=pure_z,pure_e=pure_e,originalA=f["A"],branchEquation=f["A"]-A,
        coefficientField=kernel.field.field_id,
        polynomialCoefficients=coefficients,finiteCoefficients=raw_coefficients,
        finiteEvaluation=context.get("RAevaluation"),physicalEvaluation=evaluation,
        finiteInverseEvaluation=context.inv("RAevaluation"),
        evaluationWitness=inverse,physicalRA=at_x,ordinaryDividedDifference=divided,
        substitutedZ=Z,startModelRows=kernel.generators,
        fourPhysicalImages=images)
    def position_relations(eval_unit,actual_R,leading_return):
        # The boundary belongs to the selected lower chart. It must come
        # from the actual split/inverse and N3/N4 parents for this same frame.
        assert eval_unit.value.i==(one-evaluation*inverse).i
        assert actual_R.value.i==at_x.i
        assert eval_unit.labels==actual_R.labels
        difference=eval_unit+actual_R.scale(inverse)
        difference.bind(one-(physical_x-j)*Z,(context.label,"inverse-x-minus-j"),
            "geometric difference of R at two arguments",
            dict(actualOperands=selection,chartEvaluationUnit=eval_unit,
                 actualPhysicalRA=actual_R,coefficientDifference=divided))
        geom=zero
        for i,a in enumerate(coefficients):
            mixed=ordinary["sumx"]((one+j*Z)**(i-1-v)*(physical_x*Z)**v for v in range(i))
            geom=geom+a*Z**(6-i)*mixed
        homogenized=ordinary["sumx"](a*Z**(6-i)*(one+j*Z)**i
                                    for i,a in enumerate(coefficients))
        raw_h=actual_R.scale(Z**6)+difference.scale(geom)
        raw_h.bind(homogenized,(context.label,"full-six-homogenization"),
            "difference of the i-th powers of 1+jZ and physical_x Z",
            dict(actualRA=actual_R,reciprocalRelation=difference,
                 dividedDifference=geom,allOperands=selection))
        top=kernel.monic[-1]
        assert top["variable"]=="position_Z"
        monic_value=full(top["polynomial"])
        # This supplied leading fee is obtained coefficient-by-coefficient
        # in the LOWER kernel, before the new six-degree row is introduced.
        fee=leading_return(top,monic_value,homogenized,inverse)
        assert fee.value.i==(monic_value-inverse*homogenized).i
        result=raw_h.scale(inverse)+fee
        result.bind(monic_value,(context.label,"monic-six-to-original"),
            "lower-model coefficients and actual positive position relation",
            dict(lowerLeadingAndPhiFee=fee,fullSix=raw_h,paidEvaluation=inverse,
                 originalModel=top,allOperands=selection))
        return dict(reciprocal=difference,homogenized=raw_h,monic=result)
    remember("ACTUAL_FOUR_PHYSICAL_IMAGES_AND_POSITION_CHART",selection)
    return dict(evaluate=full,evaluate_lower=lower,images=images,selection=selection,
                position_relations=position_relations)

# Whole p=0 full original multiplicities: positive targets and ordinary CRT.
# UNREGISTERED STATIC COMPONENT. It takes only completed original-33+phi
# identities, all chart/scope fees already composed. The caller must not pass
# a component or a partial field result as a completed field identity.

def make_original_factor_return(runtime, arithmetic, ordinary, generators, labels, physical_z):
    C, expr = ordinary["Certificate"], ordinary["expr"]
    zero, one = ordinary["zero"], ordinary["one"]
    remember, tick = runtime["remember"], runtime["tick"]
    generators, labels = tuple(expr(x) for x in generators), tuple(labels)
    assert labels == tuple(["P"+str(i) for i in range(16)] +
        ["N"+str(i) for i in range(11)] + ["E0","E1","E2","EB","EC","p"])
    assert len(generators)==33
    physical_z=expr(physical_z)

    def zpoly(q):
        result=zero
        for i in reversed(range(int(q.degree())+1)):
            result=result*physical_z+expr(q[i])
        return result

    def extend(poly):
        return generators+(zpoly(poly),), labels+("actual-z-factor",)

    def frame(certificate, expected_generators, expected_labels):
        assert isinstance(certificate,C)
        assert certificate.labels==expected_labels
        assert tuple(x.i for x in certificate.generators)==tuple(x.i for x in expected_generators)

    def actual_target(certificate, target):
        assert certificate.value.i==expr(target).i

    def geometric(left, right, e):
        assert isinstance(e,int) and e>=1
        total=zero
        for j in range(e):
            total=total+left**(e-1-j)*right**j
        return total

    def thick_return(phi, exponent, residual, Sraw, multiplier, inverse_witness,
                     inverse_error, complete_field_composition, support_payment):
        tick()
        e=int(exponent)
        assert phi and e==exponent and e>=1
        base_rows,base_labels=extend(phi)
        thick_rows,thick_labels=extend(phi**e)
        for c in (residual,inverse_error):
            frame(c,base_rows,base_labels)
        Sraw,U,W=expr(Sraw),expr(multiplier),expr(inverse_witness)
        target=U*Sraw**60
        actual_target(residual,target)
        # The sign convention of this payment is 1-W*T. It may itself have
        # phi cost. Residual chart payments must already cover the entire
        # field before they can be submitted to this function.
        actual_target(inverse_error,one-W*target)
        assert complete_field_composition is not None and support_payment is not None
        B=residual.c[-1]
        phi_value=base_rows[-1]
        powered_factor=phi**e
        rhs=B*phi_value
        positive_sum=geometric(target,rhs,e)
        positive_coefficients=tuple(c*positive_sum for c in residual.c[:-1])+(B**e,)
        positive=C(thick_rows,thick_labels,positive_coefficients)
        positive.bind(U**e*Sraw**(60*e),("positive-original-thick",e),
            "difference of two e-th powers and positive support monomial identity",
            dict(phi=phi,originalExponent=e,physicalZ=physical_z,
                 fullField=complete_field_composition,residual=residual,actualT=target,
                 support=Sraw,multiplier=U,factorPower=powered_factor,
                 actualDifferenceSum=positive_sum,expectedPhiCoefficient=B**e,
                 targetBeforeMonomialIdentification=target**e,
                 repeatedPhiEvaluation=phi_value**e,ordinaryThickGenerator=thick_rows[-1]))

        normalized=residual.scale(W)+inverse_error
        normalized.bind(one,("normalize-residual",e),
            "W*T plus 1-W*T including both phi coefficients",
            dict(residual=residual,W=W,T=target,inverseError=inverse_error,
                 supportPayment=support_payment,completeField=complete_field_composition))
        coefficient=normalized.c[-1]
        correction=geometric(one,coefficient*phi_value,e)
        unit=C(thick_rows,thick_labels,
               tuple(c*correction for c in normalized.c[:-1])+(coefficient**e,))
        unit.bind(one,("unit-original-thick",e),"difference of two e-th powers",
            dict(normalizedOriginal33PlusPhi=normalized,phi=phi,physicalZ=physical_z,
                 fullField=complete_field_composition,originalExponent=e,
                 coefficient=coefficient,correction=correction,
                 actualOriginalThickGenerator=thick_rows[-1],
                 originalSupportPositiveReturn=positive))
        result=dict(phi=phi,exponent=e,poweredFactor=powered_factor,
                    residual=normalized,positive=positive,unit=unit,
                    completeField=complete_field_composition,supportPayment=support_payment)
        remember("COMPLETE_ONE_ORIGINAL_PHI_POWER_RETURN",result)
        return result

    def factor_product(fs):
        product=arithmetic["UP1"]
        for f in fs:
            product=product*f
        return product

    def complete_product(R,content,original_pairs,fields,original_R_certificate):
        # One entry per original irreducible factor, preserving exponent and
        # order. Missing results are errors and can never become a closure.
        tick()
        assert content and len(fields)==len(original_pairs)
        frame(original_R_certificate,generators,labels)
        actual_target(original_R_certificate,zpoly(R))
        closed,unclosed=[],[]
        for i,((phi,e),part) in enumerate(zip(original_pairs,fields)):
            assert part["index"]==i and part["phi"]==phi and part["exponent"]==e
            assert part["status"] in ("completed-closed","completed-open")
            if part["status"]=="completed-closed":
                outcome=part["wholeOriginalPower"]
                assert outcome["phi"]==phi and outcome["exponent"]==e
                assert outcome["poweredFactor"]==phi**e
                rs,ls=extend(phi**e)
                frame(outcome["unit"],rs,ls)
                actual_target(outcome["unit"],one)
                closed.append((i,phi**e,outcome))
            else:
                assert part["completeOpenComponentRecord"] is not None
                unclosed.append((i,phi**e,part["completeOpenComponentRecord"]))
        Fclosed=factor_product(f for _,f,_ in closed)
        Fopen=factor_product(f for _,f,_ in unclosed)
        assert content*Fclosed*Fopen==R
        crt=[]
        ordinary_tags=[zero for _ in generators]
        total=arithmetic["UP0"]
        product_coefficient=zero
        # Ei=ai*(Fclosed/fi). Sum Ei-1=q*Fclosed; consequently the
        # coefficient of Fclosed is sum ai*Bi-q, with its sign retained.
        for i,fi,outcome in closed:
            tick()
            Mi,remainder=arithmetic["udiv"](Fclosed,fi,("component-complement",i))
            assert not remainder and Mi*fi==Fclosed
            g,ai,bi=arithmetic["uxgcd"](Mi,fi,("original-power-CRT",i))
            assert g==arithmetic["UP1"] and ai*Mi+bi*fi==g
            Ei=ai*Mi
            total=total+Ei
            evaluated_Ei=zpoly(Ei)
            unit=outcome["unit"]
            ordinary_tags=[x+evaluated_Ei*y for x,y in zip(ordinary_tags,unit.c[:-1])]
            product_coefficient=product_coefficient+zpoly(ai)*unit.c[-1]
            crt.append(dict(index=i,fi=fi,complement=Mi,ai=ai,bi=bi,Ei=Ei,
                            evaluatedEi=evaluated_Ei,wholeOriginalUnit=unit))
        q,rem=arithmetic["udiv"](total-arithmetic["UP1"],Fclosed,("CRT-sum",))
        assert not rem and total-arithmetic["UP1"]==q*Fclosed
        product_coefficient=product_coefficient-zpoly(q)
        fs,fl=extend(Fclosed)
        closed_certificate=C(fs,fl,tuple(ordinary_tags)+(product_coefficient,))
        closed_certificate.bind(one,"all-closed-original-powers","exact power CRT",
            dict(actualCRT=crt,total=total,q=q,Fclosed=Fclosed,physicalZ=physical_z,
                 allSourceFields=fields,fullOriginalPairs=original_pairs))
        # c*Fopen = c*Fopen*Aclosed.raw + Bclosed*R. Divide by the
        # nonzero rational content only. Includes the no-closed-factor case.
        target=zpoly(Fopen)
        scalar_inverse=expr(runtime["fmpq"](1)/content)
        answer=C(generators,labels,tuple(
            target*a+scalar_inverse*product_coefficient*b
            for a,b in zip(ordinary_tags,original_R_certificate.c)))
        answer.bind(target,"remaining-full-original-product",
            "multiply CRT by open product then substitute full adjugate relation",
            dict(closedCertificate=closed_certificate,R=R,content=content,
                 literalFactorProduct=content*Fclosed*Fopen,
                 Fclosed=Fclosed,Fopen=Fopen,originalR=original_R_certificate,
                 allUnclosed=unclosed,ordinaryContentInverse=scalar_inverse))
        result=dict(R=R,content=content,originalFactors=original_pairs,fields=fields,
                    Fclosed=Fclosed,Fopen=Fopen,CRT=crt,
                    closedProductCertificate=closed_certificate,
                    original33Necessary=answer,wholePzeroClosed=not unclosed,
                    conclusionScope="whole original p=0 only")
        remember("FINAL_FULL_FACTOR_PRODUCT_TO_ORIGINAL_33",result)
        return result

    return dict(evaluate_z=zpoly,thick_return=thick_return,complete_product=complete_product)

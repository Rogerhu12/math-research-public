# Actual finite fractions in whole p=0: exact denominator and model errors.
# UNFINISHED static input component. No importer or executable entry.
# Input chart binders must supply the original physical operand and its exact
# 33-plus-model certificate at the named leaves and the paid division nodes.

def make_fraction_transport(runtime, ordinary, kernel, physical_rows, physical_labels,
                            substitution, leaf_return, paid_inverse_return, lookup_record, label):
    X, expr = ordinary["X"], ordinary["expr"]
    Certificate = ordinary["Certificate"]
    remember, tick = runtime["remember"], runtime["tick"]
    ring = kernel.ring
    physical_variables = tuple(substitution["images"])
    assert len(physical_variables)==4
    assert tuple(physical_labels) == tuple(
        ["P"+str(i) for i in range(16)] + ["N"+str(i) for i in range(11)]
        + ["E0","E1","E2","EB","EC","p"])
    assert len(physical_rows) == len(physical_labels) == 33

    def poly(polynomial):
        if not polynomial:
            return ordinary["zero"]
        if all(int(degree)==0 for degree in polynomial.degrees()):
            return expr(polynomial.to_dict()[(0,0,0,0)])
        return substitution["evaluate"](polynomial)

    model_rows = tuple(poly(p) for p in kernel.generators)
    branch_equation=substitution["selection"]["branchEquation"]
    rows = tuple(expr(x) for x in physical_rows) + model_rows + (branch_equation,)
    labels = tuple(physical_labels) + tuple(("model", i) for i in range(len(model_rows))) + ("original-A-branch",)

    def empty_certificate():
        return Certificate(rows, labels)

    def from_model(tags):
        assert len(tags) == len(model_rows)
        return Certificate(rows, labels, [ordinary["zero"]]*33 + [poly(q) for q in tags] + [ordinary["zero"]])

    def checked_boundary(certificate, target):
        assert isinstance(certificate, Certificate)
        assert certificate.labels == labels
        assert tuple(v.i for v in certificate.generators) == tuple(v.i for v in rows)
        assert certificate.value.i == target.i
        return certificate

    def difference_sum(left, right, exponent):
        # (left-right)*sum = left^exponent-right^exponent, including exponent 0.
        total = ordinary["zero"]
        for j in range(exponent):
            total = total + left**(exponent-1-j)*right**j
        return total

    def parents(kind, record):
        if kind in ("FINITE_FRACTION_ADD","FINITE_FRACTION_MULTIPLY",
                    "FINITE_FRACTION_PAID_DIVISION"):
            return (record["left"],record["right"])
        if kind in ("FINITE_FRACTION_NEGATE","FINITE_FRACTION_POWER",
                    "FINITE_FRACTION_COEFFICIENT_SCALE"):
            return (record["parent"],)
        if kind == "FINITE_FRACTION_LEAF":
            return ()
        raise ValueError(("unknown finite-fraction operation",kind))

    memo = {}
    def process(ix, kind, record):
        tick()
        if kind == "FINITE_FRACTION_LEAF":
            assert record["algebra"] == ring.id
            finite_n, finite_d = record["numerator"], record["denominator"]
            cn, cd = kernel.lift(finite_n), kernel.lift(finite_d)
            n, d = poly(cn), poly(cd)
            key = record["leafKey"]
            if key[0] == "rational":
                assert record["inputDenominator"] is None
                r = key[1]
                assert record["inputNumerator"] == r
                raw = expr(r)
                remainder, tags, normal = kernel.normal_return(
                    cd*r-cn,(label,ix,"rational-leaf"),ring.zero)
                assert not remainder
                error = from_model(tags)
                boundary = dict(rational=r, actualPolynomial=cd*r-cn, division=normal)
            else:
                # Both canonical arguments are exact operands, supplied once
                # to avoid confusing two fractions with identical residue.
                raw, error, boundary = leaf_return(record, n, d, rows, labels)
                raw = expr(raw)
                checked_boundary(error, d*raw-n)
            error.bind(d*raw-n,(label,ix),"actual-leaf",boundary)
            return dict(raw=raw,n=cn,d=cd,num=n,den=d,error=error,
                        finiteN=finite_n,finiteD=finite_d,node=ix,binding=boundary)

        source_ids = parents(kind,record)
        values = [memo[j] for j in source_ids]
        a = values[0]
        na, da, an, ad = a["n"], a["d"], a["num"], a["den"]
        ra, ea = a["raw"], a["error"]
        if len(values)==2:
            b = values[1]
            nb, db, bn, bd = b["n"], b["d"], b["num"], b["den"]
            rb, eb = b["raw"], b["error"]
        origin = dict(operation=kind,parents=source_ids,sourceRecord=record)
        if kind == "FINITE_FRACTION_ADD":
            raw, pn, pd = ra+rb, na*db+nb*da, da*db
            ordinary_error = ea.scale(bd) + eb.scale(ad)
        elif kind == "FINITE_FRACTION_NEGATE":
            raw, pn, pd = -ra, -na, da
            ordinary_error = -ea
        elif kind == "FINITE_FRACTION_MULTIPLY":
            raw, pn, pd = ra*rb, na*nb, da*db
            ordinary_error = ea.scale(bd*rb) + eb.scale(an)
        elif kind == "FINITE_FRACTION_PAID_DIVISION":
            unit_origin = record["unitOrigin"]
            if isinstance(unit_origin,dict) and unit_origin.get("kind")=="nonzero_QQ_scalar":
                scalar = unit_origin["value"]
                assert scalar and rb.i == expr(scalar).i
                inverse = expr(runtime["fmpq"](1)/scalar)
                fee = empty_certificate()
                fee.bind(rb*inverse-1,(label,ix),"nonzero rational inverse",
                         dict(operand=scalar,inverse=runtime["fmpq"](1)/scalar))
                payment = dict(nonzeroRational=scalar)
            else:
                inverse, fee, payment = paid_inverse_return(
                    unit_origin,rb,rows,labels)
                inverse = expr(inverse)
                checked_boundary(fee,rb*inverse-1)
            raw, pn, pd = ra*inverse, na*db, da*nb
            ordinary_error = (ea.scale(bd)-eb.scale(ad*ra*inverse)
                              +fee.scale(ad*ra*bd))
            origin.update(actualDenominatorOperand=rb,actualInverse=inverse,
                          completePayment=payment,unitError=fee)
        elif kind == "FINITE_FRACTION_POWER":
            power=record["exponent"]
            raw, pn, pd = ra**power, na**power, da**power
            telescope=difference_sum(ad*ra,an,power)
            ordinary_error=ea.scale(telescope)
            origin.update(exponent=power,ordinaryDifferenceSum=telescope)
        elif kind == "FINITE_FRACTION_COEFFICIENT_SCALE":
            assert a["finiteN"] == record["beforeNumerator"]
            assert a["finiteD"] == record["beforeDenominator"]
            assert record["scalar"]*record["inverse"] == ring.field.one
            scalar = kernel.lift(record["inverse"])
            raw, pn, pd = ra, na*scalar, da*scalar
            ordinary_error = ea.scale(poly(scalar))
            origin.update(coefficientInverse=record["inverse"],
                          coefficientOperand=record["scalar"],liftedFactor=scalar)
        else:
            raise ValueError(kind)
        finite_n, finite_d=record["actualNumerator"],record["actualDenominator"]
        cn, ntags, nrec=kernel.normal_return(pn,(label,ix,"numerator"),finite_n)
        cd, dtags, drec=kernel.normal_return(pd,(label,ix,"denominator"),finite_d)
        # kernel.lift caches each actual finite value. Bind ordinary leaves to
        # those canonical objects rather than a second equal FLINT object.
        canonical_n,canonical_d=kernel.lift(finite_n),kernel.lift(finite_d)
        assert cn==canonical_n and cd==canonical_d
        n,d=poly(canonical_n),poly(canonical_d)
        # For PN=CN+sum(RN_i M_i), PD=CD+sum(RD_i M_i),
        # CD*raw-CN=(PD*raw-PN)+sum((RN_i-raw*RD_i) M_i).
        error=ordinary_error+from_model(ntags)-from_model(dtags).scale(raw)
        origin.update(raw=raw,unreducedNumerator=pn,unreducedDenominator=pd,
                      reducedNumerator=cn,reducedDenominator=cd,
                      numeratorReturn=nrec,denominatorReturn=drec,
                      previousIdentity=ordinary_error)
        error.bind(d*raw-n,(label,ix),"two ordinary model divisions",origin)
        return dict(raw=raw,n=cn,d=cd,num=n,den=d,error=error,
                    finiteN=finite_n,finiteD=finite_d,node=ix,binding=origin)

    def transport(fraction_roots):
        # The node handles are opaque. An explicit postorder follows every
        # operation, including normalization after an ordinary paid division.
        for fraction in fraction_roots:
            assert fraction.ring is ring
            pending=[(fraction.node,False)]
            while pending:
                ix,finish=pending.pop()
                if ix in memo:
                    continue
                kind,record=lookup_record(ix)
                if finish:
                    memo[ix]=process(ix,kind,record)
                    remember("FINITE_FRACTION_ORDINARY_MODEL_AND_PHYSICAL_ERROR",
                             dict(chart=label,algebra=ring.id,operation=kind,output=memo[ix]))
                else:
                    pending.append((ix,True))
                    pending.extend((j,False) for j in reversed(parents(kind,record))
                                   if j not in memo)
            value=memo[fraction.node]
            assert value["finiteN"] == fraction.n and value["finiteD"] == fraction.d
        return tuple(memo[f.node] for f in fraction_roots)

    return dict(transport=transport, physicalAndModelRows=rows, labels=labels,
                zeroCertificate=empty_certificate, modelCertificate=from_model,
                ordinaryPolynomial=poly, memory=memo)

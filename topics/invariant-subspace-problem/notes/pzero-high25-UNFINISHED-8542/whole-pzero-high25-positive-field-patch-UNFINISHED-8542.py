# Whole-field positive representatives for genuinely different physical
# charts. Each U,S,W is extended by 1 off its own physical idempotent.
# This permits an honest U*S^60 in the original 33+phi before thickening.
def make_positive_field_patch(runtime,ordinary,scales,gluing,phi):
    C,one,zero=ordinary["Certificate"],ordinary["one"],ordinary["zero"]
    sm=ordinary["sumx"];rows,labels=gluing["field_frame"](phi)
    Araw=scales["data"]["raw"]["frame"]["parameters"]["A"]
    H0=gluing["A_product"]
    H=C(rows,labels,H0.c+(zero,),H0.value)
    def branch_scale(c,A):
        assert c.labels==labels+("original-A-branch",)
        assert tuple(x.i for x in c.generators[:34])==tuple(x.i for x in rows)
        selector=(Araw+6)/8 if A==2 else (2-Araw)/8
        sign=1 if A==2 else -1
        assert A in (2,-6) and c.generators[-1].i==(Araw-A).i
        raw=C(rows,labels,tuple(selector*x for x in c.c[:34]))
        result=raw+H.scale(sign*c.c[-1]/8)
        result.bind(selector*c.value,(A,"lift-positive-branch"),
              "L_A*(Araw-A) is its signed 1/8 multiple of H(Araw)",
              dict(actualH=H,branchValue=c,selector=selector,branch=A))
        return result,selector
    def local_to_scope(local,scope,A):
        r,l=gluing["branch_frame"](phi,A)
        assert local.labels[:33]==l[:33] and local.labels[-1]==l[-1]
        assert local.generators[-1].i==r[-1].i
        assert len(local.c)==34+len(scope.model_payments)
        E=scope.E
        result=C(r,l,tuple(E*c for c in local.c[:33])+(zero,E*local.c[-1]))
        for i,mc in enumerate(scope.model_payments):
            assert mc.value.i==(E*local.generators[33+i]).i
            result=result+mc.scale(local.c[33+i])
        result.bind(E*local.value,(A,scope.kernel.label,"whole-positive-chart-error"),
                    "pay each complete chart model parent after multiplication by E",
                    dict(localParent=local,scope=scope.origin,modelParents=scope.model_payments))
        return result
    def extend(entry):
        A,scope,chart=entry["A"],entry["scope"],entry["chartReturn"]
        lerr=local_to_scope(chart["inverseError"],scope,A)
        inner,sel=branch_scale(lerr,A)
        square,_=branch_scale(scope.idem_error,A)
        P=sel*scope.E
        square=square+H.scale(scope.E**2/64)
        square.bind(P**2-P,(A,scope.kernel.label,"global-model-projector"),
                   "sel*(E^2-E)+(sel^2-sel)*E^2, sel^2-sel=H/64",
                   dict(scopedSquare=scope.idem_error,supportSelector=sel,H=H,E=scope.E))
        s,u,w=chart["Sraw"],chart["multiplier"],chart["witness"]
        def bar(t):return one+P*(t-one)
        S,U,W=bar(s),bar(u),bar(w)
        # Set F(X)=1-bar_X(w)bar_X(u)bar_X(s)^60. F(0)=0 and
        # F(X)-X F(1)=(X^2-X) sum_{k>=2} f_k sum_{h<k-1} X^h.
        binomial=[];choose=1
        for j in range(61):
            binomial.append((s-one)**j*choose)
            if j<60:choose=choose*(60-j)//(j+1)
        quad=(one,(u-one)+(w-one),(u-one)*(w-one))
        coeff=[]
        for k in range(2,63):
            coeff.append(-sm(quad[h]*binomial[k-h] for h in range(3) if 0<=k-h<=60))
        quotient=sm(a*sm(P**j for j in range(k-1)) for k,a in enumerate(coeff,2))
        h=inner+square.scale(quotient)
        h.bind(one-W*U*S**60,(A,scope.kernel.label,"globally-defined-positive-physical-support"),
               "extend each support by one on the complement; bounded projector polynomial difference",
               dict(posChart=chart,physicalSelector=P,selectorSquare=square,
                    localPositiveError=inner,binomial=binomial,quadratic=quad,coefficients=coeff,
                    dividedPolynomial=quotient,terminalExponent=60))
        return dict(S=S,U=U,W=W,error=h,source=chart,projector=P)
    def compose(whole_field_unit,entries):
        assert whole_field_unit.labels==labels and whole_field_unit.value.i==one.i
        lifted=[extend(entry) for entry in entries]
        S,U,W=one,one,one
        error=C(rows,labels)
        for row in lifted:
            old=W*U*S**60
            error=error+row["error"].scale(old)
            S=S*row["S"];U=U*row["U"];W=W*row["W"]
            error.bind(one-W*(U*S**60),(phi,"whole-field-positive-product"),
                 "multiply independently extended physical supports and their original payments",
                 dict(previousProduct=old,newSupport=row,allUpToCurrent=(S,U,W)))
        target=U*S**60
        result=whole_field_unit.scale(target)
        result.bind(target,(phi,"positive-target-on-all-A"),"actual complete field return times paid positive target",
                  dict(wholeField=whole_field_unit,allPositiveChartInputs=lifted,rawGlobalSupport=S,
                       positiveMultiplier=U,exponent=60,initialPureOrWeightClosureOnly=not entries))
        error.bind(one-W*target,(phi,"all-chart-positive-witness"),"same global ordered product",
                   dict(allPositiveInputs=lifted,rawGlobalSupport=S,positiveMultiplier=U,witness=W))
        runtime["remember"]("WHOLE_ORIGINAL_PHI_POSITIVE_TARGET_COMPLETE",dict(
              phi=phi,allChartPayments=lifted,wholeField=whole_field_unit,S=S,U=U,W=W,
              residual=result,physicalWitnessError=error))
        return dict(Sraw=S,multiplier=U,witness=W,inverseError=error,
                     residual=result,allEligiblePhysicalCharts=lifted)
    return compose

# Whole p=0, complete high-P triangular return in the original P model.
# Incomplete static source component, zero mathematical entries executed.
# No old P5 entry is called. The integral recurrence records exactly the
# contribution of the single C-derivative denominator to each coefficient.

def make_full_implicit_C(runtime, original_models, finite):
    remember,tick=runtime["remember"],runtime["tick"]
    FF=finite["FiniteFraction"]

    def through_15(p,data,label):
        ring=p["t"].ring
        zero,one=FF(ring,0),FF(ring,1)
        t=p["t"]
        YB,YC=data["YB"],data["YC"]
        Q=original_models["query_coefficients"](p,YB,[t]+[zero]*5,zero)
        model=original_models["central_P_model"](p,zero,one,(label,"all-implicit-C"))
        polar=model["P3"]
        direction=[zero,zero,zero,zero,one]
        # P(Q(T)+w*direction)-P(Q(0))=A0(T)+A1(T)w+A2(T)w^2+A3*w^3.
        # Q is the whole physical A query, including the actual QA2 and the
        # same B column. C is fixed at t in Q, and w has constant term zero.
        A0=original_models["P_coefficients"](model,Q)
        constant=A0[0]
        A0[0]=A0[0]-constant
        A1=[zero for _ in range(11)]
        for i in range(6):
            for j in range(i,6):
                factor=3 if i==j else 6
                A1[i+j]=A1[i+j]+polar(Q[i],Q[j],direction)*factor
        A2=[3*polar(value,direction,direction) for value in Q]
        A3=[model["P"](direction)]
        coefficients=(A0,A1,A2,A3)
        derivative=A1[0]
        pure_head=-3*p["V"]*p["qstar"]
        derivative.cleared_equal(pure_head,(label,"actual-C-derivative"))
        # The upstream paid-origin binder must include the derivative's
        # ordinary difference from -3Vq*, including its physical parents.
        payment=runtime["unit_origin"]("actual_DP_T0_eC_minus3Vqstar",derivative)
        derivative_inverse=one.divide(derivative,payment)
        head_powers=[one]
        inverse_powers=[one]
        for j in range(29):
            head_powers.append(head_powers[-1]*derivative)
            inverse_powers.append(inverse_powers[-1]*derivative_inverse)

        def compositions(total,parts):
            if parts==0:
                if total==0:
                    yield ()
                return
            for first in range(1,total-parts+2):
                for rest in compositions(total-first,parts-1):
                    yield (first,)+rest

        cleared=[zero]
        star=[zero]
        recurrence=[]
        for j in range(1,16):
            tick()
            current=zero
            terms=[]
            for r,row in enumerate(coefficients):
                for h in range(min(j,len(row)-1)+1):
                    if r==1 and h==0:
                        continue
                    for indices in compositions(j-h,r):
                        # r=0 gives 2j-2. r=1 occurs here only when h>=1.
                        # For r=2,3 the exponent is nonnegative for all h.
                        exponent=2*h+r-2
                        assert 0<=exponent<=2*j-2
                        assert all(1<=i<j for i in indices)
                        summand=row[h]*head_powers[exponent]
                        for i in indices:
                            summand=summand*cleared[i]
                        current=current-summand
                        terms.append(dict(r=r,h=h,indices=indices,
                                          headExponent=exponent,actualTerm=summand.node))
            cleared.append(current)
            actual=current*inverse_powers[2*j-1]
            star.append(actual)
            recurrence.append(dict(degree=j,clearedNumerator=current,
                                   headExponent=2*j-1,coefficient=actual,
                                   completeTerms=terms))
        def series_product(left,right):
            result=[zero for _ in range(16)]
            for i,a in enumerate(left):
                for j,b in enumerate(right[:16-i]):
                    result[i+j]=result[i+j]+a*b
            return result
        def series_sum(*series):
            out=[zero for _ in range(16)]
            for values in series:
                for i,x in enumerate(values):
                    out[i]=out[i]+x
            return out
        def scaled_series(values,factor):
            return [v*factor for v in values]
        def evaluate(w):
            value=[A3[0]]
            for row in (A2,A1,A0):
                value=series_sum(series_product(value,w),row)
            return value

        raw=[zero]+list(YC[1:])+[zero]*10
        assert len(raw)==len(star)==16
        finite_star=evaluate(star)
        finite_raw=evaluate(raw)
        for j in range(16):
            finite_star[j].numerator_zero((label,"complete-implicit-series",j))
            expected=data["Pcoeff"][j] if j else data["Pcoeff"][0]-constant
            finite_raw[j].cleared_equal(expected,(label,"physical-P",j))
        # Both directions have the constant y_C(0)=t. P(Q(0)) is retained
        # as its own original row. The divided difference has old unit head.
        rawstar=series_product(raw,star)
        divided=series_sum(A1,series_product(A2,series_sum(raw,star)),
            scaled_series(series_sum(series_product(raw,raw),rawstar,
                                     series_product(star,star)),A3[0]))
        divided[0].cleared_equal(derivative,(label,"divided-difference-head"))
        difference=[a-b for a,b in zip(raw,star)]
        product=series_product(divided,difference)
        for j in range(16):
            product[j].cleared_equal(finite_raw[j]-finite_star[j],
                                     (label,"ordinary-forward-convolution",j))
        # Monic inverse in truncated T; the geometric ratio has order >=1.
        ratio=scaled_series(divided,-derivative_inverse)
        ratio[0]=ratio[0]+one
        ratio[0].numerator_zero((label,"nilpotent-ratio-constant"))
        # Using a literal zero for the constant speeds the finite series and
        # requires its ordinary fee. Keep the unreplaced ratio, the exact
        # difference at degree zero and its full ordinary inverse error below.
        exact_ratio=tuple(ratio)
        ratio[0]=zero
        inverse=[derivative_inverse]+[zero]*15
        power=[one]+[zero]*15
        all_powers=[tuple(power)]
        for j in range(1,16):
            power=series_product(power,ratio)
            all_powers.append(tuple(power))
            inverse=series_sum(inverse,scaled_series(power,derivative_inverse))
        nil=series_product(power,ratio)
        for j in range(16):
            nil[j].numerator_zero((label,"ratio-sixteenth-power",j))
        geometric=series_sum(*all_powers)
        # Let b be the physical inverse witness, v the zero-constant ratio
        # and c0=1-b*divided[0]. Then b*divided=1-v-c0 exactly.
        # (b sum v^k)*divided=1-v^16-c0 sum v^k with no mod-phi shortcut.
        inverse_defect=series_sum(nil,scaled_series(geometric,exact_ratio[0]))
        check=series_product(inverse,divided)
        for j in range(16):
            expected=(one if j==0 else zero)-inverse_defect[j]
            check[j].cleared_equal(expected,(label,"ordinary-inverse-with-full-fee",j))
            inverse_defect[j].numerator_zero((label,"finite-inverse-fee",j))
        back=series_product(inverse,product)
        for j in range(16):
            back[j].cleared_equal(difference[j],(label,"ordinary-backward-convolution",j))
        # N8 uses the same physical Gram/trace N and its symmetric polarization.
        original_Q=data["Q"]
        actual_N8=(data["model"]["N"](original_Q[4])+
                   data["model"]["BN"](original_Q[3],original_Q[5]))
        actual_N8.cleared_equal(data["Ncoeff"][8],(label,"full-N8-polarization"))
        result=dict(label=label,wholeAQuery=Q,YB=YB,degreeFiveYC=YC,
                    originalConstant=constant,pureHead=pure_head,
                    actualDerivative=derivative,paidDerivative=payment,
                    derivativeInverse=derivative_inverse,allFourCubics=coefficients,
                    triangular=recurrence,allCleared=cleared,completeStar=star,
                    completeRaw=raw,rawP=finite_raw,starP=finite_star,
                    completeDividedDifference=divided,actualForward=product,
                    completeInverse=inverse,actualBackward=back,
                    actualRatio=exact_ratio,ratioAfterZeroConstant=tuple(ratio),
                    ratioDifferenceAtZero=exact_ratio[0],
                    geometricPowerOperands=all_powers,fullGeometricSum=geometric,
                    exactSixteenthPower=nil,inverseDefect=inverse_defect,
                    fullN8=actual_N8,sourceN8=data["Ncoeff"][8],
                    originalData=data,remainingOriginal33Transport=True)
        remember("ALL_FIFTEEN_IMPLICIT_C_AND_FULL_N8",result)
        return result

    return dict(through_15=through_15)

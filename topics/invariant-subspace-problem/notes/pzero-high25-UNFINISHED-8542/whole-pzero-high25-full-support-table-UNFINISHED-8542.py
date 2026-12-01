# Static, unregistered, unexecuted. Fixed physical supports for whole p=0.
# Every named support needs its original ordinary payment at this exact
# operand; the callback supplies the complete certificate in the current
# 33-plus-model frame. No finiteness or rank test supplies a payment.

def make_full_support_table(runtime, finite, original_models, scan_module):
    FF=finite["FiniteFraction"]
    weight_names=("z","r","g","k","e","Db","H","Lb","f","n","fminus1",
                  "Delta","Uminus1","b","c","chi","a","U","pi","Ktheta",
                  "xi","eta","orderedDifference","m","t","tminus1","V","L",
                  "mathsfA","qstar","Dcal")
    extra_names=("J_N","d_P","Y_F","mminus1","twomminus1",
                 "ThetaB-current","RA-evaluation","position-Z","physical-dA",
                 "delta","kappa","G","C-derivative","N-triangular-head",
                 "lambdaB","lambdaC","xBminusxC","d-xB","d-xC","Dd","W",
                 "position-discriminant","Phi","Q-BC")
    raw_labels=scan_module["labels"]
    names=weight_names+extra_names+tuple("den:"+k for k in raw_labels)
    assert len(set(names))==len(names)

    def build_fractions(p,data,A,j,context):
        ring=p["t"].ring
        one,zero=FF(ring,1),FF(ring,0)
        m,t,b,c=p["m"],p["t"],p["b"],p["c"]
        V,L,qstar=p["V"],p["L"],p["qstar"]
        q0,r0,b3=p["q0"],p["r0"],p["b3"]
        alpha=c+qstar
        JN=m*(one-2*b)*(one-2*c)*p["inverse:t"]*p["inverse:L"]/2+qstar**2
        dP=3*c*(t-m)/2-3*c*t*alpha+3*m*alpha**2
        YF=one-m*p["F"]*p["inverse:V"]
        lb,lc=data["vB"][5],data["vC"][5]
        # Restore both ordered positions from the complete K-inverse columns.
        # The paid lambda maps include the respective column errors.
        def quotient(numerator,denominator,name):
            return numerator.divide(denominator,runtime["unit_origin"](name,denominator))
        x=quotient(data["vB"][4],lb,"restored_B_last_coordinate")
        y=quotient(data["vC"][4],lc,"restored_C_last_coordinate")
        pos_sum,pos_product=x+y,x*y
        dx=-q0*x**2+5*x-r0
        dy=-q0*y**2+5*y-r0
        Dd=dx*dy
        W=(-q0*q0*pos_product**2+5*q0*pos_sum*pos_product
           -q0*r0*pos_sum**2+(5*b3+6*q0*r0)*pos_product
           -(b3*r0+q0)*pos_sum+5*(1-r0*r0))
        QBC=((b3-q0*pos_sum)*pos_product**2+
             (5*pos_sum**2+6*r0*pos_sum+5)*pos_product-r0*pos_sum**3-pos_sum**2)
        f=(zero,zero,zero,one,-pos_sum,pos_product)
        Phi=zero
        Kinv=data["Kinv"]
        for row in range(3,6):
            for col in range(3,6):
                Phi=Phi+f[row]*f[col]*Kinv[row][col]
        position_discriminant=pos_sum**2-4*pos_product
        position_discriminant.cleared_equal((x-y)**2,("actual-ordered-pair",context.label))
        if A==2:
            phi_factors=16*(pos_product+2*pos_sum/5+one*5/16)*(
                            pos_product+3*pos_sum/5+one*3/8)
        elif A==-6:
            phi_factors=(one*432/25)*(pos_sum-5*pos_product-one*5/24)*(
                            128*pos_sum-655*pos_product-one*435/16)
        else:
            raise ValueError(A)
        Phi.cleared_equal(phi_factors,("normal-Phi-fixed-K",context.label,A))
        base=[p[k] for k in weight_names]
        extra=[JN,dP,YF,m-1,2*m-1,p["ThetaB"],p["RAevaluation"],p["position_Z"],
               p["position_dA"],p["delta"],p["kappa"],p["G"],-3*V*qstar,
               p["chi"]*qstar*p["delta"]**2,lb,lc,x-y,dx,dy,Dd,W,
               position_discriminant,Phi,QBC]
        assert len(extra)==len(extra_names)
        return dict(names=weight_names+extra_names,fractions=tuple(base+extra),
                    data=data,context=context,A=A,evaluation=j,
                    trueCoordinates=(x,y),actualReciprocalQuery=p["position_x"],
                    fixedKernel=Kinv,normal=f,phiProduct=phi_factors,
                    distinctActualSourceCoordinatesRetained=True)

    def paid_entries(description,transport,payments,actual_support_payment):
        values=description["fractions"]
        data=description["data"]
        assert tuple(data["labels"])==tuple(raw_labels)
        sources=tuple(data["sources"])
        images=transport["transport"](values+sources)
        entries=[]
        for name,fraction,image in zip(description["names"],values,images[:len(values)]):
            scope="actual-chart" if name in ("ThetaB-current","RA-evaluation","position-Z") else "original-p0"
            raw_unit=actual_support_payment(name=name,actualRaw=image["raw"],
                       denominator=fraction,description=description,scope=scope,
                       frameRows=transport["physicalAndModelRows"],labels=transport["labels"])
            assert raw_unit["operand"].i==image["raw"].i
            paid_num=payments["namedNumerator"](fraction,raw_unit)
            entries.append(dict(name=name,scope=scope,finiteFactor=fraction.n,
                          physicalOperand=image["raw"],fractionNode=fraction.node,
                          actualFiniteDenominator=fraction.d,
                          ordinaryPayment=paid_num,physicalPayment=raw_unit,
                          actualPositiveClearing=payments["denominator"](fraction),
                          completeFractionError=image["error"]))
        for name,fraction,image in zip(raw_labels,sources,images[len(values):]):
            paid_den=payments["denominator"](fraction)
            entries.append(dict(name="den:"+name,scope="positive-clearing",
                          finiteFactor=fraction.d,physicalOperand=image["den"],
                          fractionNode=fraction.node,ordinaryPayment=paid_den,
                          actualSource=image["raw"],completeFractionError=image["error"]))
        assert tuple(row["name"] for row in entries)==names
        runtime["remember"]("FIXED_ACTUAL_ALL_PHYSICAL_SUPPORTS_AND_25_DENOMINATORS",
                  dict(frozenNames=names,entries=entries,description=description))
        return tuple(entries)

    return dict(frozenNames=names,build_fractions=build_fractions,paid_entries=paid_entries)

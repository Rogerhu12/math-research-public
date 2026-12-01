# Whole p=0, full 25 actual sources: seven evaluation charts and true position.
# INCOMPLETE STATIC DRAFT. NOT REGISTERED. DO NOT IMPORT OR EXECUTE.

def make_position_dispatch(runtime,arithmetic,finite,original_models):
    remember=runtime["remember"]
    tick=runtime["tick"]
    split=arithmetic["unit_nil_split"]
    Restriction,Tower,FF=(finite[n] for n in
                          ("Restriction","Tower","FiniteFraction"))
    q=runtime["fmpq"]
    UP=runtime["fmpq_poly"]
    trim=arithmetic["trim"]
    psub,pmul=arithmetic["psub"],arithmetic["pmul"]

    def poly_add(a,b,zero):
        return arithmetic["padd"](a,b,zero)
    def poly_scale(a,c):
        return arithmetic["pscale"](a,c)
    def poly_eval(coefficients,x,zero):
        out=zero
        for c in reversed(coefficients):
            out=out*x+c
        return out
    def qq_div_finite(coefficients,divisor,ring,label):
        a=trim(coefficients)
        b=[ring.scalar(x) for x in divisor]
        assert b and b[-1]
        actual=list(a)
        quotient=[ring.zero for _ in range(max(0,len(a)-len(b)+1))]
        # divisor is a fixed QQ polynomial, so only its nonzero QQ head is
        # inverted. No variable coefficient or physical norm is inverted.
        inv=q(1)/divisor[-1]
        while a and len(a)>=len(b):
            shift=len(a)-len(b)
            value=a[-1]*inv
            quotient[shift]=quotient[shift]+value
            for j,c in enumerate(b):
                a[shift+j]=a[shift+j]-value*c
            a=trim(a)
        quotient=trim(quotient)
        assert poly_add(pmul(quotient,b,ring.zero),a,ring.zero)==actual
        remember("FIXED_QQ_DIVISOR_OVER_WHOLE_WEIGHT_ALGEBRA",
                 dict(algebra=ring.id,label=label,dividend=actual,
                      divisor=divisor,quotient=quotient,remainder=a))
        return quotient,a

    def n4_position_coefficients(context,A):
        c=context
        K,(q0,s0,r0,b3)=original_models["fixed_K"](A)
        ring=c.ring
        c.set("fixed_q0",q0)
        c.set("fixed_s0",s0)
        c.set("fixed_r0",r0)
        c.set("fixed_b3",b3)
        m,t,b,cc,F,V,alpha,beta=(c.get(n) for n in
            ("m","t","b","c","F","V","alpha","beta"))
        dP=3*cc*(t-m)/2-3*cc*t*alpha+3*m*alpha**2
        HP=2*m*alpha-cc*t
        AT=c.get("AT")
        Ptan=alpha**3-3*cc*alpha/2+cc/2
        rho2=-dP*c.inv("V")/3
        rho3=-(3*HP*rho2+Ptan)*c.inv("V")/3
        C0=cc*(-c.get("a")*(c.get("C")+m)-c.get("M2")+
               2*c.get("a")*F+(c.get("a")*t+c.get("HC"))/2)
        C02=(1-2*c.get("a"))*(m-F)-c.get("M2")
        A1=c.get("SA")*c.inv("Dcal")*c.inv("qstar")/2
        h1=c.get("Hdiff")*c.inv("Dcal")-A1
        nu0=alpha+m*beta
        jmath=q(b3,q0)
        lambdaA=q(2*s0+5,q0)
        LN=2*beta-c.get("Hdiff")*c.inv("Dcal")-rho2*c.inv("qstar")
        muA=q(13*r0,q0)-jmath*jmath+q(3*s0,2*q0)*jmath+q(s0*s0,4*q0*q0)
        mu1=(-jmath*A1+q(s0,q0)*h1+
             q(s0,q0)*rho2*c.inv("qstar")+
             beta*(2*jmath+q(5,q0)-q(s0,2*q0)))
        mu2=(h1*h1+2*rho2*h1*c.inv("qstar")-beta*A1-beta*beta+
             2*c.get("HB")*c.inv("Dcal")+rho3*c.inv("qstar")+
             c.get("a")*c.inv("Dcal"))
        ZN=((F-m)*rho2*rho2*c.inv("qstar")-nu0*rho2+
            (m-F)*c.get("qstar")*c.inv("Dcal")/2-
            (C0+C02*c.get("qstar"))*c.inv("Dcal")-
            V*(h1-beta)*c.inv("Dcal")/2)
        MN=mu2+ZN*c.inv("chi")
        u0=-q(b3-s0,2*q0)
        itheta=c.inv("ThetaB")
        a2=-1+LN*itheta+MN*itheta**2
        a1=lambdaA-LN*u0*itheta+mu1*itheta-2*u0*MN*itheta**2
        a0=muA-mu1*u0*itheta+u0*u0*MN*itheta**2
        for name,value in (
            ("dP",dP),("HP",HP),("Ptan",Ptan),("rho2",rho2),("rho3",rho3),
            ("C0",C0),("C02",C02),("N_A1",A1),("N_h1",h1),("nu0",nu0),
            ("lambdaA",lambdaA),("LN",LN),("muA",muA),("mu1",mu1),("mu2",mu2),
            ("ZN",ZN),("MN",MN),("u0",u0),("a2",a2),("a1",a1),("a0",a0)):
            c.set(name,value)
        d=[ring.scalar(-r0),ring.scalar(5),ring.scalar(-q0)]
        e=[ring.scalar(-1),ring.scalar(5*r0),ring.scalar(b3),ring.scalar(q0)]
        f=[ring.zero,ring.scalar(5),ring.scalar(-4*r0),ring.scalar(s0),ring.scalar(q0)]
        RA=psub(psub(psub(pmul(f,d,ring.zero),
                          poly_scale(pmul(e,e,ring.zero),a2),ring.zero),
                      poly_scale(pmul(e,d,ring.zero),a1),ring.zero),
                  poly_scale(pmul(d,d,ring.zero),a0),ring.zero)
        while len(RA)<7:
            RA.append(ring.zero)
        assert len(RA)==7
        for i,value in enumerate(RA):
            c.set("RAcoef:"+str(i),value)
        parent=runtime["bridge"].actual_N3_N4_position_relation(
            context=c,A=A,RA=RA,low_parameters=c.values,
            exactFormula=dict(N3MultiplierNumerator="qstar*delta^2",
                              N3MultiplierDenominator="Dcal",
                              RA_FNCoefficient="-dA(x)^2/chi",
                              RA_ENCoefficient="-dA(x)^2/(2Dcal*chi*ThetaB)",
                              RACorrection="LN*u+mu1+(delta+deltaStar)*MN"),
            actualPolynomials=dict(d=d,e=e,f=f))
        c.ancestry.append(parent)
        return c

    def primitive_functional(context,A):
        ring=context.ring
        _,(q0,s0,r0,b3)=original_models["fixed_K"](A)
        d=UP([-r0,5,-q0])
        e=UP([-1,5*r0,b3,q0])
        gcd,Ud,Ve=arithmetic["uxgcd"](d,e,("fixed-d-e",A))
        assert gcd==arithmetic["UP1"]
        # Exact fixed functional on degree <=6 polynomials. These values
        # depend only on the fixed K component, never on a physical head.
        L=[]
        lambda_coefficients=[]
        for i in range(7):
            monomial=UP([0]*i+[1])
            _,remainder=arithmetic["udiv"](
                Ve*Ve*monomial,d,("lambda-functional",A,i))
            lam=remainder[0]
            quotient,_=arithmetic["udiv"](
                monomial-lam*e*e,d,("L-functional",A,i))
            L.append(quotient[4]/q0)
            lambda_coefficients.append(lam)
        RA=[context.get("RAcoef:"+str(i)) for i in range(7)]
        literal_lambda=sum((RA[i]*lambda_coefficients[i] for i in range(7)),ring.zero)
        literal_L=sum((RA[i]*L[i] for i in range(7)),ring.zero)
        assert literal_lambda==-context.get("a2")
        assert literal_L==ring.one
        evaluation_weights=[]
        for j in range(7):
            numerator=arithmetic["UP1"]
            denominator=q(1)
            for k in range(7):
                if k!=j:
                    numerator=numerator*UP([-k,1])
                    denominator=denominator*(j-k)
            interpolation=numerator/denominator
            weight=sum((L[i]*interpolation[i] for i in range(7)),q(0))
            evaluation_weights.append(weight)
        evaluations=[poly_eval(RA,ring.scalar(j),ring.zero) for j in range(7)]
        assert sum((evaluations[j]*evaluation_weights[j] for j in range(7)),
                   ring.zero)==ring.one
        remember("FULL_SEVEN_EVALUATION_PRIMITIVE_CERTIFICATE",
                 dict(label=context.label,A=A,algebra=ring.id,d=d,e=e,
                      Ud=Ud,Ve=Ve,lambdaCoefficients=lambda_coefficients,
                      LCoefficients=L,actualLambda=literal_lambda,
                      actualL=literal_L,RA=RA,evaluations=evaluations,
                      evaluationWeights=evaluation_weights,
                      exactUnit=sum((evaluations[j]*evaluation_weights[j]
                                     for j in range(7)),ring.zero)))
        return evaluations,evaluation_weights

    def evaluation_charts(context,A):
        original=context.clone((context.label,"A",A))
        original=n4_position_coefficients(original,A)
        initial_evaluations,weights=primitive_functional(original,A)
        pending=original
        charts=[]
        all_splits=[]
        for j in range(7):
            if pending is None:
                break
            ring=pending.ring
            RA=[pending.get("RAcoef:"+str(i)) for i in range(7)]
            value=poly_eval(RA,ring.scalar(j),ring.zero)
            eu,en,iv,split_record=split(
                ring,value,ring.one,(pending.label,"fixed-evaluation",j))
            all_splits.append(split_record)
            if eu:
                chart=pending.clone((pending.label,"evaluation",j))
                if eu!=ring.one:
                    newring=Restriction(ring,eu,(chart.label,"unit-component"))
                    chart.project(newring,split_record)
                    inverse=newring.coerce(iv)
                else:
                    inverse=iv
                chart.set("RAevaluation",chart.ring.coerce(value))
                chart.set("inverse:RAevaluation",inverse)
                assert chart.get("RAevaluation")*inverse==chart.ring.one
                chart.ancestry.append(runtime["bridge"].evaluation_chart(
                    context=chart,A=A,evaluation=j,
                    complete_split=split_record,
                    primitive_weights=weights))
                charts.append((chart,j))
            if en:
                assert j<6, "primitive seven-evaluation cover left a nil last block"
                if en!=ring.one:
                    newring=Restriction(ring,en,(pending.label,"nil-evaluation",j))
                    pending.project(newring,split_record)
                pending.ancestry.append(runtime["bridge"].evaluation_nil_remainder(
                    pending,A,j,split_record))
            else:
                pending=None
        assert pending is None
        remember("ALL_POSITION_EVALUATION_COMPONENTS",
                 dict(label=original.label,A=A,
                      initialEvaluations=initial_evaluations,weights=weights,
                      allActualSplits=all_splits,
                      retainedCharts=[(c.label,j) for c,j in charts],
                      lastUnaccountedComponentZero=True,
                      nilAndPhiErrorsRemainInOrdinaryLift=True))
        return charts

    def choose_integer(n,k):
        assert 0<=k<=n
        value=1
        for i in range(1,k+1):
            value=value*(n-k+i)//i
        return value

    def position_tower(context,A,j):
        c=context
        ring=c.ring
        RA=[c.get("RAcoef:"+str(i)) for i in range(7)]
        inverse=c.inv("RAevaluation")
        coefficients=[ring.zero for _ in range(7)]
        for i,ri in enumerate(RA):
            for power in range(i+1):
                coefficients[6-power]=coefficients[6-power]+(
                    ri*choose_integer(i,power)*(j**(i-power))*inverse)
        assert coefficients[-1]==ring.one
        origin=runtime["bridge"].monic_six_position_model(
            context=c,A=A,j=j,RA=RA,actualEvaluation=c.get("RAevaluation"),
            actualEvaluationInverse=inverse,coefficients=coefficients,
            originalPositionFormula="Z^6 RA(j+1/Z)/RA(j)",
            actualN3N4Parent=c.ancestry)
        tower=Tower(ring,coefficients,"position_Z",origin)
        c.project(tower,origin)
        c.set("position_Z",tower.generator)
        assert tower.dim<=60
        return c

    def position_parameters(context,A,j):
        c=context
        ring=c.ring
        zero,one=FF(ring,0),FF(ring,1)
        p={name:FF(ring,value,leaf_key=("position-context",ring.id,name))
           for name,value in c.values.items()}
        _,(q0,s0,r0,b3)=original_models["fixed_K"](A)
        p.update(q0=q0,s0=s0,r0=r0,b3=b3)
        runtime["bridge"].activate(context=c,A=A,evaluation=j,parameters=p)
        def quotient(a,b,name):
            return a.divide(b,runtime["unit_origin"](name,b))
        Z=p["position_Z"]
        x=FF(ring,j)+quotient(one,Z,"chart_position_Z_inverse_x_minus_j")
        dA=-q0*x*x+5*x-r0
        eA=q0*x**3+b3*x*x+5*r0*x-1
        fA=q0*x**4+s0*x**3-4*r0*x*x+5*x
        u=quotient(eA,dA,"physical_A_B_edge_dA")
        actual_v2=quotient(fA,dA,"physical_A_B_edge_dA")
        v2=p["a2"]*u*u+p["a1"]*u+p["a0"]
        actual_v2.cleared_equal(v2,("whole-position-RA",c.label,A,j))
        delta=(u-p["u0"])*p["inverse:ThetaB"]
        kappa=quotient(p["Dcal"],delta*delta,"whole_p0_delta_squared")
        G=p["qstar"]*delta**3*FF(ring,q(1,q0))*p["inverse:Dcal"]
        beta_g=p["beta"]*delta-u
        alpha_g=FF(ring,q(-s0,2*q0))+p["SA"]*delta*p["inverse:Dcal"]*p["inverse:qstar"]/2
        delta_g=p["HB"]*delta*delta*p["inverse:Dcal"]-v2-alpha_g*u
        p.update(position_x=x,position_dA=dA,position_eA=eA,
                 position_fA=fA,u_position=u,v2_position=v2,delta=delta,
                 kappa=kappa,G=G,beta_g=beta_g,alpha_g=alpha_g,
                 delta_g=delta_g)
        p["w"]=p["beta"]*delta
        p["rjet"]=(1+p["t"]*p["beta"])*delta
        p["q"]=quotient(p["qstar"]*delta,kappa,"actual_kappa")
        p["hjet"]=quotient(p["HB"],kappa,"actual_kappa")
        p["jjet"]=quotient(p["HC"],kappa,"actual_kappa")
        p["s"]=quotient(p["SA"],kappa*kappa,"actual_kappa_squared")
        (kappa*delta*delta).cleared_equal(p["Dcal"],("actual-D-definition",c.label))
        (kappa*G*q0).cleared_equal(p["qstar"]*delta,("actual-kappa-G",c.label))
        (p["rjet"]-p["t"]*p["w"]).cleared_equal(delta,("actual-cross-difference",c.label))
        remember("COMPLETE_ACTUAL_POSITION_AND_GERM_PARAMETERS",
                 dict(label=c.label,A=A,evaluation=j,algebra=ring.id,
                      positionGenerator=Z,parameters=p,
                      QA2Name="actual_epsilon_squared_query",
                      Z2Definition="kappa*QA2",
                      correctedParent="2e513363ec757436e02faba8b38d9cea00fec87a",
                      originalPaidOperandMap=runtime["bridge"].active_operand_map()))
        return p

    return dict(n4_position_coefficients=n4_position_coefficients,
                primitive_functional=primitive_functional,
                evaluation_charts=evaluation_charts,
                position_tower=position_tower,position_parameters=position_parameters)

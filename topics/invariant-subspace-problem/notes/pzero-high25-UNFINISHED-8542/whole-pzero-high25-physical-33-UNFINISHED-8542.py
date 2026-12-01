# Whole p=0: actual original 33 and fifteen low parent images, before quotient.
# Static input component. Original p is a generator and is never set to zero
# in this frame. Fixed kernel: 303ee02c675847995792a0c174d2312b88bd181c (1.1-2).
# Original Frobenius operations: 4173 (3)-(9), actual query: 4247 (48a).
# This is the finite-A reciprocal-simple chart, including x=0 or y=0.

def make_physical_33(runtime, ordinary, models):
    expr,symbol=ordinary["expr"],ordinary["symbol"]
    zero,one=ordinary["zero"],ordinary["one"]
    sm=ordinary["sumx"]
    remember=runtime["remember"]

    def choose(n,k):
        if k<0 or k>n: return 0
        a=1
        for i in range(1,k+1): a=a*(n-i+1)//i
        return a

    def fixed_raw_kernel():
        # q(z,t) is not the Frobenius coefficient q. These are the exact
        # bidegrees and coefficients of the fixed original six-mode kernel.
        q={(3,1):1,(1,3):1,(2,2):-3,(3,0):1,(0,3):1,
           (2,1):-3,(1,2):-3,(2,0):-5,(0,2):-5,(1,1):22}
        K=[[0]*6 for _ in range(6)]
        for (i,j),coefficient in q.items():
            for u,v,mult in ((2,0,-1),(1,1,2),(0,2,-1)):
                K[i+u][j+v]+=mult*coefficient
        assert all(K[i][j]==K[j][i] for i in range(6) for j in range(6))
        # Literal integer checks of both translated fixed kernels bind the
        # ambient source to the two old branches. The ambient matrix remains.
        for point in (2,-6):
            S=[[choose(i,j)*point**(i-j) if j<=i else 0 for j in range(6)]
               for i in range(6)]
            translated=[[sum(S[i][a]*K[i][j]*S[j][b] for i in range(6)
                            for j in range(6)) for b in range(6)] for a in range(6)]
            prescribed,_=models["fixed_K"](point)
            assert translated==prescribed
        return tuple(tuple(row) for row in K)

    def make_frame():
        names=("A","x","y","gamma","lambda_g","beta_g","alpha_g","delta_g",
               "Gamma_B","Gamma_C","omega","b","c","kappa")
        f={k:symbol("physical:"+k) for k in names}
        # omega,gamma,lambda_g, Gamma_B/C and the Frobenius chart parameters
        # are primitive old units in the original coordinate algebra itself.
        # Derived units (u, unequal nodes, q, V, etc.) are not put here.
        primitive_units={}
        for k in ("gamma","lambda_g","Gamma_B","Gamma_C","omega","b","c","kappa"):
            primitive_units[k]=ordinary["inverse"](f[k],
                dict(kind="original-localized-coordinate",scope="physical-311",
                     coordinate=k,operand=f[k],sourceFrame=f,
                     role="original Frobenius trace, curve scale or jet chart",
                     canonical=("e75f291baea3e8b5fa317966a8672289845d81d4",
                                "9413797175cdfbafde1db3a5acb1710a89ddfb60")))
        sep=f["x"]-f["y"]
        primitive_units["xMinusY"]=ordinary["inverse"](sep,dict(
            kind="original-separated-simple-support",canonical="9413797175cdfbafde1db3a5acb1710a89ddfb60",
            equation="(32)-(34)",actualOperand=sep,physicalB=(one+f["A"]*f["x"],f["x"]),
            physicalC=(one+f["A"]*f["y"],f["y"]),permittedAtEitherIndividualZero=True))
        K=fixed_raw_kernel()
        A,x,y=(f[k] for k in ("A","x","y"))
        g,lam,beta,alpha,dg=(f[k] for k in ("gamma","lambda_g","beta_g","alpha_g","delta_g"))
        omega_i=primitive_units["omega"]
        S=[[expr(choose(i,j))*A**(i-j) if i>=j else zero for j in range(6)]
           for i in range(6)]
        column=lambda j: tuple(S[i][j] for i in range(6))
        v0,v1,v2=(column(j) for j in range(3))
        def reciprocal_point(position):
            return tuple(position**(5-i)*(one+A*position)**i for i in range(6))
        ub=reciprocal_point(x)
        uc=reciprocal_point(y)
        U=(tuple(g*t for t in v0),
           tuple(g*lam*(h+beta*t) for t,h in zip(v0,v1)),
           tuple(g*lam**2*(v+alpha*h+dg*t) for t,h,v in zip(v0,v1,v2)),
           tuple(f["Gamma_B"]*t for t in ub),
           tuple(f["Gamma_C"]*t for t in uc))
        def Kpair(a,b):
            return sm(a[i]*K[i][j]*b[j] for i in range(6) for j in range(6) if K[i][j])
        gram=tuple(tuple(Kpair(a,b)*omega_i for b in U) for a in U)
        # The actual straight physical curve is gamma*v(T), including its
        # scale. Q is U^t K actual_curve/omega; the bare v(T) is never
        # substituted for actual_curve in the original source array.
        curve=tuple(tuple(g if i==j else zero for i in range(6)) for j in range(6))
        Q=tuple(tuple(Kpair(a,c)*omega_i for a in U) for c in curve)
        params=dict(a=one-f["b"]-f["c"],b=f["b"],c=f["c"],kappa=f["kappa"])
        model=models["frobenius_model"](params,gram,zero,one,"raw-before-p")
        pcoef=models["P_coefficients"](model,Q)
        ncoef=models["N_coefficients"](model,Q)
        generators=tuple(pcoef+ncoef+model["mean"]+[gram[0][2]])
        labels=tuple(["P"+str(i) for i in range(16)]+["N"+str(i) for i in range(11)]
                    +["E0","E1","E2","EB","EC","p"])
        assert len(generators)==len(labels)==33
        frame=dict(parameters=f,primitiveUnits=primitive_units,K=K,Atranslation=S,
                   physicalTrace=params,actualJetAndSimpleColumns=U,actualPhysicalCurve=curve,
                   actualGram=gram,actualQuery=Q,model=model,original33=generators,
                   labels=labels,p=gram[0][2],originalP=pcoef,originalN=ncoef)
        coef=ordinary["basis_certificate"]
        basis=tuple(coef(generators,labels,i) for i in range(33))
        def linear(coefficients,base):
            xs=ordinary["Certificate"](generators,labels)
            for c,h in zip(coefficients,base):
                xs=xs+h.scale(c)
            return xs
        def extract(d,off,low_row_values):
            # At the triple node: lambda*(Q'+beta Q) and lambda^2 times
            # (Q''/2+alpha Q'+delta Q) are the actual first/two-jet rows.
            # Use coefficients of the translated polynomial, not ordinary
            # derivatives with missing factorials.
            n=5*d
            parent=basis[off:off+n+1]
            w0,w1,w2=[],[],[]
            for j in range(n+1):
                w0.append(A**j)
                w1.append(expr(j)*A**(j-1) if j>=1 else zero)
                w2.append(expr(choose(j,2))*A**(j-2) if j>=2 else zero)
            e0,e1,e2=(linear(w,parent) for w in (w0,w1,w2))
            g0=e0
            g1=(e1+e0.scale(d*beta)).scale(lam)
            g2=(e2+e1.scale(alpha+(d-1)*beta)+
                e0.scale(d*dg+choose(d,2)*beta**2)).scale(lam**2)
            converted=[g0,g1,g2]
            for key,z in (("Gamma_B",x),("Gamma_C",y)):
                weights=[(one+A*z)**j*z**(n-j) for j in range(n+1)]
                converted.append(linear(weights,parent).scale(
                         (f[key]*primitive_units["gamma"])**d))
            for i,h in enumerate(converted):
                h.bind(low_row_values[i],("original-node",d,i),"homogeneous jet or simple-node evaluation",
                    dict(frame=frame,degree=d,node=i,allCurveParents=parent,
                         tripleJets=(w0,w1,w2),curveCoefficients=Q,actualRows=gram,
                         lambda_g=lam,beta_g=beta,alpha_g=alpha,delta_g=dg,
                         actualNode=U[i],gamma=g,omega=f["omega"],
                         rawSimpleCoordinates=(x,y),simpleScales=(f["Gamma_B"],f["Gamma_C"])))
            return tuple(converted)
        low15=(extract(3,0,model["lowP"])+extract(2,16,model["lowN"])
               +basis[27:32])
        low_labels=("P0","P1","P2","PB","PC","N0","N1","N2","NB","NC",
                    "E0","E1","E2","EB","EC")
        dvec=model["dvec"]
        physical=dict(a=params["a"],b=params["b"],c=params["c"],kappa=params["kappa"],
                      p=gram[0][2],q=gram[1][2],s=gram[2][2],u=gram[0][3],
                      v=gram[0][4],w=gram[1][3],r=gram[1][4],
                      h=gram[2][3],j=gram[2][4],ell=gram[3][4],
                      m=dvec[0],nu=dvec[1],d2=dvec[2],B=dvec[3],C=dvec[4],
                      F=model["Factual"])
        remember("EXACT_TRUE_RAW_33_AND_COMPLETE_15_LOW_PARENT_EVALUATIONS",
                 dict(frame=frame,originalBasis=basis,lowLabels=low_labels,
                      lowOrdinaryImages=low15,allRawTraceGramOperands=physical))
        return dict(frame=frame,basis=basis,low15=low15,lowLabels=low_labels,physical=physical)

    return dict(make_frame=make_frame)

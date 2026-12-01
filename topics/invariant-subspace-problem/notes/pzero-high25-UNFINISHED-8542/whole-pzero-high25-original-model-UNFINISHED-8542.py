# Whole p=0, full 25 actual sources: original Frobenius P/N/mean.
# INCOMPLETE STATIC DRAFT. NOT REGISTERED. DO NOT IMPORT OR EXECUTE.
# QA2 is an actual epsilon^2 query. Z2=kappa*QA2 is its TRACE-normal
# coordinate; these names are never identified.

def make_original_models(runtime, finite):
    remember=runtime["remember"]
    tick=runtime["tick"]
    FF=finite["FiniteFraction"]

    def quotient(a,b,name):
        return a.divide(b,runtime["unit_origin"](name,b))

    def vadd(x,y):
        assert len(x)==len(y)==5
        return [a+b for a,b in zip(x,y)]
    def vscale(x,a):
        return [a*b for b in x]
    def vmul(x,y):
        return [x[0]*y[0],
                x[0]*y[1]+x[1]*y[0],
                x[0]*y[2]+x[1]*y[1]+x[2]*y[0],
                x[3]*y[3],x[4]*y[4]]
    def vsum(values,zero):
        out=[zero for _ in range(5)]
        for value in values:
            out=vadd(out,value)
        return out

    def frobenius_model(parameters,rows,zero,one,label):
        a,b,c,kappa=(parameters[n] for n in ("a","b","c","kappa"))
        T0,T1,T2,TB,TC=rows
        unit=[one,zero,zero,one,one]
        def trace(x):
            return a*x[0]+kappa*x[2]+b*x[3]+c*x[4]
        def operator(x):
            return vsum([vscale(T0,a*x[0]+kappa*x[2]),
                         vscale(T1,kappa*x[1]),vscale(T2,kappa*x[0]),
                         vscale(TB,b*x[3]),vscale(TC,c*x[4])],zero)
        dvec=operator(unit)
        Factual=trace(dvec)/2
        def ppolar(x,y,z):
            return (trace(vmul(vmul(x,y),z))/2-
                    (trace(x)*trace(vmul(y,z))+
                     trace(y)*trace(vmul(x,z))+
                     trace(z)*trace(vmul(x,y)))/2+
                    trace(x)*trace(y)*trace(z))
        def P(x):
            tx=trace(x)
            return trace(vmul(vmul(x,x),x))/2-3*tx*trace(vmul(x,x))/2+tx**3
        def N(x):
            tx=trace(x)
            return (trace(vmul(dvec,vmul(x,x)))/2-
                    Factual*trace(vmul(x,x))/2-
                    tx*trace(vmul(dvec,x))+Factual*tx**2+
                    trace(vmul(x,operator(x)))/4)
        def BN(x,y):
            return (trace(vmul(dvec,vmul(x,y)))-
                    Factual*trace(vmul(x,y))-
                    trace(x)*trace(vmul(dvec,y))-
                    trace(y)*trace(vmul(dvec,x))+
                    2*Factual*trace(x)*trace(y)+
                    (trace(vmul(x,operator(y)))+
                     trace(vmul(y,operator(x))))/4)
        casimir=vsum([vscale(vmul(T0,T0),a),
                      vscale(vmul(T0,T2),2*kappa),
                      vscale(vmul(T1,T1),kappa),
                      vscale(vmul(TB,TB),b),
                      vscale(vmul(TC,TC),c)],zero)
        mean=vsum([casimir,vscale(operator(dvec),-2),
                   vscale(vmul(dvec,dvec),-2),vscale(dvec,4*Factual)],zero)
        lowP=[P(T0),3*ppolar(T0,T0,T1),
              3*ppolar(T0,T0,T2)+3*ppolar(T0,T1,T1),P(TB),P(TC)]
        lowN=[N(T0),BN(T0,T1),BN(T0,T2)+N(T1),N(TB),N(TC)]
        remember("ACTUAL_SAME_D_TRACE_FROBENIUS_MODEL",
                 dict(label=label,a=a,b=b,c=c,kappa=kappa,rows=rows,unit=unit,
                      dvec=dvec,Factual=Factual,casimir=casimir,mean=mean,
                      lowP=lowP,lowN=lowN,
                      meanOrder=("E0","E1","E2","EB","EC")))
        return dict(trace=trace,multiply=vmul,operator=operator,dvec=dvec,
                    Factual=Factual,P=P,N=N,BN=BN,P3=ppolar,mean=mean,
                    lowP=lowP,lowN=lowN,rows=rows,zero=zero,one=one)

    def central_P_model(parameters,zero,one,label):
        # P depends only on the actual trace and multiplication. The same
        # trace is retained; no D-dependent quantity is frozen or replaced.
        a,b,c,kappa=(parameters[n] for n in ("a","b","c","kappa"))
        def trace(x):
            return a*x[0]+kappa*x[2]+b*x[3]+c*x[4]
        def ppolar(x,y,z):
            return (trace(vmul(vmul(x,y),z))/2-
                    (trace(x)*trace(vmul(y,z))+trace(y)*trace(vmul(x,z))+
                     trace(z)*trace(vmul(x,y)))/2+
                    trace(x)*trace(y)*trace(z))
        def P(x):
            tx=trace(x)
            return trace(vmul(vmul(x,x),x))/2-3*tx*trace(vmul(x,x))/2+tx**3
        remember("ACTUAL_P_TRIANGULAR_TRACE",
                 dict(label=label,a=a,b=b,c=c,kappa=kappa,
                      originalMultiplication="epsilon^3=0; B,C simple"))
        return dict(trace=trace,P=P,P3=ppolar,zero=zero,one=one)

    def canonical_rows(p,zero,one):
        return [
            [zero,zero,zero,one,p["t"]],
            [zero,zero,p["q"],p["w"],p["rjet"]],
            [zero,p["q"],p["s"],p["hjet"],p["jjet"]],
            [one,p["w"],p["hjet"],zero,p["ell"]],
            [p["t"],p["rjet"],p["jjet"],p["ell"],zero]
        ]

    def query_coefficients(p,YB,YC,zero):
        q0,s0,r0,b3=(p[name] for name in ("q0","s0","r0","b3"))
        G,beta_g,alpha_g,delta_g=(p[name] for name in ("G","beta_g","alpha_g","delta_g"))
        k0=[zero,zero,zero,-q0,5,-r0]
        k1=[zero,zero,q0,b3,5*r0,-1]
        k2=[zero,q0,s0,-4*r0,5,zero]
        QA0=[G*x for x in k0]
        QA1=[G*(x+beta_g*y) for x,y in zip(k1,k0)]
        QA2=[G*(x+alpha_g*y+delta_g*z) for x,y,z in zip(k2,k1,k0)]
        Z2=[p["kappa"]*x for x in QA2]
        Q=[[QA0[i],QA1[i],QA2[i],YB[i],YC[i]] for i in range(6)]
        remember("ACTUAL_QUERY_QA2_AND_TRACE_Z2_DISTINCT",
                 dict(k0=k0,k1=k1,k2=k2,QA0=QA0,QA1=QA1,QA2=QA2,
                      kappa=p["kappa"],Z2=Z2,YB=YB,YC=YC,Q=Q))
        return Q

    def P_coefficients(model,Q,limit=15):
        out=[model["zero"] for _ in range(limit+1)]
        for i in range(6):
            for j in range(i,6):
                for k in range(j,6):
                    if i+j+k>limit:
                        break
                    multiplicity=1 if i==j==k else (3 if i==j or j==k else 6)
                    out[i+j+k]=out[i+j+k]+multiplicity*model["P3"](Q[i],Q[j],Q[k])
        return out

    def N_coefficients(model,Q,limit=10):
        out=[model["zero"] for _ in range(limit+1)]
        for i in range(6):
            for j in range(i,6):
                if i+j>limit:
                    break
                term=model["N"](Q[i]) if i==j else model["BN"](Q[i],Q[j])
                out[i+j]=out[i+j]+term
        return out

    class Dual:
        # Only an auxiliary coefficient extractor. The caller supplies the
        # jet-order proof 2*parameterOrder > requestedCoefficient.
        __slots__=("a","b","zero")
        def __init__(self,a,b=None):
            self.a=a
            self.zero=FF(a.ring,0)
            self.b=self.zero if b is None else b
        def coerce(self,x):
            if isinstance(x,Dual):
                return x
            return Dual(self.a.coerce(x))
        def __neg__(self):
            return Dual(-self.a,-self.b)
        def __add__(self,x):
            x=self.coerce(x)
            return Dual(self.a+x.a,self.b+x.b)
        __radd__=__add__
        def __sub__(self,x):
            return self+(-self.coerce(x))
        def __rsub__(self,x):
            return self.coerce(x)+(-self)
        def __mul__(self,x):
            x=self.coerce(x)
            return Dual(self.a*x.a,self.a*x.b+self.b*x.a)
        __rmul__=__mul__
        def __truediv__(self,x):
            if isinstance(x,(int,runtime["fmpq"])):
                return Dual(self.a/x,self.b/x)
            raise TypeError("auxiliary dual division needs its actual constant head")
        def divide(self,x,origin):
            x=self.coerce(x)
            x.b.numerator_zero(("auxiliary-constant-denominator",origin))
            return Dual(self.a.divide(x.a,origin),self.b.divide(x.a,origin))
        def __pow__(self,n):
            assert isinstance(n,int) and n>=0
            if n==0:
                return self.coerce(1)
            return Dual(self.a**n,n*(self.a**(n-1))*self.b)
        def __bool__(self):
            return bool(self.a) or bool(self.b)

    def restore_C_coefficients(p,YB,label,dual=False):
        zero=Dual(FF(p["t"].a.ring,0)) if dual else FF(p["t"].ring,0)
        one=zero.coerce(1)
        model=central_P_model(p,zero,one,(label,"P-only-actual-trace"))
        YC=[p["t"]]+[zero for _ in range(5)]
        dC=-3*p["V"]*p["qstar"]
        for j in range(1,6):
            tick()
            before=list(YC)
            Q=query_coefficients(p,YB,YC,zero)
            pj=P_coefficients(model,Q,j)[j]
            YC[j]=quotient(-pj,dC,"actual_DP_T0_eC_minus3Vqstar")
            if dual and j<label[-1]:
                YC[j].b.numerator_zero((label,"YC-parameter-order",j))
            remember("FULL_P0_TO_P5_TRIANGULAR_RETURN",
                     dict(label=label,coefficient=j,YB=YB,
                          previousYC=before,actualPj=pj,
                          actualPaidHead=dC,recoveredYCj=YC[j],
                          noLeadingCubicHeadInverted=True))
        return YC

    def restore_first_whole_column(p,label):
        ring=p["t"].ring
        zero,one=FF(ring,0),FF(ring,1)
        u=p["u_position"]
        v=p["a2"]*u*u+p["a1"]*u+p["a0"]
        YB=[one,u,v,zero,zero,zero]
        head=p["chi"]*p["qstar"]*p["delta"]**2
        for j in (3,4,5):
            tick()
            ndegree=j+2
            assert ndegree<2*j
            dp={key:Dual(value) if isinstance(value,FF) else value for key,value in p.items()}
            # All scalar constants are explicitly lifted to the same dual ring.
            for key in ("q0","s0","r0","b3"):
                dp[key]=Dual(FF(ring,p[key]))
            dy=[Dual(value) for value in YB]
            dy[j]=Dual(zero,one)
            dYC=restore_C_coefficients(dp,dy,(label,"recover-N",j),dual=True)
            dmodel=frobenius_model(dp,canonical_rows(dp,Dual(zero),Dual(one)),
                                  Dual(zero),Dual(one),(label,"N-head",j))
            dQ=query_coefficients(dp,dy,dYC,Dual(zero))
            coefficient=N_coefficients(dmodel,dQ,ndegree)[ndegree]
            coefficient.b.cleared_equal(head,(label,"actual-N-head",ndegree))
            YB[j]=quotient(-coefficient.a,head,"chi_qstar_delta_squared")
            remember("ACTUAL_HIGH_N_TRIANGULAR_RECOVERY",
                     dict(label=label,coefficient=ndegree,recoveredYDegree=j,
                          parameterJetOrder=j,firstPossibleQuadraticJetOrder=2*j,
                          requestedCoefficient=ndegree,
                          actualConstant=coefficient.a,actualLinear=coefficient.b,
                          paidHead=head,recoveredValue=YB[j],
                          dualOnlyAuxiliaryExtractor=True))
        YC=restore_C_coefficients(p,YB,(label,"final-C"),dual=False)
        model=frobenius_model(p,canonical_rows(p,zero,one),
                              zero,one,(label,"final-low-model"))
        Q=query_coefficients(p,YB,YC,zero)
        pcoeff=P_coefficients(model,Q)
        ncoeff=N_coefficients(model,Q)
        for i in range(6):
            pcoeff[i].numerator_zero((label,"actual-P-low-return",i))
        for i in range(8):
            ncoeff[i].numerator_zero((label,"actual-N-low-return",i))
        return dict(YB=YB,YC=YC,Q=Q,model=model,Pcoeff=pcoeff,Ncoeff=ncoeff)

    def fixed_K(A):
        if A==2:
            q0,s0,r0,b3=-16,-42,3,16
        elif A==-6:
            q0,s0,r0,b3=144,-234,-5,112
        else:
            raise AssertionError("not one of the two complete original A components")
        K=[[0,0,0,-q0,5,-r0],
           [0,0,q0,b3,5*r0,-1],
           [0,q0,s0,-4*r0,5,0],
           [-q0,b3,-4*r0,-8,0,0],
           [5,5*r0,5,0,0,0],
           [-r0,-1,0,0,0,0]]
        return K,(q0,s0,r0,b3)

    def rational_inverse(K,label):
        q=runtime["fmpq"]
        n=len(K)
        M=[[q(x) for x in row]+[q(int(i==j)) for j in range(n)]
           for i,row in enumerate(K)]
        steps=[]
        for column in range(n):
            row=next((r for r in range(column,n) if M[r][column]),None)
            assert row is not None
            if row!=column:
                M[row],M[column]=M[column],M[row]
            pivot=M[column][column]
            M[column]=[x/pivot for x in M[column]]
            for r in range(n):
                if r==column or not M[r][column]:
                    continue
                c=M[r][column]
                M[r]=[x-c*y for x,y in zip(M[r],M[column])]
            steps.append(dict(column=column,selectedRow=row,pivot=pivot,
                              actualMatrix=[list(row) for row in M]))
        inv=[row[n:] for row in M]
        assert all(sum((q(K[i][k])*inv[k][j] for k in range(n)),q(0))==int(i==j)
                   for i in range(n) for j in range(n))
        assert all(sum((inv[i][k]*q(K[k][j]) for k in range(n)),q(0))==int(i==j)
                   for i in range(n) for j in range(n))
        remember("FIXED_QQ_K_TWO_SIDED_INVERSE",
                 dict(label=label,K=K,inverse=inv,completeElimination=steps))
        return inv

    def bilinear_K(K,x,y,zero):
        out=zero
        for i in range(6):
            for j in range(6):
                if K[i][j]:
                    out=out+x[i]*y[j]*K[i][j]
        return out

    def inverse_K_column(Kinv,Y,zero):
        out=[]
        for row in Kinv:
            a=zero
            for coefficient,value in zip(row,Y):
                if coefficient:
                    a=a+value*coefficient
            out.append(a)
        return out

    def build_all_twentyfive(p,A,label):
        data=restore_first_whole_column(p,label)
        model,Q=data["model"],data["Q"]
        ring=p["t"].ring
        zero,one=FF(ring,0),FF(ring,1)
        K,_=fixed_K(A)
        Kinv=rational_inverse(K,(label,"K"))
        vB=inverse_K_column(Kinv,data["YB"],zero)
        vC=inverse_K_column(Kinv,data["YC"],zero)
        HB=[vB[j]*vB[5]**(4-j)-vB[4]**(5-j) for j in range(4)]
        HC=[vC[j]*vC[5]**(4-j)-vC[4]**(5-j) for j in range(4)]
        Rell=p["G"]*p["ell"]-bilinear_K(K,vB,vC,zero)
        low=[model["lowP"][3],model["lowP"][4],
             model["lowN"][3],model["lowN"][4],
             p["kappa"]*model["mean"][2],
             model["mean"][3],model["mean"][4]]
        sources=low+HB+HC+[Rell]+data["Pcoeff"][6:14]+[data["Ncoeff"][8]]
        labels=["PB","PC","NB","NC","kappaE2","EB","EC"]+[
            "HB"+str(i) for i in range(4)]+["HC"+str(i) for i in range(4)]+[
            "Rell"]+["P"+str(i) for i in range(6,14)]+["N8"]
        assert len(sources)==len(labels)==25
        QB=bilinear_K(K,vB,vB,zero)
        QC=bilinear_K(K,vC,vC,zero)
        r2C=(data["YC"][2]+p["alpha_g"]*data["YC"][1]+
             p["delta_g"]*p["t"]-p["jjet"])
        physical_rows=[
            [zero,zero,zero,one,p["t"]],
            [zero,zero,p["G"]*p["q0"],
             data["YB"][1]+p["beta_g"],
             data["YC"][1]+p["beta_g"]*p["t"]],
            [zero,p["G"]*p["q0"],
             p["G"]*(p["s0"]+2*p["alpha_g"]*p["q0"]),
             data["YB"][2]+p["alpha_g"]*data["YB"][1]+p["delta_g"],
             data["YC"][2]+p["alpha_g"]*data["YC"][1]+p["delta_g"]*p["t"]],
            [one,data["YB"][1]+p["beta_g"],
             data["YB"][2]+p["alpha_g"]*data["YB"][1]+p["delta_g"],
             quotient(QB,p["G"],"actual_G_sigma_gamma_squared"),
             quotient(bilinear_K(K,vB,vC,zero),p["G"],"actual_G_sigma_gamma_squared")],
            [p["t"],data["YC"][1]+p["beta_g"]*p["t"],
             data["YC"][2]+p["alpha_g"]*data["YC"][1]+p["delta_g"]*p["t"],
             quotient(bilinear_K(K,vB,vC,zero),p["G"],"actual_G_sigma_gamma_squared"),
             quotient(QC,p["G"],"actual_G_sigma_gamma_squared")]
        ]
        physical=frobenius_model(p,physical_rows,zero,one,(label,"actual-physical-Gram"))
        physicalP=P_coefficients(physical,Q)
        physicalN=N_coefficients(physical,Q)
        original32=physicalP+physicalN+physical["mean"]
        assert len(original32)==32
        remember("ALL_25_ACTUAL_SOURCES_AND_32_PHYSICAL_ROWS",
                 dict(label=label,A=A,K=K,Kinv=Kinv,parameters=p,
                      labels=labels,sources=sources,
                      numerator=[x.n for x in sources],
                      denominator=[x.d for x in sources],
                      allFractionRoots=[x.node for x in sources],
                      YB=data["YB"],YC=data["YC"],Q=Q,
                      vB=vB,vC=vC,lambdaB=vB[5],lambdaC=vC[5],
                      HB=HB,HC=HC,QB=QB,QC=QC,Rell=Rell,r2C=r2C,
                      lowModel=model["rows"],physicalModel=physical_rows,
                      lowF=model["Factual"],physicalF=physical["Factual"],
                      actualOriginal32=original32,
                      originalLabels=["P"+str(i) for i in range(16)]+[
                          "N"+str(i) for i in range(11)]+[
                          "E0","E1","E2","EB","EC"],
                      extraOriginalLabel="p"))
        data.update(sources=sources,labels=labels,K=K,Kinv=Kinv,vB=vB,vC=vC,
                    HB=HB,HC=HC,QB=QB,QC=QC,Rell=Rell,r2C=r2C,
                    physical=physical,original32=original32)
        return data

    return dict(quotient=quotient,vadd=vadd,vmul=vmul,vscale=vscale,
                frobenius_model=frobenius_model,central_P_model=central_P_model,
                canonical_rows=canonical_rows,
                query_coefficients=query_coefficients,P_coefficients=P_coefficients,
                N_coefficients=N_coefficients,Dual=Dual,
                restore_C_coefficients=restore_C_coefficients,
                restore_first_whole_column=restore_first_whole_column,
                fixed_K=fixed_K,build_all_twentyfive=build_all_twentyfive)

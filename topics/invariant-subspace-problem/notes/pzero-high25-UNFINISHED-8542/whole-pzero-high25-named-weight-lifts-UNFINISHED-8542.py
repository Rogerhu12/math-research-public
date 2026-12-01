# Literal physical arithmetic lift of the new weight formulae (no field
# splitting, search, gcd or legacy mathematical entry is invoked here).
# Static source, currently unregistered. The input is an already selected
# prefix/chart with its actual scalar values and an ordinary base Scope.
def make_named_weight_lifts(runtime,ordinary,models,kernels,scope,substitution,lift_values,
        original_snapshot,current_snapshot,actual_old_unit,swap,A,evaluation=None,stop_before=None):
    q=runtime["fmpq"]
    E=scope.E
    K=scope.kernel
    ring=K.ring
    CpZ,Cpxi,Cpe,Cpz=kernels["variables"]
    coerce=lift_values["coerce"]
    gen=lift_values["generator"]
    class Names:
        def __init__(self):
            self.values={}
            self.expected=original_snapshot
            self.unpaid=None
        def get(self,name):return self.values[name]
        def inv(self,name):return self.values["inverse:"+name]
        def set(self,name,value):
            value=coerce(value)
            if name in self.expected:
                value.check(self.expected[name],name)
            self.values[name]=value
            return value
        def pay(self,name,operand,role):
            if name==stop_before:
                self.unpaid=(name,operand,role)
                return False
            inverse=ring.coerce(self.expected["inverse:"+name])
            witness,fee,source=actual_old_unit(name=name,operand=operand.raw,
                              role=role,scope=scope,currentValues=dict(self.values))
            self.set("inverse:"+name,operand.invert(inverse,witness,fee,source))
            return True
        def chart_inverse(self,name):
            operand=self.get(name)
            inv=ring.coerce(self.expected["inverse:"+name])
            vi=K.lift(inv)
            witness=substitution["evaluate"](vi)
            fee=scope.ordinary_zero(kernels["one"]-K.lift(operand.finite)*vi,
                                    (K.label,"same-chart-inverse",name))-operand.fee.scale(witness)
            fee.bind(E*(ordinary["one"]-witness*operand.raw),(K.label,name),
                     "finite unit in this selected physical projector only",
                     dict(source=operand,algebra=ring.id,actualInverse=inv,
                          scope=scope.origin,physicalWitness=witness))
            self.set("inverse:"+name,operand.invert(inv,witness,fee,
                     dict(kind="selected-chart-only",name=name,scope=scope.origin)))
    c=Names()
    c.set("z",gen(Cpz,original_snapshot["z"],"z"))
    c.set("e",gen(Cpe,original_snapshot["e"],"e"))
    def recover_pure():
        z,e=c.get("z"),c.get("e")
        for name,value in (("r",1-z),("g",2-z),("k",3-4*z),
                           ("h_unpaid",4-3*z),
                           ("Db",(1-z)*(2-z)+e*(2-3*z+2*z*z)),
                           ("H",2-z+2*e*(4-3*z)),
                           ("Lb",1-z+e*(3-2*z)),
                           ("f",z/2-e*(1-z))):
            c.set(name,value)
        for name,parent in (
            ("z","4247:moment-V"),
            ("r","4257:trace-quadratic-r"),
            ("g","4260:entire-a-half-exclusion"),
            ("k","4267:entire-threequarters-exclusion"),
            ("e","4267:old-Y"),
            ("Db","4267:ordinary-denominator-payment"),
            ("H","4267:ordinary-pi-H-payment"),
            ("Lb","4267:actual-P2-and-Dcal"),
            ("f","4264:entire-F-zero-exclusion")):
            if not c.pay(name,c.get(name),parent):
                return None
        z,e,r,g,k,H,Db=(c.get(n) for n in ("z","e","r","g","k","H","Db"))
        c.set("a",k*e*c.inv("H"))
        c.set("n",1-c.get("a"))
        c.set("fminus1",c.get("f")-1)
        if not c.pay("n",c.get("n"),"4272:entire-n-zero-exclusion"):
            return None
        if not c.pay("fminus1",c.get("fminus1"),"4257:whole-p0-F-minus-m"):
            return None
        z,e,r,k,H,Db=(c.get(n) for n in ("z","e","r","k","H","Db"))
        U=z*k*e*c.inv("Db")
        pi=z*r*H*c.inv("Db")
        S=U+2
        Delta=S*S-4*pi
        for name,value in (("U",U),("pi",pi),("S",S),("Delta",Delta),
                           ("Uminus1",U-1),("Bzero",1-H/2),
                           ("betabar",(e*(2*z-1)-c.get("g"))*c.inv("z")),
                           ("Ktheta",-z*z*H*c.get("Lb")*c.inv("Db")/2)):
            c.set(name,value)
        # The following two are old physical supports. They are treated after
        # the whole E/G algebra is finite and retain their entire nil parts.
        if not c.pay("Delta",c.get("Delta"),"4276:ordered-old-base-edge-difference"):
            return None
        if not c.pay("Uminus1",c.get("Uminus1"),"4257:mathsf-A-ordinary-unit"):
            return None
        # Product inverses are literal products of the already paid operands.
        c.set("inverse:U",c.get("Db")*c.inv("z")*c.inv("k")*c.inv("e"))
        c.set("inverse:pi",c.get("Db")*c.inv("z")*c.inv("r")*c.inv("H"))
        c.set("inverse:Ktheta",-2*c.get("Db")*c.inv("z")**2*
              c.inv("H")*c.inv("Lb"))
        c.set("inverse:a",c.get("H")*c.inv("k")*c.inv("e"))
        return c
    def recover_ordered():
        c.set("xi",gen(Cpxi,original_snapshot["xi"],"ordered-xi"))
        c.set("eta",c.get("S")-c.get("xi"))
        difference=c.get("xi")-c.get("eta")
        c.set("inverse:xi",c.get("eta")*c.inv("pi"))
        c.set("inverse:eta",c.get("xi")*c.inv("pi"))
        c.set("orderedDifference",difference)
        c.set("inverse:orderedDifference",difference*c.inv("Delta"))
        xi,eta,n=(c.get(k) for k in ("xi","eta","n"))
        c.set("m",c.inv("xi"))
        c.set("t",eta*c.inv("xi"))
        c.set("tminus1",(eta-xi)*c.inv("xi"))
        c.set("inverse:t",xi*c.inv("eta"))
        c.set("inverse:tminus1",-xi*c.inv("orderedDifference"))
        c.set("b",(1-n*eta)*c.inv("orderedDifference"))
        c.set("c",(n*xi-1)*c.inv("orderedDifference"))
        for name in ("b","c"):
            if not c.pay(name,c.get(name),"original-simple-trace-unit"):
                return None
        # M=1 pure variables and the u=1 physical low Gram have distinct scale.
        m,t,z,e=(c.get(n) for n in ("m","t","z","e"))
        c.set("F",m*c.get("f"))
        c.set("V",m*m*z/2)
        c.set("inverse:m",c.get("xi"))
        c.set("inverse:V",2*c.get("xi")**2*c.inv("z"))
        c.set("ellbar",-2*e*c.get("Delta"))
        c.set("ell",m*c.get("ellbar"))
        c.set("Bbar",c.get("Bzero")+e*c.get("xi"))
        c.set("Cbar",c.get("Bzero")+e*c.get("eta"))
        c.set("B",m*c.get("Bbar"))
        c.set("C",m*c.get("Cbar"))
        c.set("beta",-(1+c.get("betabar")*c.get("xi"))*c.inv("tminus1"))
        c.set("Dcal",(m*c.get("tminus1"))**2*c.get("Ktheta"))
        c.set("inverse:Dcal",c.get("xi")**2*c.inv("tminus1")**2*c.inv("Ktheta"))
        c.set("L",-c.get("U")*c.inv("xi"))
        c.set("inverse:L",-c.get("xi")*c.inv("U"))
        c.set("mathsfA",c.get("Uminus1")*c.inv("xi"))
        c.set("inverse:mathsfA",c.get("xi")*c.inv("Uminus1"))
        c.set("qstar",-c.get("a")*c.inv("tminus1"))
        c.set("inverse:qstar",-c.get("tminus1")*c.inv("a"))
        qstar,alpha=c.get("qstar"),c.get("c")+c.get("qstar")
        c.set("alpha",alpha)
        c.set("HB",c.get("B")-c.get("a")-c.get("c")*c.get("ell"))
        c.set("HC",c.get("C")-c.get("a")*t-c.get("b")*c.get("ell"))
        c.set("Hdiff",c.get("HC")-t*c.get("HB"))
        c.set("SA",2*(c.get("F")-c.get("b")*c.get("B")-
                     c.get("c")*c.get("C")+c.get("b")*c.get("c")*c.get("ell")))
        c.set("M2",2*c.get("F")-c.get("a")*m-
              c.get("b")*c.get("B")-c.get("c")*c.get("C"))
        c.set("AT",alpha*alpha-c.get("c")/2)
        c.set("Bbeta",c.get("V")*c.get("beta")**2-c.get("AT"))
        c.set("Gamma",c.get("V")/2+c.get("Dcal")*c.get("Bbeta"))
        c.set("chi",-c.get("V")*c.get("beta")+c.get("c")*t/2-m*alpha)
        if not c.pay("chi",c.get("chi"),"4207:entire-p0-chi-zero-exclusion"):
            return None
        c.set("ThetaB",(c.get("chi")*c.get("Hdiff")-c.get("Gamma"))*
              c.inv("Dcal")*c.inv("chi")/2)
        c.set("ThetaC",c.get("ThetaB")+c.inv("t"))
        return c
    def actual_swap():
        old=dict(c.values)
        t,ti=old["t"],old["inverse:t"]
        transform={
            "xi":old["eta"],"eta":old["xi"],"inverse:xi":old["inverse:eta"],
            "inverse:eta":old["inverse:xi"],
            "orderedDifference":-old["orderedDifference"],
            "inverse:orderedDifference":-old["inverse:orderedDifference"],
            "b":old["c"],"c":old["b"],"inverse:b":old["inverse:c"],
            "inverse:c":old["inverse:b"],"m":old["m"]*ti,
            "inverse:m":old["inverse:m"]*t,"t":ti,"inverse:t":t,
            "tminus1":-old["tminus1"]*ti,
            "inverse:tminus1":-t*old["inverse:tminus1"],
            "F":old["F"]*ti,"V":old["V"]*ti**2,
            "inverse:V":old["inverse:V"]*t**2,
            "ell":old["ell"]*ti,"B":old["C"]*ti,"C":old["B"]*ti,
            "Bbar":old["Cbar"],"Cbar":old["Bbar"],
            "beta":-t-t*t*old["beta"],
            "Dcal":old["Dcal"]*ti**4,"inverse:Dcal":old["inverse:Dcal"]*t**4,
            "L":old["L"]*ti,"inverse:L":old["inverse:L"]*t,
            "mathsfA":old["mathsfA"]*ti,
            "inverse:mathsfA":old["inverse:mathsfA"]*t,
            "qstar":-t*old["qstar"],"inverse:qstar":-ti*old["inverse:qstar"],
            "alpha":old["b"]-t*old["qstar"],
            "HB":old["HC"]*ti,"HC":old["HB"]*ti,
            "SA":old["SA"]*ti,"M2":old["M2"]*ti,
            "chi":-old["chi"],"inverse:chi":-old["inverse:chi"]}
        for name,value in transform.items():
            c.set(name,value)
        c.set("Hdiff",c.get("HC")-c.get("t")*c.get("HB"))
        c.set("AT",c.get("alpha")**2-c.get("c")/2)
        c.set("Bbeta",c.get("V")*c.get("beta")**2-c.get("AT"))
        c.set("Gamma",c.get("V")/2+c.get("Dcal")*c.get("Bbeta"))
        c.set("ThetaB",(c.get("chi")*c.get("Hdiff")-c.get("Gamma"))*
              c.inv("Dcal")*c.inv("chi")/2)
        c.set("ThetaC",c.get("ThetaB")+c.inv("t"))
        c.chart_inverse("ThetaB")
    def coefficients():
        K,(q0,s0,r0,b3)=models["fixed_K"](A)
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
        d=[-r0,5,-q0];edge=[-1,5*r0,b3,q0];f=[0,5,-4*r0,s0,q0]
        def product(v,w,n):
            return sum((v[i]*w[n-i] for i in range(len(v)) if 0<=n-i<len(w)),0)
        for n in range(7):
            value=(product(f,d,n)-a2*product(edge,edge,n)
                      -a1*product(edge,d,n)-a0*product(d,d,n))
            c.set("RAcoef:"+str(n),value)
    if recover_pure() is None or stop_before=="ordered-quadratic":
        return c.values,c.unpaid
    if recover_ordered() is None or stop_before=="ThetaB":
        return c.values,c.unpaid
    c.expected=current_snapshot
    if swap:
        actual_swap()
    else:
        c.chart_inverse("ThetaB")
    coefficients()
    if evaluation is not None:
        value=coerce(0)
        for i in range(6,-1,-1):
            value=value*evaluation+c.get("RAcoef:"+str(i))
        c.set("RAevaluation",value)
        c.chart_inverse("RAevaluation")
    runtime["remember"]("ALL_NAMED_WEIGHT_AND_N3_N4_COEFFICIENT_PHYSICAL_LIFTS",
             dict(A=A,evaluation=evaluation,actualSwap=swap,completeValues=c.values,
                  originalSnapshot=original_snapshot,currentSnapshot=current_snapshot,
                  scope=scope.origin,physicalImages=substitution["images"]))
    return c.values,c.unpaid

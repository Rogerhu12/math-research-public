# Whole p=0, full 25 actual sources: weight fields and paid chart dispatch.
# INCOMPLETE STATIC DRAFT. NOT REGISTERED. DO NOT IMPORT OR EXECUTE.
# This module has no mathematical entry and is text-only until final registration.

def make_weight_dispatch(runtime, arithmetic, finite, mean_input):
    remember=runtime["remember"]
    emit=runtime["emit"]
    tick=runtime["tick"]
    Field=arithmetic["Field"]
    CF=arithmetic["CF"]
    FieldAlgebra=finite["FieldAlgebra"]
    Tower=finite["Tower"]
    Restriction=finite["Restriction"]
    split=arithmetic["unit_nil_split"]
    UP0,UP1=arithmetic["UP0"],arithmetic["UP1"]
    native=mean_input["context"]

    def map_polynomial(coefficients,field):
        return [field.element(c) for c in coefficients]

    def polynomial_lift(coefficients):
        data={}
        for j,c in enumerate(coefficients):
            for i in range(int(c.v.degree())+1):
                if c.v[i]:
                    data[(i,j)]=c.v[i]
        return native.from_dict(data)

    def gcd_model(field,index):
        Ec=map_polynomial(mean_input["Ec"],field)
        Gc=map_polynomial(mean_input["Gc"],field)
        Cc=map_polynomial(mean_input["Cc"],field)
        assert Ec or Gc
        g,U,V=arithmetic["pxgcd"](Ec,Gc,field,("new-weight-gcd",index))
        assert g and len(g)<=6
        assert g[-1]==field.one
        Eg,Er=arithmetic["pdiv"](Ec,g,field,("E-by-g",index))
        Gg,Gr=arithmetic["pdiv"](Gc,g,field,("G-by-g",index))
        assert not Er and not Gr
        gp,Up,Vp=map(polynomial_lift,(g,U,V))
        phi_cp=native.from_dict({(i,0):field.phi[i]
                                 for i in range(int(field.phi.degree())+1)
                                 if field.phi[i]})
        difference=gp-Up*mean_input["E"]-Vp*mean_input["G"]
        rq,rr=divmod(difference,phi_cp)
        assert not rr
        assert gp==Up*mean_input["E"]+Vp*mean_input["G"]+phi_cp*rq
        origin=remember("COMPLETE_EG_MODEL_WITH_ACTUAL_PHI_ERROR",
                        dict(field=index,phi=field.phi,E=mean_input["E"],
                             G=mean_input["G"],C=mean_input["C"],
                             gcd=g,U=U,V=V,Equotient=Eg,Gquotient=Gg,
                             actualGcdLift=gp,actualULift=Up,actualVLift=Vp,
                             actualPhiCofactor=rq,
                             notFreeInOriginalPhiPower=True))
        return g,origin

    class Context:
        def __init__(self,ring,values,label,ancestry=()):
            self.ring=ring
            self.values={k:ring.coerce(v) for k,v in values.items()}
            self.label=label
            self.ancestry=list(ancestry)
            self.nil_closures=[]
            self.supports=[]
            self.swapped=False
        def get(self,name):
            return self.values[name]
        def set(self,name,value):
            self.values[name]=self.ring.coerce(value)
            return self.values[name]
        def inv(self,name):
            return self.get("inverse:"+name)
        def project(self,newring,reason):
            old=self.ring
            old_values=self.values
            self.ring=newring
            self.values={k:newring.coerce(v) for k,v in old_values.items()}
            event=remember("ACTUAL_WEIGHT_CONTEXT_PROJECTION",
                           dict(label=self.label,oldAlgebra=old.id,
                                newAlgebra=newring.id,reason=reason,
                                oldValues=old_values,newValues=self.values))
            self.ancestry.append(event)
        def clone(self,label):
            other=Context(self.ring,self.values,label,self.ancestry)
            other.nil_closures=list(self.nil_closures)
            other.supports=list(self.supports)
            other.swapped=self.swapped
            return other
        def pay(self,name,operand,parent):
            # Only an already proved original p0 unit can close the nil part.
            # The complete actual witness/error image is bound by bridge, not
            # by a fresh unbound variable or a source-name-only record.
            operand=self.ring.coerce(operand)
            origin=runtime["bridge"].bind_paid_unit(
                name=name,operand=operand,context=self,parent=parent)
            eu,en,inverse,record=split(
                self.ring,operand,self.ring.one,(self.label,"old-unit",name))
            self.supports.append(dict(name=name,operand=operand,origin=origin,
                                      completeResidualSplit=record))
            if en:
                closed=runtime["bridge"].paid_nil_component(
                    context=self,operand=operand,unit_origin=origin,
                    nil_idempotent=en,nil_exponent=record["nilExponent"],
                    actual_split=record)
                self.nil_closures.append(closed)
            if not eu:
                remember("WHOLE_WEIGHT_BLOCK_CLOSED_BY_PAID_SUPPORT",
                         dict(label=self.label,algebra=self.ring.id,name=name,
                              actualUnitOrigin=origin,split=record,
                              closedComponents=self.nil_closures))
                return False
            if eu!=self.ring.one:
                newring=Restriction(self.ring,eu,(self.label,"unit",name))
                self.project(newring,record)
                operand=newring.coerce(operand)
                inverse=newring.coerce(inverse)
            assert operand*inverse==self.ring.one
            self.set(name,operand)
            self.set("inverse:"+name,inverse)
            remember("PAID_WEIGHT_UNIT_INVERSE",
                     dict(label=self.label,name=name,algebra=self.ring.id,
                          operand=operand,inverse=inverse,unitOrigin=origin,
                          actualProduct=operand*inverse,
                          residualPhiErrorRetained=True))
            return True

    def pure_weights(context):
        c=context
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
        for name in ("U","pi","Ktheta","a"):
            assert c.get(name)*c.inv(name)==c.ring.one
        return c

    def ordered_weights(context):
        c=context
        qxi=(c.get("pi"),-c.get("S"),c.ring.one)
        origin=runtime["bridge"].ordered_weight_quadratic(c,qxi)
        tower=Tower(c.ring,qxi,"xi",origin)
        c.project(tower,origin)
        c.set("xi",tower.generator)
        c.set("eta",c.get("S")-c.get("xi"))
        difference=c.get("xi")-c.get("eta")
        # The following are exact identities in the complete quadratic,
        # including a nonreduced base and both ordered roots.
        assert c.get("xi")*c.get("eta")==c.get("pi")
        assert difference*difference==c.get("Delta")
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
        assert c.get("a")+c.get("b")+c.get("c")==c.ring.one
        assert c.get("b")+c.get("c")*c.get("t")==c.get("m")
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
        # These are literal normalized identities, not new source conditions.
        assert c.get("L")==2*c.get("m")-c.get("t")-1
        assert c.get("mathsfA")==c.get("t")+1-3*c.get("m")
        assert c.get("qstar")==(-c.get("c")*
            (2*c.get("V")+c.get("t")**2-2*c.get("m")*c.get("t"))*
            c.inv("V")/2)
        for name in ("m","t","tminus1","V","L","mathsfA","qstar","Dcal"):
            assert c.get(name)*c.inv(name)==c.ring.one
        c.set("ThetaB",(c.get("chi")*c.get("Hdiff")-c.get("Gamma"))*
              c.inv("Dcal")*c.inv("chi")/2)
        c.set("ThetaC",c.get("ThetaB")+c.inv("t"))
        remember("COMPLETE_M_ONE_TO_U_ONE_WEIGHT_MODEL",
                 dict(label=c.label,algebra=c.ring.id,values=c.values,
                      correctedParent="2e513363ec757436e02faba8b38d9cea00fec87a",
                      completeOriginalErrorMap=runtime["bridge"].weight_map(c)))
        return c

    def swapped_context(context,thetaC_inverse,label):
        c=context.clone(label)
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
        assert c.get("ThetaB")==-t*t*old["ThetaC"]
        c.set("inverse:ThetaB",-ti*ti*thetaC_inverse)
        assert c.get("ThetaB")*c.inv("ThetaB")==c.ring.one
        c.swapped=True
        event=runtime["bridge"].actual_BC_swap(
            context=c,previous_values=old,new_values=c.values,
            actual_33_label_map=dict(Pweight=3,Nweight=3,meanWeight=2,
                                     pWeight=1,simpleLabelsSwapped=True),
            scale=ti,deltaMultiplier=-ti**2,GMultiplier=ti,kappaMultiplier=1)
        c.ancestry.append(event)
        return c

    def theta_charts(context):
        c=context
        eu,en,ib,record=split(c.ring,c.get("ThetaB"),c.ring.one,
                             (c.label,"ThetaB-whole-unit-nil"))
        answer=[]
        if eu:
            u=c.clone((c.label,"ThetaB"))
            if eu!=u.ring.one:
                ring=Restriction(u.ring,eu,(u.label,"component"))
                u.project(ring,record)
                ib=ring.coerce(ib)
            u.set("inverse:ThetaB",ib)
            assert u.get("ThetaB")*u.inv("ThetaB")==u.ring.one
            u.ancestry.append(runtime["bridge"].chart_idempotent(u,record,"ThetaB"))
            answer.append(u)
        if en:
            n=c.clone((c.label,"ThetaC-on-ThetaB-nil"))
            if en!=n.ring.one:
                ring=Restriction(n.ring,en,(n.label,"component"))
                n.project(ring,record)
            # This is a finite geometric inverse, not a new physical head.
            exponent=record["nilExponent"]
            tb,t=n.get("ThetaB"),n.get("t")
            assert not tb**exponent
            series=n.ring.zero
            for j in range(exponent):
                series=series+(-t*tb)**j
            ic=t*series
            assert n.get("ThetaC")*ic==n.ring.one
            source=runtime["bridge"].theta_complement_inverse(
                n,record,ic,exponent,actual_geometric_sum=series)
            n.ancestry.append(source)
            answer.append(swapped_context(n,ic,(n.label,"actual-BC-swap")))
        remember("ALL_THETA_CHARTS_RESIDUAL_FIELD",
                 dict(label=c.label,algebra=c.ring.id,split=record,
                      returnedLabels=[x.label for x in answer],
                      preservesAllPhiPowerErrors=True))
        return answer

    def initial_field(index,phi,exponent):
        field=Field(phi,index)
        for j,support in enumerate(mean_input["pureZSupport"]):
            value=field.element(support)
            if not value:
                quotient,remainder=arithmetic["udiv"](
                    support,phi,("pure-z-support",index,j))
                assert not remainder
                assert quotient*phi==support
                closed=runtime["bridge"].pure_z_support_block(
                    index=index,phi=phi,exponent=exponent,
                    actual_support=support,exact_quotient=quotient,
                    actual_target=support**exponent,
                    actual_phi_power_cofactor=quotient**exponent,
                    coefficient=0)
                return dict(field=field,closed=closed,context=None)
        g,origin=gcd_model(field,index)
        if len(g)==1:
            closed=runtime["bridge"].gcd_one_field(
                index=index,phi=phi,exponent=exponent,
                exact_gcd_origin=origin)
            return dict(field=field,closed=closed,context=None)
        base=FieldAlgebra(field)
        ring=Tower(base,g,"e",origin)
        c=Context(ring,dict(z=ring.scalar(field.z),e=ring.generator),
                  ("whole-phi",index))
        root_context=c
        c=pure_weights(c)
        if c is not None:
            root_context=c
            c=ordered_weights(c)
        return dict(field=field,closed=None,context=c,
                    paidNilClosures=root_context.nil_closures,
                    originalMultiplicity=exponent,gcdOrigin=origin)

    return dict(Context=Context,initial_field=initial_field,pure_weights=pure_weights,
                ordered_weights=ordered_weights,theta_charts=theta_charts,
                swapped_context=swapped_context,gcd_model=gcd_model)

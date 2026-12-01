# Whole p=0: descend every model equation, multiplying by the actual
# nested projector. Static incomplete component. All source payments here
# are in original33 + phi + (original A - branch A). No projected unit
# or thick-root identity is put into this frame for free.

def make_scoped_model_descent(runtime,ordinary,kernels,substitution,gluing,pure,phi,A):
    C,expr=ordinary["Certificate"],ordinary["expr"]
    one,zero=ordinary["one"],ordinary["zero"]
    rows,labels=gluing["branch_frame"](phi,A)
    evaluate=substitution["evaluate"]
    cp1=kernels["one"]
    _,xi,e,z=kernels["variables"]
    remember=runtime["remember"]
    def empty(): return C(rows,labels)
    def check(c):
        assert c.labels==labels and tuple(g.i for g in c.generators)==tuple(v.i for v in rows)
    def embed(c):
        assert c.labels==labels[:len(c.labels)]
        assert tuple(g.i for g in c.generators)==tuple(v.i for v in rows[:len(c.labels)])
        return C(rows,labels,tuple(c.c)+(zero,)*(len(rows)-len(c.c)),c.value)
    class Scope:
        def __init__(self,kernel,E,idem_error,model_payments,origin):
            self.kernel,self.E,self.idem_error=kernel,expr(E),idem_error
            self.model_payments=tuple(model_payments)
            self.origin=origin
            assert len(self.model_payments)==len(kernel.generators)
            check(idem_error)
            for g,c in zip(kernel.generators,self.model_payments):
                check(c)
                assert c.value.i==(self.E*evaluate(g)).i
        def ordinary_zero(self,p,label):
            remainder,tags,rec=self.kernel.normal_return(p,label,self.kernel.ring.zero)
            assert not remainder
            total=empty()
            for q,cert in zip(tags,self.model_payments):
                total=total+cert.scale(evaluate(q))
            total.bind(self.E*evaluate(p),label,"all ordinary kernel generators paid on this scope",
                dict(actualKernel=rec,actualScope=self.E,physicalImages=substitution["images"],
                     alrdyPaid=self.model_payments,baseState=self.origin))
            return total
        def restrict(self,child):
            assert child.ring.parent is self.kernel.ring
            hcp=self.kernel.lift(child.ring.idempotent)
            h=evaluate(hcp)
            P=self.E*h
            inherited=self.ordinary_zero(hcp**2-hcp,(child.label,"parent-h-square"))
            square=inherited+self.idem_error.scale(h**2)
            square.bind(P**2-P,(child.label,"nested-square"),
                 "Pparent*(h^2-h)+(Pparent^2-Pparent)*h^2",
                 dict(parent=self.E,parentSquare=self.idem_error,h=h,parentReturn=inherited))
            assert child.generators[:-1]==self.kernel.generators[:len(self.kernel.divisors)]
            weighted=[]
            for g,cert in zip(child.generators[:-1],self.model_payments):
                p=cert.scale(h)
                p.bind(P*evaluate(g),(child.label,"nested-inherited-model"),
                       "multiply the already scoped equation by h",dict(parent=cert,h=h))
                weighted.append(p)
            last=inherited.scale(one)
            assert child.generators[-1]==hcp-cp1
            last.bind(P*evaluate(child.generators[-1]),(child.label,"selected-projection"),
                      "Pparent*h*(h-1)",dict(h=h,parent=self.E,fullParentReturn=inherited))
            return Scope(child,P,square,weighted+[last],dict(parent=self.origin,idempotent=h,
                        inherited=inherited,actualProjection=P,child=child.label))
        def split_defect(self,eu,en,label):
            u,n=self.kernel.lift(eu),self.kernel.lift(en)
            rec=self.ordinary_zero(cp1-u-n,(label,"actual-split-cover"))
            plus,minus=self.E*evaluate(u),self.E*evaluate(n)
            rec.bind(self.E-(plus+minus),label,"both complements in the same parent ring",
                     dict(parent=self.E,unitPart=eu,nilPart=en,physicalChildren=(plus,minus)))
            return rec
        def tower(self,child,new_payment):
            assert child.ring.parent is self.kernel.ring
            assert len(child.generators)==len(self.kernel.generators)+1
            assert tuple(child.generators[1:])==tuple(self.kernel.generators)
            g=child.generators[0]
            check(new_payment)
            assert new_payment.value.i==(self.E*evaluate(g)).i
            return Scope(child,self.E,self.idem_error,(new_payment,)+self.model_payments,
                         dict(parent=self.origin,monic=child.monic[-1],paid=new_payment))
        def ordered_quadratic(self,child,Hxi,Db_unit):
            top=child.monic[-1]
            assert top["variable"]=="xi" and top["degree"]==2
            c0,c1=top["lowerLifts"]
            r,g,k,h=1-z,2-z,3-4*z,4-3*z
            Db=r*g+e*(2-3*z+2*z**2)
            H=g+2*e*h
            Sn=2*Db+z*k*e
            Hcp=Db*xi**2-Sn*xi+z*r*H
            p1=Db*c1+Sn
            p0=Db*c0-z*r*H
            assert Db*top["polynomial"]-Hcp==p1*xi+p0
            Hraw=embed(Hxi)
            assert Hraw.value.i==evaluate(Hcp).i
            d=evaluate(Db)
            assert Db_unit["operand"].i==d.i
            fee=embed(Db_unit["error"])
            parent1=self.ordinary_zero(p1,(child.label,"xi-first"))
            parent0=self.ordinary_zero(p0,(child.label,"xi-constant"))
            Dq=Hraw.scale(self.E)+parent1.scale(evaluate(xi))+parent0
            q=evaluate(top["polynomial"])
            value=Dq.scale(Db_unit["witness"])+fee.scale(self.E*q)
            value.bind(self.E*q,(child.label,"paid-ordered-quadratic"),
                "all lower coefficient errors before removal of paid Db",
                dict(Db=Db,p1=p1,p0=p0,originalClearedXi=Hraw,scope=self.E,
                     clearedMonic=Dq,DbPayment=Db_unit,upperMonic=top))
            return self.tower(child,value)
        def nil_with_paid_support(self,value,power,actual_witness,scoped_fee,label):
            # scoped_fee = E*(1-w*s), with s the actual substituted lift.
            s=self.kernel.lift(value)
            S=evaluate(s);w=expr(actual_witness)
            check(scoped_fee)
            assert scoped_fee.value.i==(self.E*(one-w*S)).i
            nilcert=self.ordinary_zero(s**power,(label,"residual-nil-power"))
            geom=ordinary["sumx"]((w*S)**j for j in range(power))
            result=scoped_fee.scale(geom)+nilcert.scale(w**power)
            result.bind(self.E,label,"paid nil factor closes only its actual projector",
                  dict(scopedPayment=scoped_fee,witness=w,finiteSupport=value,
                       exponent=power,geometry=geom,actualNilReturn=nilcert,
                       sameResidualFieldOnly=True))
            return result
    def initial(kernel):
        assert len(kernel.generators)==1 and kernel.projection_model is None
        h=embed(pure["phi_parent"](phi))
        h.bind(one*evaluate(kernel.generators[0]),"root-field-phi","same physical univariate Horner",
               dict(actualPhi=phi,physicalZ=substitution["images"][-1]))
        defect=empty()
        defect.bind(one**2-one,"initial-scoped-unit","one squared is one",dict(unit=one))
        return Scope(kernel,one,defect,(h,),dict(initialPhi=phi,branchA=A))
    return dict(Scope=Scope,initial=initial,embed=embed)

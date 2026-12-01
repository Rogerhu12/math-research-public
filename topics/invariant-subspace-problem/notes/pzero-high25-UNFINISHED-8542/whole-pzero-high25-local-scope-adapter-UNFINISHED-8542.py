# Positive boundary adapter from E-weighted physical parents to the actual
# selected chart. No factor is multiplied by a new ambient inverse.
# Static unfinished source; E is paid using each inherited idempotent.
def make_local_scope_adapter(runtime,ordinary,scope,substitution,physical_rows,physical_labels,named):
    C=ordinary["Certificate"]
    zero,one,expr=ordinary["zero"],ordinary["one"],ordinary["expr"]
    K=scope.kernel
    ring=K.ring
    ev=substitution["evaluate"]
    original=tuple(physical_rows)
    model=tuple(ev(g) for g in K.generators)
    Aeq=substitution["selection"]["branchEquation"]
    rows=original+model+(Aeq,)
    labels=tuple(physical_labels)+tuple(("model",i) for i in range(len(model)))+("original-A-branch",)
    assert len(original)==33
    phi_index=next(i for i,g in enumerate(K.generators) if g==K.field_model)
    cp1=K.field_model**0
    def normal(q,name):
        rem,tags,record=K.normal_return(q,(K.label,"local-scope",name),ring.zero)
        assert not rem
        c=C(rows,labels,(zero,)*33+tuple(ev(a) for a in tags)+(zero,))
        c.bind(ev(q),(K.label,name),"positive polynomial kernel division on the selected chart",
               dict(kernel=record,tags=tags,ordinaryImage=ev(q),substitution=substitution["selection"]))
        return c
    def embed(c):
        assert tuple(c.labels[:33])==tuple(physical_labels)
        assert tuple(g.i for g in c.generators[:33])==tuple(g.i for g in original)
        h=[zero]*len(rows)
        h[:33]=c.c[:33]
        tail=c.labels[33:]
        assert tail in ((),("actual-z-factor",),("actual-z-factor","original-A-branch"))
        if tail:
            assert c.generators[33].i==model[phi_index].i
            h[33+phi_index]=c.c[33]
        if len(tail)==2:
            assert c.generators[34].i==Aeq.i
            h[-1]=c.c[34]
        return C(rows,labels,h,c.value)
    # The last selected idempotent is a summand of each of its ancestors.
    # normal_return on each 1-h checks the relation in the final quotient.
    # Form 1-product(h_i) with all old positive model coefficients retained.
    E=one
    selector=C(rows,labels)
    payments=[]
    for i,restriction in enumerate(K.restrictions):
        hcp=restriction["idempotent"]
        h=ev(hcp)
        p=normal(cp1-hcp,("inherited-idempotent",i))
        old=E
        selector=selector+p.scale(E)
        E=E*h
        selector.bind(one-E,(K.label,"scope-product",i),
                      "1-P*h=(1-P)+P*(1-h)",
                      dict(parentProduct=old,child=h,childFee=p,actualRestriction=restriction))
        payments.append(p)
    assert E.i==scope.E.i
    selector.bind(one-E,(K.label,"scope-product-complete"),
                  "complete nested positive projector product",dict(scope=scope.origin,fees=payments))
    def unscope(c,target,role):
        target=expr(target)
        assert c.value.i==(E*target).i
        h=embed(c)+selector.scale(target)
        h.bind(target,(K.label,role),"E*f+(1-E)*f with every selector parent",
               dict(physicalScopedFee=c,selector=selector,target=target,chart=K.label))
        return h
    def leaf(rec,n,d,check_rows,check_labels):
        assert tuple(check_labels)==labels and tuple(x.i for x in check_rows)==tuple(x.i for x in rows)
        key=rec["leafKey"]
        assert key[:2]==("position-context",ring.id)
        v=named[key[2]]
        assert v.finite==rec["inputNumerator"] and rec["inputDenominator"] is None
        assert n.i==v.canonical.i and d.i==ev(K.lift(ring.one)).i
        true=unscope(v.fee,v.raw-v.canonical,("literal-weight-leaf",key[2]))
        delta=normal(K.lift(ring.one)-cp1,("proper-unit-denominator",key[2]))
        h=true+delta.scale(v.raw)
        data=dict(actualNamedValue=v,projectedPhysicalReturn=v.fee,
                  scopedReturn=true,selectedIdentityReturn=delta,selector=selector,
                  actualFourImages=substitution["images"],name=key[2])
        h.bind(d*v.raw-n,(K.label,"D*raw-N",key[2]),
               "positive leaf numerator and the actual selected algebra's identity",data)
        return v.raw,h,data
    def old_payment(x,w,scoped,metadata):
        x,w=expr(x),expr(w)
        h=unscope(scoped,one-w*x,("scoped-original-unit",metadata["name"]))
        return dict(operand=x,witness=w,error=h,origin=metadata)
    return dict(rows=rows,labels=labels,embed=embed,unscope=unscope,localZero=normal,
                selectedUnit=selector,sourcePayments=payments,leaf=leaf,oldPayment=old_payment)

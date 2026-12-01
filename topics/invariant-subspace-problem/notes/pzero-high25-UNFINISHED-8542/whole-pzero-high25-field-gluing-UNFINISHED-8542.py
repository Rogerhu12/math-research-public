# Whole p=0: finite A branch, chart projectors and full field reconstruction.
# Static unfinished input. None of the returned local units is treated as an
# ordinary whole-field 1 until all chart products and both A branches return.

def make_field_gluing(runtime,ordinary,scales,pure):
    C,expr=ordinary["Certificate"],ordinary["expr"]
    zero,one=ordinary["zero"],ordinary["one"]
    data=scales["data"]
    raw=data["raw"]
    frame=raw["frame"]
    f=frame["parameters"]
    orig,names=frame["original33"],frame["labels"]
    original=raw["basis"]
    remember=runtime["remember"]
    def make_A_product():
        # Original K on a finite-A chart, with neither branch imposed and
        # before reducing p. q+theta_q*p is the actual derivative of f(A).
        A=f["A"]
        gamma,lam=f["gamma"],f["lambda_g"]
        sigma=frame["primitiveUnits"]["omega"]
        beta,alpha=f["beta_g"],f["alpha_g"]
        pp,qq=raw["physical"]["p"],raw["physical"]["q"]
        source_map={"raw-"+name:source for name,source in zip(names,original)}
        source_map.update({"low-"+name:source for name,source in zip(raw["lowLabels"],raw["low15"])})
        q_unit=scales["parent_unit"]("e981562c043021a4a5d8ca59545817f8aedf7b03",
            "entire joint p=q=0 exclusion; q cofactor after returning p to Jp",
            qq,dict(actualRawFrame=frame,physicalP=pp,physicalQ=qq,originalCurvatureRow=original[32]),
            source_map)
        theta=lam*(2*alpha-beta)
        H=(A-2)*(A+6)
        derivative_factor=-2*sigma*gamma**2*lam**3*(A**2+3*A-6)
        A_witness=derivative_factor*q_unit["witness"]
        A_error=q_unit["error"]-original[32].scale(theta*q_unit["witness"])
        A_error.bind(one-A_witness*A,"ordinary-finite-A-unit",
            "q+theta_q*p=A*(-2*sigma*gamma^2*lambda^3*(A^2+3A-6))",
            dict(fixedOriginalK=frame["K"],firstThreeColumns=frame["actualJetAndSimpleColumns"][:3],
                 actualGram=frame["actualGram"],q=qq,p=pp,theta=theta,
                 actualQUnit=q_unit,scale=sigma*gamma**2*lam**3,
                 fixedCurvature=A**2*H))
        up=f["omega"]*frame["primitiveUnits"]["gamma"]**2*frame["primitiveUnits"]["lambda_g"]**2
        Hcert=A_error.scale((one+A*A_witness)*H)+original[32].scale(A_witness**2*up)
        Hcert.bind(H,"ordinary-finite-A-branch-product",
              "p=sigma*gamma^2*lambda_g^2*A^2*(A-2)*(A+6) with finite inverse error",
              dict(actualK=frame["K"],p=pp,primitiveInverseScale=up,
                   truePhysicalColumns=frame["actualJetAndSimpleColumns"][:3],
                   qUnit=q_unit,actualA=A,A_Witness=A_witness,A_Error=A_error,
                   curvaturePolynomial=A**2*H))
        return Hcert
    Hcert=make_A_product()

    def field_frame(phi):
        return tuple(orig)+(pure["UP"](phi),),tuple(names)+("actual-z-factor",)
    def branch_frame(phi,A):
        rows,labels=field_frame(phi)
        return rows+(f["A"]-A,),labels+("original-A-branch",)
    def verify(c,rows,labels):
        assert c.labels==labels
        assert tuple(g.i for g in c.generators)==tuple(g.i for g in rows)
    def leaf_to_projector(chart,kernel,substitution,phi,A,E,ordinary_model_payments):
        # The physical evaluation of E*g must be returned for every model
        # generator, including E*(projector-1). Each is in original33+phi+
        # (physical A-component A), with no Z/xi/e rows left.
        rows,labels=branch_frame(phi,A)
        local=chart["localChartUnit"]
        assert local.value.i==one.i and local.labels[-1]=="original-A-branch"
        E=expr(E)
        assert len(ordinary_model_payments)==len(kernel.generators)
        assert len(local.c)==33+len(kernel.generators)+1
        result=C(rows,labels,[E*c for c in local.c[:33]]+[zero,E*local.c[-1]])
        for i,(g,parent) in enumerate(zip(kernel.generators,ordinary_model_payments)):
            actual=substitution["evaluate"](g)
            verify(parent,rows,labels)
            assert local.generators[i+33].i==actual.i
            assert parent.value.i==(E*actual).i
            result=result+parent.scale(local.c[33+i])
        result.bind(E,("field-chart-to-own-projector",chart["chart"]),
                   "multiply by actual chart projector and redeem every model parent",
                   dict(physicalChartUnit=local,projector=E,
                        substitutedModelRows=tuple(substitution["evaluate"](p) for p in kernel.generators),
                        actualModelParents=ordinary_model_payments,
                        retainedAEquation=rows[-1],retainedPhi=rows[-2]))
        return result
    def all_components(phi,A,items,cover_defect,cover_record):
        rows,labels=branch_frame(phi,A)
        verify(cover_defect,rows,labels)
        full=C(rows,labels)
        for parent in items:
            verify(parent,rows,labels)
            full=full+parent
        total=ordinary["sumx"](p.value for p in items)
        assert cover_defect.value.i==(one-total).i
        result=full+cover_defect
        result.bind(one,("all-residual-chart-components",A),
               "actual original idempotents and complete projected support/position cover",
               dict(phi=phi,A=A,allClosedParents=items,idempotentSum=total,
                    numericalAndOrdinaryCover=cover_record,ordinaryCoverDefect=cover_defect))
        return result
    def both_A_branches(phi,plus,minus):
        A=f["A"]
        rows,labels=field_frame(phi)
        for a,cert in ((2,plus),(-6,minus)):
            rs,ls=branch_frame(phi,a)
            verify(cert,rs,ls)
            assert cert.value.i==one.i
        eplus,eminus=(A+6)/8,(2-A)/8
        # eplus*(A-2)=H/8, eminus*(A+6)=-H/8.
        coeffs=tuple(eplus*x+eminus*y for x,y in zip(plus.c[:-1],minus.c[:-1]))
        result=C(rows,labels,coeffs)+pure["extend"](Hcert,phi).scale((plus.c[-1]-minus.c[-1])/8)
        result.bind(one,"both-entire-A-branches-to-one-whole-phi",
            "ordinary CRT of A-2,A+6 with original curvature product cofactor",
            dict(phi=phi,plus=plus,minus=minus,eplus=eplus,eminus=eminus,
                 difference=8,curvatureProduct=Hcert,physicalA=A))
        remember("TWO_ACTUAL_A_BRANCHES_COMPLETE_WHOLE_ORIGINAL_RESIDUAL_FIELD",result)
        return result
    return dict(A_product=Hcert,field_frame=field_frame,branch_frame=branch_frame,
                leaf_to_projector=leaf_to_projector,all_components=all_components,
                both_A_branches=both_A_branches)

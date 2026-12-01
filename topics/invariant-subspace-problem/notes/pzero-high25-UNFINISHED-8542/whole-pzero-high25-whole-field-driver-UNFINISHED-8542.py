# Whole deterministic field sequence, all original QQ multiplicities, two A's
# and every evaluation chart. Static, not registered as a complete first run.
def make_whole_pzero_calculation(runtime):
    arithmetic=make_arithmetic(runtime)
    finite=make_finite_algebras(runtime,arithmetic)
    ordinary=make_ordinary_expressions(runtime)
    models=make_original_models(runtime,finite)
    physical=make_physical_33(runtime,ordinary,models)["make_frame"]()
    scales=make_original_scales(runtime,ordinary,models,physical)
    mean=build_three_mean_input(runtime,arithmetic)
    pure=make_pure_original_return(runtime,ordinary,models,scales,mean,
           runtime["one_record"]("THREE_ACTUAL_MEAN_POLYNOMIALS"),runtime["lookup"])
    gluing=make_field_gluing(runtime,ordinary,scales,pure)
    weights=make_weight_dispatch(runtime,arithmetic,finite,mean)
    kernels=make_model_kernel(runtime,arithmetic,finite)
    scan=make_whole_column_scan(runtime,arithmetic,kernels)
    support=make_full_support_table(runtime,finite,models,scan)
    position=make_position_dispatch(runtime,arithmetic,finite,models)
    implicit=make_full_implicit_C(runtime,models,finite)
    wp=make_original_weight_payments(runtime,ordinary,scales,pure)
    bridge=make_field_events(runtime,finite,mean,pure,wp)
    runtime["bridge"]=bridge
    fr=physical["frame"]
    thick=make_original_factor_return(runtime,arithmetic,ordinary,
                 fr["original33"],fr["labels"],scales["data"]["pure_z"])
    fields=[]
    counts=dict(fields=0,allChartLeaves=0,allPaidNilLeaves=0,all25Columns=0,
                fieldOrdinaryClosed=0,fieldNecessaryOpen=0)
    for i,(phi,multiplicity) in enumerate(mean["factors"]):
        runtime["tick"]()
        dispatch=weights["initial_field"](i,phi,multiplicity)
        leaves=[];branches={};closed=True
        if dispatch["closed"] is not None:
            assert i in bridge.fields
            field_unit=bridge.fields[i]
            branches["initialClosure"]=dispatch["closed"]
        else:
            theta=weights["theta_charts"](dispatch["context"]) if dispatch["context"] is not None else ()
            for A in (2,-6):
                prefix=make_prefix_scopes(runtime,ordinary,finite,kernels,scales,
                     pure,gluing,wp,make_scoped_model_descent,make_true_xi_parent,phi,A)
                nil=[close_true_weight_nil(runtime,ordinary,models,kernels,prefix,event,
                        wp,make_scoped_weight_values,make_named_weight_lifts,A)
                     for event in bridge.nil if event["ring"].field.field_id==i]
                counts["allPaidNilLeaves"]+=len(nil)
                charts=[]
                for w in theta:
                    for c,j in position["evaluation_charts"](w,A):
                        result=solve_one_physical_chart(runtime,arithmetic,finite,models,kernels,scan,
                             support,position,implicit,ordinary,scales,pure,gluing,wp,bridge,prefix,c,A,j)
                        counts["allChartLeaves"]+=1
                        counts["all25Columns"]+=len(result["scanned"]["allColumns"])
                        charts.append(result)
                full=nil+charts
                cover,coverdata=complete_split_cover(runtime,ordinary,bridge,prefix,i,A,full)
                branch=dict(nil=nil,charts=charts,cover=cover,coveredProjectors=coverdata)
                branches[A]=branch
                if all("parent" in row for row in full):
                    branch["unit"]=gluing["all_components"](phi,A,[row["parent"] for row in full],cover,coverdata)
                else:closed=False
                leaves.extend(charts)
            if closed:
                field_unit=gluing["both_A_branches"](phi,branches[2]["unit"],branches[-6]["unit"])
        counts["fields"]+=1
        field=dict(index=i,phi=phi,exponent=int(multiplicity),branches=branches,finiteDispatch=dispatch)
        if closed:
            positive=make_positive_field_patch(runtime,ordinary,scales,gluing,phi)(field_unit,leaves)
            outcome=thick["thick_return"](phi,multiplicity,positive["residual"],positive["Sraw"],
                positive["multiplier"],positive["witness"],positive["inverseError"],branches,positive)
            field.update(status="completed-closed",wholeOriginalPower=outcome,entireResidual=field_unit)
            counts["fieldOrdinaryClosed"]+=1
        else:
            open_rows=[row for row in leaves if not row["scanned"]["member"]]
            assert open_rows
            field.update(status="completed-open",completeOpenComponentRecord=dict(
                 actualSeparatingFunctionals=[row["scanned"]["nonmemberDual"] for row in open_rows],
                 allBranchesAndCompleteFields=branches,countsAsOriginalSolution=False))
            counts["fieldNecessaryOpen"]+=1
        fields.append(field)
        runtime["emit"]("FIELD_ALL_CHARTS_AND_ORIGINAL_MULTIPLICITY_PROCESSED",index=i,
             degree=int(phi.degree()),exponent=int(multiplicity),finiteChartLeaves=len(leaves),
             closedByCurrentInput=closed)
    result=thick["complete_product"](mean["R"],mean["content"],mean["factors"],fields,pure["R"])
    return dict(allOriginalRows=physical,rawScales=scales["data"],pure=pure,
                originalNecessaryPolynomial=mean["R"],allFactorPowers=fields,
                finalReturn=result,counts=counts,ordinary=ordinary)

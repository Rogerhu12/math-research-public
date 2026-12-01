# All concrete operations for one genuine ordered weight/A/evaluation leaf.
# This routine has no independent entry or timer. It shares the field driver's
# complete 900-second budget with every other field, chart, and original CRT.
def solve_one_physical_chart(runtime,arithmetic,finite,models,kernels,scanmod,
         supportmod,position,implicit,ordinary,scales,pure,gluing,weight_pay,
         bridge,prefix,context,A,j):
    label=(context.label,"all25",A,j)
    lowctx=context.clone(context.label)
    lower_ring=lowctx.ring
    final=position["position_tower"](context,A,j)
    tower=final.ring
    assert tower.parent is lower_ring and tower.name=="position_Z" and tower.degree==6
    kernel=kernels["Kernel"](tower,label)
    sub=make_physical_model_substitution(runtime,ordinary,kernel,scales,final,A,j)
    lower=prefix["fullClass"](prefix["scope"](lower_ring),sub)
    lv=make_scoped_weight_values(runtime,ordinary,lower,sub)
    before,after=bridge.snapshots(lowctx)
    nl,unpaid=make_named_weight_lifts(runtime,ordinary,models,kernels,lower,sub,lv,
                      before,after,weight_pay["scoped"],lowctx.swapped,A,j)
    assert unpaid is None
    ra=make_original_RA_payment(runtime,ordinary,models,scales,pure,lower,sub,
                     nl,A,j,lowctx.swapped,make_true_25_targets)
    scope=attach_true_position_tower(runtime,ordinary,lower,kernel,sub,ra["RA"])
    # A monic extension preserves all its lower physical representatives;
    # each incoming quotient and every lambda/Gram primitive stays scoped.
    fv=make_scoped_weight_values(runtime,ordinary,scope,sub)
    ctx_before,ctx_after=bridge.snapshots(final)
    named,unpaid=make_named_weight_lifts(runtime,ordinary,models,kernels,scope,sub,fv,
                     ctx_before,ctx_after,weight_pay["scoped"],final.swapped,A,j)
    assert unpaid is None
    named["position_Z"]=fv["generator"](kernels["variables"][0],tower.generator,"position-Z")
    for name,val in final.values.items():
        assert name in named,(label,"unbound physical leaf",name)
        named[name].check(val,name)
    p=position["position_parameters"](final,A,j)
    data=models["build_all_twentyfive"](p,A,label)
    implicit_result=implicit["through_15"](p,data,label)
    description=supportmod["build_fractions"](p,data,A,j,final)
    fr=scales["data"]["raw"]["frame"]
    adapter=make_local_scope_adapter(runtime,ordinary,scope,sub,fr["original33"],fr["labels"],named)
    book=make_positive_unit_book(runtime,ordinary,kernel,adapter,label)
    transport=make_fraction_transport(runtime,ordinary,kernel,fr["original33"],fr["labels"],
                    sub,adapter["leaf"],book["resolve"],runtime["lookup"],label)
    pay=make_denominator_payments(runtime,ordinary,kernel,transport,runtime["lookup"],label)
    book["connect"](transport,pay)
    target=make_true_25_targets(runtime,ordinary,models,scales,transport,A,final.swapped)
    ops=make_25_physical_differences(runtime,ordinary,models,transport,label)
    base=make_base_position_payments(runtime,ordinary,adapter,scope,sub["selection"],target,A,j)
    trace=make_actual_trace_coefficients(runtime,ordinary,scales,pure,scope,named,final.swapped,target)
    low=make_original_low_defects(runtime,ordinary,scales,adapter,target,ra,named,base,label,trace)
    germ=make_germ_payments(runtime,ordinary,scales,scope,adapter,book,transport,pay,
                           ops,target,base,low,named,p,label)
    gram=make_true_gram_pairs(runtime,ordinary,transport,adapter,book,pay,ops,target,
                              scales,low,germ,p,data,label)
    qa=make_fixed_A_query_pairs(runtime,ordinary,models,ops,target,germ["parameters"],data,A,label)
    true_query=target["right"]["Q"]
    actual_points=tuple(true_query[i][3] for i in (3,4,5))+tuple(true_query[i][4] for i in range(1,6))
    formal=make_jet_polynomials(runtime,ordinary,finite,transport,pay,tower,actual_points,label)
    ys=make_triangular_column_pairs(runtime,ordinary,models,formal,transport,ops,target,p,
             data,germ["parameters"],gram["gram"],qa,gram["firstB"],gram["firstC"],
             germ["Chead"],germ["Nhead"],label)
    polar=make_physical_query_pairs(runtime,ordinary,models,transport,ops,target,
                    germ["parameters"],ys,p,data,A,label,qa)
    node_pay=make_restored_node_payments(runtime,ordinary,scales,adapter,book,pay,
                    transport,ops,target,data,polar,description,label)
    source=ops["all25"](dict(parameters=germ["parameters"],rows=gram["gram"],
                 Q=polar["Q"],vB=polar["vB"],vC=polar["vC"]),data,target["parents"],target["nodes"],label)
    support_lookup=make_true_support_lookup(runtime,ordinary,adapter,book,ops,germ,
              base,node_pay,low,target,scales,transport,description,p,data,gram["gram"],pay,label)
    entries=supportmod["paid_entries"](description,transport,pay,support_lookup)
    # Redeem the actual polar derivative as well as the differently spelled
    # old pure -3Vq* representative; all fifteen positive implicit fractions
    # come from the same full chart and the same real denominator witnesses.
    roots=tuple(implicit_result["completeStar"])
    roots=roots+tuple(implicit_result["allCleared"])+(
                  implicit_result["actualDerivative"],implicit_result["derivativeInverse"])
    images=transport["transport"](roots)
    ipay=tuple(pay["denominator"](f) for f in roots)
    scanned=scanmod["scan_chart"](kernel,data,entries,supportmod["frozenNames"],label)
    result=dict(chart=label,A=A,evaluation=j,field=tower.field.field_id,dimension=tower.dim,
                scanned=scanned,scope=scope,projector=scope.E,all55And25=entries,
                actualImplicit15=implicit_result,implicitOrdinaryFractions=images,implicitPayments=ipay)
    if scanned["member"]:
        ret=make_chart_member_return(runtime,ordinary,kernel,transport,pay)["chart_member"](
                scanned,description,source)
        actual=gluing["leaf_to_projector"](ret,kernel,sub,tower.field.phi,A,scope.E,scope.model_payments)
        result.update(parent=actual,chartReturn=ret)
    runtime["remember"]("COMPLETE_SINGLE_25_TRUE_CHART_RETURN_OR_SEPARATING_FUNCTIONAL",result)
    runtime["emit"]("CHART_COMPLETE",field=int(tower.field.field_id),A=A,evaluation=j,
              dimension=int(tower.dim),columns=len(scanned["allColumns"]),member=bool(scanned["member"]),
              rank=len(scanned["scan"]["pivots"]),targetExponent=60)
    return result

# One-process dispatch provenance for all physical fields and every local
# component. Finite events are held apart from ordinary closures until an
# actual field/position parent has been computed. Static, unregistered source.
def make_field_events(runtime,finite,mean,pure,weight_pay):
    remember=runtime["remember"]
    class Bridge:
        def __init__(self):
            self.fields={};self.splits={};self.nil=[];self.swaps={};self.active=None
        def snapshot(self,c):
            return dict(ring=c.ring,values=dict(c.values),label=c.label,
                        ancestry=tuple(c.ancestry),swapped=c.swapped)
        def finite_event(self,role,c,extra):
            return remember(role,dict(snapshot=self.snapshot(c),detail=extra))
        def split(self,rec,A):
            eu,en=rec["unitIdempotent"],rec["nilIdempotent"]
            if not eu or not en:return
            ambient=rec["identity"].ring
            key=(id(rec),A)
            if key not in self.splits:self.splits[key]=(ambient,rec,A)
        def pure_z_support_block(self,**meta):
            idx=meta["index"];phi=meta["phi"];p=meta["actual_support"]
            names=("z","r","g","k")
            matches=[n for n,s in zip(names,mean["pureZSupport"]) if s==p]
            assert len(matches)==1
            pay=weight_pay["original"](matches[0],pure["UP"](p),
                  dict(kind="entire-old-z-support",support=p,index=idx,phi=phi),{})
            ordinary=pure["support_whole_phi"](phi,p,meta["exact_quotient"],pay)
            self.fields[idx]=ordinary
            return remember("ORDINARY_FIELD_CLOSED_BY_ORIGINAL_PURE_SUPPORT",
                            dict(source=meta,actualUnit=pay,ordinaryParent=ordinary))
        def gcd_one_field(self,**meta):
            idx=meta["index"]
            h=pure["gcd_return"](idx,meta["exact_gcd_origin"])
            self.fields[idx]=h
            return remember("ORDINARY_FIELD_CLOSED_BY_ACTUAL_E_G_BEZOUT",dict(source=meta,ordinaryParent=h))
        def bind_paid_unit(self,name,operand,context,parent):
            return self.finite_event("BOUND_ORIGINAL_SUPPORT_BEFORE_SPLIT",context,
                       dict(name=name,operand=operand,parentRole=parent,canonical=weight_pay["roles"][name]))
        def paid_nil_component(self,context,operand,unit_origin,nil_idempotent,nil_exponent,actual_split):
            self.split(actual_split,None)
            kind,bound=runtime["lookup"](unit_origin)
            assert kind=="BOUND_ORIGINAL_SUPPORT_BEFORE_SPLIT"
            r=context.ring
            nr=r if nil_idempotent==r.one else finite["Restriction"](
                r,nil_idempotent,(context.label,"actual-old-support-nil",bound["detail"]["name"]))
            row=dict(original=self.snapshot(context),ring=nr,operand=nr.coerce(operand),
                     actualSplit=actual_split,exponent=int(nil_exponent),unit=bound)
            self.nil.append(row)
            return remember("OLD_SUPPORT_NIL_BRANCH_REQUIRING_PHYSICAL_PARENT",row)
        def ordered_weight_quadratic(self,context,coeff):
            return self.finite_event("LITERAL_ORDERED_QUADRATIC_PHYSICAL_BINDING",context,
                  dict(monic=tuple(coeff),actualXi="baseEdge/original-m",actualEta="oppositeEdge/original-m"))
        def weight_map(self,c):
            return self.snapshot(c)
        def chart_idempotent(self,c,record,label):
            self.split(record,None)
            return self.finite_event("BOUND_THETA_IDEMPOTENT_CHART",c,dict(split=record,label=label))
        def theta_complement_inverse(self,c,record,inverse,exponent,actual_geometric_sum):
            self.split(record,None)
            return self.finite_event("THETA_COMPLEMENT_ACTUAL_INV",c,
                  dict(split=record,inverse=inverse,exponent=int(exponent),series=actual_geometric_sum))
        def actual_BC_swap(self,context,previous_values,new_values,**details):
            event=self.finite_event("ACTUAL_SCALED_BC_SWAP",context,
                  dict(before=dict(previous_values),after=dict(new_values),fullMap=details))
            self.swaps[event]=dict(previous_values)
            return event
        def actual_N3_N4_position_relation(self,context,**details):
            return self.finite_event("BOUND_N3_N4_FOR_SELECTED_WEIGHT_AND_A",context,details)
        def evaluation_chart(self,context,A,evaluation,complete_split,primitive_weights):
            self.split(complete_split,A)
            return self.finite_event("BOUND_UNIT_EVALUATION_CHART",context,
                       dict(A=A,j=evaluation,split=complete_split,weights=primitive_weights))
        def evaluation_nil_remainder(self,c,A,j,record):
            self.split(record,A)
            return self.finite_event("BOUND_RETAINED_EVALUATION_NIL",c,dict(A=A,j=j,split=record))
        def monic_six_position_model(self,context,**details):
            return self.finite_event("BOUND_SIX_POSITION_MODEL_AT_ACTUAL_EVALUATION",context,details)
        def activate(self,context,A,evaluation,parameters):
            self.active=dict(chart=self.snapshot(context),parameters=parameters,A=A,evaluation=evaluation)
            remember("ACTUAL_FIELD_POSITION_CHART_ACTIVATION",self.active)
        def active_operand_map(self):
            assert self.active is not None
            return self.active
        def unit_origin(self,name,b):
            assert self.active is not None
            operand=b.a if type(b).__name__=="Dual" else b
            assert isinstance(operand,finite["FiniteFraction"])
            assert operand.ring is self.active["chart"]["ring"]
            return dict(kind="bound_original_or_selected_position_unit",name=name,
                        physicalChart=self.active,denominatorNode=operand.node,
                        denominatorFraction=operand,dualConstantOperand=b)
        def snapshots(self,context,ring=None):
            if ring is None:ring=context.ring
            current={k:ring.coerce(v) for k,v in context.values.items()}
            if not context.swapped:return current,current
            found=[a for a in context.ancestry if type(a) is int and a in self.swaps]
            assert len(found)==1
            original={k:ring.coerce(v) for k,v in self.swaps[found[0]].items()}
            return original,current
    return Bridge()

def close_true_weight_nil(runtime,ordinary,models,kernels,prefix,event,weight_pay,
                          make_values,make_named,A):
    ring=event["ring"];scope=prefix["scope"](ring);sub=prefix["substitution"]
    assert not event["original"]["swapped"]
    base={k:ring.coerce(v) for k,v in event["original"]["values"].items()}
    name=event["unit"]["detail"]["name"]
    ar=make_values(runtime,ordinary,scope,sub)
    named,unpaid=make_named(runtime,ordinary,models,kernels,scope,sub,ar,
                    base,base,weight_pay["scoped"],False,A,stop_before=name)
    label,v,role=unpaid
    assert label==name and v.finite==event["operand"]
    witness,oldfee,source=weight_pay["scoped"](name,v.raw,role,scope,named)
    h=oldfee+v.fee.scale(witness)
    h.bind(scope.E*(ordinary["one"]-witness*v.canonical),(scope.kernel.label,name),
           "actual old support payment with its scoping and named-operand difference",
           dict(actualSupport=v,originalPayment=source,scopedReturn=oldfee))
    result=scope.nil_with_paid_support(v.finite,event["exponent"],witness,h,
                                       (scope.kernel.label,name,"true-nil-closure"))
    return dict(projector=scope.E,parent=result,event=event,scope=scope.origin)

def complete_split_cover(runtime,ordinary,bridge,prefix,field_id,A,leaves):
    one,zero=ordinary["one"],ordinary["zero"]
    def count(bank,key,delta):
        bank[key]=bank.get(key,0)+delta
        if bank[key]==0:del bank[key]
    balance={one.i:1};fees=[];events=[]
    for r,record,a in bridge.splits.values():
        if r.field.field_id!=field_id or a not in (None,A):continue
        scope=prefix["scope"](r);p=scope.E
        eu,en=record["unitIdempotent"],record["nilIdempotent"]
        eu0=prefix["substitution"]["evaluate"](scope.kernel.lift(eu))
        en0=prefix["substitution"]["evaluate"](scope.kernel.lift(en))
        cp,cn=p*eu0,p*en0
        fee=scope.split_defect(eu,en,(field_id,A,r.id,"two-child-cover"))
        assert fee.value.i==(p-(cp+cn)).i
        count(balance,p.i,-1);count(balance,cp.i,1);count(balance,cn.i,1)
        fees.append(fee);events.append(dict(parent=p,children=(cp,cn),split=record,fee=fee))
    assert leaves
    base=leaves[0].get("parent")
    if base is None:base=leaves[0]["scope"].idem_error
    result=ordinary["Certificate"](base.generators,base.labels)
    for fee in fees:result=result+fee
    for item in leaves:
        p=item["projector"]
        if "parent" in item:
            assert item["parent"].value.i==p.i
        else:
            assert not item["scanned"]["member"] and item["scanned"]["nonmemberDual"] is not None
            assert item["scope"].E.i==p.i
        count(balance,p.i,-1)
    assert not balance,("missing or duplicated physical support branch",balance)
    total=ordinary["sumx"](v["projector"] for v in leaves)
    result.bind(one-total,(field_id,A,"full-cover"),"telescope all true split parent and child occurrences",
                dict(allLeaves=leaves,allProperSplits=events,checkedIntegerBalance=balance))
    return result,events

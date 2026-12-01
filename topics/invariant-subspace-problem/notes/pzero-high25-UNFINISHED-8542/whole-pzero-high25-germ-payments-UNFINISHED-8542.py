# Genuine low-unit and five-germ differences. The actual unit matrix here is
# built before any high-B/C or support-position reconstruction is attempted.
def make_germ_payments(runtime,ordinary,scales,scope,adapter,book,transport,pay,
                       pair_ops,targets,base,low,named,p,chart):
    one,zero,expr=ordinary["one"],ordinary["zero"],ordinary["expr"]
    C=ordinary["Certificate"];rows,labels=adapter["rows"],adapter["labels"]
    fixed=book["fixed"];mult=pay["multiply"]
    compare=book["compare"];register=book["register"];direct=book["registerDirect"]
    actual=pair_ops["actual"]
    ff=lambda x:transport["transport"]((x,))[0]["raw"]
    geom=targets["geometry"];right=targets["right"]
    f=scales["data"]["raw"]["frame"]["parameters"]
    prim=scales["data"]["raw"]["frame"]["primitiveUnits"]
    K=targets["selectedK"];q0,s0=-K[0][3],K[2][2]
    g=right["rows"];ko,go=right["parameters"]["kappa"],right["parameters"]["G"]
    S=scope.kernel;E=scope.E
    def rat(q):
        q=runtime["fmpq"](q);assert q
        return fixed(expr(q),expr(1/q),C(rows,labels),dict(rational=q))
    def as_operand(unit,x,detail):
        return fixed(x,unit["witness"],unit["error"].scale(one),
                     dict(literalMultiplicativeIdentity=detail,original=unit))
    def old_named(k):
        v,inv=named[k],named["inverse:"+k]
        normal=scope.ordinary_zero(S.field_model**0-S.lift(v.finite)*S.lift(inv.finite),
                                 (chart,"named-unit-product",k))
        h=normal-v.fee.scale(inv.raw)-inv.fee.scale(v.canonical)
        h.bind(E*(one-inv.raw*v.raw),(chart,k,"unit-scoped"),"restore both named factors",
               dict(operand=v,inverse=inv,wholeLowerReturn=normal))
        return fixed(v.raw,inv.raw,adapter["unscope"](h,one-inv.raw*v.raw,k),dict(named=v,inverse=inv))
    def remove(h,unit,d,detail):
        h.bind(unit["operand"]*d,(chart,"positive-germ-before-division"),
               "collect both operands in the given multiplicative clearing",detail)
        out=h.scale(unit["witness"])+unit["error"].scale(d)
        out.bind(d,(chart,"positive-germ"),"inverse with full old cofactor vector",
                 dict(weighted=h,unit=unit,wholeDifference=d,derivation=detail))
        return out
    direct("chart_position_Z_inverse_x_minus_j",base["Z"])
    direct("physical_A_B_edge_dA",base["dA"])
    de,dt,df=low["delta"],low["deltaTrue"],low["deltaFee"]
    assert ff(p["delta"]).i==de.i
    old=scales["parent_unit"]("b88b5c59d67fe56b6a19c07b4d8f59f9e99a7bcd",
         "4212 section 2 actual first-Gram ordered difference r-tw, whole original p0",dt,
         dict(completeBasis=geom,originalOrder=geom["edge"],actualGram=g,oldLow=low["frame"]),
         scales["data"]["originalSources"])
    du0=fixed(dt,old["witness"],adapter["embed"](old["error"]),dict(original=old))
    du=book["transfer"](du0,de,df,dict(recovered="delta",whole=low))
    du2=mult(du,du)
    direct("whole_p0_delta_squared",du2)
    oldK=fixed(ko,prim["lambda_g"]**2*prim["kappa"],C(rows,labels),
               dict(actualRaw=f,primitive=prim,germ=geom["germLambda"]))
    edge=targets["edgePayment"]
    oldG=fixed(go,edge["operand"]*f["omega"]*prim["gamma"]**2,
               adapter["embed"](edge["error"]),dict(actualScale=geom,paidOriginalEdge=edge))
    k,gg=ff(p["kappa"]),ff(p["G"])
    fees=low["fees"];qstar=named["qstar"].raw
    ck=compare(p["kappa"]*p["delta"]*p["delta"],p["Dcal"],"whole delta squared clearing")
    kfee=remove(ck-fees["rD"]-df.scale(ko*(de+dt)),du2,k-ko,
                 dict(model=ck,oldD=fees["rD"],delta=df,originalKappa=ko,positiveDelta=du2))
    ku=book["transfer"](oldK,k,kfee,"true kappa")
    register("actual_kappa",p["kappa"],ku)
    register("actual_kappa_squared",p["kappa"]*p["kappa"],mult(ku,ku))
    cg=compare(p["kappa"]*p["G"]*q0,p["qstar"]*p["delta"],"kappa G q0")
    gq=low["geometryK"][1,2]
    gfee=remove(cg-kfee.scale(gg*q0)+df.scale(qstar)-fees["rq"]+gq.scale(ko),
                mult(oldK,rat(q0)),gg-go,
                dict(model=cg,kappa=kfee,delta=df,trueQ=fees["rq"],translatedQ=gq))
    gu=book["transfer"](oldG,gg,gfee,"true positive physical G")
    register("actual_G_sigma_gamma_squared",p["G"],gu)
    u0=low["u"];uf=low["uFee"];vf=low["vFee"]
    be,al,dg=(ff(p[k]) for k in ("beta_g","alpha_g","delta_g"))
    betaf=(df.scale(named["beta"].raw)-fees["rw"]-uf-low["B0"].scale(f["beta_g"]))
    betaf.bind(be-f["beta_g"],(chart,"actual-beta-g"),"true first query row w=Q1+beta_g*Q0",
               dict(low=low,trueGram=g,firstTwoQueries=right["Q"][:2],originalBeta=f["beta_g"]))
    cs=compare(p["kappa"]**2*p["G"]*(s0+2*q0*p["alpha_g"]),p["SA"],"true Gram scalar SA")
    Bs=kfee.scale(-(k+ko)*go)-gfee.scale(k*k)
    gs=low["geometryK"][2,2]
    alpha_fee=remove(Bs.scale(s0+2*q0*al)+cs-fees["rS"]+gs.scale(ko**2),
            mult(mult(mult(oldK,oldK),oldG),rat(2*q0)),al-f["alpha_g"],
            dict(oldGM=gs,model=cs,oldSquaredGram=fees["rS"],kappa=kfee,G=gfee,scaleDifference=Bs))
    X=p["delta_g"]+p["v2_position"]+p["alpha_g"]*p["u_position"]
    cb=compare(p["kappa"]*X,p["HB"],"whole recovered second first-node Gram")
    hg=(-vf-alpha_fee.scale(u0)-uf.scale(f["alpha_g"])-low["B0"].scale(f["delta_g"]))
    delta_g_fee=remove(cb-kfee.scale(ff(X))-fees["rB"]+hg.scale(ko),oldK,dg-f["delta_g"],
             dict(model=cb,rB=fees["rB"],allSecondQueryDifferences=hg,
                  trueKappa=ko,trueGerm=f,allOriginalQueries=right["Q"]))
    pmap={}
    for name,h in (("a",fees["a"]),("b",fees["b"]),("c",fees["c"]),("ell",fees["ell"]),
                   ("kappa",kfee),("G",gfee),("beta_g",betaf),("alpha_g",alpha_fee),("delta_g",delta_g_fee)):
        true=f[name] if name in ("beta_g","alpha_g","delta_g") else right["parameters"][name]
        pmap[name]=actual(p[name],true,h,dict(wholeLow=low,actualGeometry=geom,name=name))
    head=-3*p["V"]*p["qstar"]
    nh=p["chi"]*p["qstar"]*p["delta"]**2
    dv=mult(mult(rat(-3),old_named("V")),old_named("qstar"))
    nv=mult(mult(old_named("chi"),old_named("qstar")),du2)
    dv=as_operand(dv,ff(head),dict(product=head,role="exact C derivative pure formula"))
    nv=as_operand(nv,ff(nh),dict(product=nh,role="N triangular head"))
    register("actual_DP_T0_eC_minus3Vqstar",head,dv)
    register("chi_qstar_delta_squared",nh,nv)
    result=dict(parameters=pmap,deltaUnit=du,kappaUnit=ku,GUnit=gu,Chead=dv,Nhead=nv,
          trueKappa=oldK,trueG=oldG,oldNamed=old_named,remove=remove,
          positiveGermFees=dict(kappa=kfee,G=gfee,beta=betaf,alpha=alpha_fee,deltaG=delta_g_fee))
    runtime["remember"]("ACTUAL_ORDINARY_FIVE_GERM_FEES_AND_HEAD_PAYMENTS",
          dict(physicalParameters=pmap,deltaUnit=du,kappaUnit=ku,GUnit=gu,
               oldKappa=oldK,oldG=oldG,CHead=dv,NHead=nv,low=low))
    return result

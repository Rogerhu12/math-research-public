# Ordinary recovered-last-coordinate and ordered-position payments. Static.
def make_restored_node_payments(runtime,ordinary,scales,adapter,book,pay,transport,
            ops,targets,data,polar_pairs,support,chart):
    C,one,zero=ordinary["Certificate"],ordinary["one"],ordinary["zero"]
    rows,labels=adapter["rows"],adapter["labels"]
    sm=ordinary["sumx"]
    sd=scales["data"];ph=sd["raw"];fr=ph["frame"];f=fr["parameters"]
    inv=fr["primitiveUnits"];edge=targets["edgePayment"]
    order=targets["geometry"]["edge"];permutation=targets["geometry"]["permutation"]
    xys=support["trueCoordinates"];xs=[];units={}
    q0=-targets["selectedK"][0][3];r0=-targets["selectedK"][0][5]
    for index,(name,hname,key) in enumerate((("vB","HB","B"),("vC","HC","C"))):
        col=polar_pairs[name];tag=order[index]
        node=targets["nodes"][hname];pt=node["position"];amp=node["lambda"]
        raw_amp_w=edge["operand"]*f["omega"]*inv["gamma"]*inv["Gamma_"+tag]
        before=book["fixed"](amp,raw_amp_w,adapter["embed"](edge["error"]),
              dict(canonical="9413797175cdfbafde1db3a5acb1710a89ddfb60",actualNodes=node,
                   physicalGeometry=targets["geometry"],originalPrimitives=inv,baseEdge=edge))
        after=book["transfer"](before,col[5].left,col[5].difference,dict(fullColumn=col))
        book["register"]("restored_"+key+"_last_coordinate",data[name][5],after)
        units["lambda"+key]=after
        xp=transport["transport"]((xys[index],))[0]["raw"]
        h=(col[4].difference-col[5].difference.scale(pt)).scale(after["witness"])-after["error"].scale(pt)
        h.bind(xp-pt,(chart,"true-simple-point",key),"fourth/last coordinate and its ordinary inverse",
               dict(physicalPoint=pt,physicalColumn=col,homogeneousTarget=node,paidLambda=after))
        xs.append(ops["actual"](xys[index],pt,h,dict(column=col,actualPaidLast=after)))
        # Use the original edge in the original unnormalized Gram, including
        # the opposite node where the chosen chart has first normalized B.
        source=ph["physical"]["u" if tag=="B" else "v"]
        original_edge=edge if index==0 else scales["parent_unit"](
               "cadcf741678f3892c24068e3ea01a919e959e3b8",
               "entire general original base edge "+tag+" inverse for actual d-position",
               source,dict(node=tag,ordered=order,actualOriginal=fr,scope=chart),
               dict(zip(ph["lowLabels"],ph["low15"])))
        bare=f["gamma"]*f["Gamma_"+tag]*inv["omega"]
        w=bare*original_edge["witness"]
        divided=sm(targets["translatedKernelDifference"][0][i]*pt**(5-i) for i in range(6))
        fee=adapter["embed"](original_edge["error"])+targets["originalAParent"].scale(w*divided)
        d0=-q0*pt**2+5*pt-r0
        real=book["fixed"](d0,w,fee,dict(original=original_edge,truePoint=pt,
                   scaledPhysical=targets["geometry"],AParent=targets["originalAParent"],divided=divided))
        dp=-q0*xs[-1]**2+5*xs[-1]-r0
        h=dp.difference.scale(one)
        h.bind(dp.left-d0,(chart,"position-denominator-difference",key),
               "same d polynomial on both actual operands",dict(physical=pt,positionPair=xs[-1]))
        units["d-x"+key]=book["transfer"](real,dp.left,h,dict(actualNode=key,position=xs[-1]))
    diff=xs[0]-xs[1]
    sign=1 if order[0]=="B" else -1
    w=inv["xMinusY"]*sign
    old=book["fixed"](diff.right,w,C(rows,labels),
             dict(originalPhysicalNode=f,orderedNodes=targets["nodes"],primitive=inv["xMinusY"],sign=sign))
    units["xBminusxC"]=book["transfer"](old,diff.left,diff.difference,dict(physicalPair=xs))
    units["position-discriminant"]=pay["multiply"](units["xBminusxC"],units["xBminusxC"])
    units["Dd"]=pay["multiply"](units["d-xB"],units["d-xC"])
    runtime["remember"]("ACTUAL_RESTORED_ORDINARY_SUPPORT_OF_BOTH_SIMPLE_NODES",
                    dict(orderedPoints=xs,ordinaryPayments=units,permutation=permutation))
    return dict(points=xs,units=units)

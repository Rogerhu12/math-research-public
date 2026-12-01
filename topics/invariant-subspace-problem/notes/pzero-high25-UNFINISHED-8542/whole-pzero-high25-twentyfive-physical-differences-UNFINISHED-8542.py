# Whole p=0 residuals: actual two-operand ordinary errors for all 25.
# Static incomplete component. All incoming coordinate differences must
# be certificates in this exact chart frame, including original A and phi.
# No vanishing of an element in a finite model supplies a coordinate error.

def make_25_physical_differences(runtime,ordinary,models,transport,chart_label):
    X,expr=ordinary["X"],ordinary["expr"]
    zero,one=ordinary["zero"],ordinary["one"]
    rows,labels=transport["physicalAndModelRows"],transport["labels"]
    empty=transport["zeroCertificate"]
    remember=runtime["remember"]
    class Pair:
        __slots__=("left","right","difference")
        def __init__(self,left,right,difference):
            self.left,self.right,self.difference=expr(left),expr(right),difference
            assert difference.labels==labels
        def __neg__(self):
            return Pair(-self.left,-self.right,-self.difference)
        def __add__(self,z):
            z=pair(z)
            return Pair(self.left+z.left,self.right+z.right,self.difference+z.difference)
        __radd__=__add__
        def __sub__(self,z):return self+(-pair(z))
        def __rsub__(self,z):return pair(z)+(-self)
        def __mul__(self,z):
            z=pair(z)
            return Pair(self.left*z.left,self.right*z.right,
                        self.difference.scale(z.left)+z.difference.scale(self.right))
        __rmul__=__mul__
        def __truediv__(self,q):
            assert isinstance(q,(int,runtime["fmpq"])) and q
            return self*expr(runtime["fmpq"](1)/q)
        def __pow__(self,k):
            assert type(k) is int and k>=0
            geom=ordinary["sumx"](self.left**(k-1-i)*self.right**i for i in range(k))
            return Pair(self.left**k,self.right**k,self.difference.scale(geom))
    def pair(x):
        if isinstance(x,Pair):return x
        x=expr(x)
        return Pair(x,x,empty())
    def actual(fraction,raw_right,fee,origin):
        image=transport["transport"]((fraction,))[0]
        left,right=image["raw"],expr(raw_right)
        assert fee.labels==labels and tuple(x.i for x in fee.generators)==tuple(x.i for x in rows)
        assert fee.value.i==(left-right).i
        remember("EXACT_RECEIVED_PHYSICAL_OPERAND_DIFFERENCE",
                 dict(chart=chart_label,left=left,right=right,fullFee=fee,
                      fraction=image,publishedOrDerivedOrigin=origin))
        return Pair(left,right,fee)
    def all25(pairs,data,physical_parents,physical_nodes,chart_model):
        # All lists are in original (A0,A1,A2,B,C) order for this chart.
        p=pairs["parameters"]
        g=pairs["rows"]
        query=pairs["Q"]
        vB,vC=pairs["vB"],pairs["vC"]
        assert len(g)==5 and all(len(r)==5 for r in g)
        assert len(query)==6 and all(len(v)==5 for v in query)
        assert len(vB)==len(vC)==6
        m=models["frobenius_model"](p,g,pair(zero),pair(one),(chart_label,"paired-true-Gram"))
        P=models["P_coefficients"](m,query)
        N=models["N_coefficients"](m,query)
        low=(m["lowP"][3],m["lowP"][4],m["lowN"][3],m["lowN"][4],
             p["kappa"]*m["mean"][2],m["mean"][3],m["mean"][4])
        H=tuple(v[k]*v[5]**(4-k)-v[4]**(5-k) for v in (vB,vC) for k in range(4))
        K=data["K"]
        bc=pair(zero)
        for i in range(6):
            for j in range(6):
                if K[i][j]:bc=bc+vB[i]*vC[j]*K[i][j]
        Rell=p["G"]*p["ell"]-bc
        pieces=low+H+(Rell,)+tuple(P[6:14])+(N[8],)
        assert len(pieces)==25
        images=transport["transport"](data["sources"])
        assert len(images)==25
        # Exact RNC parents for the two actual columns. If their physical
        # coordinate expressions are presented in a different literal form,
        # the six supplied errors change those coordinates to lambda*vhom
        # before the final cancellation of equal monomials.
        rnc_right={}
        for tag,v in (("HB",vB),("HC",vC)):
            specs=physical_nodes[tag]
            lam,x=expr(specs["lambda"]),expr(specs["position"])
            node_pairs=[]
            for j in range(6):
                literal=lam*x**(5-j)
                fee=specs["coordinateDefects"][j]
                assert fee.labels==labels
                assert fee.value.i==(v[j].right-literal).i
                node_pairs.append(Pair(v[j].right,literal,fee))
            for k in range(4):
                result=node_pairs[k]*node_pairs[5]**(4-k)-node_pairs[4]**(5-k)
                assert result.left.i==H[(0 if tag=="HB" else 4)+k].right.i
                c=result.difference.scale(one)
                c.bind(result.left,(chart_label,tag,k),"cancel identical homogeneous monomials",
                    dict(lambdaOperand=lam,position=x,expectedBothSides=lam**(5-k)*x**(5-k),
                         truePhysicalColumn=v,actualCoordinatePayments=specs,
                         expandedRight=result.right,sourceDifference=result.difference))
                rnc_right[tag+str(k)]=c
        actual=[]
        for i,(name,component,image) in enumerate(zip(data["labels"],pieces,images)):
            assert component.left.i==image["raw"].i
            parent=rnc_right[name] if name in rnc_right else physical_parents[name]
            assert parent.labels==labels and parent.value.i==component.right.i
            result=parent+component.difference
            result.bind(component.left,(chart_label,name),"both actual operands in one physical source",
                dict(rightParent=parent,completeRowOrQueryDifference=component.difference,
                     physicalRight=component.right,recoveredLeft=component.left,
                     allPhysicalRowPairs=g,allQueryPairs=query,allParameterPairs=p,
                     firstColumn=vB,secondColumn=vC,sourceName=name,finiteFraction=image,
                     wholeFBeforeAndAfter=m["Factual"],actualDvecPair=m["dvec"],
                     chartModel=chart_model))
            actual.append(result)
        remember("COMPLETE_25_POSITIVE_DIRECTION_PHYSICAL_PARENT_IMAGES",
             dict(chart=chart_label,all25=actual,sourceNames=data["labels"],allOperands=pairs,
                  actualLow=low,actualRNC=H,actualBC=Rell,actualPN=(P,N),
                  completeMean=m["mean"],physicalParents=physical_parents,
                  actualOrderedPoints=physical_nodes))
        def source_return(index,name,actual,rows,labels,description):
            c=actual_sources[index]
            assert name==data["labels"][index] and c.value.i==actual.i
            assert c.labels==labels and tuple(z.i for z in c.generators)==tuple(z.i for z in rows)
            return c,dict(index=index,sourceName=name,actualRaw=actual,
                          exactPhysicalDifference=pieces[index],physicalChart=chart_model)
        actual_sources=tuple(actual)
        return source_return
    return dict(Pair=Pair,pair=pair,actual=actual,all25=all25)

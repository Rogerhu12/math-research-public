# Original E/xi/field provenance for all prefixes, including pure supports
# which close a nil component before any position-six chart can exist.
def make_prefix_scopes(runtime,ordinary,finite,kernels,scales,pure,gluing,weight_pay,
                       make_descent,make_xi,phi,A):
    expr,zero,one=ordinary["expr"],ordinary["zero"],ordinary["one"]
    sd=scales["data"]
    images=(None,sd["physicalXi"],sd["pure_e"],sd["pure_z"])
    cache={}
    def ev(p):
        key=id(p);prev=cache.get(key)
        if prev is not None:
            assert prev[0] is p
            return prev[1]
        terms=tuple(p.to_dict().items())
        def horner(items,axis):
            if not items:return zero
            if axis==4:
                assert len(items)==1
                return expr(items[0][1])
            grouped={}
            for degrees,c in items:grouped.setdefault(int(degrees[axis]),[]).append((degrees,c))
            maximum=max(grouped)
            if not maximum:return horner(grouped[0],axis+1)
            assert images[axis] is not None,"position polynomial before original six-tower attachment"
            v=zero
            for k in range(maximum,-1,-1):
                v=v*images[axis]+horner(grouped.get(k,()),axis+1)
            return v
        val=horner(terms,0)
        cache[key]=(p,val)
        return val
    f=sd["raw"]["frame"]["parameters"]
    subst=dict(evaluate=ev,evaluate_lower=ev,images=images,
               selection=dict(A=A,branchEquation=f["A"]-A,originalTowerXi=images[1],
                              pure_e=images[2],pure_z=images[3],originalA=f["A"]))
    descent=make_descent(runtime,ordinary,kernels,subst,gluing,pure,phi,A)
    by_id={};xi_inputs=[]
    def get_kernel(r):
        item=by_id.get(r.id)
        if item is None:
            k=kernels["Kernel"](r,("original-field-prefix",r.field.field_id,A,r.id))
            by_id[r.id]=[r,k,None]
            return k
        assert item[0] is r
        return item[1]
    def get(r):
        k=get_kernel(r)
        if by_id[r.id][2] is not None:return by_id[r.id][2]
        runtime["tick"]()
        if isinstance(r,finite["FieldAlgebra"]):
            s=descent["initial"](k)
        elif isinstance(r,finite["Restriction"]):
            s=get(r.parent).restrict(k)
        elif isinstance(r,finite["Tower"]):
            lower=get(r.parent)
            if r.name=="e":
                h=descent["embed"](pure["gcd_return"](r.field.field_id,r.origin))
                assert len(k.monic)==1 and int(k.monic[0]["degree"])==r.degree
                h.bind(lower.E*ev(k.monic[0]["polynomial"]),(A,r.id,"gcd-e"),
                     "actual three-mean E/G Bezout including the phi polynomial quotient",
                     dict(gcdOrigin=r.origin,childMonic=k.monic[0],actualE=ev(k.monic[0]["polynomial"]),
                          scopedLower=lower.origin,exponentRetainedForLaterCRT=True))
                s=lower.tower(k,h)
            elif r.name=="xi":
                if not xi_inputs:
                    xi_inputs.extend(make_xi(runtime,ordinary,scales,pure,ev,kernels,
                                      weight_pay["Rf"],weight_pay["Db"]))
                s=lower.ordered_quadratic(k,*xi_inputs)
            else:raise ValueError(("physical prefix has unexpected tower",r.name))
        else:raise TypeError(type(r).__name__)
        by_id[r.id][2]=s
        return s
    def full_class(lower,full_substitution):
        # A prefix itself contains no position variable. Recheck every ordinary
        # generator in the full substitution before allowing any Z polynomial.
        d=make_descent(runtime,ordinary,kernels,full_substitution,gluing,pure,phi,A)
        refreshed=d["Scope"](lower.kernel,lower.E,lower.idem_error,
                             lower.model_payments,lower.origin)
        return refreshed
    return dict(scope=get,kernel=get_kernel,fullClass=full_class,substitution=subst,
                byId=by_id,descent=descent,originalXi=xi_inputs)

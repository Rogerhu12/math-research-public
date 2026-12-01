# Recover the three original trace weights and the ordered edge ratio by
# two actual moments. No historical coefficient is requested for b,c,a,t.
# The same lower-scope routine also works before b or c is inverted.
def make_actual_trace_coefficients(runtime,ordinary,scales,pure,scope,named,swapped,targets=None):
    one,zero=ordinary["one"],ordinary["zero"]
    C=ordinary["Certificate"];K=scope.kernel;E=scope.E
    rows,labels=scope.idem_error.generators,scope.idem_error.labels
    def sc(h):
        assert h.labels==labels[:33]
        return C(rows,labels,h.c+(zero,)*(len(labels)-33),h.value).scale(E)
    def none():return C(rows,labels)
    def zero_value(x,role):
        # x.fee contains all previously paid ordinary polynomial remainders
        # of the full nonreduced selected algebra, including phi and xi.
        assert not x.finite and x.canonical.i==zero.i
        h=x.fee.scale(one)
        h.bind(E*x.raw,(K.label,"true-trace-fixed-identity",role),
              "scoped positive model arithmetic with zero final polynomial remainder",dict(value=x,scope=scope.origin))
        return h
    def bound(h,val,role,origin):
        h.bind(E*val,(K.label,"actual-two-moment-trace",role),
               "both actual moment operands, their original unit errors and explicit linear elimination",origin)
        return h
    def divide(h,val,den,winv,role):
        correction=zero_value(1-den*winv,(role,"inverse"))
        return bound(h.scale(winv.raw)+correction.scale(val),val,role,
                     dict(positiveWeighted=h,denominator=den,witness=winv,oldError=correction))
    sd=scales["data"];ph=sd["raw"];fr=ph["frame"];raw=ph["physical"];f=fr["parameters"]
    native=pure["sourceFrame"]["trueOrderedNumerator"]
    A0=native["UParent"];mi=sd["mPayment"]["witness"];wm=sc(sd["mPayment"]["error"])
    M=raw["m"];mu0=M*mi
    origin=(sd["physicalXi"],sd["physicalEta"])
    truexy=origin[::-1] if swapped else origin
    b0,c0=(f["c"],f["b"]) if swapped else (f["b"],f["c"])
    x0,y0=truexy;n0=b0+c0
    x,y,Db,U,dbi=(named[k] for k in ("xi","eta","Db","U","inverse:Db"))
    z,k,e=(named[n] for n in ("z","k","e"))
    U0=x0+y0-2
    hU=zero_value(U-z*k*e*dbi,"physical-U-definition")-sc(A0).scale(dbi.raw)
    hU=hU-zero_value(1-Db*dbi,"positive-Db").scale(U0)
    hS=hU+zero_value(x+y-2-U,"ordered-sum")
    bound(hS,x.raw+y.raw-(x0+y0),"real-ordered-sum",
          dict(actualDbTimesU=A0,pure=sd["pureFrame"],trueSum=x0+y0,physicalZ=sd["pure_z"]))
    hx,hy=(hS,none()) if swapped else (none(),hS)
    hx=bound(hx,x.raw-x0,"xi",dict(enteredXi=sd["physicalXi"],swapped=swapped,ordinarySum=hS))
    hy=bound(hy,y.raw-y0,"eta",dict(enteredXi=sd["physicalXi"],swapped=swapped,ordinarySum=hS))
    hprod=hx.scale(y.raw)+hy.scale(x0)
    # mu differs from one by the original curvature term and the error in
    # choosing M inverse, even before taking any branch or evaluating a root.
    hmu=wm+sc(ph["basis"][32]).scale(f["kappa"]*mi)
    mu=b0*x0+c0*y0
    bound(hmu,one-mu,"normalized-simple-first-moment",
          dict(curvature=ph["basis"][32],MInverse=sd["mPayment"],trace=fr["physicalTrace"]))
    moment=hmu.scale(x0+y0)-wm.scale(2*(mu0+1))
    # pi_real*n_real = S_real*mu - (2*mu0^2-z). Thus moment is
    # S_real-2+z-pi_real*n_real, with both raw m and p errors retained.
    n,a=named["n"],named["a"]
    nnum=(zero_value(n*x*y-(x+y-2+z),"n-pi-through-pure-z-e")
          +hS+moment-hprod.scale(n0))
    hn=divide(nnum,n.raw-n0,x*y,named["inverse:pi"],"n")
    ha=bound(zero_value(a+n-1,"a=1-n")-hn,a.raw-fr["physicalTrace"]["a"],"a",
             dict(n=hn,physical=fr["physicalTrace"]))
    b,c=named["b"],named["c"]
    bnum=(zero_value(b*(x-y)-1+n*y,"moment-b") + hmu-hn.scale(y.raw)
          -hy.scale(n0)-(hx-hy).scale(b0))
    hb=divide(bnum,b.raw-b0,x-y,named["inverse:orderedDifference"],"b")
    hc=bound(zero_value(b+c-n,"b+c=n")+hn-hb,c.raw-c0,"c",dict(b=hb,n=hn))
    out=dict(a=ha,b=hb,c=hc,n=hn,xi=hx,eta=hy,physicalXi=x0,physicalEta=y0,
             physicalN=n0,physicalB=b0,physicalC=c0,positivePi=hprod)
    if targets is not None:
        edge=targets["edgePayment"];we=edge["witness"];wefee=sc(edge["error"])
        m,t=named["m"],named["t"]
        g=targets["right"]["rows"];mt=we*M;tt=g[0][4];ft=we*raw["F"]
        ht=divide(zero_value(t*x-y,"t*xi=eta")+hy-hx.scale(tt)+wefee.scale(y0),
                  t.raw-tt,x,named["inverse:xi"],"true-unnormalised-other-edge")
        hm=divide(zero_value(m*x-1,"m*xi=1")+wefee+wm.scale(edge["operand"]*we)-hx.scale(mt),
                  m.raw-mt,x,named["inverse:xi"],"true-m")
        v=sd["pure_z"]-2*sd["pure_f"]
        ef=sc(sd["rPayment"]["error"]).scale(v/2)
        ef=ef+zero_value(named["f"]-z/2+e*named["r"],"f=z/2-er")
        hf=(zero_value(named["F"]-m*named["f"],"F=m*f")+hm.scale(named["f"].raw)
            +ef.scale(mt)-wm.scale(ft))
        bound(hf,named["F"].raw-ft,"F",dict(normM=hm,oldR=ef,rawF=raw["F"],edge=edge))
        vt=we**2*(M**2-(f["b"]*raw["u"]**2+f["c"]*raw["v"]**2)/2)
        hv=(zero_value(named["V"]-m**2*z/2,"V=m^2*z/2")
            +hm.scale((m.raw+mt)*z.raw/2)-wm.scale(vt*(mu0+1)))
        bound(hv,named["V"].raw-vt,"V",dict(rawV=vt,normalizedM=hm,MInverse=sd["mPayment"]))
        out.update(t=ht,m=hm,F=hf,V=hv,trueM=mt,trueT=tt,trueF=ft,trueV=vt)
    runtime["remember"]("ACTUAL_TRACE_BY_TWO_MOMENTS_WITH_RAW_CURVATURE_AND_ORDER",out)
    return out

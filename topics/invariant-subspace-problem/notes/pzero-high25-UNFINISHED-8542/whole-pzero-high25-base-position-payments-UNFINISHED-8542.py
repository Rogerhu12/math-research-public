# Whole p=0 actual base-edge inverse and first three position polars on
# the physical selected chart. Z may vanish in the necessary finite model.
def make_base_position_payments(runtime,ordinary,adapter,scope,selection,targets,A,j):
    expr,one,zero=ordinary["expr"],ordinary["one"],ordinary["zero"]
    C=ordinary["Certificate"]
    rows,labels=adapter["rows"],adapter["labels"]
    x=selection["physicalReciprocalPosition"]
    Z=selection["substitutedZ"]
    scoped=scope.origin["actualPositionPayment"]
    zfee=adapter["unscope"](scoped,one-(x-j)*Z,("original-position-Z",A,j))
    def unit(val,w,fee,role,detail):
        fee.bind(one-w*val,(A,j,role),"physical unit at the specified operand",detail)
        return dict(operand=val,witness=w,error=fee,origin=detail)
    zpay=unit(Z,x-j,zfee,"positive-position-Z",dict(actualScope=scope.origin,
                     point=x,chartPoint=j,substitutedZ=Z,positiveParent=scoped))
    rawx=expr(j)+(x-j)
    xfee=C(rows,labels)
    xfee.bind(rawx-x,(A,j,"actual-position"),"j+(x-j)=x",
              dict(point=x,chartPoint=j,positiveZInverse=zpay))
    K=targets["selectedK"];div=targets["translatedKernelDifference"]
    q0,s0,r0,b3=-K[0][3],K[2][2],-K[0][5],K[1][3]
    dcoef=(-r0,5,-q0)
    ecoef=(-1,5*r0,b3,q0)
    fcoef=(0,5,-4*r0,s0,q0)
    def peval(poly,t):
        return ordinary["sumx"](expr(a)*t**i for i,a in enumerate(poly))
    def pdiv(poly):
        return ordinary["sumx"](expr(a)*ordinary["sumx"](rawx**(i-1-h)*x**h
                                    for h in range(i)) for i,a in enumerate(poly))
    points=targets["right"]["vB"]
    lam=targets["nodes"]["HB"]["lambda"]
    aq=targets["originalAParent"]
    qtrue=targets["right"]["Q"]
    edge=targets["edgePayment"]
    source=adapter["embed"](edge["error"])
    source.bind(one-qtrue[0][3],(A,j,"actual-edge-value-at-zero"),
             "Q_B(0) is w times the selected physical base edge",
             dict(physical=targets,wholeEdgePayment=edge,originalRawQuery=qtrue[0][3]))
    def branch_diff(i):
        h=aq.scale(ordinary["sumx"](div[i][l]*points[l] for l in range(6)))
        h.bind(qtrue[i][3]-lam*peval((dcoef,ecoef,fcoef)[i],x),(A,j,"translated-query",i),
               "row of translated physical K and its divided A difference",
               dict(actualQuery=qtrue,dividedKernel=div,physicalColumn=points,
                    fixedK=K,amplitude=lam,rawPoint=x,AEquation=aq))
        return h
    # Match the exact operation order of position_parameters positive fractions.
    d=-q0*rawx*rawx+5*rawx-r0
    e=q0*rawx**3+b3*rawx*rawx+5*r0*rawx-1
    f=q0*rawx**4+s0*rawx**3-4*r0*rawx*rawx+5*rawx
    dfee=source+branch_diff(0)-xfee.scale(lam*pdiv(dcoef))
    dpay=unit(d,lam,dfee,"actual-A-B-edge-dA",dict(physicalEdge=source,
             trueZInverse=zpay,wholeColumn=points,positionDimensionFive=True,
             selectedK=K,physicalPoint=x,enteredPoint=rawx,rawBaseEdge=edge,
             exactDividedD=pdiv(dcoef),actualAEquation=aq))
    polars=[]
    for i,(rawpoly,cf) in enumerate(((e,ecoef),(f,fcoef)),1):
        h=xfee.scale(lam*pdiv(cf))-branch_diff(i)
        h.bind(rawpoly*lam-qtrue[i][3],(A,j,"physical-polar",i),
               "edge amplitude times the divided polynomial plus actual A translation",
               dict(rawOperand=rawpoly,physicalPoint=x,incomingPoint=rawx,divided=pdiv(cf),
                    physicalDInverse=dpay,physicalQuery=qtrue,translation=aq))
        polars.append(h)
    result=dict(Z=zpay,rawx=rawx,xDifference=xfee,dA=dpay,actualPoint=x,
                B0=source,u=polars[0],vPhysical=polars[1],rawU=e*lam,
                rawVPhysical=f*lam,enteredD=d,enteredE=e,enteredF=f,
                actualB0=qtrue[0][3],literalAmplitudes=targets["nodes"])
    runtime["remember"]("POSITIVE_TRUE_POSITION_AND_FIRST_QUERY_POLARS",result)
    return result

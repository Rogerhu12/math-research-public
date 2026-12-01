# Whole p=0: original cleared xi model including p and finite inverse fees.
# Static, incomplete; no historical mathematics is run.
def make_true_xi_parent(runtime,ordinary,scales,pure,lower_substitution,model_context,Rf_parent,Db_unit):
    data=scales["data"]
    frame=data["raw"]["frame"]
    raw=data["raw"]["physical"]
    basis=data["raw"]["basis"]
    pure_frame=pure["sourceFrame"]
    zero,one=ordinary["zero"],ordinary["one"]
    _,XI,E,Z=model_context["variables"]
    z,e=pure["UP"](runtime["fmpq_poly"]([0,1])),data["pure_e"]
    xi,eta=data["physicalXi"],data["physicalEta"]
    r=1-z;g=2-z;k=3-4*z;h=4-3*z
    U=xi+eta-2
    S=xi+eta
    product=xi*eta
    L=2-3*z+2*z**2
    Db=r*g+e*L
    H=g+2*e*h
    v=z-2*data["pure_f"]
    mi=data["mPayment"]["witness"]
    mbar=raw["m"]*mi
    rW=data["rPayment"]["witness"]
    mfee=data["mPayment"]["error"]
    rfee=data["rPayment"]["error"]
    # Difference between normalized trace moment and the two simple
    # values is exactly kappa*mu*p before using the curvature row.
    factor=4*(mbar**2+mbar+1)-2*S*(mbar+1)-3*z+product
    D0=mfee.scale(-factor)-basis[32].scale(product*raw["kappa"]*mi)
    pzero=pure_frame["allPureLow"]["P0"]
    D0.bind(U*g+z-product-2*pzero.value,"true-p0-quadratic-before-any-root",
       "expand P0=mu^3-3mu*S2/2+S3/2 and S3=S*S2-P*(mu-kappa*p*w_m)",
       dict(original=raw,originalK=frame["K"],trueGram=frame["actualGram"],
            S=S,pi=product,z=z,mu=mbar,actualP0=pzero,
            rawP=basis[32],mInverseError=mfee,completeFactor=factor))
    # Rf refers to the actual 4267(27) root, on exactly these operands.
    Df=(5-4*data["pure_f"])*z**2+(6*data["pure_f"]-8)*z+4*(1-data["pure_f"])
    Rf=Rf_parent(U,Df,z,k,v,pure_frame)
    assert Rf.value.i==(U*Df-z*k*v).i
    dv=rfee.scale(v)
    dv.bind(v-2*r*e,"true-e-with-r-inverse",
            "2e=(z-2f)*w_r; retain 1-r*w_r",dict(v=v,e=e,r=r,rPayment=data["rPayment"]))
    Au=Db*U-z*k*e
    twice=Rf+dv.scale(z*k-U*L)
    twice.bind(2*r*Au,"true-DbU-clear","Df=2r*Db+L*dv and v=2r*e+dv",
               dict(actualRf=Rf,dv=dv,Db=Db,Df=Df,L=L,r=r,U=U,z=z,k=k,e=e))
    Aparent=twice.scale(rW/2)+rfee.scale(Au)
    Aparent.bind(Au,"original-DbU","remove only paid r using its original error",
                 dict(cleared=twice,originalRUnit=data["rPayment"],target=Au))
    root=Aparent.scale(xi-g)+(pzero.scale(2)+D0).scale(Db)
    dbcp=(1-Z)*(2-Z)+E*(2-3*Z+2*Z**2)
    numerator=dbcp*XI**2-(2*dbcp+Z*(3-4*Z)*E)*XI+Z*(1-Z)*(2-Z+2*E*(4-3*Z))
    target=lower_substitution(numerator)
    root.bind(target,"physical-cleared-xi-model",
              "Db=r*H-k*e*g; xi^2=(U+2)*xi-pi",
              dict(physicalZ=z,physicalE=e,actualXi=xi,actualEta=eta,
                   clearedWeight=Aparent,quadraticP0=D0,originalP0=pzero,
                   actualDb=Db,H=H,g=g,k=k,exactPolynomial=numerator))
    pure_frame["trueOrderedNumerator"]=dict(UParent=Aparent,rawU=U,rawXi=xi,rawEta=eta,
                    weightedU=Au,originalRf=Rf,oldM=data["mPayment"],oldR=data["rPayment"])
    paid_Db=Db_unit(lower_substitution(dbcp),dbcp,pure_frame)
    runtime["remember"]("PHYSICAL_CLEARED_XI_AND_TRUE_M_R_P_FEES",
                        dict(Hxi=root,DbUnit=paid_Db,Rf=Rf,A=Aparent,D0=D0,p0=pzero))
    return root,paid_Db

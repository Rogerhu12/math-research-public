"""Continuous hard-donor certificate for the single W=.15, h=1.17 Smyth choice."""
from fractions import Fraction as F
import numpy as np
from flint import arb,arb_mat,ctx


def ar(x):
    if isinstance(x,F):return arb(x.numerator)/arb(x.denominator)
    return arb(x)


def freeze(q):
    # The dyadic integer is accepted only after an Arb enclosure proves
    # the claimed distance to it.
    scale=2**32;i=int(round(float(q.mid())*scale));f=ar(F(i,scale))
    if not abs(q-f)<ar(F(1,2**30)):raise ArithmeticError('unresolved coordinate rounding')
    return i


def facts():
    W,h,H=map(ar,[F(3,20),F(117,100),F(53,50)]);k=2*h;A=W.sinh()/W
    lower=lambda q:W*(1-A*q**2/4+A*q**4/64-A**2*q**6/2304)
    upper=lambda q:W*(1-q**2/4+A*q**4/64)
    q0=ar(F(8,5));qmin=k*(-W/2).exp()
    qmax=k-W/2*(q0-A*q0**3/12)
    assert qmin>q0 and lower(k)>0 and qmax<ar(F(2249,1000))
    # The derivative of the lower polynomial has the sign of
    # -1+q²/8-Aq^4/192 <0 throughout the interval used below.
    assert k*k<8
    wlo=lower(qmax);ell=h*(1-(-wlo).exp());b=h*(-W).exp()
    mat=b-b**3/12-b*h*h/36
    schur1=ar(2).sqrt()/k;schur2=2*k.sin()/k
    zmin=H-1+(arb.pi()/2-1)/k
    vm=1-k*k*W.sinh()/4
    qc=ar(F(19,10))
    assert qmin>qc
    vM=1-W/2*(qc**2/2-A*qc**4/16)
    assert ell>ar(F(12,1000)) and mat>ar(F(88,100)) and vm>0 and vM<ar(F(927,1000))
    assert min(schur1,schur2)>ar(F(60,100)) and zmin>ar(F(303,1000))
    return W,h,H,A,lower,upper,qmax,dict(q_window=[str(qmin),str(qmax)],w_lower=str(wlo),
        principal_lower=str(ell),v_window=[str(vm),str(vM)],marker_lower=str(mat),
        far_chord_lower=str(min(schur1,schur2)),upper_minimum_z=str(zmin))


def hard_certificate(rad=128,az=128,direc=18):
    ctx.prec=160;W,h,H,A,lower,upper,qmax,info=facts();rho=ar(F(29,100))
    ds=ar(F(1,rad));bins=16
    assert rad%bins==0
    rates=[];errF=arb(0);errX=arb(0)
    for j in range(bins):
        sl=ar(F(j,bins));sr=ar(F(j+1,bins))
        # q(a) increases and is between 2ha exp(-W/2) and 2ha.
        qlo=2*h*(-W/2).exp()*sl;qhi=min(2*h*sr,qmax)
        dlo=(-upper(qlo)).exp();dhi=(-lower(qhi)).exp()
        dc=ar(F(freeze((dlo+dhi)/2),2**32))
        ed=h*max(abs(dc-dlo),abs(dc-dhi));length=1/ar(bins)
        errX+=length*errF+ed*length**2/2;errF+=ed*length
        rates.append(dc)
    eye=arb_mat([[1,0,0],[0,1,0],[0,0,1]])
    out=[[],[]];maxrad=arb(0)
    for j in range(az+1):
        u=arb.pi()*j/(2*az);co=u.cos();si=u.sin()
        frame=arb_mat([[co,-si,0],[si,co,0],[0,0,1]])
        point=arb_mat([[0],[0],[H]])
        record=lambda A:[freeze(A[k,0]) for k in range(3)]
        out[0].append(record(point));out[1].append(record(point-rho*arb_mat([[frame[i,2]] for i in range(3)])))
        for d in rates:
            n=h*(1+d*(2*u).cos());m=-h*d*(2*u).sin();f=(n*n+m*m).sqrt()
            sk=arb_mat([[0,0,n],[0,0,m],[-n,-m,0]])
            ss=sk*sk;t=ds*f
            rot=eye+(t.sin()/f)*sk+((1-t.cos())/f**2)*ss
            mv=ds*eye+((1-t.cos())/f**2)*sk+((ds-t.sin()/f)/f**2)*ss
            v=arb_mat([[mv[i,0]] for i in range(3)])
            for _ in range(rad//bins):
                point+=frame*v;frame=frame*rot
                out[0].append(record(point));out[1].append(record(point-rho*arb_mat([[frame[i,2]] for i in range(3)])))
    # Bound the full continuous widths in every direction by a cubical
    # direction net. All sampled lower-reference points are included by
    # reflection and the physical quarter turn. Dot products are integers.
    norms=[np.asarray(arr,dtype=np.int64) for arr in out];sc=2**32
    if max(int(np.max(abs(a))) for a in norms)>=3*sc:raise ArithmeticError('integer bound')
    net={(M,i,j) for M in [direc] for i in range(M+1) for j in range(M+1)}
    net|={(i,k,j) for k,i,j in list(net)}|{(i,j,k) for k,i,j in list(net)}
    true_error=(ds/2+arb.pi()/(4*az))  # |X_a|=1, |X_u|=P<=1
    # For both inner centers the positive shape eigenvalues are below
    # 1/rho, so the same material net covers their true values.
    es=[true_error+errX+ar(F(2,2**30)),true_error+errX+rho*errF+ar(F(2,2**30))]
    cs=ar(1)-ar(F(1,direc*direc))
    for order,arr in enumerate(norms):
        w2=F(0);active=None;x,y,z=abs(arr[:,0]),abs(arr[:,1]),arr[:,2]
        for i,j,k in sorted(net):
            a=i*x+j*y;b=i*y+j*x
            # Top and transformed lower patches have opposite z and
            # exchange horizontal coordinates.
            mz=k*z
            hi=int(max(np.max(a+mz),np.max(b-mz)))
            lo=int(max(np.max(a-mz),np.max(b+mz)))
            val=F((hi+lo)**2,(i*i+j*j+k*k)*sc**2)
            if val>w2:w2=val;active=[i,j,k]
        # For the exact unknown diameter direction a cubical grid vector
        # differs by <=sqrt(2)/(2M) before normalization. Its cosine is
        # >=1-1/M² by the triangle bound for normalized unit vectors.
        diam=(ar(w2).sqrt()+2*es[order])/cs
        info[['whole_hard_diameter','whole_inward_center_diameter'][order]]=dict(
            upper=str(diam),width_squares=str(w2),direction=active,error_per_point=str(es[order]),
            passes_design=bool(diam+(2*rho if order else 0)<ar(F(288,100))))
    info.update(frame_error=str(errF),position_error=str(errX),bins=bins,angular=az,radial=rad,
             directions=len(net),inner_radius=str(rho),center_diameter_plus_2r_upper=
             str(diam+2*rho))
    return info,norms

"""Combine the signed original physical observations with the two calibrated phase reactions."""
import itertools
import json
from fractions import Fraction as Q
from pathlib import Path
import sys

from r623_parameter_and_field_skew import dot, eliminate, exact_matrix, get_json, interval, sqrt_upper, upper

RAYS=((Q(33,64),Q(1)),(Q(1),Q(-5,8)))
RESERVES=(Q("4.79154174e-10"),Q("2.43e-10"))
OMEGA_LO=Q(".0047141229")
OBSERVERS="75b33a678791e50f21a09292166ef5e3dd74e0972ff73a8738af0f081f1b2236"
CALIBRATED="65c3e93578bd12cdbd861684167fdedf8a9f2e3abff0ba188ff6220bd078320c"
SCALAR="84c59ceca6d0755d588f352234e42787479eb91d1191d6a1f73df62ce65f43c1"
NATIVE="97cc91b99584e6c7713630771baf26412ca2f08cf9dd4fcbcb1a4d2b1467b3a5"

def add(a,b):return a[0]+b[0],a[1]+b[1]

def neg(a):return -a[1],-a[0]

def mul(a,b):
    t=[x*y for x in a for y in b]
    return min(t),max(t)

def symmetric(a):return -a,a

def corners(box):return itertools.product(*box)

def quad(a,v):return dot(v,[dot(row,v) for row in a])

def normal_input(i,gauge):
    r=[Q(0)]*6
    r[i]=1
    r[2:4]=gauge
    return r

def symp(a,b):return a[0]*b[2]+a[1]*b[3]-a[2]*b[0]-a[3]*b[1]

def jr(v):return [v[2],v[3],-v[0],-v[1]]

def norm_box(box):return sqrt_upper(sum(max(x*x,y*y) for x,y in box))

def physical_ellipsoid(forms,ray,observation,debit):
    # The exact witness value is shared across tests. Its real Schur form is
    # Loewner bounded by a convex combination of its two endpoint forms.
    gbox=observation[2:4]
    active=observation[:2]
    allcenters=[]
    probe_centers=[[] for _ in range(4)]
    datamax=0
    for a in forms:
        tail=[row[4:] for row in a[4:]]
        for g in corners(gbox):
            v=normal_input(ray,g)
            q=quad(tail,v)+debit
            datamax=max(datamax,q)
            center=[2*dot(row[4:],v) for row in a[:4]]
            for k in range(4):probe_centers[k].append(center[k])
            for p in corners(active):
                # Signed skew uses (p, P(V)-P*x), hence the sign reversal
                # below only on the final two output coordinates.
                allcenters.append(center[:2]+[center[2]-p[0],center[3]-p[1]])
    probemax=[]
    for k in range(4):
        radius=2*sqrt_upper(datamax*max(a[k][k] for a in forms))
        probemax.append((min(probe_centers[k])-radius,max(probe_centers[k])+radius))
    return allcenters,2*sqrt_upper(datamax),datamax,probemax

def maxlinear(forms,vset):
    return sqrt_upper(max(quad([r[:4] for r in a[:4]],jr(v)) for a in forms for v in vset))

def fourport(forms,shapes,omega):
    v0,v1=shapes[0][0],shapes[1][0]
    # k4=-symp((p,P*x-PV)_+,(p,P*x-PV)_-)/2.
    centers=[-symp(a,b)/2 for a in v0 for b in v1]
    r0,r1=shapes[0][1],shapes[1][1]
    cross=(r1*maxlinear(forms,v0)+r0*maxlinear(forms,v1))/2
    square=r0*r1*omega/2
    return (min(centers)-cross-square,max(centers)+cross+square),cross,square

def direct_ports(a,b,columns):
    # Each column is a true four-port right-hand side. b carries the separate
    # signed scalar passive load on the two physical comparison faces.
    cs=[]
    for v,p in zip(b,columns,strict=True):
        c=[dot(row,v) for row in a[:6]]
        for j in range(4):c[j]+=p[j]
        cs.append(c)
    n=len(b)
    hh=[a[i][:6]+[c[i] for c in cs] for i in range(6)]
    for i in range(n):
        hh.append(cs[i]+[dot(b[i],[dot(row,v) for row in a]) for v in b])
    return eliminate(hh,6)

def transpose_info(cs,i,params,debit):
    a,b=RAYS[i]
    d=[-a/2,-b/2,a/2,b/2]
    bs=[[Q(0)]*14,[Q(0)]*14,[Q(0)]*6+d+d]
    highest=opmax=midmax=Q(0)
    for m in cs:
        for p in corners(params):
            seen=direct_ports(m,bs,[[0,0,1,0],[0,0,0,1],[p[0],p[1],0,0]])
            v=seen[2][2]+debit
            highest=max(highest,v)
            op=max(seen[0][0]+abs(seen[0][1]),seen[1][1]+abs(seen[1][0]))
            mid=sqrt_upper(sum(seen[j][2]**2 for j in range(2)))
            midmax=max(mid,midmax)
            opmax=max(op,opmax)
    return highest,2*(midmax+sqrt_upper(highest*opmax))

def bordered_diagonal(cs,ray,obs,sign):
    u,w=RAYS[ray]
    d=[-u,-w,u,w]
    x=[Q(0)]*6 + (d+[Q(0)]*4 if sign==1 else [Q(0)]*4+[-t for t in d])
    allm=[]
    for mat in cs:
        # A negative semidefinite component in the four-border observation
        # block could have an interior maximum. Keep the full affine range
        # and a direct absolute quadratic remainder around the box center.
        cube=[(min(sign*a,sign*b),max(sign*a,sign*b)) for a,b in obs[:2]]+list(obs[2:4])
        c=[(a+b)/2 for a,b in cube]
        r=[(b-a)/2 for a,b in cube]
        ee=[[int(i==j) for j in range(4)] for i in range(4)]
        t=direct_ports(mat,[x]+[[Q(0)]*14 for _ in range(4)],[c]+ee)
        allm.append(t[0][0]+2*sum(r[i]*abs(t[0][i+1]) for i in range(4))
                    +sum(r[i]*r[j]*abs(t[i+1][j+1]) for i in range(4) for j in range(4)))
    return max(allm)

def port_action(field,box):
    value=(Q(0),Q(0))
    for coefficient,x in zip(field,box,strict=True):
        value=add(value,mul(coefficient,x))
    return value

def original_trial_ports(obs):
    # These four centers are the original binary64 values printed as JSON
    # by the two-foot trial generator, run 48071506968, job 147495260581.
    # The three correction vectors come from its original meeting solve,
    # run 48090913784, job 147578954429, printed after dividing each column
    # by its original scale. The intervals cover every displayed digit.
    q0=list(map(Q,[6.884134683812727e-05,-0.014669611352384874]))
    p0=list(map(Q,[8.860492687696134e-06,5.634053794318613e-11]))
    qeta=[(Q("-.002192634"),Q("-.002192631")),(Q(".42652498"),Q(".42652500"))]
    ps=[(Q("-11.367163"),Q("-11.367162")),(Q("1.5775462"),Q("1.5775463"))]
    pn=[(Q("64.282025"),Q("64.282027")),(Q("-1.5786306"),Q("-1.5786304"))]
    q=port_action([(v,v) for v in q0],obs[2:4])
    q=add(q,mul(symmetric(Q(".029194208")),port_action(qeta,obs[2:4])))
    p=port_action([(v,v) for v in p0],obs[:2])
    p=add(p,mul(symmetric(Q("3.358096e-11")),port_action(ps,obs[:2])))
    p=add(p,mul(symmetric(Q("1.002192e-11")),port_action(pn,obs[:2])))
    return q,p

def phase_feedback(forms,native,i,obs,w,encoded,meta,ret,charge,shape):
    lengths=dot(RAYS[i],RAYS[i])
    debit=charge*lengths/2
    retained=sqrt_upper(ret*lengths)
    ts,gauge_multiplier=transpose_info(native,i,obs[:2],debit)
    qp,pp=original_trial_ports(obs)
    p0=add(tuple(map(Q,encoded["encodedDifferenceOnCalibratedPulse"])),pp)
    q0=add(tuple(map(Q,encoded["encodedDifferenceOnCalibratedPhaseAdjoint"])),qp)
    # The calibrated trials have both the continuous P6 field and the actual
    # physical coordinates. The two complementary residuals use the original
    # derivative-dual allocation. The test data have already paid their H1
    # zero-node conversion once in the input charge.
    c_err=(Q(w["calibratedPulseTrialWeighted"])*retained
           +Q(w["pulseResidualDiagonalRoot"])*sqrt_upper(2*ts)
           +Q(meta["pulseGaugeResidualUpper"])*gauge_multiplier)
    h_err=(Q(w["calibratedPhaseTrialWeighted"])*retained
           +Q(w["phaseResidualDiagonalRoot"])*sqrt_upper(2*shape[2])
           +Q(meta["phaseKappaResidualUpper"])*max(map(abs,shape[3][1])))
    c=add(add(obs[4],neg(p0)),symmetric(c_err))
    phi=add(add(obs[5],neg(q0)),symmetric(h_err))
    # Separate the term read by the physical comparison from the direct
    # signed trial and the two remaining physical-coordinate residuals.
    tiny_p=c_err-Q(w["pulseResidualDiagonalRoot"])*sqrt_upper(2*ts)
    tiny_q=h_err-Q(w["phaseResidualDiagonalRoot"])*sqrt_upper(2*shape[2])
    joint=dict(shape=shape,transposeSquare=ts,sigPulse=Q(w["pulseResidualDiagonalRoot"]),
               sigPhase=Q(w["phaseResidualDiagonalRoot"]),
               centerPulse=add(add(obs[4],neg(p0)),symmetric(tiny_p)),
               centerPhase=add(add(obs[5],neg(q0)),symmetric(tiny_q)))
    return (c,phi),joint

def sx_div(box):
    # R618 gives the signed lower endpoint -.009818896, and the true
    # real-foot refinement gives the strict negative upper endpoint.
    return mul(box,(-1/OMEGA_LO,-1/Q(".009818896")))

def pretty(t):return interval(t[0],t[1])

def joint_six(forms,labdata,omega,normden):
    results=[]
    foursets=[d["shape"][0] for d in labdata]
    core4=[symp(v,w) for v in foursets[0] for w in foursets[1]]
    p0,p1=[d["centerPulse"] for d in labdata]
    q0,q1=[d["centerPhase"] for d in labdata]
    m=add((min(core4),max(core4)),sx_div(add(mul(p0,q1),neg(mul(p1,q0)))))
    center=( -m[1]/2,-m[0]/2)
    lin4=[maxlinear(forms,v)**2 for v in foursets]
    for step in range(1,41):
        lam=Q(step,16)
        # The two copies of the same physical comparison act on independent
        # test amplitudes. Lambda is shared by the two source rays.
        radii=[2*sqrt_upper(d["shape"][2]+lam*lam*d["transposeSquare"]) for d in labdata]
        sigp=[d["sigPulse"] for d in labdata]
        sigq=[d["sigPhase"] for d in labdata]
        factor=max(omega,sigp[0]*sigq[1]/(2*lam*OMEGA_LO),sigq[0]*sigp[1]/(2*lam*OMEGA_LO))
        lin=Q(0)
        for i in range(2):
            j=1-i
            phase=max(map(abs,labdata[j]["centerPhase"]))
            pulse=max(map(abs,labdata[j]["centerPulse"]))
            lin+=radii[i]*sqrt_upper(lin4[j]+((sigp[i]*phase/lam)**2+(sigq[i]*pulse)**2)/(2*OMEGA_LO**2))/2
        square=radii[0]*radii[1]*factor/2
        fee=max(map(abs,center))+lin+square
        results.append((fee,lam,lin,square,center))
    fee,lam,lin,square,cent=min(results,key=lambda t:t[0])
    return fee*normden,dict(directCenterRaw=pretty(cent),copyScale=str(lam),
                      normalizedCenterTimesResidual=upper(lin*normden),normalizedResidualTimesResidual=upper(square*normden))

LAW_PIECES=[[1216,1702,"436076e486dfcfb9dac36d5bbfbecaf46f0cebdae8ccf8cde2eb9c0f809f5eba"],
         [1702,2188,"3b3102b086271179e7ef9b145fdc6652d928f2b80a3b3abc9396a900a2a3452f"],
         [2188,2674,"190b7d0cfc024362df284ec480879af75bc80d0c120d17fb5c4d21a94f9b7566"],
         [2674,3160,"24b158aa7dac77feae8f62e493099037af60ada7767d394339ba9c4817dd9f74"]]
PRINCIPAL_SHA="3b722cd74c8817af821c1a154a2fd195e2625374f7814d920f07c919e7a15231"
EXTRA_SHA="1565cfd18968f640b66f16a3e8f6bfced380b670fb4d16260928bb5f0fa37bd3"

def meridian_pair_prices(base,old_phase):
    import hashlib
    import numpy as np
    def unique(name,expected):
        paths=[p for p in base.rglob(name) if hashlib.sha256(p.read_bytes()).hexdigest()==expected]
        if len(paths)!=1:raise ValueError(("missing locked measurement",name,expected))
        return paths[0]
    with np.load(unique("installed-weights.npz",PRINCIPAL_SHA),allow_pickle=False) as data:
        nodes,principal=data["nodes"],data["principal"]
    with np.load(unique("extra-physical-principal-weights.npz",EXTRA_SHA),allow_pickle=False) as data:
        keys,extra=data["key"].tolist(),data["extra"]
        if not np.array_equal(nodes,data["nodes"]):raise ValueError("different physical weak weights")
    if nodes.shape!=(4120,) or principal.shape!=(4119,3):raise ValueError("incorrect material grid")
    eps=np.zeros((4119,3),dtype=np.float64)
    right=1216
    for lo,hi,sha in LAW_PIECES:
        with np.load(unique("recentered-phase-squares.npz",sha),allow_pickle=False) as data:
            if (lo!=right or int(data["first"])!=lo or int(data["end"])!=hi
                    or not np.array_equal(nodes[lo:hi+1],data["nodes"])):
                raise ValueError("gapped original four-arc phase ledger")
            eps[lo:hi]=data["coefficientL2Squared"]
            right=hi
    if right!=3160 or not np.isfinite(eps).all() or eps.min()<0:raise ValueError("bad phase squares")
    old_control=Q(".0047141229")
    detail={}
    for rho in RESERVES:
        for j in (4,9):
            label="%g:%g:%d:%g:%g"%(float(rho),2.1e-6,j,.90,.065)
            ex=extra[keys.index(label)]
            saved=old_phase["weights"][label]
            tr=sqrt_upper(Q(saved["oldToNewSquaredWeightRatio"]))
            # Accumulate dyadic upper quotients so that their denominator does
            # not grow with the 1944 elements. Every individual round is upward.
            scale=2**148
            units=0
            support=[None,None,None]
            for e in range(1216,3160):
                for k in range(3):
                    ww=Q(float(principal[e,k]))/(2*(1+1/Q(".90")))+rho
                    if k<2:ww+=Q(float(ex[e,k]))/4
                    ww*=Q(".999999")
                    if ww<=0:raise ArithmeticError("nonpositive physical weight")
                    val=scale*Q(float(eps[e,k]))/ww
                    units+=(val.numerator+val.denominator-1)//val.denominator
                    if 3142<=e<3159:
                        if support[k] is None or ww<support[k]:support[k]=ww
            density=sqrt_upper(Q(units,scale))*Q("1.0000001")
            physical=(sqrt_upper(sum(a*a/w for a,w in zip(map(Q,("1.54279e-11","1.16370e-11","2.47259e-11")),support,strict=True)))
                      +Q("1.47e-14")*sqrt_upper(1/rho))*Q("1.00000002")
            # The first parenthesis comprises the reference signed discrepancy,
            # regression and ordinary cut cost. The second is its complete
            # continuous zero-node slot. The last term is the actual eta trial.
            root_q=(sqrt_upper((density+tr*Q("9.80496"))**2+(tr*Q("1.126397"))**2)
                    +tr*Q("3.604770"))*Q("1.0000002")
            # Three independent geometry L2 fees and original weak remainder
            # now use the same physical weights on the actual 17-element pulse.
            root_g=(sqrt_upper((physical+tr*Q("2.704070e-6"))**2+(tr*Q("1.63848e-7"))**2)
                    +tr*Q("2.87257e-9"))*Q("1.0000002")
            root_q=min(root_q,Q(saved["phaseResidualDiagonalRoot"]))
            root_g=min(root_g,Q(saved["pulseResidualDiagonalRoot"]))
            saved["phaseResidualDiagonalRoot"]=upper(root_q)
            saved["pulseResidualDiagonalRoot"]=upper(root_g)
            fixed=(Q("1.652996e-6")+Q("1.602664e-6")+Q("8.901e-9"))
            lower=Q(".00592100105")-(root_q*root_g+fixed)*Q("1.0000002")
            old_control=max(old_control,lower)
            detail[label]=dict(densityWeighted=upper(density),pulseGeometryWeighted=upper(physical),
                        adjointResidual=upper(root_q),pulseResidual=upper(root_g),pivotMagnitudeLower=interval(lower,lower)[0])
    return old_control,detail

def main(base,out,six_hash,measure_new_density=False):
    global OMEGA_LO
    high=get_json(base,"six-original-observations-on-the-shared-rays.json",six_hash)
    stage=get_json(base,"actual-parameter-and-field-skew-readers.json",OBSERVERS)
    phase=get_json(base,"original-phase-trials-on-the-two-material-rays.json",CALIBRATED)
    revised=None
    if measure_new_density=="--retained-dual-prices":
        receipt=get_json(base,"complete-two-ray-material-skew.json","f61a6030846a8fab3b681fe5fafeb6579a9d5c01aff0af2878714d498279bcb4")
        revised=receipt["physicalDualWeights"]
        if set(revised)!=set(phase["weights"]):raise ValueError("changed physical weight cases")
        for name,row in revised.items():
            phase["weights"][name]["phaseResidualDiagonalRoot"]=row["adjointResidual"]
            phase["weights"][name]["pulseResidualDiagonalRoot"]=row["pulseResidual"]
        OMEGA_LO=Q(receipt["physicalPhaseMagnitudeLower"])
    elif measure_new_density=="--actual-weak-weights":
        OMEGA_LO,revised=meridian_pair_prices(base,phase)
    elif measure_new_density:
        raise ValueError("unknown price source")
    scal=get_json(base,"both-retained-and-zero-source-radii.json",SCALAR)
    native=get_json(base,"native-two-root-source-and-witness-corners.json",NATIVE)
    cs=list(map(exact_matrix,native["corners"][str(Q("2.1e-6"))]["terminalCorners"]))
    forms=list(map(exact_matrix,stage["exactRationalUpperForms"]))
    for mat,probe in zip(cs,forms,strict=True):
        tail=[row[4:] for row in probe[4:]]
        for i,(u,w) in enumerate(RAYS):
            half=[-u/2,-w/2,u/2,w/2]
            encoded=[Q(0)]*6+half+[-q for q in half]
            for g in ((0,0),(1,0),(0,1),(1,-1)):
                direct=direct_ports(mat,[encoded],[[0,0,*g]])[0][0]
                if direct!=quad(tail,normal_input(i,g)):
                    raise ArithmeticError("four-port orientation or normalization changed")
    v=[[(Q(a),Q(b)) for a,b in row] for row in high["highMinusU"]]
    if len(v)!=2 or any(len(row)!=6 for row in v):raise ValueError("missing one of the six physical observations")
    if Q(phase["upperFormDiagonalEnlargement"]):raise ArithmeticError("different four-output ellipsoid")
    omega=Q(phase["skewEllipsoidGain"])
    answers={}
    # These already contain the complete normalized uncertain field,
    # including both positive wings and the independent zero-node endpoint.
    initial=(Q(".00017326609518"),Q(".00081005713004"))
    for ii,rho in enumerate(RESERVES):
        rays=sorted((d for d in scal["rows"] if abs(Q(d["rho"])-rho)<Q("1e-19")),key=lambda d:d["ray"])
        norm=[dot(rr,rr) for rr in RAYS]
        den=sqrt_upper(1/(norm[0]*norm[1]))
        scale=(1/sqrt_upper(norm[0]*norm[1]),den)
        shapes=[]
        feedback=[]
        jointdata=[]
        base_floors=[]
        border_costs=[]
        for i in range(2):
            ch=Q(rays[i]["scalarComparisonCharge"])
            shape=physical_ellipsoid(forms,i,v[i],ch*norm[i]/2)
            shapes.append(shape)
            lab="%g:%g:%d:%g:%g"%(float(rho),2.1e-6,(4,9)[i],.90,.065)
            f,jd=phase_feedback(forms,cs,i,v[i],phase["weights"][lab],phase["encoded"][i],phase,
                             Q(rays[i]["retainedSquared"]),ch,shape)
            feedback.append(f)
            jointdata.append(jd)
            cb=bordered_diagonal(cs,i,v[i],(1,-1)[i])/norm[i]
            border_costs.append(cb)
            base_floors.append(initial[i]-ch-cb)
        k,linear,quadfee=fourport(forms,shapes,omega)
        (c0,h0),(c1,h1)=feedback
        phase_skew=sx_div(neg(add(mul(c0,h1),neg(mul(c1,h0)))))
        total=add(k,(phase_skew[0]/2,phase_skew[1]/2))
        p=base_floors[0]-sx_div(mul(c0,h0))[1]/norm[0]
        n=base_floors[1]+sx_div(mul(c1,h1))[0]/norm[1]
        triangle=max(map(abs,total))*den
        joint,joint_detail=joint_six(forms,jointdata,omega,den)
        kk=min(triangle,joint)
        determinant=p*n-kk*kk if p>0 and n>0 else None
        sigma=Q(0)
        if determinant is not None and determinant>0:
            sigma=2*determinant/(p+n+sqrt_upper((p-n)**2+4*kk**2))
            sigma/=1+56*sqrt_upper(1/Q(461465))
        k_original=kk*sqrt_upper(Q(461465))/677
        if p>0 and n>0 and p*n>k_original**2:
            sigma=max(sigma,2*(p*n-k_original*k_original)/
                      (p+n+sqrt_upper((p-n)**2+4*k_original*k_original)))
        answers[str(rho)]=dict(
            prephasePositive=interval(base_floors[0],base_floors[0])[0],prephaseNegativeMagnitudeFloor=interval(base_floors[1],base_floors[1])[0],
            normalizedPhysicalPortCosts=list(map(upper,border_costs)),
            normalSquares=[upper(d["shape"][2]) for d in jointdata],
            transposeSquares=[upper(d["transposeSquare"]) for d in jointdata],
            plusControl=pretty(c0),minusControl=pretty(c1),plusPhase=pretty(h0),minusPhase=pretty(h1),
            normalizedFourPortSkew=pretty(mul(k,scale)),
            normalizedFourPortCenterCross=upper(linear*den),normalizedFourPortUncertainProduct=upper(quadfee*den),
            normalizedPhaseSkew=pretty(mul((phase_skew[0]/2,phase_skew[1]/2),scale)),
            normalizedFullSkew=upper(kk),separateSkewEnvelope=upper(triangle),jointSkewEnvelope=upper(joint),jointDetails=joint_detail,strictPositiveFloor=interval(p,p)[0],
            strictNegativeMagnitudeFloor=interval(n,n)[0],
            determinantGap=None if determinant is None else interval(determinant,determinant)[0],
            ordinaryTwoRayLeastSingularFloor=interval(sigma,sigma)[0] if sigma else 0)
    out.mkdir(parents=True,exist_ok=True)
    result=dict(observationDigest=six_hash,rows=answers,
                scope="Two enriched physical material directions after the original complete 355-mode continuous bordered inverse. Other finite optical ranges are separate.")
    if revised is not None:
        result["physicalDualWeights"]=revised
        result["physicalPhaseMagnitudeLower"]=interval(OMEGA_LO,OMEGA_LO)[0]
    (out/"complete-two-ray-material-skew.json").write_text(json.dumps(result,sort_keys=True,allow_nan=False)+"\n")
    print("R623_COMPLETE_SKEW",json.dumps(result,sort_keys=True))

if __name__=="__main__":main(Path(sys.argv[1]),Path(sys.argv[2]),sys.argv[3],sys.argv[4] if len(sys.argv)>4 else False)

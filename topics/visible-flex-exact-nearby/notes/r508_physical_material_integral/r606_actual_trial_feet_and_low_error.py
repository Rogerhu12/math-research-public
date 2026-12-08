"""New prices for the saved actual three C2 trial fields and the unknown low error.
No old scalar producer, matrix factorization, or flow observer is replayed.
The trial first-jet calculation is real and fixed-metric; the low H1 flow
calculation uses the already certified complex velocity density and root boxes.
"""
import hashlib, json, sys, math
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball

def digest(p):
    with p.open("rb") as f:return hashlib.file_digest(f,"sha256").hexdigest()
def unique(root,name):
    z=list(root.rglob(name));assert len(z)==1,(name,len(z));return z[0]
def plus_radius(b):
    return np.broadcast_to(b.r,np.shape(b.c))
def outer(a,b):
    return Ball(a.c[:,None],plus_radius(a)[:,None])*Ball(b.c[None,:],plus_radius(b)[None,:])
def symouter(a,b):
    z=outer(a,b)
    return (z+Ball(z.c.T,plus_radius(z).T))/2
def lower(x):
    return (x.c-x.r)*(1-1e-12)-1e-180
def exp_small(x):
    assert float(x.mag())<.01
    term=Ball(1.);value=term
    for k in range(1,14):term=term*x/k;value=value+term
    rem=term*x/14/(1-x/15)
    return value+Ball(0.,float(rem.mag()))
def arraymax(xs):
    return np.max(xs,axis=0)*(1+1e-12)+1e-170

def trial_prices(root,out):
    names=["nodes.npy","material-jets.npy","physical-jets.npy",
           "tube-0.03.npy","variation-0.03.npy","metric.json"]
    files={n:unique(root,n) for n in names}
    expected={"nodes.npy":"83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff",
       "material-jets.npy":"d8f529a3f3e57732275104267c6ea8b4a818250ad33ec40298739f1b7ebdfa81",
       "physical-jets.npy":"2867e7993b7d7a2ecffdcf3ffa94f0ad5145c4cde5fc93cf46cf15761dddd551",
       "metric.json":"6e3db1b9b6fc366477b66d8431643c643267677178a62e3ce3422b44e8073b5e",
       "tube-0.03.npy":"d43cdeef9e01916049b944fa0ae307293ddbe7785f6a71242a41f9ceaf63c571",
       "variation-0.03.npy":"a4ee609b17a7a9870f7559f09bcd243ae632c77df704f3665c0078dc16dd8107"}
    hashes={n:digest(p) for n,p in files.items()}
    for n,sha in expected.items():assert hashes[n]==sha,n
    nodes=np.load(files["nodes.npy"])
    jets=np.load(files["material-jets.npy"],mmap_mode="r")
    physical=np.load(files["physical-jets.npy"],mmap_mode="r")
    tube=np.load(files["tube-0.03.npy"]);var=np.load(files["variation-0.03.npy"])
    rows=json.loads(files["metric.json"].read_text())
    assert nodes.shape==(4120,) and jets.shape==(4119,3,2,6,3)
    assert physical.shape==(4119,3,2,8,3)
    assert tube.shape==(2952,7) and var.shape==(2952,13) and len(rows)==2952
    assert np.min(tube[:,5])>.457019264 and np.min(tube[:,6])>.647640182
    assert np.max(tube[:,4])<5.224934
    strong=Ball(arraymax(np.max(physical[:,0,0],axis=1)))
    assert float(np.max(strong.mag()))<.001
    e=Ball(1)/1000
    # Real R596 negative-band first gradients fit these already proved bounds.
    pw=Ball(1514)/1000;aw=Ball(515)/1000;umax=Ball(1002)/1000
    # |Delta W|/W <= .01 follows from the eight-jet .001 tube.
    assert float(((2+2*(pw+aw)+2*e)*e/Ball(.647640182)).mag())<.01
    mu=Ball(1)/100;root=(1-mu).sqrt()
    expH=exp_small(Ball(6102)/1000000)
    ky=Ball(float(np.max(var[:,7])))*expH
    kp=3*(Ball(1042496)/1000000)*(Ball(1138)/1000)*expH/Ball(.739814705)
    ly=Ball(np.zeros(3));lp=Ball(np.zeros(3));lp_value=Ball(np.zeros(3))
    qy=Ball(np.zeros((3,3)));qp=Ball(np.zeros((3,3)))
    yboundary=np.zeros(3);pboundary=np.zeros(3);pvalueboundary=np.zeros(3)
    minry=1.;minrp=1.;total=Ball(0.);coverage=[]
    for i,row in enumerate(rows):
        l,r=float(row["l"]),float(row["r"])
        # Pad only the new-frame readout, retaining the original proved body
        # envelope and time weight. This contains the common-anchor root motion.
        inds=np.flatnonzero((nodes[:-1]<=r+1e-10)&(nodes[1:]>=l-1e-10))
        assert len(inds)>0 and l>=nodes[0] and r<=nodes[-1]
        f=Ball(arraymax(jets[inds,0,0]))
        h,p,a,_,pa,aa=[f.at(k) for k in range(6)]
        dt=Ball(tube[i,0])*(1+1e-11)+1e-180
        total=total+dt
        w=Ball(row["w"][0])*(1-Ball(1)/1000000000)
        # The same R592 closed physical box, already enlarged for R596.
        cm=Ball(tube[i,5]);wf=Ball(tube[i,6]);qi=Ball(tube[i,4])
        iq=Ball(var[i,7]);z=Ball(var[i,11])
        c=Ball(var[i,10])+z*iq
        bz,bp,ba=[Ball(var[i,k]) for k in (2,3,4)]
        ti=qi*expH;ni=ti/Ball(.739814705)
        ry=(min(.0029,float(lower(Ball(.02999)/(Ball(2.356)*ti)))))*.999999
        rp=min(ry,float(lower(Ball(.00401975)/(Ball(1.138)*ni)))*.999999)
        assert ry>0 and rp>0
        minry=min(minry,ry);minrp=min(minrp,rp)
        vy=ky/(w*wf.sqrt());vp=kp/(w*wf.sqrt())
        dvy=3*vy/Ball(ry);dvp=3*vp/Ball(rp)
        gy=qi*ky;gp=qi*kp
        # Linear envelope T dominates |W_h-|grad h|^2| in the fixed tube.
        tw=2*h+(2*pw+e)*p/w+(2*aw+e)*a/w
        dm=(pa+umax*a)/(w*w);dc=(aa+umax*p)/(w*w)
        velocity=(dm/cm+c*dc/cm+z*iq*tw/(wf*(1+root)))/(1-e/cm)
        # R_t/C for t=sqrt(-K W), including W_hh=-2|grad h|^2.
        rt=z*iq*((outer(p,p)+outer(a,a))/(2*w*w*wf)
                  +outer(tw,tw)/(8*wf*wf*root*root*root))
        qy=qy+dt*(gy*rt+symouter(velocity,dvy*a+umax*vy*p))
        qp=qp+dt*(gp*rt+symouter(velocity,dvp*a+umax*vp*p))
        lin=bz*h+bp*p+ba*a
        ly=ly+dt*ky*lin
        lp_value=lp_value+dt*kp*lin
        lp=lp+dt*kp*(3*lin/Ball(rp)+bz*a+bp*pa+ba*aa)
        yboundary=np.maximum(yboundary,(2*vy*a).mag())
        pboundary=np.maximum(pboundary,(2*(dvp*a+vp*aa)).mag())
        pvalueboundary=np.maximum(pvalueboundary,(2*vp*a).mag())
        coverage.append([l,r,int(inds[0]),int(inds[-1])+1])
    ly=ly+Ball(yboundary*(1+1e-12)+1e-170)
    lp=lp+Ball(pboundary*(1+1e-12)+1e-170)
    lp_value=lp_value+Ball(pvalueboundary*(1+1e-12)+1e-170)
    # Bernstein coefficients of the actual family are nonnegative and sum to one.
    # The same prices allow arbitrary signed coefficients with sum |a_i| <= 1.
    qlinear=Ball(arraymax(qy.mag()))
    displacement=ly+qlinear
    remainder=qp+symouter(lp,displacement)
    family_first=float(np.max(lp_value.mag()))
    family_remainder=float(np.max(remainder.mag()))
    pi=Ball.endpoints(3.141592653589793,3.141592653589794)
    mean=remainder/pi
    result=dict(session="Astra-exact-e68bc6c3-20261206",
       scope="fixed R596 metric; real two-foot first-jet prices for the actual three reference trials",
       inputs=dict(sha256=hashes,R592run=47949691154,R592artifact=16116823595,
                   actualC2run=48025282499,actualC2artifact=16150559781),
       consumerSha256=digest(Path(__file__)),
       hypothesis="sum_i |a_i| <= 1; these are the actual three tiny C2 fields",
       frameOrder=["left Bernstein coefficient","middle Bernstein coefficient","right Bernstein coefficient"],strongJ=strong.mag().tolist(),
       completePhysicalTime=total.hull(),commonXstripLower=[minry,minrp],
       physicalFootDisplacementLinear=displacement.mag().tolist(),
       fixedNorthCoordinateLinearValue=lp_value.mag().tolist(),
       fixedNorthCoordinateLinearAngularDerivative=lp.mag().tolist(),
       wholeFamilyFirst=family_first,wholeFamilyQuadratic=family_remainder,
       wholeFamilyPerFoot=float((Ball(family_first)+Ball(family_remainder)).mag()),
       fixedNorthCoordinateFootRemainderQuadratic=remainder.mag().tolist(),
       signedMeanCyclesRemainderQuadratic=mean.mag().tolist(),
       conjugacyCrossTerm="Each foot adds 3 ||delta H_N'(X)||_infinity times displacement dot |a|; south conjugacy is affine.",
       sourceConventions="X=3 theta, H_N lift period 2pi; per-foot radians, signed difference mean divided by 2pi",
       exclusions=["metric variation and moving roots remain separate",
                   "complex evaluation is not claimed by this real first-jet calculation",
                   "no rotation-number smoothness on an open ball",
                   "no claim of a full inverse or nonlinear zero"])
    out.mkdir(parents=True,exist_ok=True)
    (out/"trial-real-feet.json").write_text(json.dumps(result,indent=2)+"\n")
    (out/"coverage.json").write_text(json.dumps(coverage)+"\n")
    print("R606_ACTUAL_TRIAL_REAL_FEET",json.dumps(result),flush=True)


def sqrt_up(q):
    assert q>=0
    k=256
    n=(q.numerator*(1<<(2*k))+q.denominator-1)//q.denominator
    z=math.isqrt(n)
    if z*z<n:z+=1
    return F(z,1<<k)
def exp_up(q):
    assert 0<=q<F(1)
    t=F(1);v=t
    for n in range(1,81):t=t*q/n;v+=t
    return v+(t*q/81)/(1-q/82)
def cosine_hyperbolic_up(q):
    # Positive even Taylor coefficients avoid needing a lower exponential.
    t=F(1);v=t
    for n in range(1,41):t=t*q*q/((2*n-1)*(2*n));v+=t
    return v+(t*q*q/(81*82))/(1-q*q/(83*84))
def out_up(q):
    z=float(q)
    if F(z)<q:z=math.nextafter(z,math.inf)
    return z
def low_prices(root,out):
    p=unique(root,"middle-joint-velocity-jets.json")
    expected="d42426828b55685aa7fd0c0d905265fd3b704e97b2a7e2d5835622cd26d7a915"
    assert digest(p)==expected
    # The original file carries the producer's literal backslash-n terminator.
    raw=p.read_text().strip()
    if raw.endswith("\\n"):raw=raw[:-2]
    rows=json.loads(raw)
    assert len(rows)==2949 and len({r["index"] for r in rows})==2949
    mm2=sum((F(r["timeWeight"])*(F(r["baseNorthWeight"])*F(r["first"][0]))**2
             for r in rows),F(0))
    # Four separately proved platform/shoulder zones. They may overlap the
    # middle readouts, so add L2 norms, never subtract or assume disjointness.
    zones=[("south platform","0.00008","9.624773"),("north platform","0.00008","6.316520"),
           ("south shoulder","0.00006","9.898220"),("north shoulder","0.00006","6.439686")]
    mr2=sum((F(dt)*(22*F(beta))**2 for _,dt,beta in zones),F(0))
    mm,mr=sqrt_up(mm2),sqrt_up(mr2)
    sigma=F("0.0009")
    cv=[cosine_hyperbolic_up(3*j*sigma) for j in range(1,47)]
    c0sq=1+2*sum((x*x for x in cv),F(0))
    c1sq=2*sum(((3*j*x)**2 for j,x in enumerate(cv,1)),F(0))
    r=F("1.112");u=F("4.42")
    L2=max(c0sq,r*r*c0sq,r**4*(c1sq+u*u*c0sq),r**4*c0sq)
    L=sqrt_up(L2)
    Y=F("3.265e-12");Y0=F("3.266e-12")
    # Actual |delta eta| <= Y/16 and the root reference pullback. This factor
    # covers the seven-jet connection change and the time Jacobian together.
    pullback=F("1.000001")
    scalar=(mm+mr)*L*Y*pullback
    metric=F("9959.481693")*Y/16
    trial=F("0.000006081702")
    root_data=[]
    for side,wmin,wmax,uu,ell in [
        ("south",F(".999"),F("1.004"),F(".061"),F(1,8192)),
        ("north",F("1.572"),F("1.616"),F(".391"),F(1,16384))]:
        # Both dyadic lengths have an exact or irrational square root.
        # Use an exact lower enclosure in a denominator.
        slow=F(ell)/sqrt_up(ell)
        first=F("1.065")*(sqrt_up(F(93))*Y0/(wmin*slow)
                          +wmax*F(".000030")*ell/2)+F("1.901e-12")/wmin
        aa=F("1.834e-8");a=F("1.859e-10")
        jets=[F("4.74e-12"),first,a/wmin,138*first/wmin+uu*a/(wmin*wmin),
              aa/(wmin*wmin)+uu*first/wmin,first/wmin,a/(wmin*wmin)]
        seven=max(jets)
        complex7=seven*exp_up(138*sigma)*pullback
        combined=complex7+F("4.324193e-8")
        assert combined<F("2e-6")
        root_data.append(dict(side=side,firstPhysical=out_up(first),sevenReal=out_up(seven),
             sevenTheta0009=out_up(complex7),withActualTrial=out_up(combined),
             parameters=dict(wmin=str(wmin),wmax=str(wmax),u=str(uu),ell=str(ell))))
    total=scalar+metric+trial
    assert total<F(".00001")
    result=dict(session="Astra-exact-e68bc6c3-20261206",
       scope="complex whole-flow domain for unknown finite-47 low y plus actual three C2 reference trials",
       input=dict(run=48012385875,artifact=16144769178,sha256=expected,rows=len(rows)),
       thetaStrip=str(sigma),Y=str(Y),Y0=str(Y0),metricEtaBound=str(Y/16),
       middleDensityL2=out_up(mm),rootDensityL2=out_up(mr),
       angularC0=out_up(sqrt_up(c0sq)),angularC1=out_up(sqrt_up(c1sq)),
       sevenJetL2PerH1=out_up(L),pullbackFactor=str(pullback),
       lowScalarDisplacement=out_up(scalar),lowMetricDisplacement=out_up(metric),
       actualTrialDisplacement=str(trial),wholeDisplacement=out_up(total),
       rootSevenGates=root_data,rootZones=zones,
       arithmetic="binary64 upper inputs embedded exactly in Fraction; positive Taylor and 256-bit upward square roots",
       exclusions=["not a true-foot residual or an alpha lock","remaining full-source inverse correction is excluded",
                   "no global y_tau_theta supremum inferred from H1",
                   "Gauss still retains the full Hss requirement"],
       consumerSha256=digest(Path(__file__)))
    out.mkdir(parents=True,exist_ok=True)
    (out/"low-error-complex-domain.json").write_text(json.dumps(result,indent=2)+"\n")
    print("R606_LOW_ERROR_COMPLEX_DOMAIN",json.dumps(result),flush=True)
if __name__=="__main__":
    root,out=Path(sys.argv[1]),Path(sys.argv[2])
    trial_prices(root,out)
    low_prices(root,out)


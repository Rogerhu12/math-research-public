"""Consume the actual narrow C2 fields on the true complex reference-label domain.
Only saved envelopes are read; no earlier field, inverse, or characteristic is recomputed.
"""
import json,sys
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball
from r606_actual_trial_feet_and_low_error import (digest,unique,outer,symouter,
                                                 exp_small,arraymax)

def exp_positive(x):
    a=exp_small(x/64)
    for _ in range(6):a=a*a
    return a

def main(root,out):
    names=["nodes.npy","material-jets.npy","physical-jets.npy",
           "tube-0.03.npy","variation-0.03.npy","metric.json","short-collars.json"]
    files={n:unique(root,n) for n in names}
    expected={"nodes.npy":"83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff",
        "material-jets.npy":"3bf17c01170b5e8dd2cecebb0db7086595312b7a2c5c74a02f15d8f3bab13eab",
        "physical-jets.npy":"9e0e3e01fe52e5ea8d6403040815a6c68ce60bbd724a368ef6a397f56283c40d",
        "metric.json":"6e3db1b9b6fc366477b66d8431643c643267677178a62e3ce3422b44e8073b5e",
        "tube-0.03.npy":"d43cdeef9e01916049b944fa0ae307293ddbe7785f6a71242a41f9ceaf63c571",
        "variation-0.03.npy":"a4ee609b17a7a9870f7559f09bcd243ae632c77df704f3665c0078dc16dd8107"}
    hashes={n:digest(p) for n,p in files.items()}
    for n,v in expected.items():assert hashes[n]==v,n
    nodes=np.load(files["nodes.npy"]);jets=np.load(files["material-jets.npy"],mmap_mode="r")
    physical=np.load(files["physical-jets.npy"],mmap_mode="r")
    tube=np.load(files["tube-0.03.npy"]);var=np.load(files["variation-0.03.npy"])
    rows=json.loads(files["metric.json"].read_text())
    short=json.loads(files["short-collars.json"].read_text())
    assert max(short["sqrtSumH1"][2][0])<1.345964e-13
    assert nodes.shape==(4120,) and jets.shape==(4119,3,2,6,3)
    assert physical.shape==(4119,3,2,8,3)
    assert tube.shape==(2952,7) and var.shape==(2952,13) and len(rows)==2952
    assert np.min(tube[:,5])>.457019264 and np.min(tube[:,6])>.647640182
    assert np.max(var[:,7])<2 and np.max(tube[:,4])<5.224934
    assert all(float(rows[i]["l"])<=float(rows[i+1]["l"]) for i in range(len(rows)-1))
    seven=[0,1,2,4,5,6,7]
    strong=Ball(arraymax(np.max(physical[:,1,0,seven,:],axis=(0,1))))
    assert float(np.max(strong.mag()))<1.e-6
    e=Ball(1)/1000000
    pw=Ball(342)/100;aw=Ball(117)/100;umax=Ball(1002)/1000
    mu=Ball(1)/10000
    assert float(((2+2*(pw+aw)+2*e)*e/Ball(.647640182)).mag())<float(mu.c-mu.r)
    rtden=(1-mu).sqrt()
    expH=exp_small(Ball(6102)/1000000)
    expNeg=exp_positive(Ball(255926759)/1000000000)
    # Z=H_N(g_sigma); its exact inverse uses the old curvature inverse psi_N.
    R=Ball(67)/100000;Rb=Ball(24)/10000;delta=Rb-R
    qn=Ball(919527626)/1000000000;psi=Ball(1671)/1000
    beta=qn*psi*expNeg
    assert float((Rb*beta*2*3).mag())<.030
    assert float((Rb*psi).mag())<.010
    assert float((Rb/Ball(.957504389)).mag())<.00401975552
    assert float((R*beta*2).mag())<.0027
    ky=Ball(float(np.max(var[:,7])))*expH
    kp=3*(Ball(1042496)/1000000)*(Ball(1138)/1000)*expH/Ball(.739814705)
    # On the wider base-only chart use chi_N'=h_A' a_N', not a false
    # continuation of the smaller physical H_N' bound.
    kpw=3*(Ball(1042496)/1000000)*(Ball(1621)/1000)*expH/Ball(.739814705)
    ly=Ball(np.zeros(3));lp=Ball(np.zeros(3));lv=Ball(np.zeros(3))
    qy=Ball(np.zeros((3,3)));qp=Ball(np.zeros((3,3)))
    ystart=None;ymax=np.zeros(3);pb=Ball(np.zeros(3));pvb=Ball(np.zeros(3))
    total=Ball(0.);coverage=[];maxsigma=0.;interpolation=[]
    for i,row in enumerate(rows):
        l,r=float(row["l"]),float(row["r"])
        ix=np.flatnonzero((nodes[:-1]<=r+1e-10)&(nodes[1:]>=l-1e-10))
        assert len(ix)>0 and l>=nodes[0] and r<=nodes[-1]
        iq=Ball(var[i,7]);sigma=beta*iq*R/3
        tb=float((sigma/(Ball(225)/100000)).mag())*(1+1e-12)
        assert 0<=tb<1
        m0=arraymax(jets[ix,0,0]);m1=np.maximum(m0,arraymax(jets[ix,1,0]))
        f=(1-Ball(tb))*Ball(m0)+Ball(tb)*Ball(m1)
        h,p,a,_,pa,aa=[f.at(k) for k in range(6)]
        dt=Ball(tube[i,0])*(1+1e-11)+1e-180;total=total+dt
        w=Ball(row["w"][0])*(1-Ball(1)/1000000000)
        cm=Ball(tube[i,5]);wf=Ball(tube[i,6]);qi=Ball(tube[i,4]);z=Ball(var[i,11])
        c=Ball(var[i,10])+z*iq
        bz,bp,ba=[Ball(var[i,k]) for k in (2,3,4)]
        vy=ky/(w*wf.sqrt());vp=kp/(w*wf.sqrt());vpwide=kpw/(w*wf.sqrt())
        gy=qi*ky;gp=qi*kp
        dvy=gp*vy/delta;dvp=gp*vpwide/delta
        tw=2*h+(2*pw+e)*p/w+(2*aw+e)*a/w
        dm=(pa+umax*a)/(w*w);dc=(aa+umax*p)/(w*w)
        velocity=(dm/cm+c*dc/cm+z*iq*tw/(wf*(1+rtden)))/(1-e/cm)
        rt=z*iq*((outer(p,p)+outer(a,a))/(2*w*w*wf)
               +outer(tw,tw)/(8*wf*wf*rtden*rtden*rtden))
        qy=qy+dt*(gy*rt+symouter(velocity,dvy*a+umax*vy*p))
        qp=qp+dt*(gp*rt+symouter(velocity,dvp*a+umax*vp*p))
        lin=bz*h+bp*p+ba*a
        ly=ly+dt*ky*lin
        lv=lv+dt*kp*lin
        lp=lp+dt*(gp*kpw*lin/delta+kp*(bz*a+bp*pa+ba*aa))
        yhere=(vy*a).mag()
        if i==0:ystart=yhere
        ymax=np.maximum(ymax,yhere)
        if i in (0,len(rows)-1):
            pb=pb+dvp*a+vp*aa
            pvb=pvb+vp*a
        maxsigma=max(maxsigma,float(sigma.mag()))
        coverage.append([l,r,int(ix[0]),int(ix[-1])+1])
        interpolation.append(tb)
    linearBody=lv.mag().tolist();derivativeBody=lp.mag().tolist()
    ly=ly+Ball(arraymax(np.stack([ystart]))+ymax*(1+1e-12)+1e-170)
    lv=lv+pvb;lp=lp+pb
    qlinear=Ball(arraymax(qy.mag()))
    dy=ly+qlinear
    remainder=qp+symouter(lp,dy)
    first=float(np.max(lv.mag()));quad=float(np.max(remainder.mag()))
    # Coarse true whole-flow gate plus a straight physical-angle segment
    # remains strictly inside R, validating the Cauchy comparison above.
    D=Ball(5)/10000000;r0=Ball(59)/100000
    angleSegment=beta*2*D/3
    segmentZ=kp*Ball(5.224934)*angleSegment
    assert float((r0+D+segmentZ).mag())<float(R.c-R.r)
    pi=Ball.endpoints(3.141592653589793,3.141592653589794)
    out.mkdir(parents=True,exist_ok=True)
    np.save(out/"coverage.npy",np.asarray(coverage))
    np.save(out/"strip-interpolation.npy",np.asarray(interpolation))
    result=dict(session="Astra-exact-e68bc6c3-20261206",
        scope="Actual narrow C2 three-coefficient fields, fixed R596 metric, complex acoustic feet",
        inputs=dict(sha256=hashes,actualTrialRun=48044857846,actualTrialArtifact=16158474961,
                    originalTraceRun=48018531793,baseRun=47949691154,baseArtifact=16116823595),
        consumerSHA256=digest(Path(__file__)),
        helperSHA256=digest(Path(__file__).with_name("r606_actual_trial_feet_and_low_error.py")),
        coefficientHypothesis="sum |a_i|<=1; includes the whole nonnegative Bernstein interval",
        materialStripUsed=".00225",candidateReferenceStrip=".00067",baseReferenceStrip=".0024",
        commonSouthStrip=".00059",baseCauchyLoss=".00173",
        maximumActualThetaStrip=maxsigma,sevenJetGateAt00225=strong.mag().tolist(),
        baseGradientBounds=[3.42,1.17],baseMultiplier=beta.hull(),
        partialReadoutWeight=ky.hull(),northReadoutWeight=kp.hull(),wideNorthReadoutWeight=kpw.hull(),
        segmentReferenceBound=(r0+D+segmentZ).hull(),wholeTime=total.hull(),
        linearNorthBody=linearBody,linearNorthBoundary=pvb.mag().tolist(),
        derivativeNorthBody=derivativeBody,derivativeNorthBoundary=pb.mag().tolist(),
        linearNorthValue=lv.mag().tolist(),linearNorthAngularDerivative=lp.mag().tolist(),
        linearPartialValue=ly.mag().tolist(),completePartialDisplacement=dy.mag().tolist(),
        completeNorthRemainder=remainder.mag().tolist(),signedMeanCycleRemainder=(remainder/pi).mag().tolist(),
        wholeFamilyFirst=first,wholeFamilyQuadratic=quad,
        wholeFamilyPerFoot=float((Ball(first)+Ball(quad)).mag()),
        coverageSHA256=digest(out/"coverage.npy"),
        interpolationSHA256=digest(out/"strip-interpolation.npy"),
        mathematicalGates=["exact density inverse chart for the full base field",
             "analytic a_N on curvature width .010 and h_A on .00401975552",
             "coefficient Cauchy bounds use the larger base chart",
             "three-lines convex upper envelope for each actual material jet",
             "both actual turning endpoints retained, partial endpoint takes its full maximum",
             "only Hss omitted from the acoustic seven-jet gate; the field remains C2"],
        exclusions=["unknown low y and its actual source are not included",
             "metric variation, moving roots, and the control correction are separate",
             "no signed cancellation or vanishing of the linear functional asserted",
             "no actual new alpha lock, complete Cauchy retraction, nonlinear zero, or uniform full inverse"])
    (out/"complex-narrow-feet.json").write_text(json.dumps(result,indent=2)+"\n")
    print("R606_COMPLEX_NARROW_FEET",json.dumps(result),flush=True)

if __name__=="__main__":main(Path(sys.argv[1]),Path(sys.argv[2]))

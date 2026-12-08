"""Price the actual low meridian and narrow three-field correction on a wider chart.
The old complete field and derivative arrays are read unchanged.
"""
import sys,json
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball
from r606_actual_trial_feet_and_low_error import digest,unique,arraymax,exp_small

def ex(x):
    t=x/64
    assert float(np.max(t.mag()))<.01
    term=Ball(1.);a=term
    for k in range(1,14):term=term*t/k;a=a+term
    rem=term*t/14/(1-t/15)
    a=a+Ball(0.,rem.mag())
    for _ in range(6):a=a*a
    return a

def main(root,out):
    names=["nodes.npy","material-jets.npy","physical-jets.npy",
           "tube-0.03.npy","variation-0.03.npy","metric.json"]
    files={n:unique(root,n) for n in names}
    expected={"nodes.npy":"83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff",
        "material-jets.npy":"3bf17c01170b5e8dd2cecebb0db7086595312b7a2c5c74a02f15d8f3bab13eab",
        "physical-jets.npy":"9e0e3e01fe52e5ea8d6403040815a6c68ce60bbd724a368ef6a397f56283c40d",
        "metric.json":"6e3db1b9b6fc366477b66d8431643c643267677178a62e3ce3422b44e8073b5e",
        "tube-0.03.npy":"d43cdeef9e01916049b944fa0ae307293ddbe7785f6a71242a41f9ceaf63c571",
        "variation-0.03.npy":"a4ee609b17a7a9870f7559f09bcd243ae632c77df704f3665c0078dc16dd8107"}
    hashes={n:digest(p) for n,p in files.items()}
    assert all(hashes[n]==v for n,v in expected.items())
    nodes=np.load(files["nodes.npy"]);jet=np.load(files["material-jets.npy"],mmap_mode="r")
    physical=np.load(files["physical-jets.npy"],mmap_mode="r")
    T=np.load(files["tube-0.03.npy"]);V=np.load(files["variation-0.03.npy"])
    rows=json.loads(files["metric.json"].read_text())
    assert nodes.shape==(4120,) and jet.shape==(4119,3,2,6,3)
    assert physical.shape==(4119,3,2,8,3) and T.shape==(2952,7) and V.shape==(2952,13)
    assert np.min(T[:,5])>.457019264 and np.min(T[:,6])>.647640182
    assert np.max(V[:,7])<2 and np.max(T[:,4])<5.224934
    seven=[0,1,2,4,5,6,7]
    assert np.max(physical[:,2,0,seven,:])<1.416462e-7
    Y=Ball(1267373)/10**18
    qr=Ball(3253865)/10**15
    e=Ball(1)/10**6;mu=Ball(1)/10**4;rtden=(1-mu).sqrt()
    R=Ball(18)/10000;Rb=Ball(24)/10000;r0=Ball(16)/10000;delta=Rb-R
    expH=exp_small(Ball(6102)/1000000)
    beta=(Ball(919527626)/1000000000)*(Ball(1671)/1000)*ex(Ball(255926759)/1000000000)
    kp=3*(Ball(1042496)/1000000)*(Ball(1621)/1000)*expH/(Ball(91952716)/100000000)
    ky=Ball(float(np.max(V[:,7])))*expH
    assert float((Rb*beta*2*3).mag())<.030
    assert float((Rb*(Ball(1671)/1000)).mag())<.010
    assert float((Rb/Ball(.957504389)).mag())<.00401975552
    assert float((R*beta*2).mag())<.0072
    pw=Ball(14);aw=Ball(5);u=Ball(442)/100
    assert float(((2+2*(pw+aw)+2*e)*e/Ball(.647640182)).mag())<float(mu.c-mu.r)
    sig=Ball(V[:,7])*beta*R/3
    assert float(np.max(sig.mag()))<.0035
    c0=Ball(np.full(len(rows),1.095));c1=Ball(np.zeros(len(rows)));c2=Ball(np.zeros(len(rows)))
    ev0=Ball(np.ones(len(rows)));d2=Ball(np.zeros(len(rows)))
    # Complete radial H1 trace per mode and finite-angle local derivative dual.
    bz,bp,ba=[Ball(V[:,k]) for k in (2,3,4)]
    for j in range(1,47):
        n=3*j;x=n*sig;ch=(ex(x)+ex(-x))/2
        wt=Ball(2.0004)*ch*ch/Ball(1+n*n).sqrt()
        c0=c0+wt;c1=c1+n*n*wt;c2=c2+n**4*wt
        ev0=ev0+2*ch*ch
        d2=d2+2*ch*ch*(bz+n*ba)*(bz+n*ba)/(1+n*n)
    dual2=bp*bp*ev0+bz*bz+d2
    lowh=c0.sqrt()*Y;lowa=c1.sqrt()*Y;lowaa=c2.sqrt()*Y
    lowq=qr*ex(138*sig)
    lowIntegral=Ball(0.);trialBody=Ball(np.zeros(3));derBody=Ball(0.)
    qpartial=Ball(0.);qnorth=Ball(0.);time=Ball(0.)
    start=None;last=None;maxBoundary=0.;edge=Ball(0.);edgeDer=Ball(0.)
    coverage=[];interp=[]
    for i,row in enumerate(rows):
        l,r=float(row["l"]),float(row["r"])
        ix=np.flatnonzero((nodes[:-1]<=r+1e-10)&(nodes[1:]>=l-1e-10))
        assert len(ix)>0 and l>=nodes[0] and r<=nodes[-1]
        ss=float(sig.at(i).mag())*(1+1e-12)
        if ss<=.00225:
            ta=ss/.00225;left=0;right=1
        else:
            ta=(ss-.00225)/(.005-.00225);left=1;right=2
        assert 0<=ta<1
        ml=arraymax(jet[ix,left,0]);mr=np.maximum(ml,arraymax(jet[ix,right,0]))
        f=(1-Ball(ta))*Ball(ml)+Ball(ta)*Ball(mr)
        trial=[f.at(k) for k in range(6)]
        ww=Ball(row["w"][1])*(1+Ball(1)/10**9)
        pp=ww*lowq.at(i)
        low=[lowh.at(i),pp,lowa.at(i),Ball(0.),138*pp,lowaa.at(i)]
        h,p,a,_,pa,aa=[low[k]+Ball(float(np.max(trial[k].mag()))) for k in range(6)]
        dt=Ball(T[i,0])*(1+1e-11)+1e-180;time=time+dt
        w=Ball(row["w"][0])*(1-Ball(1)/10**9)
        cm=Ball(T[i,5]);wf=Ball(T[i,6]);qi=Ball(T[i,4]);iq=Ball(V[i,7]);z=Ball(V[i,11])
        c=Ball(V[i,10])+z*iq
        b0,b1,b2=[Ball(V[i,k]) for k in (2,3,4)]
        vy=ky/(w*wf.sqrt());vp=kp/(w*wf.sqrt())
        gp=qi*kp;gy=qi*ky
        dvy=gp*vy/delta;dvp=gp*vp/delta
        tw=2*h+(2*pw+e)*p/w+(2*aw+e)*a/w
        dm=(pa+u*a)/(w*w);dc=(aa+u*p)/(w*w)
        speed=(dm/cm+c*dc/cm+z*iq*tw/(wf*(1+rtden)))/(1-e/cm)
        rt=z*iq*((p*p+a*a)/(2*w*w*wf)+tw*tw/(8*wf*wf*rtden*rtden*rtden))
        qpartial=qpartial+dt*(gy*rt+speed*(dvy*a+u*vy*p))
        qnorth=qnorth+dt*(gp*rt+speed*(dvp*a+u*vp*p))
        lowIntegral=lowIntegral+dt*dual2.at(i)
        trialBody=trialBody+dt*(b0*trial[0]+b1*trial[1]+b2*trial[2])
        lin=b0*h+b1*p+b2*a
        derBody=derBody+dt*(gp*kp*lin/delta+kp*(b0*a+b1*pa+b2*aa))
        bd=vy*a
        maxBoundary=max(maxBoundary,float(bd.mag()))
        if i==0:start=bd
        if i==len(rows)-1:last=bd
        if i in (0,len(rows)-1):
            edge=edge+vp*a
            edgeDer=edgeDer+dvp*a+vp*aa
        coverage.append([l,r,int(ix[0]),int(ix[-1])+1])
        interp.append([left,right,ta])
    lowCoeff=kp*lowIntegral.sqrt()
    trialN=kp*trialBody
    body=lowCoeff*Y+Ball(float(np.max(trialN.mag())))
    partialBody=body*ky/kp
    displacement=partialBody+start+Ball(maxBoundary)+qpartial
    quadratic=qnorth+(derBody+edgeDer)*displacement
    # The linear endpoint terms are canceled identically by k_N,k_S.
    foot=body+quadratic
    referenceWidth=r0+kp*Ball(5.224934)*displacement
    assert float(referenceWidth.mag())<float(R.c-R.r)
    metricFirst=kp*Ball(51.239937)
    jointLinear=(lowCoeff*lowCoeff+(metricFirst/16)*(metricFirst/16)).sqrt()*Y
    result=dict(session="Astra-exact-e68bc6c3-20261206",
        scope="Actual finite-47 low y plus all signed narrow trials, fixed metric, true complex feet",
        sha256=hashes,consumerSHA256=digest(Path(__file__)),
        actualOriginalRoot="R596",lowJointNorm="1.267373e-12",globalRealLowRadialGradient="3.253865e-9",
        referenceRadius=".0018",baseRadius=".0024",commonSouthRadius=".0016",cauchyLoss=".0006",
        maximumPhysicalThetaWidth=float(np.max(sig.mag())),northReadout=kp.hull(),partialReadout=ky.hull(),
        lowBodyCoefficient=lowCoeff.hull(),lowBodyValue=(lowCoeff*Y).hull(),
        trialBody=trialN.mag().tolist(),combinedBody=body.hull(),
        combinedPartialDisplacement=displacement.hull(),northQuadratic=quadratic.hull(),
        endpointCanceledFixedMetricFoot=foot.hull(),referenceBootstrap=referenceWidth.hull(),
        endpointLabelValue=edge.hull(),endpointLabelXDerivative=(edgeDer/3).hull(),
        metricBodyFirstCoefficient=metricFirst.hull(),jointLowAndMetricBodyFirst=jointLinear.hull(),
        derivativeBody=derBody.hull(),derivativeBoundary=edgeDer.hull(),
        directQuadratic=qnorth.hull(),partialQuadratic=qpartial.hull(),wholeTime=time.hull(),
        exclusions=["metric mixed and second variations and moving-root nonlinear remainder",
          "new prescribed rotation control","full-source Newton increment","a new full inverse or exact nonlinear zero"])
    out.mkdir(parents=True,exist_ok=True)
    np.save(out/"wide-coverage.npy",np.asarray(coverage));np.save(out/"wide-strip-interpolation.npy",np.asarray(interp))
    result["coverageSHA256"]=digest(out/"wide-coverage.npy")
    result["interpolationSHA256"]=digest(out/"wide-strip-interpolation.npy")
    (out/"wide-combined-feet.json").write_text(json.dumps(result,indent=2)+"\n")
    print("R606_WIDE_COMBINED_FEET",json.dumps(result),flush=True)

if __name__=="__main__":main(Path(sys.argv[1]),Path(sys.argv[2]))

"""Consume the actual C2 reference trials in R600 and R605; never replay their construction."""
import argparse,hashlib,json,math
from fractions import Fraction as F
from pathlib import Path
import numpy as np

PHYSICAL_SHA="2867e7993b7d7a2ecffdcf3ffa94f0ad5145c4cde5fc93cf46cf15761dddd551"
SCALE=1<<256
def rat(x):
    return F.from_float(float(x)) if isinstance(x,(float,np.floating)) else F(x)
def sqr(x):return x*x
def root_up(q,k=2):
    if q<0:raise ValueError("negative norm square")
    if not q:return F(0)
    n=q.numerator*SCALE**k//q.denominator
    if k==2:x=math.isqrt(n)
    else:
        x=1<<((n.bit_length()+k-1)//k)
        while True:
            y=((k-1)*x+n//x**(k-1))//k
            if y>=x:break
            x=y
        while x**k>n:x-=1
        while (x+1)**k<=n:x+=1
    return F(x+1,SCALE)
def upper(q):
    f=float(q)
    while F.from_float(f)<q:f=math.nextafter(f,math.inf)
    return math.nextafter(f,math.inf)
def pair(q):return {"upper":upper(q),"exact":[str(q.numerator),str(q.denominator)]}
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def verify(directory):
    doc=json.loads((directory/"summary.json").read_text())
    for file,want in doc["files"].items():
        if sha(directory/file)!=want:raise ValueError("changed artifact file "+file)
    return doc
def overlap(a,b,c,d):return max(F(0),min(b,d)-max(a,c))
def cut_inputs(height,first,second,eta,side):
    wlo=F(".01831563") if side==0 else F(".009733273")
    rho_ratio=F(".99799") if side==0 else F(".63429")
    whi=F(".01831565") if side==0 else F(".009733305")
    rho_hi=F(1) if side==0 else F(".63470")
    wn=wlo*wlo*rho_ratio*F("2.09")
    w2=wlo*wlo
    totals=[F(0)]*6; U=F(0); slope=F(0);grad2=F(0)
    weight=F(1)
    for j in range(355):
        n=3*j;z=abs(rat(height[j]));p=abs(rat(first[j]));pp=abs(rat(second[j]))
        terms=(z,p,n*z,pp,n*p,n*n*z)
        totals=[a+b for a,b in zip(totals,terms)]
        if j:U+=weight*n*(F(n)-F(".9997"))*z/wn
        slope+=weight*p/wn
        grad2+=(F(1,2) if j else F(1))*(p*p+n*n*z*z)
        weight*=F(101,100)
    z,p,a,pp,pa,aa=totals
    jets=(z,p/wlo,a/wlo,(pp+p)/w2,(pa+a)/w2,(aa+p)/w2,p/w2,a/w2)
    gamma=F(0) if side==0 else F("1.235")*eta
    e=max(*jets,gamma)
    epsilon=max(U,abs(rat(height[0]))/F("2.09")**2,slope,gamma)
    if epsilon>=F(".0002") or e>=F(".001"):raise ValueError("true polar chart gate")
    cut_flux=F(367)*e*root_up(grad2)
    cap_weak=(6 if side==0 else 34)*whi**2*rho_hi*F("2.12")*epsilon**2
    return dict(jets=jets,e=e,epsilon=epsilon,gradient=root_up(grad2),
                cutFlux=cut_flux,capWeak=cap_weak,U=U,slope=slope,gamma=gamma)
def main(o):
    ps=verify(o.physical);ts=verify(o.trace)
    if sha(o.physical/"physical-jets.npy")!=PHYSICAL_SHA:raise ValueError("different C2 reference trial")
    if ps["traceSHA"]!=ts["files"]["values.npy"]:raise ValueError("different nodal field")
    phys=np.load(o.physical/"physical-jets.npy",allow_pickle=False)
    components=np.load(o.physical/"component-norms.npy",allow_pickle=False)
    nodes=np.load(o.trace/"nodes.npy",allow_pickle=False)
    values=np.load(o.trace/"values.npy",allow_pickle=False)
    parameters=np.load(o.trace/"parameters.npy",allow_pickle=False)
    first=np.load(o.physical/"selected-first.npy",allow_pickle=False)
    second=np.load(o.physical/"selected-second.npy",allow_pickle=False)
    if phys.shape!=(4119,3,2,8,3) or components.shape!=(4119,2,3,3,3):raise ValueError("price axes")
    if parameters.shape!=(2,3) or values.shape!=(4120,355,3) or not np.all(np.diff(nodes)>0):raise ValueError("true grid/parameters")
    eta=[abs(rat(parameters[0,b]))/16 for b in range(3)]
    if max(eta)>=F("8.18e-18"):raise ValueError("actual metric price changed")
    # Existing physical frames used a 1e-10 metric-radius guard. This consumer
    # widens every scalar jet by another 1e-8 for the same R596 base frame.
    guard=F("1.00000001")
    field=phys[:,:,0,:,:]
    cuts=[[cut_inputs(values[e,:,b],first[e,:,b],second[e,:,b],eta[b],s)
           for s,e in enumerate((0,-1))] for b in range(3)]
    columns=[]
    local=np.empty((4119,2,4),dtype="<f8")
    for b in range(4):
        ee=eta[b] if b<3 else max(eta)
        sums=[F(0),F(0)]
        maxjet=F(0)
        for i in range(4119):
            l,r=rat(nodes[i]),rat(nodes[i+1])
            jets=[rat(field[i,0,k,b] if b<3 else np.max(field[i,0,k,:]))*guard for k in range(8)]
            maxjet=max(maxjet,*jets)
            p,t,z=[rat(components[i,1,0,k,b] if b<3 else np.max(components[i,1,0,k,:])) for k in range(3)]
            h0=overlap(l,r,F("4.6473"),rat(nodes[-1]))
            h1=overlap(l,r,F("4.6473"),F("6.757"))
            G0=F("1.235")*ee*root_up(h0)
            G1=F("22.87")*ee*root_up(h1)
            metric=F(2500)*ee if h1 else F("1.235")*ee if h0 else F(0)
            e=max(*jets[:6],metric)
            if e>=F(".001"):raise ValueError("R600 strong path gate")
            grad=e*(367*root_up(p*p+t*t)+F("6.72")*G1)
            value=e*(12930*z+831*G1+45466*G0)
            sums[0]+=grad*grad;sums[1]+=value*value
            local[i,:,b]=(upper(grad),upper(value))
        selected=cuts[b] if b<3 else [
            {key:max(cuts[c][side][key] for c in range(3))
             for key in ("cutFlux","capWeak","epsilon","gradient","e","U","slope","gamma")}
            for side in range(2)]
        # The family uses independent maxima before the positive quadratic
        # majorant. A middle Bernstein coefficient is never a point sample.
        if b==3:
            for side in range(2):
                selected[side]["cutFlux"]=367*selected[side]["e"]*selected[side]["gradient"]
                whi=F(".01831565") if side==0 else F(".009733305")
                rhohi=F(1) if side==0 else F(".63470")
                selected[side]["capWeak"]=(6 if side==0 else 34)*whi**2*rhohi*F("2.12")*selected[side]["epsilon"]**2
        boundary=F("1.26")*root_up(sum(x["cutFlux"]**2 for x in selected))
        polar=F("1.26")*root_up(sum(x["capWeak"]**2 for x in selected))
        volume=root_up(sum(sums))
        real=max(rat(x) for x in (field[:,0,:,b].ravel() if b<3 else field[:,0,:,:].ravel()))*guard
        wide=max(rat(x) for x in (field[:,1,:,b].ravel() if b<3 else field[:,1,:,:].ravel()))*guard
        acoustic=root_up(real**3*wide**2,5)
        # theta=.0009 is .4 of the certified theta=.00225 strip.
        aligned=F("1.000000000001")*acoustic
        displacement=F("140.643614")*aligned+F("9959.481693")*ee
        if aligned>=F("2e-6") or displacement>=F("1e-5"):raise ValueError("R605 trial domain")
        columns.append(dict(label=("left","middle coefficient","right","whole Bernstein family")[b],
            metricEta=pair(ee),strongReal=pair(maxjet),
            volumeGradient=pair(root_up(sums[0])),volumeValue=pair(root_up(sums[1])),
            volume=pair(volume),bothFreeCuts=pair(boundary),bothTruePolarRows=pair(polar),
            completeRawTaylor=pair(volume+boundary+polar),
            polarRadius=[pair(x["epsilon"]) for x in selected],
            acousticTheta0009=pair(acoustic),rootAlignedSeven=pair(aligned),
            completeFootDisplacement=pair(displacement)))
    o.out.mkdir(parents=True,exist_ok=True)
    np.save(o.out/"local-volume-prices.npy",local,allow_pickle=False)
    report=dict(kind="new consumer of the actual three C2 reference trials",
        inputs=dict(physicalArtifact=16150559781,traceArtifact=16149849698,
                    physicalSHA=PHYSICAL_SHA,physicalSummary=sha(o.physical/"summary.json"),
                    traceSummary=sha(o.trace/"summary.json")),
        columns=columns,
        localAxes=["4119 actual cells","gradient/value L2 coefficient bound","left/middle coefficient/right/whole family"],
        localSHA=sha(o.out/"local-volume-prices.npy"),
        scope=["same R596 base; true nonzero cut heights and selected slopes",
               "sign of each Newton trial can be reversed without changing these prices",
               "the unknown low center error y and every remaining true-source correction are excluded",
               "complete raw Taylor, not type-fixed Taylor; no exact Cauchy-tangent assertion",
               "phase price is whole-flow displacement, not a claim of exact rotation"],
        arithmetic="input binary64 upper bounds embedded exactly in Fraction; all roots rounded upward at 256 bits")
    (o.out/"trial-nonlinear-prices.json").write_text(json.dumps(report)+"\n")
    print(json.dumps({**report,"columns":[{k:(v["upper"] if isinstance(v,dict) and "upper" in v else [x["upper"] for x in v] if k=="polarRadius" else v) for k,v in c.items()} for c in columns]}),flush=True)
if __name__=="__main__":
    p=argparse.ArgumentParser()
    for name in ("physical","trace","out"):p.add_argument("--"+name,type=Path,required=True)
    main(p.parse_args())

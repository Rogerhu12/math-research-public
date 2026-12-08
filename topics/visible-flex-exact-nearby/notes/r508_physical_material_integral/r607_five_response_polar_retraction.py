"""Two-cut consumer for the completed five C2 reference responses.

Only immutable endpoint traces and their new polar-graph/lift bounds are
evaluated. Positive formulas use exact fractions; square roots and upper
binary64 output round upward. No response or physical producer is replayed.
"""
import hashlib,json,math,sys
from fractions import Fraction as F
from pathlib import Path
import numpy as np
PIN={
 "cut-values.npz":"ae557456b63ecd38a4b63a58557e359c5fbb36d49a2a4c21f61420b192e47511",
 "selected-first.npy":"c1704ac0a277220e9dc1bcc01fd61b47b4b81ca91bf1a9296d7fb61c796db54c",
 "selected-second.npy":"a88c3a28e2ca6398b8fab25b19a680031bdb0653cab4f2f5088dc01e8e4d7139"}
SOURCE="9a8dacb669dded2424f1ba6d197036d90b4c2c9179468b55c50617bd16118629"
Q=1<<160
A=list(map(F,[".197555","1.000001","3.941407"]))
B=list(map(F,[".017283",".067805","1.000001"]))
AL=list(map(F,[".122505",".478092"]))
BL=list(map(F,[".010404",".039842"]))
WEIGHT=[F(26,25)**j for j in range(355)]
SMALL=[F(101,100)**j for j in range(355)]

def digest(p):
    h=hashlib.sha256()
    with p.open("rb") as f:
        for b in iter(lambda:f.read(1<<20),b""):h.update(b)
    return h.hexdigest()

def one(root,name):
    files=list(root.rglob(name))
    if len(files)!=1:raise ValueError("ambiguous input "+name)
    return files[0]

def sq(x):
    if x<0:raise ValueError("negative square-root argument")
    return F(math.isqrt(x.numerator*Q*Q//x.denominator)+1,Q)

def down(x):
    y=float(x)
    if F.from_float(y)>x:y=math.nextafter(y,-math.inf)
    return y

def up(x):
    if isinstance(x,F):
        y=float(x)
        if F.from_float(y)<x:y=math.nextafter(y,math.inf)
        return y
    if isinstance(x,dict):return {k:up(v) for k,v in x.items()}
    if isinstance(x,(list,tuple)):return [up(v) for v in x]
    return x

def magnitude(c,r=None):
    c=np.asarray(c)
    if not np.all(np.isfinite(c)):raise ValueError("nonfinite coefficients")
    if r is None:r=np.zeros_like(c)
    if not np.all(np.isfinite(r)) or np.min(r)<0:raise ValueError("invalid radius")
    return [[abs(F.from_float(float(c[j,k])))+F.from_float(float(r[j,k]))
             for k in range(5)] for j in range(355)]

def norms(m,derivative=0,weight=WEIGHT):
    return [sum((m[j][k]*weight[j]*(3*j)**derivative
                 for j in range(355)),F(0)) for k in range(5)]

def cap_norm(m):
    return [sum((m[j][k]*SMALL[j]*(1+3*j)**2
                 for j in range(355)),F(0)) for k in range(5)]

def lifted(b,q,delta,wlo,x):
    # log(1.04)>.039; q is analytic on |Im(3 theta)|<=.019.
    if not F(0)<=x<F(".019"):raise ValueError("invalid output strip")
    p=[F(1),F(3)/(F(".039")-x),(F(6)/(F(".039")-x))**2]
    t=[F(1),F(3)/(F(".019")-x),F(18)/(F(".019")-x)**2]
    def jet(i,j):
        return delta**(1-i)*A[i]*b*p[j]+delta**(2-i)*B[i]*q*t[j]
    w=wlo*(1-2*delta);u=F("1.003")
    z,p0,a0=jet(0,0),jet(1,0),jet(0,1)
    return [z,p0/w,a0/w,(jet(2,0)+u*p0)/w**2,
        (jet(1,1)+u*a0)/w**2,(jet(0,2)+u*p0)/w**2,p0/w**2,a0/w**2]

def energy(b,q,delta):
    rt=sq(delta)
    value=rt*(delta*AL[0]*b+delta**2*BL[0]*q)
    radial=rt*(AL[1]*b+delta*BL[1]*q)
    angular=rt*(delta*AL[0]*b*3/F(".039")
                 +delta**2*BL[0]*q*3/F(".019"))
    return sq(value**2+radial**2+angular**2)

def main(root,out):
    paths={name:one(root,name) for name in PIN}
    for name,path in paths.items():
        if digest(path)!=PIN[name]:raise ValueError("changed "+name)
    report=json.loads(one(root,"summary.json").read_text())
    if report["sourceSha256"]!=SOURCE:raise ValueError("different C2 definition")
    if report["budgetMisses"]:raise ValueError("unpaid original C2 collar")
    cut=np.load(paths["cut-values.npz"],allow_pickle=False)
    v,r=cut["center"],cut["radius"]
    pt=np.load(paths["selected-first.npy"],mmap_mode="r",allow_pickle=False)
    at=np.load(paths["selected-second.npy"],mmap_mode="r",allow_pickle=False)
    if v.shape!=(2,355,5) or r.shape!=v.shape:
        raise ValueError("incomplete endpoint heights")
    if pt.shape!=(4120,355,5) or at.shape!=pt.shape:
        raise ValueError("incomplete common derivative targets")
    params=report["parameterCenter"];rparams=report["parameterRadius"]
    max16eta=max(abs(F.from_float(float(x)))+F.from_float(float(y))
                for x,y in zip(params[0],rparams[0]))
    if max16eta>=F("1.001760e-19"):raise ValueError("different scalar parameters")
    records=[]
    for side in range(2):
        label=("south","north")[side];node=(0,4119)[side]
        expected=report["cuts"][label]
        if hashlib.sha256(pt[node].tobytes()).hexdigest()!=expected["chosenFirstSha"]:
            raise ValueError("changed chosen slope")
        if hashlib.sha256(at[node].tobytes()).hexdigest()!=expected["chosenSecondSha"]:
            raise ValueError("changed chosen acceleration")
        vm=magnitude(v[side],r[side]);pm=magnitude(pt[node]);qm=magnitude(at[node])
        raw=[norms(vm,d) for d in range(3)]+[norms(pm),norms(qm)]
        z,a,aa,p0,q0=map(max,raw)
        mean=max(vm[0])/F("4.35")
        gamma=F(0) if side==0 else F("1.235")*max16eta/16
        if gamma>=F("1e-10"):raise ValueError("scale outside exponential bound")
        wlo=F((".01831560",".00973320")[side])
        whi=F((".018316",".009734")[side])
        dplus=F((".000712",".000128")[side])
        dminus=F((".000698",".0001255")[side])
        du=(1+3*gamma)*aa/dminus+3*gamma*F(".002218")
        dm=(1+3*gamma)*mean+3*gamma*F(".500802")
        if F(".002218")+du>=F(".00296745"):
            raise ValueError("outside full genuine polar chart")
        # Uniform first derivative of the full R484/R597 graph, both
        # implicit inversions and the northern homothety included.
        dp=dplus*(F(".6")*du+F("1.1")*dm)+3*gamma*F(".0021")
        b=dp+p0
        # Both genuine caps solve F=0. No original F_b occurs in their
        # acceleration difference. The old R607 cap and cut agree in C2.
        dc=(aa+F("1.003")*dp)/wlo**2+3*gamma*50
        dmix=(3*dp/F(".020")+F("1.003")*a)/wlo**2+3*gamma*F("1.19")
        dw=2*z+((F(".020")+dp)*dp+(F(".002")+a)*a
                +3*gamma*(F(".01")**2+F(".001")**2))/wlo**2
        dk=3*gamma*F("10.1")
        cmin=F(("2","1.2")[side])-dc
        if cmin<=1:raise ValueError("lost complex circular pivot")
        dx=((F("2.38")+dmix)*dmix+(F("10.1")+dk)*dw
            +F("8.8")*dk+F("3.01")*dc)/cmin
        qcap=F("1.003")*dp+whi**2*(dx+3*gamma*F("4.01"))
        qgap=qcap+q0
        accepted=False
        for power in range(100,15,-1):
            delta=F(1,1<<power)
            jets=lifted(b,qgap,delta,wlo,F(".015"))
            if max(jets)<F("1e-7"):
                accepted=True;break
        if not accepted:
            power=16;delta=F(1,1<<power)
        jets=[lifted(b,qgap,delta,wlo,x)
              for x in (F(0),F(".00675"),F(".015"))]
        h1=energy(b,qgap,delta)
        trace_norm=max(cap_norm(vm))
        # This line uses the separately proved uniform full-polar recovery.
        # The mean and the northern scale are both explicitly retained.
        cap_delta=(1+3*gamma)*F("1.904e7")*((1+3*gamma)*trace_norm+15*gamma)+F("9.9")*gamma
        records.append(dict(side=label,inputWienerWeight="26/25",
            inputOrder=["height","theta","theta2","chosen tau","chosen tau2"],
            fiveInputBounds=raw,capNormalizedAngular=du,capNormalizedMean=dm,
            logScale=gamma,trueCapSlopeChange=dp,slopeGap=b,
            coefficientChange=[dc,dmix,dw,dk],newCircularPivotLower=down(cmin),
            trueCapAccelerationChange=qcap,accelerationGap=qgap,
            accelerationStripIn3Theta=".019",collarPower=power,
            collarWidth=delta,meetsExtraEightJetBudget=accepted,
            physicalStripWidths=[0,.00225,.005],eightJetBounds=jets,
            H1Lift=h1,rawWeakLift=F(".47")*h1,
            fullRegularCapTraceNorm=trace_norm,
            wholeCapEightJetChangeUsingPolarRecovery=cap_delta))
    total=sq(sum((x["H1Lift"]**2 for x in records),F(0)))
    result=up(dict(status="new complete five-response polar retraction bounds",
        inputRun=48122331925,inputArtifact=16196825330,inputHashes=PIN,
        originalC2Source=SOURCE,sourceSha256=digest(Path(__file__)),
        arithmetic="exact fractions; square-root ceilings at160 binary places; upper output rounded upward and pivot lower downward",
        interval="whole original five Bernstein control interval",
        capDefinition="original complete R478/R484 caps at updated traces and metric",
        liftDefinition="zero-height disjoint A/B collars with actual full cap slope and acceleration gaps",
        records=records,H1Lift=total,rawWeakLift=F(".47")*total,
        collarPolynomialCaps=[A,B],collarPolynomialL2=[AL,BL],
        invariants=["both exact Dirichlet traces retained","both affine gauges unchanged by the lift",
          "negative band and its actual rotation unchanged by the lift"],
        scope="Explicit C2 candidate. Full equation and full inverse remain separate. The whole-cap jet line uses the stated uniform polar recovery theorem."))
    out.mkdir(parents=True,exist_ok=True)
    (out/"summary.json").write_text(json.dumps(result,separators=(",",":"))+"\n")
    print("FIVE_POLAR_RETRACTION",json.dumps(result,separators=(",",":")),flush=True)

if __name__=="__main__":main(Path(sys.argv[1]),Path(sys.argv[2]))

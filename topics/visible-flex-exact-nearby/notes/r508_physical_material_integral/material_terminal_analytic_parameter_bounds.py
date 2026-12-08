"""Actual analytic parameter columns at the R596 and R607 material anchors."""
import json
from decimal import Decimal as D, getcontext, ROUND_CEILING
from pathlib import Path

getcontext().prec = 70
getcontext().rounding = ROUND_CEILING
notes = Path(__file__).resolve().parent.parent
def read(name):
    return json.loads(next(notes.glob("*-" + name + ".json")).read_text(), parse_float=D)
def ds(items):
    return list(map(D, items.split()))
def main():
    box = read("R567-balanced-angular-strip-receipt")["rows"][0]
    pivot = read("R575-cutoff-strips-receipt")["rows"][0]
    assert box["physicalPhi"] > D(".0219") and pivot["realNegativeC"] > D(".242298")
    wb = ds("1.529 .707 8.206 1.475 12.251")
    assert all(box[k] < v for k,v in zip(("pw","aw","X","M","C"), wb))
    assert box["W"] < D("7.277") and box["ReW"] > D(".61311")
    moments = read("R487-continuous-physical-residual-receipt")["parts"]["residual"]["coefficientwiseWholeRadialBounds"]
    assert len(moments)==195 and sum(x*D("1.057")**k for k,x in enumerate(moments)) < D("8e-8")
    delta = 3*D("7.704e-16")
    hv = D("1.00001")*D("9.645")*delta
    hp = 5*D("9.645")*delta/D(".01960")
    ha = 138*hv
    w0 = D(".00972")
    u = D("1.003")
    c = (hv,hp/w0,ha/w0,(32*hp/D(".000384395")+u*hp)/w0**2,
         (138*hp+u*ha)/w0**2,(138*ha+u*hp)/w0**2)
    h0 = ds("2.544e-12 1.773e-11 7.171e-13 6.779e-10 1.194e-11 2.198e-11")
    h1 = ds("1.792e-6 5.694e-5 6.39e-7 .013986 1.28216e-4 1.7180e-5")
    ell = D(7)/2048
    wc = D("1.58")
    xi = D("1.715474e-7")
    a,ap,app = (D("1.047")*s for s in ds("2.32 .789 3.132"))
    shell = (a*ell**2,a*ell/wc,ap*ell**2/wc,a*(1+u*ell)/wc**2,
             ap*(ell+u*ell**2)/wc**2,(app*ell**2+u*a*ell)/wc**2)
    z = [2*(c[i]+h0[i]+xi*h1[i])+xi*shell[i]
         +(D(".000098801")+D(".00009986") if i==3 else D("1.54e-7")) for i in range(6)]
    P,A,X,M,C = wb
    # Both low and collar components use the actual R606 normalization; the
    # extra conformal correction here also covers the change of that metric.
    e = D("1.000000000004")
    slope = D("6.1e-10")/w0
    dp=(e-1)*P+e*z[1]
    da=(e-1)*A+e*z[2]
    dw=2*z[0]+dp*(2*P+dp)+da*(2*A+da)
    def cov(i,old,sl):
        return (e**2-1)*(1+old)+e**2*(z[i]+slope*sl)
    dx,dm,dc=cov(3,X,P+dp),cov(4,M,A+da),cov(5,C,P+dp)
    assert dw<D(".000002") and dx<D(".0103") and dm<D(".000018") and dc<D(".000010")
    # R596 has its own 46-mode tube and its own two high boundary extensions.
    # Its published complex cut differences are separately included here.
    zz = ds("3.673e-10 1.172e-6 .984e-6 .00002358 .00002218 .00002063")
    sh = ds("5.99e-12 1.108e-9 1.288e-12 2.055e-7 2.388e-10 2.837e-10")
    z=[2*(v+(D(".00000015") if k==3 else 0))+D("1.047")*sh[k] for k,v in enumerate(zz)]
    e=D("1.000000000005")
    slope=D("5e-10")
    dp2=(e-1)*P+e*z[1];da2=(e-1)*A+e*z[2]
    dw2=2*z[0]+dp2*(2*P+dp2)+da2*(2*A+da2)
    assert max(dw2,D("9.485e-8"))<D(".000011")
    assert max(cov(3,X,P+dp2),D(".00004516"))<D(".000051")
    assert max(cov(4,M,A+da2),D(".000000409"))<D(".000046")
    assert max(cov(5,C,P+dp2),D(".000000406"))<D(".000043")
    mid=read("R539-middle-radial-coefficient-receipt")["upper"]
    assert max(row[7]**2*row[15] for row in mid)<D("14.64")
    # The two exterior supports have w<.209, |K|<10.
    W=D(".612");wu=D("7.278");J=D("2.090");w=D("1.726");wm=D(".898")
    assert W**3*J**2>1
    p,aa,x,m,cc=ds("1.530 .708 8.217 1.476 12.252")
    v=(wu+p*p+aa*aa)/2
    kw=D("14.91"); cp=D(".242")
    f=D("8e-8")+C*D(".0103")+X*D(".000043")+2*M*D(".000046")+D(".0103")*D(".000043")+D(".000046")**2+D("1e-7")*wu+10*D(".000011")
    n=w*w*J*f
    assert n<D(".79")
    def metric(g,gp):
        metric_value=gp*J*w*(p*cc+aa*m)+2*g*J*(w*w*(x+cc)+2*kw*v)+g*n*(1+6*v/W)
        compact_value=n*(2*g*(1+1/cp)+gp*p/(wm*cp))
        return gp/D(".782"),metric_value+compact_value
    gt,gv=metric(D("1.236"),D("24.2"))
    dt,dv=metric(ell**2,ell)
    hr=ell*a;hh=ell**2*a;ha=ell**2*ap
    eta=(gt/16,D(0),gv/16)
    control=(dt+J*(cc*hr+m*ha),J*m*hr+(J*x+n/(wm**2*cp))*ha,
             dv+(2*kw*J+3*n/W)*hh)
    assert all(a<b for a,b in zip((eta[0],eta[2]),ds("2 195")))
    assert all(a<b for a,b in zip(control,ds(".218 .027 .286")))
    wN=D(".009734")
    out=(D(".0431")*D(".002968")+D(".00027")*D(".501"))/3+D(".002968")/D("1.999")+(D(".0141")*D(".002968")+D("1.001")*D(".501"))/D(".9997")
    assert out<D(".504")
    north=2*D("1.236")/16*D(".24")*(wN*D("2.12")*D(".0401")+wN*wN*D("2.12")*out)
    assert north<D(".0000346")
    print(json.dumps({"stripX":".015","rhoEta16":[str(q) for q in eta],
                      "xi":[str(q) for q in control],"northEta16":str(north),"density":str(n)}))
if __name__=="__main__":
    main()

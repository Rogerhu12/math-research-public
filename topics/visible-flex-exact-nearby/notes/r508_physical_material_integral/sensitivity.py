"""Change of the renormalized physical mean on the whole locked scalar interval.
Only two local scalar endpoint fields are constructed; the exterior sensitivity
uses the paid R500 whole-physical-angle budgets and retained R487 metric cells.
"""
import json,sys
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball,Scalar,AngleField,EPS
from r508_material_inner import innerD2

CW=2.39490e-8
wmin=Ball(.9986);wmax=Ball(1.723);wlow=Ball(.630);uminus=Ball(.3881);umax=Ball(.390);grad=Ball(2.106)
pmax=wmax*grad;Cmax=Ball(7.526);Mmax=Ball(1.142);F0=Ball(1.885e-9)
fac=(Ball(1.)-Ball(2*CW)/Ball(.6315)).sqrt().recip()
qrate=Ball(7.)
L2=4*pmax*pmax*(Mmax*Mmax/uminus+Cmax)/(wmin*wlow*wlow*wlow.sqrt())
def hullp(row,key,left,right):
   xmid=((Ball(left)-Ball(row["l"]))+(Ball(right)-Ball(row["r"])))/(Ball(row["r"])-Ball(row["l"]))
   xrad=(Ball(right)-Ball(left))/(Ball(row["r"])-Ball(row["l"]))
   x=Ball(xmid.c,xmid.r+xrad.mag()*(1+EPS));c=[Ball.endpoints(*z) for z in row[key]];q=c[-1]
   for p in reversed(c[:-1]):q=q*x+p
   j={"k":1,"kp":2}[key];return Ball(q.c,(q.r+row["remainder"][j])*(1+EPS))
def whole(r,left,right,ro):
    k=hullp(r,"k",left,right);pp=hullp(r,"kp",left,right);z=(-k).sqrt()
    L=Ball((pp/k).mag())/2
    K=Ball(k.mag())/(wmin*wmin);F=F0+2*CW*K
    G=2*pmax*(K+F/wlow)/uminus
    d=max(abs(left-ro.c),abs(right-ro.c))+ro.r+1e-13
    q=fac*(1.008+qrate*d)
    first=q*((L+umax+G)*(L+umax+G)+4*(L+umax+G)*G)/(8*z*wlow)
    second=(wmax*wmax*wmax/(2*z))*(8*K/(wlow*wlow.sqrt())+9*F/(wlow*wlow*wlow.sqrt()))
    return (first+second+3*z*L2/8)*(Ball(right)-Ball(left))

def main():
    d=Path(sys.argv[1]);rows=json.loads((d/"roots.json").read_text());rr=[Ball.endpoints(*r["root"]) for r in rows]
    scal=Scalar(d/"meta.json",d/"jets.bin");A=AngleField(scal,8192,arcs=True)
    # This is the same separated interval as the fixed integral.
    lc=np.nextafter(rr[0].c+1.99999e-5,-np.inf);rc=np.nextafter(rr[1].c-1.99999e-5,np.inf)
    pivot=5.45;sum0=[Ball(0.),Ball(0.)];count=0
    def step(row,l,r,j):
        nonlocal count
        tm=min(abs(l-rr[j].c),abs(r-rr[j].c))
        if (r-l)<.04*tm:
            try:
                val=whole(row,l,r,rr[j]);sum0[j]=sum0[j]+val;count+=1;return
            except ArithmeticError:pass
        m=(r+l)*.5
        if m==r or m==l:raise ValueError("failed to separate the true root")
        step(row,l,m,j);step(row,m,r,j)
    prev=None;covered=[None,None]
    for line in (d/"metric.ndjson").open():
        row=json.loads(line)
        if prev is not None and row["l"]!=prev:raise ValueError("metric gap")
        prev=row["r"];l=max(lc,row["l"]);r=min(rc,row["r"])
        if r<=l:continue
        if covered[0] is None:covered[0]=l
        covered[1]=r
        if l<pivot:step(row,l,min(r,pivot),0)
        if r>pivot:step(row,max(l,pivot),r,1)
    if covered!=[lc,rc]:raise ValueError("missing outer coverage")
    out=[]
    for j,row in enumerate(rows):
        e=1-2*j;a=(Ball((lc,rc)[j])-rr[j])*e
        kap=Ball.endpoints(*row["kap"][0]);kap1=Ball.endpoints(*row["kap"][1])
        if kap.c<=kap.r:raise ValueError("unresolved slope")
        q=fac*1.008
        p0=q/(32*kap.sqrt()*wlow)
        p1=(umax*wmax*8.153/(wlow*wlow.sqrt())+4*umax*q/wlow+27*wmax*pmax*F0/(wlow*wlow*wlow.sqrt())+
            q*1.5*Ball((kap1/kap).mag())/wlow)/(32*kap.sqrt())
        inner=innerD2(A,j,row,cwidth=CW,sensitivity=True)*a.sqrt()
        fee=Ball(inner.mag())+2*p0/(3*a*a.sqrt())+2*p1/a.sqrt()+sum0[j]
        out.append({"side":j,"bulkDerivativeUpper":sum0[j].mag(),"innerDerivativeUpper":inner.mag(),
                    "endpointD0Derivative":p0.mag(),"endpointD1Derivative":p1.mag(),"halfChange":(fee*CW).mag()})
    rad=(Ball(out[0]["halfChange"])+out[1]["halfChange"])/(3*Ball(3.1415926535897927))
    receipt={"status":"absolute change of the full material finite part on the R513 scalar interval","sourceState":"27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203",
             "absC":CW,"sidePrices":out,"numberOfRealTimeBoxes":count,"normalizedChange":rad.mag()}
    print(json.dumps(receipt),flush=True);(d/"sensitivity.json").write_text(json.dumps(receipt,indent=2)+"\n")
if __name__=="__main__":main()

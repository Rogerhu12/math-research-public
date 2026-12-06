"""North curvature angle composed with the actual finite polar output clock."""
import json,sys
from pathlib import Path
import numpy as np
sys.path.append(str(Path(__file__).parent/"r508_physical_material_integral"))
from r508_material_scalar import Ball, Scalar, EPS, root_table, dot_matrix
from root_density_derivatives import traced
def jet(Z,turn,means,H,N):
    den=2**160;raw=lambda low,high:Ball.endpoints(np.nextafter(int(low)/den,-np.inf),np.nextafter(int(high)/den,np.inf))
    t=turn[1];m=means[1];u=raw(*t["uIntervalQ160"]);w=Ball.endpoints(*m["physicalW"])
    root=raw(t["lowerQ160"],t["upperQ160"]);v,p=traced(Z,root,1)
    a=Ball(.43);dy=Ball(3.141592653589794/N);X,Y=root_table(N);j=np.arange(len(v.c));i=np.arange(N//2+1);idx=(j[:,None]*i[None,:])%N
    def arcs(c,k):return Ball(c.c,(c.r+dy.mag()*k)*(1+EPS)+1e-300)
    C=arcs(Ball(X.c[idx],X.r[idx]),j[:,None]);S=arcs(Ball(Y.c[idx],Y.r[idx]),j[:,None])
    J=(1+a*a+2*a*C.at(1))/(1-a*a);dJ=-(2*a*S.at(1))/(1-a*a);ddJ=-(2*a*C.at(1))/(1-a*a)
    def proj(c,n):
        z=[]
        for k in range(n+1):
            f=dot_matrix(c*Ball(j**k),S if k%2 else C)
            z.append(f if k%4 in (0,3) else -f)
        g=[z[0],J*z[1],J*J*z[2]+J*dJ*z[1]]
        if n>=3:g.append(J*J*J*z[3]+3*J*J*dJ*z[2]+J*(dJ*dJ+J*ddJ)*z[1])
        if n>=4:g.append(J*J*J*J*z[4]+6*J*J*J*dJ*z[3]+J*J*(7*dJ*dJ+4*J*ddJ)*z[2]+J*(dJ*dJ*dJ+4*J*dJ*ddJ-J*J*dJ)*z[1])
        return g
    V,v1,v2,v3,v4=proj(v,4);P,p1,p2=proj(p,2);ww=w*w
    W=2*(V+Ball(0.,2.3949e-8))-(P*P+9*v1*v1)/ww;W1=2*v1-2*(P*p1+9*v1*v2)/ww;W2=2*v2-2*(p1*p1+P*p2+9*(v2*v2+v1*v3))/ww
    Bt=(9*v2+u*P)/ww-1;Bt1=(9*v3+u*p1)/ww;Bt2=(9*v4+u*p2)/ww
    Q=-w*Bt/W.sqrt();lQ=Bt1/Bt-W1/W/2;llQ=Bt2/Bt-(Bt1/Bt)*(Bt1/Bt)-(W2/W-(W1/W)*(W1/W))/2
    # Inverse disk map x(y) is evaluated only at centers. The continuous
    # arcs then cost |dx/dy|<=2.51 on their true y half-width.
    cy,sy=X.at(i),Y.at(i);dd=1+a*a+2*a*cy
    cx=((1+a*a)*cy+2*a)/dd;sx=(1-a*a)*sy/dd
    co,si=Ball(np.ones(len(i))),Ball(np.zeros(len(i)));h=[Ball(1.),Ball(0.),Ball(0.)]
    fee=[Ball(0.),Ball(0.),Ball(0.)]
    for n,val in enumerate(H,1):
        co,si=co*cx-si*sx,si*cx+co*sx
        b=Ball(val)*3*n
        for k,zz in enumerate([co,-si,-co]):
            h[k]=h[k]+zz*b
            fee[k]=fee[k]+Ball(b.mag())*n
            b=b*n
    h=[Ball(f.c,(f.r+(e*dy*2.51).mag())*(1+EPS)+1e-300) for f,e in zip(h,fee)]
    h1,h2,h3=h
    log1=h2/h1-lQ
    log2=h3/h1-(h2/h1)*(h2/h1)-llQ
    out={}
    for key,f in [('finiteH1OverQ',h1/Q),('DxLogFiniteH1OverQ',log1),('DxxLogFiniteH1OverQ',log2),('Q',Q)]:
        out[key]=[float(np.nextafter(np.min(f.c-f.r),-np.inf)),float(np.nextafter(np.max(f.c+f.r),np.inf))]
    return out
if __name__=='__main__':
    p=Path(sys.argv[1]);base=Path(sys.argv[2]);H=json.loads(Path(sys.argv[3]).read_text());Z=Scalar(p/'meta.json',p/'jets.bin')
    r=json.loads((base/'2026-12-06-e68bc6c3-R487-final-physical-turning-circles-receipt.json').read_text())["roots"]
    m=json.loads((base/'2026-12-07-e68bc6c3-R498-narrow-physical-turning-means-receipt.json').read_text())["result"]["bounds"]
    print(json.dumps(jet(Z,r,m,H,int(sys.argv[4]) if len(sys.argv)>4 else 8192),indent=2))

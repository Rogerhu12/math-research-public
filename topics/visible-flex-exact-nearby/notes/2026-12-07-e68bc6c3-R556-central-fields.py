"""R556 central meridional jets and complete ordered wave interactions."""
import os
import json
import math
import sys
from pathlib import Path
from types import ModuleType
import numpy as np
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'r508_physical_material_integral'))
from projected_root_third import T,Pair,determinant
PFX='2026-12-07-e68bc6c3-'
original=ROOT/(PFX+'R540-three-speed-fields.py')
s=original.read_text()
start=s.index('        # Total fields differ')
end=s.index('        v=Jet(V[0]',start)
s=s[:start]+'''        V,P,Q,third=actual_jet(vv,pp,qq,jr,row)
'''+s[end:]
s=s.replace('fee(jr,bv[3])','fee(jr,third)')
s=s.replace('-.000000021,.000000021','-.00061,.00061').replace('F.x=old.clip(F.x,-.00006,.00006)','')
s=s.replace('.63,4.42428','.629,7.03').replace('.387,7.54','.386,7.56')
n=ModuleType('actual_field');n.__file__=str(original);exec(compile(s,str(original),'exec'),n.__dict__)
B=n.B
def ab(v):return n.mag(v)
def z0(x):return B(0.,float(x)*(1+1e-11)+1e-15)
def up(v):return float(np.nextafter(v*(1+5e-12)+1e-14,np.inf))
Fmax=1.885e-9
def base_f2(Z,rows,N):
    """Global F_tt on the unperturbed C4 scalar, obtained without differentiating an interval remainder."""
    an=n.angular_tables(N,Z.jets.shape[1]);m=0.
    for row in rows:
        l,r,i=row['l'],row['r'],row['i']
        vv,pp,qq=n.old.field(Z,i,l,r);jerk=n.jerk(Z,i,l,r)
        _,_,h,cf=Z.data(i);x=(B.endpoints(l,r)-B(Z.times[i]))/h
        snap=n.old.poly([v*(j*(j-1)) for j,v in enumerate(cf) if j>1],x)/(h*h)
        if l>=5.05 and r<=6.:
            le=B(6)-5.05;t=(B.endpoints(l,r)-5.05)/le
            for col,a in [(Z.ca,[0,0,0,1,-3,3,-1]),(Z.cb,[0,0,0,-1,5,-9,7,-2])]:
                snap+=col*n.old.poly([B(j*(j-1)*v) for j,v in enumerate(a) if j>1],t)/(le*le)
        V,P,Q,J,S=[an(c,d) for c,d in ((vv,2),(pp,2),(qq,2),(jerk,1),(snap,0))]
        w,u,q,qt,qtt=[n.bp(row[k]) for k in ('w','u','q','qp','qpp')]
        W=T([w,w*u,w*(u*u+q)/2]);U=T([u,q,qt/2]);K=T([-q,-qt,-qtt/2])
        def t(a,b,c):return T([a,b,c/2])
        F,C,w0=determinant(t(V[0],P[0],Q[0]),t(P[0],Q[0],J[0]),t(V[1],P[1],Q[1]),t(Q[0],J[0],S[0]),t(V[2],P[2],Q[2]),t(P[1],Q[1],J[1]),W,U,K)
        m=max(m,2*ab(F.a[2]))
    if m<=0 or m>=1e16:raise ArithmeticError('unusable reference F second derivative')
    m=up(m);step=min(.1,math.sqrt(4*Fmax/m));return m,up(2*Fmax/step+step*m/2)
def actual_jet(vv,pp,qq,jr,r):
    global max3,minmass
    w,u,q,qt=[n.bp(r[k]) for k in ('w','u','q','qp')]
    E=2.2461e-10;ud,kd,kpd=[up(c*E) for c in r['ampMax']]
    # w,u,q,qt contain the entire segment and in particular the reference.
    basew=T([w,w*u]);du=T([z0(ud),z0(kd)]);baseu=T([u,q])
    dw=z0(1.2351*E*ab(w));ww=Pair(basew,T([dw,dw*(u+du.a[0])+w*du.a[0]]))
    uu=Pair(baseu,du);kk=Pair(T([-q,-qt]),T([z0(kd),z0(kpd)]))
    v,p,a,X,M,C=r['six'];wm=ab(w);um=ab(u)
    bt=up(p*wm+3.54e-11);ba=up(a*wm+9*2.85e-12)
    btt=up(X*wm*wm+um*p*wm+3.07e-9)
    bta=up(M*wm*wm+um*a*wm+9*3.54e-11)
    baa=up(C*wm*wm+um*p*wm+81*2.85e-12)
    v=up(v+2.85e-12)
    def pair(b0,b1,d0,d1):return Pair(T([b0,b1]),T([z0(d0),z0(d1)]))
    V=pair(vv[0],pp[0],v,bt);P=pair(pp[0],qq[0],bt,btt)
    A=pair(vv[1],pp[1],ba,bta);AA=pair(vv[2],pp[2],baa,9*bta)
    PA=pair(pp[1],qq[1],bta,9*btt);PT=pair(qq[0],jr,btt,0.)
    f,c,W=determinant(V,P,A,PT,AA,PA,ww,uu,kk)
    Wt=W.a+W.b;wt=ww.a+ww.b
    invJ=Wt*Wt.sqrt();jac=wt*wt/invJ;mass=-(c.a+c.b)/invJ
    ml=n.below(mass.a[0]);assert ml>.019
    # w^2 sqrt(W)/(4v^2) is the smooth frozen factor in this entire core.
    # Its one meridional derivative uses only second jets.
    vt=V.a+V.b;aux=wt*wt*Wt.sqrt()/(4*vt*vt)
    # The frozen factor uses the explicit base, covered by the same
    # boxes with the six increments set to zero. Extend l_b/l_* if needed.
    bkw=(1+3.e-9)*(2*ab(aux.a[1])+2.238*ab(aux.a[0]))+.0112*ab(aux.a[0])
    forcing=jac.a[0]*(z0(Ft)+f.b.a[1])+jac.a[1]*(z0(Fmax)+f.b.a[0])
    third=up(math.sqrt(7)*(ab(forcing)+3.5931e-9*bkw)/ml)
    max3=max(max3,third);minmass=min(minmass,ml)
    return ([n.fee(c,v*9**j) for j,c in enumerate(vv)],
            [n.fee(c,bt*9**j) for j,c in enumerate(pp)],
            [n.fee(c,btt*9**j) for j,c in enumerate(qq)],third)
if __name__=='__main__':
    path=Path(sys.argv[1]);rows=json.loads(Path(sys.argv[2]).read_text());N=int(sys.argv[4]) if len(sys.argv)>4 else 256
    n.actual_jet=actual_jet;Z=n.old.Scalar(path/'meta.json',path/'jets.bin')
    m2,Ft=base_f2(Z,rows,N);max3=0.;minmass=1e10
    out=n.observe(Z,rows,N);Path(sys.argv[3]).write_text(json.dumps(out,separators=(',',':')))
    print(json.dumps(dict(referenceAttainedFSecond=m2,referenceFPrime=Ft,third=max3,mass=minmass,closed=len(rows))))

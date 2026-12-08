"""Outward Arb checks for the widened complete elliptic saddle disk and its two hard collars."""
import argparse,json,math
from pathlib import Path
from flint import arb,ctx
ctx.prec=112
def q(a,b=1):return arb(a)/b
PI=arb.pi();L=PI/4;A=q(3,40);S=q(23,25);DEL=q(17,200);R=q(483,1000)
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def mul(a,v):return tuple(x*v for x in a)
def dot(a,b):return sum((x*y for x,y in zip(a,b)),q(0))
def sq(x):return x*x if x>0 or x<0 else q(0).union(abs(x).upper()**2)
def sqrt0(x):return x.sqrt() if x>0 else q(0).union(abs(x.upper()).sqrt())
def norm(a):return sqrt0(sum((sq(x) for x in a),q(0)))
def unit(a):return mul(a,1/norm(a))
def cross(a,b):return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def rd(x):return float(x.mid())
def pospart(z):
    if z>=0:return z
    if z<=0:return q(0)
    return q(0).union(z.upper())
def clamp(x):
    a=(-L if x.lower()<-L else x.lower())
    b=(L if x.upper()>L else x.upper())
    if x< -L:return -L
    if x>L:return L
    return a.union(b)
def coords(x,k):
    c=clamp(x);s=(2*c).sin();co=(2*c).cos();k2=sq(k)
    # J_n = int_c^{pi/4} sin(2v)^(2n) dv.
    I=L-c;J=I;coef=q(1);kn=q(1);sp=s
    for n in range(1,17):
        J=(2*n-1)*J/(2*n)+sp*co/(4*n)
        coef=(q(1,2) if n==1 else coef*(2*n-3)/(2*n))
        kn*=k2;I-=coef*kn*J;sp*=sq(s)
    rem=(PI/2*coef*(2*17-3)/(2*17)*abs(kn*k2)/(1-abs(k2))).upper()
    I+=q(0).union(-rem)
    tail=x-c if x<-L or x>L else (pospart(x-L)-pospart(-x-L))
    # z at both plateaus: (x-c)*sign(c)=(|x|-pi/4)_+.
    z=k*(-co/2+pospart(abs(x)-L))
    ss=k*s;cc=sqrt0(1-sq(ss))
    return -I+tail*sqrt0(1-k2),z,cc,ss
def frame(m):
    k=A*m;j=-A/m
    t=(sqrt0(1-sq(k)),q(0),k);v=(q(0),sqrt0(1-sq(j)),j)
    den=sqrt0(1-A**4)
    return k,j,(t,mul(add(v,mul(t,A*A)),1/den),mul(cross(t,v),1/den))
def mapv(v,H):return tuple(S*dot(h,v) for h in H)
def disk(x,y,fr):
    k,j,H=fr;a,z,c,s=coords(x,k);b,w,e,f=coords(y,j)
    return mapv((a,b,z+w),H),mapv((c,q(0),s),H),mapv((q(0),e,f),H)
O=(q(2,25),q(-393,200),q(21,40));W=unit((q(58),q(-325,10),q(75)))
C=add((q(-95,100),q(-5,4),q(-1,10)),mul(W,q(27,200)));sphere=q(109,50);Q=add(C,mul(W,sphere))
Z=unit(sub(Q,O));E=unit(cross(Z,(q(0),q(0),q(1))));F=cross(Z,E)
p,xx,yy=disk(q(-3,8),q(-3,8),frame(q(10)));n=unit(sub(Q,p));d=add(xx,yy)
eu=unit(sub(d,mul(n,dot(n,d))));U=unit(sub(eu,mul(W,dot(W,eu))));V=cross(U,W)
def project(X):
    v=sub(X,O);l=norm(v);den=l-dot(v,Z)
    if not den>0:return None
    return dot(v,E)/den,dot(v,F)/den
def angle_gate(X,dX,z0,up):
    v=sub(X,O);l=norm(v);den=l-dot(v,Z)
    if not l>0 or not den>0:return False
    dd=dot(v,dX)/l-dot(Z,dX)
    a=dot(v,E)-den*z0[0];b=dot(v,F)-den*z0[1]
    aa=dot(dX,E)-dd*z0[0];bb=dot(dX,F)-dd*z0[1]
    r2=sq(a)+sq(b)
    margin=-(a*bb-b*aa)-r2/q(100)
    if not r2>0 or not margin>0:return False
    # All inner log-radii below log(2), all outer above log(5).
    return bool(r2>25*sq(den)) if up else bool(r2<4*sq(den))
def cap_distance(X,a):
    v=sub(X,C);h=dot(v,W);b=norm(cross(v,W));l=norm(v)
    cd=DEL.cos();sd=DEL.sin()
    if h>=l*cd:return abs(l-a)
    edge=sqrt0(sq(h-a*cd)+sq(b-a*sd))
    if h<l*cd:return edge
    # Interior closest point can only lower the value to this full-sphere distance.
    return abs(l-a)
def test(kind,time,radius,angle):
    m=((1-2*time)*q(10).log()).exp();fr=frame(m)
    co=angle.cos();si=angle.sin()
    if kind=='cross':
        x=q(-3,8)+radius*(q(39,40)*co+q(3,10)*si);y=q(-3,8)+radius*(q(39,40)*co-q(3,10)*si)
        p,X,Y=disk(x,y,fr)
        # True oriented normal can be formed before the orthogonal H rotation.
        sy=cross(Y,X);l=norm(sy)
        if not l>0:return False
        N=mul(sy,1/l);inn=sub(p,mul(N,R));ext=add(p,mul(N,R))
        return all(v>0 for v in (cap_distance(p,sphere)-2*R,cap_distance(inn,sphere)-R,cap_distance(ext,sphere)-R,
              cap_distance(p,sphere-R)-R,cap_distance(p,sphere+R)-R,cap_distance(inn,sphere+R)-2*R,cap_distance(ext,sphere-R)-2*R))
    p,_,_=disk(q(-3,8),q(-3,8),fr);z0=project(p)
    if z0 is None:return False
    if kind=='upper':
        n=add(mul(U,co),mul(V,si));d=add(mul(U,-si),mul(V,co));h=DEL*radius
        X=add(C,mul(add(mul(W,h.cos()),mul(n,h.sin())),sphere));dX=mul(d,sphere*h.sin())
        # The denominator |X-O|-Z.(X-O) suffers cancellation near Q.
        # angle_gate_upper uses |v_perp|^2/(|v|+Z.v) instead.
        v=sub(X,O);vx=dot(v,E);vy=dot(v,F);dvx=dot(dX,E);dvy=dot(dX,F)
        l=norm(v);D=l+dot(v,Z);B=sq(vx)+sq(vy)
        if not (D>0 and B>0 and l>0):return False
        # World chart coordinates z=(v_x+i v_y)(|v|+v.Z)/|v_perp|^2.
        xx=vx*D-B*z0[0];yy=vy*D-B*z0[1]
        Du=dot(v,dX)/l+dot(dX,Z);Bu=2*(vx*dvx+vy*dvy)
        xu=dvx*D+vx*Du-Bu*z0[0];yu=dvy*D+vy*Du-Bu*z0[1]
        r2=sq(xx)+sq(yy)
        if (angle.lower()<=0 or angle.upper()>=2*PI) and not yy>0:return False
        return bool(-(xx*yu-yy*xu)>r2/100 and r2>25*sq(B))
    x=q(-3,8)+radius*(q(39,40)*co+q(3,10)*si);y=q(-3,8)+radius*(q(39,40)*co-q(3,10)*si)
    X,A,B=disk(x,y,fr);dX=add(mul(A,radius*(-q(39,40)*si+q(3,10)*co)),mul(B,radius*(-q(39,40)*si-q(3,10)*co)))
    if angle.lower()<=0 or angle.upper()>=2*PI:
        zz=project(X)
        if zz is None or not zz[1]-z0[1]>0:return False
    return angle_gate(X,dX,z0,False)
def interval(k,n):return q(k,n).union(q(k+1,n))
def run(kind,part,parts):
    ns=[8,2,64] if kind!='cross' else [8,4,32]
    pending=[((i,ns[0]),(j,ns[1]),(k,ns[2])) for i in range(ns[0]) for j in range(ns[1]) for k in range(ns[2]) if k%parts==part]
    visited=0;good=0;fail=[];levels=(1,.16 if kind!='cross' else .65,5)
    while pending:
        cells=pending.pop();tt,rz,ang=(interval(*c) for c in cells);rr=rz if kind=='cross' else 1+q(3,50)*rz
        visited+=1
        if test(kind,tt,rr,2*PI*ang):good+=1;continue
        i=max(range(3),key=lambda j:levels[j]/cells[j][1])
        if cells[i][1]>16384 or visited>2200000:
            fail.append(cells)
            if len(fail)>25:break
            continue
        k,n=cells[i]
        for m in [2*k,2*k+1]:b=list(cells);b[i]=(m,2*n);pending.append(tuple(b))
    summary=dict(kind=kind,part=part,parts=parts,visited=visited,complete_leaves=good,unresolved=fail,unvisited=len(pending))
    Path('out').mkdir(exist_ok=True);Path('out/proof.json').write_text(json.dumps(summary)+'\n');print('whole_hard_wide_saddle',summary,flush=True)
    if fail or pending:raise SystemExit(2)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('kind');p.add_argument('part',type=int);p.add_argument('parts',type=int);a=p.parse_args();run(a.kind,a.part,a.parts)

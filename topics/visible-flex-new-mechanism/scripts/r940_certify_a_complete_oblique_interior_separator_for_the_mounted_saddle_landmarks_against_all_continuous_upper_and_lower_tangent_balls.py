"""The full continuous initial hard sites against a separating disk that enforces a true intrinsic distance."""
import sys,json,math
from pathlib import Path
import mounted as g
from mounted import rat,arb,box,sq,dot,n2,v,sc,un
out=Path('separator');out.mkdir(exist_ok=True)
rw=rat(49,100);a=rat(218,100);B=a-rw
W=g.W;Q=v(g.C,W,g.B+g.R);C=v(Q,W,-a);P,N,_=g.xyz((10000000,10000000,-1350000,-1350000,-1350000,-1350000))
center=sc(v(P,Q),rat(1,2));e=un(v(Q,P,-1));d=n2(v(Q,P,-1)).sqrt()
# Exact section of the prolate spheroid with foci P,Q and full major axis 4.055.
ax=rat(4055,2000);bx=(ax*ax-d*d/4).sqrt()
normal=un((rat(957932),rat(-110852),rat(264724)))
h=rat(-15,100);shift=rat(125,1000)
zeta=bx*bx+sq(d*dot(normal,e)/2);sn=v(sc(normal,bx*bx),e,d*d*dot(e,normal)/4)
O=v(v(center,sn,h/zeta),normal,shift)
radius=ax*bx*((1-sq(h)/zeta)/zeta).sqrt()-(rw*rw-sq(shift)).sqrt()
phi0=rat(977802,10**6);he=rw-C[2];r=(B*B-he*he).sqrt()
def spherical(z,ph):return ((1-sq(z)).sqrt()*ph.cos(),(1-sq(z)).sqrt()*ph.sin(),z)
D=spherical((he+rat(8,1000))/B,phi0);ang=dot(D,W).acos()
def clamp0(z):return max(rat(0),z.lower()).union(max(rat(0),z.upper()))
def support(S0,N0,src):
    A=v(S0,N0,-rw);F=v(S0,N0,rw)
    for x,lo,hi in zip(A,[-.6,-2.2,.25],[.6,.3,1.65]):
        if not x>rat(round(lo*100),100) or not x<rat(round(hi*100),100):return False
    def cyl(G):
        p=v(G,O,-1);t=dot(p,normal);u=v(p,normal,-t)
        return t,n2(u).sqrt()
    t,u=cyl(F);lower=sq(t)+sq(clamp0(u-radius))
    t,u=cyl(A);upper=sq(t)+sq(u+radius)
    return lower>(2*rw+rat(1,10000))**2 and upper<(rat(479,100)-2*rw)**2
def material(k,s,t):
    if k=='lower':
        # Sweep s and half-width t in exactly this diagonal-shaped material disk.
        x=s+t;y=s-t;m=rat(10);rr,base=g.basis(10000000,10000000);a0=g.scalar(m,x,0);b0=g.scalar(m,y,1)
        p=v((a0[0],b0[0],a0[1]+b0[1]),base,-1);nn=sc((a0[3]*b0[2],a0[2]*b0[3],-a0[2]*b0[2]),1/(1-sq(a0[3]*b0[3])).sqrt())
        return tuple(dot(z,p) for z in rr),tuple(dot(z,nn) for z in rr)
    ph=phi0+t;U=(ph.cos(),ph.sin(),rat(0));edge=v(v(C,U,r),(0,0,1),he);n=sc(v(edge,C,-1),1/B)
    if k=='plane':
        near=(rat(11,1000),rat(11,1000),rat(0));p=v(sc(near,1-s),v(edge,(0,0,1),-rw),s)
        return p,(0,0,-1)
    if k=='rounding':
        nn=un(v(sc((0,0,-1),1-s),n,s));return v(edge,nn,rw),nn
    if k=='first':nn=spherical((he+rat(8,1000)*s)/B,ph)
    else:
        # A rigorous Cartesian tube with all true angular arc points and their tiny disk cross-width.
        nn=sc(v(sc(D,((1-s)*ang).sin()),W,(s*ang).sin()),1/ang.sin())
        nn=tuple(z+arb(0,rat(12,100000)) for z in nn)
    return v(C,nn,a),nn
def evaluate(k):
    if k=='lower':p=[-1350000,840000,-50000,50000]
    elif k=='arc':p=[0,1000000,0,0]
    else:p=[0,1000000,-3000,3000]
    todo=[(p,0)];count=depth=0
    while todo:
        q,d0=todo.pop();count+=1;depth=max(depth,d0)
        s,t=g.interval(q[0],q[1]),g.interval(q[2],q[3]);x,n=material(k,s,t)
        if support(x,n,k):continue
        if d0>=45:raise ArithmeticError((k,q,d0))
        widths=[q[1]-q[0],q[3]-q[2]];i=2*widths.index(max(widths));m=(q[i]+q[i+1])//2
        if m==q[i]:raise ArithmeticError((k,q,'unresolved physical box'))
        for j in (0,1):
            z=q.copy();z[i+j]=m;todo.append((z,d0+1))
    return dict(chart=k,boxes=count,max_depth=depth)
def constants():
    # Mark is on one side of the separating plane, lower material mark on the other.
    assert abs(h)<d*dot(e,normal)/2
    assert (2*radius+2*rw)<rat(479,100)
    assert (sq(rat(12,10))+sq(rat(25,10))+sq(rat(14,10))).sqrt()+2*rw<rat(479,100)
    p1,_,_=g.xyz((100000,100000,-1350000,-1350000,-1350000,-1350000));target=n2(v(Q,p1,-1)).sqrt()
    assert target<rat(405,100) and (target-d)/2>rat(144,100)
    assert ax*2>target*rat(1000002,1000000)+rat(35,10000)
    assert (target-d)/2>rat(3,10)*rat(479,100)
    return dict(axis=str(ax),minor=str(bx),core_center=list(map(str,O)),core_radius=str(radius),required_length='4.055',terminal_chord=str(target),macroscopic_min=str((target-d)/2),permitted_diameter='4.79')
if __name__=='__main__':
    k=sys.argv[1]
    if k=='old_point':
        # Repeat only the failed final witness, apart from a handful of its own formula evaluations.
        ray=un(v(Q,P,-1));eta=un(v(W,ray,-dot(W,ray)));l=v(center,eta,(4*g.R**2-sq(d/2)).sqrt()-rat(1,1000))
        above=dot(v(l,Q,-1),W);extra=n2(v(l,g.C,-1)).sqrt()-(g.B+g.R)
        assert above>rat(9,100) and extra>rat(25,100)
        assert max(n2(v(l,Q,-1)),n2(v(l,P,-1)))<(2*g.R)**2 and n2(v(v(Q,W,-g.R),P,-1))<(2*g.R)**2
        z=dict(above=str(above),extra=str(extra))
    else:z=constants() if k=='constants' else evaluate(k)
    print(json.dumps(z));(out/'result.json').write_text(json.dumps(z,indent=2))

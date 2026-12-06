"""Directed hard-geometry test for starting poles displaced or tilted relative to the fixed lid."""
from fractions import Fraction as F
from pathlib import Path
import json,sys
from flint import arb,ctx
import directed as d

ctx.prec=100
angles=[('0','0','0','0','0'),('0','0','0','.025','0'),('0','0','0','.055','0'),
        ('0','0','0','.08','0'),('0','0','0','.10','0'),('0','0','0','.14','0'),
        ('0','0','0','.20','0'),('0','0','0','.29','-.03'),('0','0','.05','0','0'),
        ('0','0','.08','0','0'),('0','0','.14','0','0'),('.08','0','0','0','0'),
        ('-.08','0','0','0','0'),('.17','0','0','0','0'),('-.17','0','0','0','0'),
        ('-.08','0','0','.04','0'),('.08','0','0','.04','0')]
r=d.rat('.465');zero=arb(0)
pairs=[(-1,0,1),(1,0,1),(0,-1,1),(0,1,1),(-1,1,2),(1,-1,2)]
def up(x):
    return float(x.upper())+1e-12
def dn(x):
    return float(x.lower())-1e-12
def norm2(t):return d.root(sum(s*s for s in t))
def parameters(mode):
    x,y,dx,dy,dz=map(d.rat,mode)
    assert x==0 or y==0
    return x.sin(),x.cos(),y.sin(),y.cos(),dx,dy,dz
def geom(p,u,par):
    x,n=d.cap(p,u,0)
    sx,cx,sy,cy,dx,dy,dz=par
    def rot(z):
        a,b,c=z
        bb=cx*b-sx*c;cc=sx*b+cx*c
        return cy*a+sy*cc,bb,-sy*a+cy*cc
    v=rot(x);return (v[0]+dx,v[1]+dy,v[2]+dz+d.H),rot(n)
def plus(x,n,s):return [a+s*b for a,b in zip(x,n)]
def required(par):
    best=arb(0);bestrow=None
    for i in range(4):
        X,N=geom(d.q,i*d.pi/2,par)
        for j in range(32):
            ph=j*d.pi/16
            Y=[d.ell*ph.cos(),d.ell*ph.sin(),-2*d.g-d.side]
            D=[x-y for x,y in zip(X,Y)];v=[N[0],N[1],N[2]+1]
            n=d.dot(v,v);b=d.dot(D,v);e=d.dot(D,D)
            lo=e/(d.root(b*b+(64-n)*e)+b)
            if lo.lower()>best.lower():best=lo;bestrow=[i,j]
    micro=int(dn(best)*1e6)-1
    assert micro>0 and arb(micro)/1000000<best
    return arb(micro)/1000000,micro,bestrow
def bounds(p,u,par,radius=r):
    X,N=geom(p,u,par);pts=[plus(X,N,k*radius) for k in (-1,0,1)]
    hr=[norm2(a[:2]) for a in pts];gaps=[];hole=[]
    for s,t,m in pairs:
        zz=pts[s+1][2];h=hr[s+1]
        top=d.root((d.a-h).max(0)**2+(zz-t*radius).max(0)**2)
        bottom=(zz+2*d.rs+d.side+t*radius).max(0)
        gaps.append(top.min(bottom)-m*radius)
        hole.append(d.root((h-d.a)**2+(zz-t*radius)**2)-m*radius)
    Xc=pts[0]
    # At every exact normal bearing the smoothed segment support lies in [0,c ey]+disk(ell+delta).
    # The extra roll increment is at most rs-r+tau. The flat bottom centers are inside this envelope.
    hh=norm2(Xc[:2]).max(norm2([Xc[0],Xc[1]-d.cc]))+d.ell+d.rat('.0001')+d.rs-radius+d.tau
    z0=-2*(d.rs+d.tau)-d.side+radius;z1=-radius
    vert=abs(Xc[2]-z0).max(abs(Xc[2]-z1))
    D=d.root(hh*hh+vert*vert)+2*radius
    return gaps,hole,D
def cover(index,out):
    par=parameters(angles[index]);rmin,micro,wrow=required(par);reachable=None
    witness=None;work=[(3,i,5,j,0) for i in range(8) for j in range(32)]
    done=0;inc=0;V=F(0);U=F(0);lower=1.;upper=0.;Dfail=None;blocks=0
    # Compare all-phase orientation-independent half-space envelopes. At a failing midpoint separately
    # test the actual lower opening circle before reporting a real contact or skipping the D budget.
    while work:
        dp,i,du,j,tries=work.pop();blocks+=1
        rp=d.q/2**dp;ra=2*d.pi/2**du
        p=(i*rp).union((i+1)*rp);u=(j*ra).union((j+1)*ra)
        gaps,hole,D=bounds(p,u,par);gmin=min(dn(x) for x in gaps)
        if gmin>0 and (D<d.rat('4.6503936') or Dfail is not None):
            done+=1;V+=F(1,2**(dp+du));lower=min(lower,gmin);upper=max(upper,up(D))
            continue
        pm=(arb(i)+d.rat('.5'))*rp;um=(arb(j)+d.rat('.5'))*ra
        g0,h0,D0=bounds(pm,um,par)
        if Dfail is None and D0>d.rat('4.6503936'):
            Dfail=dict(box=[dp,i,du,j],conservative_value=dn(D0))
        if min(dn(g) for g in g0)<0:
            gw,hw,Dw=bounds(pm,um,par,rmin)
            jj=min(range(6),key=lambda a:up(hw[a]))
            if hw[jj]<0:
                witness=dict(upper_radius_fraction=[2*i+1,2**(dp+1)],upper_turn_fraction=[2*j+1,2**(du+1)],
                             gate=pairs[jj],gap_upper=up(hw[jj]),necessary_micro=micro)
                break
            if min(up(h) for h in h0)<0 and reachable is None:
                k=min(range(6),key=lambda a:up(h0[a]))
                reachable=dict(box=[dp,i,du,j],gate=pairs[k],gap_upper=up(h0[k]))
            if tries>=5 and not all(t>0 for t in g0):
                inc+=1;U+=F(1,2**(dp+du));continue
        if tries>=21 or blocks>=260000:
            inc+=1;U+=F(1,2**(dp+du));continue
        if dp+2<=du:
            work.extend((dp+1,2*i+k,du,j,tries+1) for k in (0,1))
        else:
            work.extend((dp,i,du+1,2*j+k,tries+1) for k in (0,1))
    pending=U+sum((F(1,2**(p+h)) for p,i,h,j,t in work),F())
    if witness is None:assert V+pending==1
    row=dict(index=index,initial_pose=angles[index],required_radius_lower_units=micro,initial_pair=wrow,
             passed=done,unresolved=inc,boxes=blocks,covered=str(V),unresolved_area=str(pending),
             measured_floor=lower,upper_diameter=upper,diameter_bound_failed_at=Dfail,
             necessary_opening_collision=witness,sufficient_radius_opening_collision=reachable)
    (out/f'pose-{index}.json').write_text(json.dumps(row))
    print('DIRECTED_REAL_INITIAL_POSE',json.dumps(row),flush=True)
def main(out,group):
    out.mkdir(exist_ok=True,parents=True)
    for i in range(group,len(angles),4):cover(i,out)
if __name__=='__main__':main(Path(sys.argv[1]),int(sys.argv[2]))

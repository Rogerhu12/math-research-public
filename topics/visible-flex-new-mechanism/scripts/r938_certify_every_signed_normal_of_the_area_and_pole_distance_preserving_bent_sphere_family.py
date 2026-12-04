"""Directed integral enclosures and all-turn normal-cone, pole, area and diameter bounds."""
import json
import sys
from pathlib import Path
from flint import arb, ctx

ctx.prec=112
Z=arb(0)
O=arb(1)
D=lambda n:arb(str(n))
E=O/1000
P=arb.pi()
Q=P/2+E/2
PATCH=D('.045')
N=8
R=D('.68')

def hull(a,b):
    return a.union(b)

def smooth(x):
    return x*x*x*(10-15*x+6*x*x)

def cap_coef(per):
    A=[Z,Z]; c=[Z,Z]; d=[Z,Z]; I=[Z,Z,Z]
    z=[Z,E,Q-2*PATCH,Q-PATCH,Q]
    for j in reversed(range(4)):
        for i in reversed(range(per)):
            h=(z[j+1]-z[j])/per
            lo=z[j]+i*h;hi=lo+h
            ang=lambda q:q*q/(2*E) if j==0 else q-E/2
            sin=hull(ang(lo).sin(),ang(hi).sin())
            cos=hull(ang(hi).cos(),ang(lo).cos())
            if j==2:
                w=hull(smooth((lo-z[j])/PATCH),smooth((hi-z[j])/PATCH))
            else:
                w=O if j==3 else Z
            H=[w,1-w]
            delta=[h*v*sin for v in H]
            for k in (0,1):
                for t in (0,1):
                    I[k+t]+=h*H[k]*(A[t]+hull(Z,delta[t]))
            for k in (0,1):
                c[k]+=h*H[k];d[k]+=h*H[k]*cos;A[k]+=delta[k]
    return A,c,d,I

def poly(v,a):
    v=list(v)
    out=v.pop()
    while v:
        out=out*a+v.pop()
    return out

def params(theta):
    delta=((D('4.4')-theta+D('.1'))/(4*P*N)).asin()
    W=D('.035')+D('4.25')*N*delta/D('1.32')
    m=hull(-W**2*delta/(2*N),Z)
    return delta,W,m

def solve(theta):
    _,w,m=params(theta)
    def mass(a):
        A=poly(AA,a);c=poly(CC,a)
        return A*(S-2*c+A*theta)+2*poly(II,a)+2*m
    def gap(a):
        return mass(a)-TARGET
    a0=D('.70');a1=D('1.003')
    assert gap(a0)<0 and gap(a1)>0, (theta,gap(a0),gap(a1))
    v=hull(a0,a1);A=poly(AA,v);c=poly(CC,v)
    derivative=AA[1]*(S-2*c)+2*A*(theta*AA[1]-CC[1])+2*(II[1]+2*v*II[2])
    assert derivative>0
    low=a0;high=a1
    for _ in range(24):
        mid=(low+high)/2
        if gap(mid)<0: low=mid
        else: high=mid
    left=low
    low=a0;high=a1
    for _ in range(24):
        mid=(low+high)/2
        if gap(mid)>0: high=mid
        else: low=mid
    return hull(left,high)

def gate(theta,a,lowerturn,cap):
    A=poly(AA,a);c=poly(CC,a)
    delta,W,_=params(theta)
    L=S-2*(c+W)
    Rmin=A+L*(1-E)/theta
    # Every longer-turn chord contains the Rmin circular contribution;
    # all remaining arclength contributes at worst cos(theta/2) times its length.
    sin=(theta/2).sin()
    cs=(theta/2).cos()
    if lowerturn:
        ce=Rmin
    else:
        loss=hull(Z,2*W+L*E)
        ce=Rmin*sin+loss*cs/2
    uppercap=A+D('.0016')
    margin=ce-uppercap-R
    # Tube and the rotating terminal appendages have regular offsets through +/-r.
    assert L>0 and Rmin-A>R and a>R and A-W*delta/(2*N)>R
    assert 4*N*delta/((1-D('.035'))*W)<1/R
    assert margin>0,(theta,a,margin)
    return float(margin.lower())

def endpoints(theta,a):
    A=poly(AA,a);c=poly(CC,a);d=poly(DD,a)
    delta,W,_=params(theta);L=S-2*(c+W)
    z=hull(W*delta.cos(),W)
    si=(theta/2).sin();co=(theta/2).cos()
    # |H(x)-x|<=E, hence normalized mean tangent differs from the circular one by <=theta*E.
    core=2*A*si+L*(2*si/theta+hull(-theta*E,theta*E))
    return core+2*z*co,core+2*(z+d)*co

def main():
    global AA,CC,DD,II,S,TARGET
    cfg=json.load(open(sys.argv[1]));p=Path(sys.argv[2])
    AA,CC,DD,II=cap_coef(cfg['cap_cells_per_piece'])
    S=4+2*poly(CC,O)
    _,_,m=params(O);A=poly(AA,O)
    TARGET=A*(4+A)+2*poly(II,O)+2*m
    print('DIRECTED MOMENTS',AA,CC,DD,II,S,TARGET,params(O),flush=True)
    margin=2.;amin=2.;amax=0.
    n=cfg['turn_cells']
    for i in range(n):
        l=O+D('3.4')*i/n;h=O+D('3.4')*(i+1)/n
        t=hull(l,h)
        a=solve(t)
        amin=min(amin,float(a.lower()));amax=max(amax,float(a.upper()))
        margin=min(margin,gate(t,a,h<=P,True))
    a=solve(D('4.4'))
    ctr0,pole0=endpoints(O,O)
    _,pole1=endpoints(D('4.4'),a)
    D0=ctr0+2*(poly(AA,O)+D('.0016'))
    # Last core lies within L*theta*E of the circle of radius A+L/theta.
    _,w,_=params(D('4.4'));L=S-2*(poly(CC,a)+w)
    D1=2*(poly(AA,a)+L/D('4.4')+L*D('4.4')*E+w+poly(AA,a)+D('.0016'))
    macro=(pole0-pole1)/2
    haus=(pole0-D1)/2
    assert D0<D('6.68') and macro>D('2.16') and haus>D('.52') and D0/10<R
    out=dict(turn_cells=n,cap_cells_per_piece=cfg['cap_cells_per_piece'],all_a=[amin,amax],
             least_normal_cone_radius_margin=margin,initial_diameter_upper=float(D0.upper()),
             last_diameter_upper=float(D1.upper()),macro_lower=float(macro.lower()),hausdorff_lower=float(haus.lower()),
             initial_pole=str(pole0),last_pole=str(pole1),S=str(S),target=str(TARGET),r=str(R))
    (p/'summary.json').write_text(json.dumps(out,indent=2)+'\n')
    print('STRICT WHOLE FAMILY',json.dumps(out),flush=True)

if __name__=='__main__':
    main()

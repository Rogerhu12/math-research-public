"""Check the full common curved component and both ends of every marked latitude."""
from flint import arb, ctx
ctx.prec=128

def Q(k):return arb(k)/1000
H,L,R,RHO,V=Q(157),Q(290),Q(202),Q(204),Q(1025)
A0=Q(660); pi=arb.pi()
def box(l,h):return l.union(h)
def minsin(x,y):return min(x.sin().lower(),y.sin().lower())
def main():
    # Terms are functions of positive latitude, reflection gives the entire south.
    n=2048;edge=[];core=[];marks=[];mass=arb(0);front=[];high=[];planes=[]
    for k in range(n):
        v=box(V*k/n,V*(k+1)/n);sine=v.sin();co=v.cos()
        zz=(-H+L*sine)/co;S=zz.acos();H0=(1-(A0*sine)**2).sqrt()
        # The radius of the enlarged parallel strictly increases with a.
        assert co-R*sine**2/co>0 and S>0 and S/A0<pi
        edge.append((A0*co+R*H0).lower()*minsin(S,S/A0))
        core.append((A0*co/H0).lower());mass+=4*V/n*S*co
        if v.lower()<Q(1009):
            M=Q(1383)+Q(323)*(-(v/Q(185))**4).exp()
            marks.append((co*M.cos()+H-L*sine).lower())
        # The old fully inclined raw family contains all these spherical feet.
        # Use a uniform q upper bound and only c>=1.05 for the old parabola.
        b=1-RHO;x=b*(-H+L*sine);z=b*sine
        high.append((b*Q(380).cos()+Q(1200).cos()*x-Q(1200).sin()*z).lower())
        planes.append((x+Q(138)+Q(1050)*z**2).lower())
        # At the front of a latitude, bound the axial point's distance
        # to the largest auxiliary disk by its radial excess.
        for j in range(64):
            a=box(A0+(1-A0)*j/64,A0+(1-A0)*(j+1)/64)
            B=a*co+R*(1-(a*sine)**2).sqrt()
            xa=a*(Q(1700)/a).cos();ba=a*(Q(1700)/a).sin()
            h=(Q(1120)**2-ba**2).sqrt()-Q(225)
            front.append((((B-xa)**2+((1+R*a)*sine)**2).sqrt()-h).lower())
    print("EVERY_ROUND_WING",n,str(min(edge)),str(min(front)),str(min(core)),
          str(min(marks)),str(mass.lower()),str(mass.upper()),
          str(min(high)),str(min(planes)),flush=True)
    assert min(edge)>Q(429) and min(front)>Q(55)*10 and min(core)>Q(414)
    assert min(marks)>Q(8) and mass>Q(5450) and mass<Q(5470)
    assert min(planes)>Q(10) and min(high)>Q(12)
    # Two genuinely overlapping source rectangles on the older oblique raw cap.
    v=box(Q(610),Q(620));s=box(arb(0),A0*pi+Q(40));b=1-RHO
    x=b*v.cos()*s.cos();z=b*v.sin()
    slacks=(x+Q(138)+Q(1050)*z**2,
            b*Q(380).cos()+Q(1200).cos()*x-Q(1200).sin()*z)
    print("OLD_CONNECTED_DOUBLE_SHEET",*[str(e.lower()) for e in slacks],flush=True)
    assert min(e.lower() for e in slacks)>Q(10)
    b=1-Q(205)
    W=b*(1+H/(1+L**2).sqrt())+2*Q(205)
    print("INITIAL_HULL_WIDTH",str(W.lower()),flush=True)
    assert W>Q(1324)

if __name__=='__main__':main()

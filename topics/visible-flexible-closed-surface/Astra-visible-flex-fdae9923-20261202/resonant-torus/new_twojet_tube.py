"""Directed static normal-tube and diameter audit for the m=3 two-cylinder reference."""
from mpmath import iv

iv.dps = 32
M=iv.mpf
P=M(17)/100
H=M(61)/1000
g=M(1)/10
T=M(127)/1000
c=M('-.5014824793677607')
d=M('.7931279734076653')
k=M('.06410821791077513')
n=10000
dy=M(1)/n
r=P
z=H
data=[]
D_upper=0.
curvature_upper=0.
r_low=1.
for i in range(n):
    y=M([i, i+1])/n
    left=i<n//2
    f=c if left else d
    v=2*iv.pi*y if left else iv.pi*(2*y-1)
    ph=iv.pi*y**2*(3-2*y)+f*iv.sin(v)**3
    vp=6*iv.pi*y*(1-y)+6*iv.pi*f*iv.sin(v)**2*iv.cos(v)
    if left:
        ph+=k*iv.sin(v)**3*iv.cos(v)
        vp+=2*iv.pi*k*(3*iv.sin(v)**2*iv.cos(v)**2-iv.sin(v)**4)
    speed=1+g*(iv.sqrt(vp**2+M(1)/4)-4)
    sr,co=iv.sin(ph),iv.cos(ph)
    dr,dz=speed*sr,speed*co
    # A partial-cell integral belongs to its integrand interval times [0,dy].
    rg=r+dr*M([0,1])*dy
    zg=z+dz*M([0,1])*dy
    if i==n//2:
        center=r
    if i<n*2//5:
        assert ph.a>-iv.pi/2 and ph.b<iv.pi/2
    elif i>=n*3//5:
        assert ph.a>iv.pi/2 and ph.b<3*iv.pi/2
    else:
        assert vp.a>0 and sr.a>0
    assert (speed - T*abs(vp)).a>0
    assert (rg - T*abs(co)).a>0
    assert (rg**2+zg**2).b < (M('1.251')/2)**2
    curvature_upper=max(curvature_upper,float((abs(vp)/speed).b),float((abs(co)/rg).b))
    D_upper=max(D_upper,2*float(iv.sqrt(rg**2+zg**2).b))
    r_low=min(r_low,float((rg-T*abs(co)).a))
    data.append((i,rg,co))
    r,z=r+dr*dy,z+dz*dy
assert z.a>0
left_gap=right_gap=1.
for i,rg,co in data:
    # Each expression is affine in signed offset, hence the two endpoints suffice.
    for s in (-T,T):
        rr=rg-s*co
        if i<n*2//5:
            assert rr.b<center.a
            left_gap=min(left_gap,float((center-rr).a))
        if i>=n*3//5:
            assert rr.a>center.b
            right_gap=min(right_gap,float((rr-center).a))
print("static midpoint radius",center,"outer top height",z)
print("sampled cell enclosures (decimal display): D below",D_upper,
      "K below",curvature_upper,"offset radii above",r_low,
      "outer/inner separation margins",left_gap,right_gap)
print("asserted rational thresholds: radius 127/1000 and D strictly below 1251/1000")

"""Use exact rational upper bounds for the whole original Fermi field after the prescribed full width cutoff."""
from fractions import Fraction as Q
import json
q=lambda n:Q(str(n))
W=q('.105');end=q('.28');length=end-W;kr=q('1.055');N=560
w=lambda x:1-x**3*(10-15*x+6*x*x)
worst=q(20);horizontal=q(2);gmin=q(1);axis_excess=q(0)
for i in range(N):
    a=end*i/N; v=end*(i+1)/N
    x=max(q(0),min(q(1),(a-W)/length));z=max(q(0),min(q(1),(v-W)/length))
    wh=w(x);wc=1-w(z)
    w1=30*z*z*(1-x)**2/length if z>x else q(0)
    w2=60*z*(1-x)*max(abs(1-2*z),abs(1-2*x))/length**2 if z>x else q(0)
    A=q('.06')*v*v;theta=q('1.45')*v**3;D=q('.363')*v**4
    J=1+q('.0013')*v**4;j=q('.0049')*v**3
    assert 301**2*(1-300**2*j*j)>300**2*J*J
    M=q('4.34')*v*v
    cors=wc*wh*(q('.06')*q('4.34')*v**5/5+J*q('.12')*q('1.45')*v**5/5)+w1*(J*q('.06')*q('4.34')*v**6/30+wh*J*A*D)
    e=1-wh*wc*J*A*A-cors; f=(1-wh*theta**2/2)**2-cors
    a11=q('1.0431')+wh*((J*J-1)*q('1.0431')+J*j)
    a12=w1*(J-1+J*A)+wh*(j+J*q('.12')*v)
    a22=wh*M+2*w1*theta+w2*D
    assert kr*e>a11 and kr*f>a22
    det=(kr*e-a11)*(kr*f-a22)-a12*a12
    assert det>0
    # Full horizontal derivative of the level of actual height within this modified strip.
    horiz_drift=wh*theta+w1*D
    av_y=1-wh*theta*theta/2
    axis_excess+=(end/N)*horiz_drift**2/(2*av_y)
    eff=wh*(J-1+J*A)+wh*J*q('.12')*q('1.45')*v**5/5*horiz_drift/av_y
    assert eff<q('.005')
    support=q('1.022')-q('4.43')*(2*eff/(1-eff))-D
    assert support>q('.943')
    worst=min(worst,det);horizontal=min(horizontal,support);gmin=min(gmin,e,f)
assert axis_excess<q('.000005')
print(json.dumps({'axis_length_excess':float(axis_excess),'rational_cells':N,'curvature_upper':float(kr),'minimum_determinant':float(worst),
                  'minimum_horizontal_support':float(horizontal),'lower_metric':float(gmin)}))

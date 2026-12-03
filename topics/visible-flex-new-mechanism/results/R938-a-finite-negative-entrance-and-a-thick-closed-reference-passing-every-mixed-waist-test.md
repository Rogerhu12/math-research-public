# A finite negative entrance and a complete thick reference that satisfies all the terminal mixed-sign waist tests

There is a new family of closed rotational reference spheres with a curved negative-Gaussian-curvature entrance of length \(8/25\). Every member has initial diameter \(D<2.38\), reach at least \(1/4\), and passes the [whole mixed-sign angular-test family](R938-all-positive-mixed-waist-tests-reduce-to-one-physical-angle-on-the-terminal-oval.md) at every meridian station for the specified R938 planar terminal oval. The test here uses \(B=4\), which is already stricter than \(10/D\). The reference has the unit vertical waist at half-height \(1/200\). The first polar compatibility equation and a second isometric embedding remain to be constructed. The earlier sampled material with a positive excess is not used as its exterior.

## An entrance with a finite amount of meridian variation

Start the upper meridian at radius \(p(0)=1\), \(z(0)=1/200\), and use \(z'=\sqrt{1-p'^2}>0\) up to the polar cap. Put
\[
 S(x)=10x^3-15x^4+6x^5,\quad L=.32,\quad T=.60,\quad a=.07,\quad b=.90 .
\]
On \(0\le t\le L\) take \(p'=aS(t/L)\). Then on \(L\le t\le L+T\) take \(p'=a-(a+b)S((t-L)/T)\). The first open segment has \(K=-p''/p<0\), the second has \(K>0\). All meridian positions and derivatives through order three agree at their common end and with the cylinder or cone at the exterior ends. At \(t=L\) the true variation is \(aL/2=.0112\) and the kernel
\[
 X(t)=\int_0^t p(v)\int_v^t p(y)^{-2}\,dy\,dv
\]
is at least \(L^2/[2(1.0112)^2]>.049\).

The complete entrance and positive turn satisfy \(p\ge .7622\), \(p<1.022\). Indeed \(p(L)=1.0112\), \(p(L+T)=1.0112+T(a-b)/2=.7622\). There is just one intermediate maximum, before \(x=(t-L)/T=1/4\) because \(S(1/4)>a/(a+b)\). Until that maximum the radius at most gains \(aT/4=.0105\) after \(L\). Thus \(X(t)\ge .762\,t^2/[2(1.022)^2]\).

For the true terminal curve and the exact all-test optimum \(F\), the tent characterization gives
\[
 F(A)\ge\min(1,4A/(\pi/2)^2)
\]
because every nonconstant participating tent has width at most \(\pi/2\) and its curvature mean is positive. The constant test gives 1. Throughout the positive turn, with \(B=4\) and \(t=L+Tx\),
\[
 {pK\over B}={30(a+b)x^2(1-x)^2\over TB}
 \le \frac{30(a+b)t^2}{TB(\sqrt L+\sqrt{L+T})^4}
 <2.25t^2< {4BX(t)\over(\pi/2)^2}.
\]
Maximizing \(x(1-x)/(L+Tx)\) gives the middle bound, or expand the square at its one critical point. The last constants follow from \(\sqrt{.32}>.565,\sqrt{.92}>.959,\ (\pi/2)^2<2.47\), and \(2B(.762)/(2.47(1.022)^2)>2.36\). Independently \(pK/B\le(15/8)(a+b)/(TB)<.76\). Hence \(pK/B\le F(BX)\) without spending any of the nonnegative \(B\,\mathrm{TV}(p)\). The initial negative segment cannot violate the positive-curvature test. By the turn end \(4BX/(\pi/2)^2>2.36(.92)^2>1\). Since \(X\) is nondecreasing, \(F(BX)=1\) after this station. Every subsequent piece with \(|p''|\le4\) therefore satisfies all these necessary tests. In particular the later geometry can vary without discarding the entrance estimate.

## A smooth cone-to-sphere closure and uniform geometric budgets

At the end of the positive turn write \(\theta_b=\arcsin b\), \(c=\cos\theta_b=\sqrt{1-b^2}\). With \(p'=-\sin\theta,\ z'=\cos\theta\), continue first along the cone \(\theta=\theta_b\). Choose any spherical radius \(r\in[1/3,4/5]\) and let \(\delta=1/250\). Starting at the downstream cone end use \(\theta'(y)=r^{-1}S(y/\delta)\) for \(0\le y\le\delta\), \(\theta_1=\theta_b+\delta/(2r)\). Start this transition when the cone has reached
\[
 p_a=r\cos\theta_1+\int_0^\delta\sin\theta(y)\,dy .
\]
This fixes the cone length uniquely and gives \(rc-\delta/2\le p_a\le rc+\delta<.354<.7622\). At the other end \(p_1=r\cos\theta_1\) and \(\theta'=1/r\). Continue by the round meridian with \(\theta'=1/r\) up to \(\theta=\pi/2\). Then \(p=r\cos\theta\) and the pole closes on an actual smooth sphere. The cone, transition, sphere and straight cylinder join with continuous second fundamental form. Reflect in \(z=0\) below the waist. This gives an embedded closed two-sphere.

On the entrance, \(|\theta'|=|p''|/\sqrt{1-p'^2}<.42\); the circumferential curvature \(\cos\theta/p\) on both early pieces is at most \(1/.762\). The positive-turn bound \(|\theta'|<4\) and the bound \(p^2+z^2<(1.19)^2\) on the entire positive turn have the following finite rational verification. Let \(P(x)=1+.0112+T(ax-(a+b)\int_0^x S)\), \(v(x)=a-(a+b)S(x)\), \(Z(x)=.325+Tx-(T/2)\int_0^x v^2\). The true radius is \(P\), and \(z\le Z\) follows from \(\sqrt{1-v^2}\le1-v^2/2\). The increasing function \(Z\) also gives \(z(L+T)<.834\). The short certificate uses exact fractions and bounds each entire subinterval.

~~~python
from fractions import Fraction as R
a,b,T=R(7,100),R(9,10),R(3,5)
s=[0,0,0,10,-15,6]
v=[a]+[-(a+b)*c for c in s[1:]]
v2=[sum(v[i]*v[k-i] for i in range(max(0,k-5),min(5,k)+1))
    for k in range(11)]
def at(c,x):
    return sum(d*x**j for j,d in enumerate(c))
def primitive(c,x):
    return sum(d*x**(j+1)/(j+1) for j,d in enumerate(c))
def P(x):
    return R(10112,10000)+T*primitive(v,x)
def Z(x):
    return R(325,1000)+T*x-T*primitive(v2,x)/2
def sp(x):
    return 30*x*x*(1-x)**2
assert Z(R(1))<R(834,1000)
for j in range(64):
    l,h=R(j,64),R(j+1,64)
    pmax=R(1022,1000) if l<R(1,4) else P(l)
    assert pmax**2+Z(h)**2<R(119,100)**2
    u=min(h,max(l,R(1,2)))
    vmax=max(abs(at(v,l)),abs(at(v,h)))
    assert ((a+b)*sp(u))**2<16*T*T*(1-vmax**2)
~~~

On the cone and transition the parallel curvature is at most \(c/(rc-\delta/2)<3.06\); the meridional curvature there and on the sphere is at most 3. Since \(|p''|=|\theta'\cos\theta|\), the preceding all-angle estimate applies.

For the remaining diameter bound put \(k=c/b<.485\). At the pole,
\[
 z_P\le z(L+T)+k(.7622)+(1-b-kc)r+\delta(k/2+c)
 <.834+.485(.7622)-1/27+.004(.243+.436)<1.171 .
\]
Here we used \(1-b-kc=-1/9\). The final sphere center \(z_1-r\sin\theta_1\) is positive: \(z(L+T)>.585\), the cone adds at least \(.48(.7622-.354)\), and \(r\sin\theta_1\le .8(.9+.006)\). On that spherical piece \(p^2+z^2\) is an increasing affine function of \(z\); hence its maximum is at the pole. Every transition point has norm at most \(z_P+\delta<1.175\), and the straight cone has its norm maximum at an endpoint. The negative entrance has \(p\le1.0112,\ z\le.325\). The entire sphere is centrally symmetric after reflection and a horizontal half-turn, so \(D=2\max\sqrt{p^2+z^2}<2.38\).

For \(|d|<1/4\) the signed parallel of the generating curve has coordinates \(p_d=p+d\cos\theta,\ z_d=z+d\sin\theta\), positive radius before the pole, and \(z'_d=\cos\theta(1+d\theta')>0\). At each fixed regular height its radius has derivative \(1/\cos\theta>0\) with respect to \(d\). For a fixed upper height above the cylindrical seam the admissible offsets are the interval cut out by \(z\le z_P+d\). The spherical tip is the zero-radius endpoint on that interval. The central cylinder supplies the same ordered radii below the upper seam, and the lower cap lies entirely below its own seam by reflection. These facts give global injectivity of the open normal tube and reach at least \(1/4\). The [original belt displacement](R938-a-thick-closed-source-and-the-true-boundary-of-an-exact-moving-polar-disk.md) would give material displacement greater than \(.718175/2.38>.3017\) times the initial diameter if that belt is realized by a full common-metric deformation. No amplitude has been assigned to the static rotational reference itself.

## First compatibility on this physical input

The metric directly supplies the first polar transfer. With \(\chi=1/r\), \(ds/dt=z'/(\chi p^2)\), \(Y=1/p\), the canonical potential is \(q=Y_{ss}/Y=-\chi^2p^3p''/(z')^4\). For the degree-two input solve \(A_{ss}=4qA\) with \(A(0)=1,\ A_s(0)=0\). In physical arclength the two real equations and the true sphere Robin condition at the rim become
\[
 A_t={z'\over p^2}B_1,\qquad (B_1)_t={-4p p''\over(z')^3}A,\qquad B_1+2r A=0 ,
\]
where \(B_1=A_s/\chi\). The cylinder leaves the initial data unchanged. This normalization permits independent changes of a later signed bend or cone span in the region where the angular tests have already saturated, followed by evaluation of the actual terminal Robin value. No root is claimed for this range of plain one-cone closures.

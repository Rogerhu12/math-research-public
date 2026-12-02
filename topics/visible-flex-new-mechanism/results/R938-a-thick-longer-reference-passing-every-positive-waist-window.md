# A longer closed reference satisfying every positive waist-window test on the whole bend

There is a fixed closed $C^2$ initial reference with reach at least $.235$, $2\le D<2.35$, an actual meridian interval of negative Gaussian curvature, an explicit true cylinder at the waist, and the same material inner pole and cone as the short-wide source. On the positive bend, every nonnegative angular test from the [two-Codazzi waist bound](R938-a-weak-positive-curvature-window-at-the-true-straight-oval.md) is compatible with every marked oval in the full time path, even at $B=1/.235$. This proves feasibility of this entire system of necessary projections. Solving the scalar Gauss and spatial boundary conditions remains necessary for a common-metric immersion.

## The new physical annulus

Use the true cone end of the [short-wide source](R938-a-short-anisotropic-ring-and-a-wide-turning-cap-with-global-initial-tube.md), with radius $.593<p_c<.597$, outgoing slope $.852<a=\cos(.551)<.853$ and zero second derivative. Write $v$ for outward meridian length, $v_0$ for the cone end, $h=.135$, $g=.04$, $A=a+g$, $p_s=p_c+h(a+g/2)$. On the first length $h$ put $p'=a+g(3x^2-2x^3)$, $x=(v-v_0)/h$, with $p(v_0)=p_c$. Its curvature $K=-p''/p$ is negative on its whole interior, with exact mass $\int(-K)p\,dv=.04$. It ends at radius $p_s$ with slope $A$ and zero second derivative.

The positive bend has physical length $T=8(1-p_s)/(3A)\in(.851,.866)$. Measure $r\in[0,1]$ **from its waist side**, in units of $T$. Set
$$
 S(r)=21r^5-35r^6+15r^7,\qquad S'(r)=105r^4(1-r)^2,\qquad
 F(r)=\frac72r^6-5r^7+\frac{15}{8}r^8 .
$$
Then $F'=S$, $F(1)=3/8$, and its radius is $1-ATF(r)$ with outgoing slope $AS(r)$. Its cone-side radius and two-jet agree with the preceding saddle, and its waist side has radius one and zero first and second derivatives. Append a true vertical cylindrical end of length $.002$. The total annulus length is now $H=h+T+.002$, $v_1=v_0+H$; both differ from the previous annuli. Use $z'=-\sqrt{1-(p')^2}$ with $z(v_1)=z_e=.1155$. Translate the earlier inner cap vertically by its change in cone-end height. Continue the surface across the middle by the straight physical cylinder and reflect below the waist. The two exact closing moments are $\int_{v_0}^{v_1}Kp\,dv=a$ and $\int_{v_0}^{v_1}(v_1-v)Kp\,dv=p_c+aH-1$ by integration by parts. Positions on the unchanged material cone transfer up to one rigid translation.

## The source tube and diameter

Let $\beta=\arccos(p')$. The saddle has $|\beta'|\le1.5(.04)/(.135\sqrt{1-.893^2})<1$. For the positive bend a bound on any $r\in[l,b]$ is
$$
 \frac{.893\max_{[l,b]} S'}{.851\sqrt{1-(.893S(b))^2}} .
$$
Here $S$ is increasing and $S'$ has its unique maximum at $2/3$. Substitution on $[0,.7],[.7,.8],[.8,.9],[.9,1]$ gives upper bounds $2.97,3.67,3.67,1.61$. Thus $|\beta'|<3.68<1/.235$. The parallel curvature radius $p/\sin\beta$ exceeds $.593$ on the entire changed annulus. For $|b|<.235$ the signed parallel has positive radius $p+b\sin\beta$, strictly decreasing height with derivative $-(1+b\beta')\sin\beta$, and radius derivative $1/\sin\beta$ at a fixed regular height. Admissible offsets at fixed height in the complete upper mantle form the interval given by $z_e\le z\le z_{\rm pole}+b$. The inner spherical pole and cone retain their earlier normal estimates. All mantle and cylinder signed parallels are embedded and disjoint, including between opposite halves since interiors of the signed slabs are disjoint in height and their common circles glue with the same normal. Compactness yields reach at least $.235$ by uniqueness of a nearest foot.

For the diameter, on the positive bend put
$$
 P(r)=1-.759F(r),\qquad
 Z(r)=.1175+.866r-.338G(r),\quad
 G(r)=441r^{11}/11-1470r^{12}/12+1855r^{13}/13-1050r^{14}/14+15r^{15}.
$$
Since $G'=S^2$, $AT>.759$, $A^2T/2>.338$, and $\sqrt{1-w}\le1-w/2$, the true positive coordinates satisfy $p\le P,z\le Z$. Here $P$ is decreasing, $Z$ is increasing. The following finite rational certificate bounds their joint norm by $1.175$ on all of $[0,1]$. It uses rational arithmetic only and is also evaluated at the start of the [scalar Gauss computation](../scripts/r938_scalar_gauss_cap_with_both_exact_shape_moments.py).

~~~python
from fractions import Fraction as R

def upper(r):
    f = R(7,2)*r**6 - 5*r**7 + R(15,8)*r**8
    g = R(441,11)*r**11 - R(1470,12)*r**12 + R(1855,13)*r**13
    g -= R(1050,14)*r**14 - 15*r**15
    return 1 - R(759,1000)*f, R(1175,10000) + R(866,1000)*r - R(338,1000)*g

nodes = [upper(R(i,256)) for i in range(257)]
assert all(nodes[i][0]**2 + nodes[i+1][1]**2 < R(47,40)**2 for i in range(256))
~~~

The far side of the saddle has $p_s<.715$ and $z_s\le Z(1)<.888$, since $G(1)>.283$. At inward saddle length $t\in[0,.135]$, the coordinate upper bounds are $.715-.852t$ and $.888+.524t$. Their norm is $<1.142$ at the two endpoints and hence throughout by convexity. The new cone-end height is $<.959$, while the old one was $>.1155+.723=.8385$. The unchanged interior had norm $<1.040$; an upward translation increases it by $<.121$, and a downward translation decreases it since heights stay positive. The waist-side cylinder has norm $<1.007$. Reflection and the diameter-two waist give the stated diameter bounds.

## All positive angular weak tests, at every latitude and every oval time

Start inward length $t=Tr$ at the end of the flat collar. For any nonnegative periodic angular test $\varphi$, let $I=\int\varphi$ and $P_+=\int(\varphi'')_+$. The same argument as for the triangular test gives the necessary inequality
$$
 \frac{pK}{B}I\ \le\ \int\varphi\kappa_w +B\Xi(t)P_+,\qquad
 \Xi(t)=\int_0^t p(y)\int_y^t p(z)^{-2}\,dz\,dy.
$$
This includes continuous tests with finite signed measure as second derivative. Along the inward positive bend $p(z)\le p(y)\le1$ for $z\ge y$, so $\Xi(t)\ge t^2/2$.

Let $\psi(u)$ be the true outward normal angle of the marked oval, starting at the major-axis end. Its arclength curvature is $\kappa_w=\psi'$. On the first quadrant, arclength as a function of support angle has derivative
$$
 \rho(\psi)=d_s+s c_e b^2/(\cos^2\psi+b^2\sin^2\psi)^{3/2},\quad d_s=1-s+.24s,\quad b=.035 .
$$
It is nondecreasing, and the quadrant has length $\pi/2$. Convexity of $u(\psi)$ and $u\ge d_s\psi$ give $u\le\psi(u)\le\min(u/.24,\pi/2)$. Axis symmetries give opposite signs of $\psi-u$ on the following quadrant and zero integral over a half circle. Thus the periodic primitive $w'=\psi-u$ has $w''=\kappa_w-1$ and
$$
 \operatorname{osc} w\le \int_0^{\pi/2}[\min(u/.24,\pi/2)-u]\,du
 = .76\pi^2/8 <.938 .
$$
Integration by parts yields $\int\varphi\kappa_w\ge I-.938P_+$; positivity also gives a zero lower bound. Minimizing $\max(0,I-.938P_+)+B\Xi P_+$ over $P_+\ge0$ bounds the entire necessary right side below by $I\min(1,B\Xi/.938)$.

For the present physical bend, $pK=A S'(r)/T$. It is $<B$ at $B=1/.235$ since $\max S'<2.305$. Using $r^2(1-r)^2\le1/16$ gives
$$
 \frac{pK}{B}\le \frac{105 A}{16BT^3}t^2
 \le \frac{B}{2(.938)}t^2\le \frac{B\Xi}{.938}.
$$
The strict constant check is $2(.938)105(.893)<16(1/.235)^2(.851)^3$. Both upper bounds together prove the claimed compatibility with **every** positive angular test. The two functions of the shape trace can also be projected by the [exact two-moment construction](R938-exact-Fourier-matching-of-both-cap-shape-traces-and-scalar-Gauss-reconstruction.md): on this changed profile $p_t^2+Kp^2<.893^2+(.893/.851)2.305<4$ uniformly, and the $k=1$ construction still uses its actual negative layer.

If a genuine closed continuation keeps the specified material belt and attains the full tube, the [original belt witnesses](R938-a-thick-closed-source-and-the-true-boundary-of-an-exact-moving-polar-disk.md) and this new diameter give $\delta_{\rm mat}/D>.718175/2.35>.3056$ and $\delta_E/D>(1.428-1.175)/2.35>.1076$. These are conditional geometric budgets. The proof supplies the new complete reference and removes the stated waist-window obstruction, independently of a scalar Gauss solution or an all-time global reach proof.

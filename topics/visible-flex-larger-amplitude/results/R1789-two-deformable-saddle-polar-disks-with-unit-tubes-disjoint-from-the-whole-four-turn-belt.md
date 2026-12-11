# R1789. Two deformable saddle polar disks with unit normal tubes disjoint from the entire four-turn belt

**A new pair of exact physical inner ports.** Keep the whole moving belt and all its material labels from [R1777](R1777-four-alternating-cylindrical-turns-give-an-exact-closed-flat-belt-with-a-large-change-of-radius.md). It can coexist with two genuine saddle disks, each of material radius $.20$ and with an open exact extension through radius $.24$. Every retained piece has a common metric over the entire motion. Their signed normal products through radius one are individually regular and injective, and all three products are mutually disjoint.

This changes the polar input of R1781. The disks themselves can deform isometrically and their whole circular boundaries have nonzero negative curvature. No flat circular entrance is used. The formula is the separable polar disk of R1715, with the scale and all-domain bounds proved here for the four-turn geometry. Two intervening physical annuli still have to be constructed with a common metric. The normal products of the prescribed pieces alone do not establish a closed surface.

## Exact disks and actual polar regularity

Fix
$$
 \kappa=\tfrac12,\qquad R=.20,\qquad R_*=.24,\qquad
 .65\le a\le .77,\qquad b=-\kappa/a .
$$
In particular $|a|,|b|<.77$ except that $a$ may equal $.77$. Put
$$
 {\cal A}_c(x)=\int_0^x\sqrt{1-cv^2}\,dv
       =\frac{x\sqrt{1-cx^2}}2+
          \frac{\arcsin(\sqrt c\,x)}{2\sqrt c}.
$$
For $x^2+y^2\le R_*^2$ define
$$
 F_a(x,y)=\left(
 {\cal A}_{\kappa+a^2}(x),
 {\cal A}_{\kappa+b^2}(y),
 \frac{ax^2+by^2}{2}\right).                              \tag{1}
$$
This is a genuine regular Cartesian disk including the center. If
$$
 A=\sqrt{1-(\kappa+a^2)x^2},\qquad
 B=\sqrt{1-(\kappa+b^2)y^2},\qquad Q=1-\kappa(x^2+y^2),
$$
then its two derivatives are $(A,0,ax)$ and $(0,B,by)$. Therefore
$$
 g=dx^2+dy^2-\kappa(x\,dx+y\,dy)^2,                       \tag{2}
$$
independently of $a$. Its positive determinant is $Q$. The upward normal and the second form are
$$
 N=\frac{(-axB,-byA,AB)}{\sqrt Q},\qquad
 h_{xx}=\frac{aB}{A\sqrt Q},\quad h_{xy}=0,\quad
 h_{yy}=\frac{bA}{B\sqrt Q}.
$$
In particular
$$
 K=-\frac{\kappa}{Q^2}<0.                                \tag{3}
$$
The open extension from $R$ to $R_*$ is part of the same exact surface and metric.

Any smooth choice $a(t)$ in the indicated fixed interval is allowed. An independent material clock $(x,y)\mapsto \operatorname{Rot}_{\theta(t)}(x,y)$ also preserves (2), including at the true pole. The center has actual principal curvatures $a(t),b(t)$. Thus the change of $a$ can change the disk image. For example $a=.65$ and $.70$ give different unordered principal spectra at its unique point minimizing $|K|$, the center. This rules out congruence of those two disk images even with their labels forgotten.

## Full disk normal products

The planar map
$$
 (x,y)\longmapsto (X,Y)=
       ({\cal A}_{\kappa+a^2}(x),{\cal A}_{\kappa+b^2}(y))
$$
is injective. The disk is the graph of a sum of one-variable functions. On the containing coordinate rectangle corresponding to $|x|,|y|\le R_*$ its Hessian is diagonal, with entries $a/A^4,b/B^4$. We have the elementary rational bounds
$$
 A^2,B^2\ge1-1.0929(.24)^2>.937,\qquad
 \|D^2f_a\|\le \frac{.77}{(.937)^2}<.879 .                 \tag{4}
$$
The extension to this rectangle is used only for Taylor estimates between two disk points. There is no claim that the whole rectangle is retained as material.

For any two points $P=(X,Y,f_a(X,Y))$ and $Q'$ of the disk, Taylor's formula on that rectangle gives
$$
 |N(P)\cdot(Q'-P)|\le\frac{.879}{2}|Q'-P|^2.              \tag{5}
$$
The horizontal distance is no greater than the spatial distance, and normalizing the graph normal can only improve the estimate. Thus every point $P+\sigma N(P)$ with $|\sigma|\le1$ is strictly closer to $P$ than to any other disk point. Two intersecting signed normal segments would give opposite strict inequalities for their distances, which is impossible. The principal curvature magnitudes are also below $.879$ by (4), so the product is regular. This proves the unit signed tube on the **whole** disk, through its boundary, uniformly for every allowed $a$ and clock.

The gradient bound is useful for separation from the other pieces,
$$
 |\nabla f_a|\le \frac{.77 R_*}{\sqrt{.937}}<.192 .
$$
Consequently every point of this signed normal product has horizontal norm below
$$
 R_*+.192=.432.                                         \tag{6}
$$

## Simultaneous upper and lower placement

Let $J$ be rotation through $\pi/2$ about the vertical axis followed by reflection of the vertical coordinate. Place the upper disk at height $H(t)$ and let the lower disk be its image under $J$, with any consistent shifted material angle. Use
$$
 H(t)\ge1.023 .
$$
Vertical rotations of the upper disk and its independent intrinsic clock are permitted. There is no upper height restriction for the normal-product assertions. Every point on the upper disk has height at least
$$
 H-.77R_*^2/2
 \ \ge\ 1.023-.022176
 \ =1.000824 .
$$
The lower disk lies at height at most $-1.000824$. The two closed signed unit normal products therefore lie in disjoint open vertical half-spaces, since their vertical offsets have magnitude at most one. This proves mutual separation for every pair of disk points, without restricting to the rims or to aligned material labels.

It remains to compare them with the moving belt. Use $k,h,c,S,A,d,w_*$ from R1777 and its inward normal. On a flat panel the signed unit normal product has horizontal distance from the axis at least
$$
 A-|k|w_*-h .
$$
Writing $\alpha=|k|$ and using $M\ge1/(\sqrt2c)$ in the R1777 expression for $A$ gives
$$
 \begin{split}
 A-\alpha w_*-h
 &\ge d/2-h^2cS-\alpha w_*\\
 &>3.27-\{1.571(1-\alpha^2)+1.043\alpha\}\\
 &\ge3.27-\left(1.571+\frac{1.043^2}{4(1.571)}\right)>1.52 .
 \end{split}                                            \tag{7}
$$
Here $S<1.571$. The final comparison is rational. In a turning sector, its horizontal $p$ coordinate on the whole signed product is at least
$$
 P-\cos B\ge\frac{d-2cS}{\sqrt2}>2.4,                    \tag{8}
$$
using $c\le1$, $S<1.571$, and $\sqrt2<1.415$. Equations (7) and (8) include the enlarged material width $w_*$ and both signs of the normal offset.

The belt's entire signed unit product is outside the horizontal cylinder of radius $1.52$. Both polar products are inside the cylinder of radius $.432$ by (6). This proves their mutual separation throughout the same full R1777 motion. Together with the belt's own tube theorem it establishes all the stated normal-product assertions at once.

## Exact circular port data

The retained disk is cut at material radius $r=R=.20$. Write $x=r\cos q,y=r\sin q$. In these variables (2) is
$$
 (1-\kappa r^2)\,dr^2+r^2\,dq^2 .
$$
Use physical radial arclength $s$ pointing into the disk. At the port,
$$
 r_s=-\frac1{\sqrt{1-\kappa R^2}},\qquad
 r_{ss}=\frac{\kappa R}{(1-\kappa R^2)^2}.                \tag{9}
$$
Thus the first and second radial jets are exactly
$$
 F_s=-\frac{F_r}{\sqrt{1-\kappa R^2}},\qquad
 F_{ss}=\frac{F_{rr}}{1-\kappa R^2}
        +\frac{\kappa R\,F_r}{(1-\kappa R^2)^2}.
 \tag{10}
$$
The mixed jet is $F_{sq}=-F_{rq}/\sqrt{1-\kappa R^2}$. All derivatives on the right are derivatives of the explicit Cartesian formula (1), after the chosen clock and rigid pose. In particular the common first form at the physical port is
$$
 g_{ss}=1,\qquad g_{sq}=0,\qquad g_{qq}=.04 .
$$
The collar out to $R_*=.24$ gives a true fixed annular neighborhood of this whole nonplanar port. It is not a limiting planar entrance.

For explicit evaluation put $C=\cos q,D=\sin q$. Then
$$
 \begin{split}
 F_r&=(AC,BD,r(aC^2+bD^2)),\\
 F_{rr}&=\left(
   -\frac{(\kappa+a^2)rC^3}{A},
   -\frac{(\kappa+b^2)rD^3}{B},
   aC^2+bD^2\right),\\
 F_q&=(-rAD,rBC,r^2(b-a)CD).
 \end{split}                                            \tag{11}
$$
Differentiating the last line gives the angular second jet, and differentiating the first gives the mixed radial-angular jet. These formulas avoid an inverse polar chart at the center.

## Size, witnesses and the remaining problem

Take, for example, $H(0)=2.3$ and $H(1)=1.023$, interpolating inside the prescribed range. At the initial time every point on either polar disk has norm below
$$
 2.3+.24+.022176<2.563 .
$$
More generally the same containment below applies to any $H(0)\le4.7$, since $4.7+.24+.022176<4.98$. The whole enlarged initial belt lies in the ball of radius $4.98$ by R1777. Hence the initial union of all the prescribed material pieces has diameter below $9.96$. This bound concerns that union. Additional connecting annuli must be included before a bound for the initial diameter of a closed surface can be claimed.

The original opposite belt labels still force material discrepancy above $2.04$ modulo the full Euclidean group. Any same-registration closed continuation retains that witness. The unit normal products proved here, the two nonflat exact ports, the fixed metric on the full belt, and the exact outer collars of R1785 are simultaneously available as physical data for the new boundary problem.

The geometric caps of R1781 used near-convex polar supports. In the present placement the final saddle disks can extend above the terminal belt's upper tangent planes. Their mutual tube separation is proved above, but the old convex-hull cap argument does not apply unchanged. One must construct the intervening annuli, verify their full common metric and their own global normal map, and recompute both the whole initial diameter and the whole-image discrepancy. This is the precise remaining work.

The companion evaluator [four_turn_rim.py](../scripts/r1789/four_turn_rim.py) returns the R1777 position, both unit first derivatives and the two radial second jets in the original uniform material angle. Its cutoff quadrature is a numerical implementation of the stated formula. The normal-product proof above is analytic and does not depend on this evaluator.

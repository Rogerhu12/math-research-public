# R1578. Changing a whole closed mirror sphere while preserving a specified first angular bend

**Status: proved** for the inverse construction, its nonrigid first field, strict support on the explicit base and the quantitative initial tube specified below. The fixed-metric finite continuations in the accompanying record did not produce the requested film.

## Exact inverse on the full material sphere

Fix an integer $m\ge2$. Use the material unit sphere with signed axial coordinate $x$, longitude $q$ and $-1\le x\le1$. Consider
$$
 X(x,q)=(r(x)e_r(q),Hx),\qquad H>0,\qquad
 r(x)=\sqrt{1-x^2}\,R(x).
$$
Here $e_r=(\cos q,\sin q)$ and $e_q=(-\sin q,\cos q)$. A smooth positive even $R$ gives a smooth embedded sphere, including its two genuine poles: the horizontal Cartesian coordinates of the unit sphere are multiplied by the smooth positive factor $R(x)$. The example below is analytic. Both signs of $x$ are included.

Take the horizontal and vertical parts of a material field to be
$$
 Y_h=Ae_r\cos(mq)-(A/m)e_q\sin(mq),\qquad Y_z=f\cos(mq).
$$
The $qq$ first strain vanishes identically. The $xx$ and $xq$ equations reduce to
$$
 H f_x=-r_x A_x,\qquad m^2 H f=-rA_x-(m^2-1)r_x A .
$$
Differentiating the second equation gives the necessary and sufficient scalar equation $rA_{xx}+(m^2-1)r_{xx}A=0$, with $f$ reconstructed by the second displayed formula.

Set $x=\tanh\xi$, $r=\operatorname{sech}\xi\,R$ and $A=\operatorname{sech}\xi\,W$. Dots below mean $d/d\xi$. The equation is
$$
 \ddot W/W+(m^2-1)\ddot R/R=m^2.                                           \tag{1}
$$
Let $b=\dot R/R$, $\ell=\dot W/W$, $w=\ell+(m^2-1)b$. Equation (1) becomes $\dot w+\ell^2+(m^2-1)b^2=m^2$. Completing the square gives
$$
 b=\frac{w}{m^2}+\operatorname{sgn}(\xi)
       \sqrt{\frac{m^2-\dot w-w^2/m^2}{m^2(m^2-1)}},
 \qquad \ell=w-(m^2-1)b .                                                    \tag{2}
$$
This supplies a freely changeable meridian while preserving an exact whole first kernel. More explicitly let
$$
 w=xT(x^2),\quad T(0)=m^2,\quad T(1)=-m,\qquad
 B(y)=\frac{m^2-(1-y)(T+2yT')-yT^2/m^2}{y},\quad y=x^2 .
$$
Take $T$ smooth on $[0,1]$ and require $B>0$ including the removable left endpoint. Then $B(1)=m^2-1$ and $b=x[T/m^2+\sqrt{B/(m^2(m^2-1))}]$. The square bracket vanishes at $y=1$. Consequently $b/(1-x^2)$ and $(\ell+mx)/(1-x^2)$ extend as smooth odd functions of $x$. Define $R(0)=J(0)=1$ by integrating these functions as $\partial_x\log R$ and $\partial_x\log J$, respectively. Thus $R,J$ are positive, smooth and even. The positive solution $W=(1-x^2)^{m/2}J$ has the logarithmic derivative $\ell$. In physical variables the complete field is
$$
 A=(1-x^2)^{(m+1)/2}J,\qquad
 f=\frac{x(m^2-T)}{m^2 H}\,(1-x^2)^{m/2}RJ .                               \tag{3}
$$
The horizontal Cartesian harmonics have orders $m-1$ and $m+1$, and the vertical harmonic has order $m$. Multiples of $(\sqrt{1-x^2})^k e^{ikq}$ by smooth axial factors are regular polar Cartesian functions. For order $m-1$ the extra factor is $1-x^2$. This proves full first-field regularity. Its horizontal part is even under the material equatorial mirror and its vertical part odd. At the waist the radial velocity is $\cos(mq)$, which no ambient infinitesimal rigid motion induces on this centered horizontal circle for $m\ge2$. The scalar field in R1574 is
$$
 X\cdot Y=RJ(1-x^2)^{m/2}\{1-x^2+x^2(m^2-T)/m^2\}\cos(mq).
$$
This formula has no dependence on $H$. The sine phase follows from the same rotation of the material and spatial axial coordinates.

## A specific positive-support input

Choose $T=m^2-m(m+1)y$. Then
$$
 B=(m+1)[3m-my-(m+1)y^2]>0 .
$$
For $m=2$ let $d=\sqrt{6-2y-3y^2}$ and $E=[3+(3y+5)/(1+d)]/2$. Rationalizing (2) gives $\partial_x\log R=xE(y)$, hence $R=\exp(\tfrac12\int_0^y E(v)\,dv)$. Since $d\ge1$, $E\le7/2$ and
$$
 r-xr_x=\frac{r}{1-x^2}\,[1-y(1-y)E]\ \ge\ \frac{r}{8(1-x^2)}
$$
away from the poles. The support of the radial position against the outward normal is strictly positive there and equals $H>0$ at either pole. The surface is nonconvex: $r_{xx}(0)=E(0)-1>0$ gives negative meridional curvature at the waist, and the positive circular curvature is nonzero. Both principal curvatures are positive at a pole. For example the formulas below give the pole limit $H/R(1)^2$ for each.

## The normal tube for the physical height selected by the finite runs

Both independent runs described in the [original records](../notes/2026-12-10-r1578-free-mirror-original-budgets.md) selected the exactly representable height $H=7/2$ of this base. Put $u=\arcsin x$, $h=-x+(1-y)xE$, $v^2=R^2h^2+H^2(1-y)$. The two curvatures in absolute value, the support and the diameter come from
$$
 k_1=-HR[xh+(1-y)(xEh+h_x)]/v^3,\qquad k_2=H/(Rv),
$$
$$
 P=HR[1-x(1-y)xE]/v,\qquad D_0=2\max_y\sqrt{R^2(1-y)+H^2y}.
$$
Indeed the meridional derivative with respect to $u$ is $(Rh,H\sqrt{1-y})$, so the first formula is the usual signed plane curvature and the second the circular curvature. Antipodal directions and even $R$ give the diameter. All formulas extend through the pole.

The [integer enclosure](../scripts/r1578/directed.py) verifies every interval in $0\le y\le1$ including both endpoints. It uses intervals with integer endpoints in units of $10^{-25}$, outward division, integer square roots and exact extrema for squares. For the integral of $E/2$ it accumulates a rectangle enclosure cell by cell. On $[0,2]$ its exponential uses terms through order 64 with one additional positive grid unit bounding the tail. In fact the latter is at most $2^{66}/65!<10^{-25}$. All denominators and radicands are checked. The independent 1024 and 4096 cell budgets both completed. The finer rational certificate yields
$$
 D_0<7.006,\qquad \max |k_i|<2.129,\qquad \min P>.8147 .
$$
For each $|v_0|\le.469$ the normal parallel at offset $v_0$ has positive meridional height derivative on the open meridian and positive circular radius. These derivatives and radii are those of the original multiplied by factors $1\pm v_0 k_i$, which are positive. The pole heights remain in the correct order since $H>.469$. Thus every parallel is a closed embedded sphere, regular at the poles by its nonsingular parallel differential. Its outward normal velocity is one. A compact embedded level therefore has a neighborhood of strictly nested levels; transitivity along the connected compact offset interval gives disjoint levels throughout. This proves reach at least $.469$ on the selected initial body, hence greater than $.0669D_0$. The certificate does not reach the target $.1D_0$.

Every candidate satisfying the hypotheses of (2) has an exact first bend before solving a finite metric equation. Small $C^1$ perturbations of $T$ with both endpoint values fixed preserve $B>0$: the only divided difference of the perturbation is bounded uniformly by its first derivative, and the remaining terms are continuous in $T,T'$. The finite polynomial family in the accompanying source checks positivity on its sampled physical words independently. A common nonconstant family at one frozen metric and the whole-body displacement and reach throughout it remain to be shown.

## Two changed complete inputs with the target initial reach

For the two actually selected physical words use the binary values printed in the original outputs (their SHA256 identities are in the accompanying record). Their polynomial is
$$
 T(y)=4-6y+y(1-y)[a+b(2y-1)+c(8y^2-8y+1)] .
$$

| Seed | $a$ | $b$ | $c$ | $H$ |
|---|---:|---:|---:|---:|
| 41 | -17.574172992704305 | 10.994447097967452 | -5.314440764617785 | 3.3492632711182533 |
| 73 | -12.82976319306335 | 9.790496542150366 | -3.5993149714178405 | 3.5583946959304833 |

Here is the directed extension needed for these actual non-base shapes. Construct $B$ from its polynomial identity above over exact dyadic rationals. Write $t=(T+2)/(1-y)$, $u=(B-3)/(1-y)$ and $d=\sqrt{B/12}$. Polynomial division is exact, including both endpoint remainders. Rationalizing (2) gives $\partial_x\log R=xE$ with $E=t/4+u/[12(d+1/2)]$. Consequently the preceding curvature, support and diameter formulas apply with this $E$ and its actual derivative. The [selected-word verifier](../scripts/r1578/selected.py) encloses the exact polynomial and its derivative by the mean-value theorem on each interval, accumulates signed integrals for $\log R$, and checks $B>0$ on all cells. Its exponential applies the preceding enclosure to absolute values divided by eight, then squares three times and uses an inverse for negative inputs. Both 1024 and 4096 cells cover the complete interval for both words.

| Seed | Upper $D_0$ | Upper $\max_i\lvert k_i\rvert$ | Lower $P$ | Lower $B$ | Upper $D_0\max_i\lvert k_i\rvert$ | Whole initial reach |
|---|---:|---:|---:|---:|---:|---:|
| 41 | 6.699 | 1.258 | .899 | 2.773 | 8.424 | at least .794 |
| 73 | 7.118 | 1.064 | .903 | 2.999 | 7.570 | at least .939 |

The last column follows from the embedded-normal-parallel argument above: the proposed radii are smaller than $H$ and their products with the curvature upper bounds are below one. Thus each selected input has a smooth global nonrigid first field and initial reach strictly larger than one tenth of its own initial diameter. The numbers concern the entire initial body of the corresponding word. Neither its later reach nor a nonzero fixed-metric time interval is established by the finite scalar solves.

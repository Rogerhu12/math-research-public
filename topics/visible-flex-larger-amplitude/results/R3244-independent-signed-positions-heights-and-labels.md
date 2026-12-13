# R3244. Independent signed positions, heights and material labels on one thick motion

Use the unscaled $P$ of R3116, $X=F_0$ and $g_*=X^*e$. Work over $[0,1/16]$ with continuous coefficient functions of physical time, zero at time zero and off this interval. Each coefficient is constant in the spatial variables.

* Take any signed combination $U$ of the fourteen original R3144 Cartesian words and the sixteen R3200 words including the two extra trials at knot 19. Let $r$ denote the sum of absolute coefficients.
* Independently take a signed combination $h$ of the fourteen **unscaled** R3188 material heights. Let $s$ denote the sum of absolute coefficients.
* Use a third independent list of coefficients to combine the fourteen R3188 projected tangent words $V$ along $X$. Let $w$ be the sum of their absolute values.

All these lists refer to the binary vectors before amplitude selection, with the exact spline interpretation of R3140 and R3212. Form $A=P+U$. Use the R3208 implicit height construction over **this** $A$, followed by the inverse label change associated to $V$. The sufficient region of coefficients at each time is
$$
 0\le r\le1,\qquad 0\le s\le1.9-.4r,\qquad 0\le w\le2.5 .       \tag{1}
$$
All such choices give motions continuous in spatial $C^2$, with the original endpoints of $P$, reach $>.330655>D_0/10$ and the same two displacement witnesses. In particular the same data allow the scalar part to be extrapolated to $1.9$ when $U=0$, and to $1.5$ even with a full Cartesian word. The permission for the label is independent of these choices. We give a polynomial test for the combined metric below.

## The Cartesian stage

Every estimate by a norm in R3216 applies unchanged to signs. Using the Euclidean position norm and the $a_0=F^*e$ metric for derivatives, the size, differential and covariant Hessian of $U$ are bounded by $r$ times $113\cdot10^{-9},3565\cdot10^{-9},929000\cdot10^{-9}$, respectively. The projected derivative bound uses $848\cdot10^{-9}r$. Thus the metric $a=A^*e$ has relative Gram error below $e=1.7\cdot10^{-6}$ on $g_*$ by the R3216 projected formula, including the original exterior band.

On either chart let $k_0$ be the respective $P$ cap, $3.019402$ on the shoulder or $3.022825$ on the disk. For $B=3565\cdot10^{-9}r$, $C=.000929r$, $m=.99999999$, the R3124 estimate is
$$
 \frac{k_0+(C+6.4B/(m-B))/m^2}{(1-B/m)^2}
 \le k_0+1.00004(C+13B) \le k_0+.000976r .
$$
For the middle inequality use $1/(m-B)^2$ as coefficient of $C$ and $6.4/(m-B)^3+k_0(2m-B)/(m-B)^2$ as coefficient of $B$ after subtracting $k_0$. The R3216 support argument applies before adding the height.

## The scalar transfer and the two distinct curvature budgets

Relative to $a_0$ one has
$$
 \|d(A-F)\|<1.45\cdot10^{-5}=z,\qquad
 \|\nabla^2_{a_0}(A-F)\|<.005329 .
$$
Indeed these follow by adding the Cartesian costs to the R3212 bounds $1.09\cdot10^{-5}$ and $.0044$. In the R3212 transfer of a scalar derivative from the flat frame the factors $1.00002$ and $1.00004$ therefore still suffice, since $(1-z)^{-1}$ and $(1-z)^{-2}$ lie below them. For the connection cost, project the covariant Hessian of $A$ onto the tangent plane of $A$. The part from $F$ is a multiple of the old normal with magnitude at most $3.025$ on $a_0$-unit directions, and its projected fraction is at most $z/(1-z)$. Thus
$$
 \frac{.005329+3.025z/(1-z)}{(1-z)^3}<.0054
$$
suffices after unit conversion. In particular each old scalar slope bound $d$ in R3212 (1) still works, and each scalar Hessian bound $B_h$ there need only be increased by $.0008d$.

With $K=3.025$, $H=10^{-7}$, averaging radius $2H$ and $m_0=1-3KH$, use the same neighborhood lists as R3212. Indeed the lower stretch is still at least $.22(1-z)$, giving a flat length below $10^{-6}$ for the projected segments. Take separate maxima of $d,B_h$ over these lists. The transfer therefore raises the old unscaled charge
$$
 J=\frac{B_h+3.25K d}{m_0}
$$
by at most $.0008d/m_0$. On the shoulder, the full R3220 bounds $B_h\le.00237$, $d\le1.0001\cdot10^{-5}$ yield an increased charge below $.00247$.

There is a stronger price on the disk even at the join. In R3220 the comparison for all fourteen full-strength arrays, after restoring knot 22, is below $3.022918$ when using the old test expression. Every disk center in that test has the same cap $3.022825$. In particular $J<3.022918-3.022825=.000093$ there, because the center term is at least $3.022825$ and all the other reserves are nonnegative. The old neighborhood maxima already include the neighboring shoulder where necessary. The increased disk charge is thus below $.000094$.

For arbitrary signed heights the local charges add with absolute coefficients, by the triangle inequality and the separate maxima over the same neighbors. The global scalar size is at most $1.9\cdot5.16\cdot10^{-8}<H$, the slope is below $2\cdot10^{-5}$ and the Hessian is below $.01$. The analogous global label bounds are $|V|<10^{-7}$ and $\|dV\|_{g_*}<8.1\cdot10^{-6}$. These are the R3220 full-size bounds multiplied by the independent limits of (1).

In R3208 (4) the enlarged slope still permits $\epsilon=2.1\cdot10^{-9}$ and $\delta=2.1\cdot10^{-16}$ by direct substitution with the above $H,m_0$. The normal changes by at most $(2\cdot10^{-5}+\epsilon)/(1-\epsilon)<.000021$ from that of $A$, by bounding the tangent of their angle. For $k=k_0+.000976r$ and $J_*$ the increased charge bound for the relevant chart, the curvature of the implicit level is bounded by
$$
 \frac{k/(1-kH)+sJ_*}{1-\epsilon}<3.02411 .
$$
Indeed $k/(1-kH)<k+.00000092$ and on the shoulder $.000976r+.00247(1.9-.4r)$ is decreasing in $r$. On the disk use $.000976+.000094\cdot1.9$. The whole position change from $P$ is below $.000001$ and the additional normal change is below $.00003$, using the Cartesian normal comparison of R3216. The R3116 weighted support loss at $.3308$ remains below $.11476$ even with the additional $.000001+.00003(1.99+2\cdot.3308)$. This proves the geometry claim by the same two-sided offsets and R3208 regular parameter construction. The final relabeling preserves the images.

## A degree-thirty-one metric test with a quadratic normalization error

Use $g_*$-orthonormal directions. Write $Z=a-I$ and
$$
 T_A(\xi,\xi)=(dA e_1\times dA e_2)\cdot \partial^2_{\xi\xi} A
$$
for the oriented triple product with an oriented orthonormal basis. The second derivative can be taken with any reference connection. Take $p$ in ppb to be an upper bound on $10^9$ times the absolute value of
$$
 Z(\xi,\xi)-2dX\xi\cdot dV\xi -2h(1-\tfrac12\operatorname{tr}Z)T_A(\xi,\xi)
             + |dh\xi|^2-|dV\xi|^2                             \tag{2}
$$
over every time, material label and unit direction. The entire relative Gram error of the resulting motion is bounded in ppb by
$$
                   \frac{p+.00066}{.99998}.                     \tag{3}
$$
In particular $p\le.00933$ ppb would suffice for the $.01$ ppb goal. The test is sufficient and the small premise is open.

To prove (3), let $b_A$ be the oriented second form, $u=\tfrac12\operatorname{tr}Z$ and $v=\sqrt{\det(I+Z)}$. Then $T_A=v b_A$. With $\lambda_i$ the eigenvalues of $Z$,
$$
 0\le 1+u-v=\frac{(\lambda_1-\lambda_2)^2}{4(1+u+v)}
 \le\frac{e^2}{2(1-e)}.
$$
It follows that $|1-(1-u)v|\le e^2+(1+e)e^2/(2(1-e))<1.51e^2$. The error in (2) from replacing the true second form therefore costs less than $2HK(1+e)\,1.51e^2<3\cdot10^{-18}$ before conversion to ppb. The remaining height-square term costs at most $H^2 K^2(1+e)$. With the enlarged slope the R3208 derivative bound permits $\gamma=2.2\cdot10^{-9}$ and the corresponding squared-speed error is less than $9\cdot10^{-14}$ even using $1+e$. Use $4.7\cdot10^{-13}$ for the label projection including approximation as in R3220. The denominator is at least $(1-8.1\cdot10^{-6})^2-4.7\cdot10^{-13}>.99998$. Adding the charges proves (3).

For field coefficients affine on each old clock interval the degree of $A$ is at most six, so $T_A$ has degree at most eighteen and $Z$ at most twelve. Thus (2) has degree at most 31 on each such interval. Without the trace multiplier the test has degree at most nineteen. Then $|1-v|\le e$ costs $2HK(1+e)e$ and the numerator of (3) may be replaced by $p+.0017$ for that version. All endpoint coefficients must be shared by the adjacent intervals. The optimum may use independent signed degrees of freedom in the three lists subject to (1). No assumption of small mixed terms between these lists enters either comparison.

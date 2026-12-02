# R9021：整赤道精确Gauss的实际闭族与独立一ppm长度障碍

**已证明，适用范围分别列明。** 在固定53d目标下，d990是明确的全时闭C²嵌入：它在整条赤道精确实现目标Gaussian曲率并保可见材料及正图像运动；同一赤道曲线的严格长度缺口又排除该场及保同一曲线像的任何重参数后继满足1ppm度量门。二阶曲率兼容不替代第一基本形式方程。此处没有给d990自己的reach下界。

## 一、具体等Gauss构造及自身闭几何

# One explicit closed family with the exact fixed-metric Gauss curvature on the whole equator

On the 38f43166 closed space-time family, the whole equatorial tangential second form is separated from zero. This permits an explicit new physical position with **exact prescribed Gaussian curvature on the complete material equator, at every time**. The new position retains a verified global $C^2$ embedding, visible material displacement and strictly positive endpoint image distance. The fixed first fundamental form remains an unsolved global constraint.

## Definition and exact identity

Let $q$ be the continuous signed-direction normalized meridian arclength, with common equator $q_*=1/2$, and let $u$ be body longitude. In one actual curved radial coordinate $x$ on the equator, write $V=X_x$, $U=X_u$, $n=V\times U$, $S=|n|^2$, $L=n\cdot X_{xx}$, $M=n\cdot X_{xu}$ and $H=n\cdot X_{uu}$. Define $q_x^2=|dX_{\rm bare}/dx|^2/L_{\rm bare}^2$ using the original bare meridian speed and its full true length; this is the derivative of the actual global material coordinate, not the deformed surface speed. With $K_g$ from the frozen 53d metric at the equator let
\[
 A=K_g S^2-(LH-M^2),\qquad P(u)=\frac{nA}{S H q_x^2}.
\]
The numerator and denominator are trigonometric polynomials. The 38f all-angle directed receipt gives $13.13048<S<13.45679$, $2.68450<|H|<12.69418$ and $|A|<.316473$. The same three central rows at every Bernstein slot make the physical equatorial two-jet time independent in the co-rotating frame. Reversing the meridian orientation reverses both $n$ and $H$ and leaves $P$ invariant.

Choose $w=1/512$, $s=q-q_*$ and
\[
 f(q)=\tfrac12 s^2(1-s^2/w^2)_+^3,\qquad
 Y_t=X_t+f(q) R_h P(u_{\rm mat}-h),\qquad h=\pi t/3,
\]
on the single untrimmed waist coordinate and use the original physical position elsewhere. The support lies strictly in the interior of the two joined curved charts. The added function and its two derivatives vanish on both edges of support. At the seam $f=f'=0$, $f''=1$, so the entire position and first jet, the mixed second derivative and the angular second derivative agree with those of $X_t$. Only the radial second derivative changes by $q_x^2 R_hP$. Consequently the new second-form numerator satisfies
\[
 (L+q_x^2 n\cdot P)H-M^2=LH-M^2+A=K_g S^2.
\]
Thus $K(Y_t)=K_g$ on every longitude of the equator at every time. Both $q$-side limits are the same explicit $C^2$ section of the global meridian coordinate. This exact identity is independent of the grid or floating-point profile evaluation.

## Global geometry for this exact position

Each Cartesian equatorial jet has angular degree at most $d=76$. Bounds for $n,A,SH$ and the classical trigonometric Bernstein derivative inequality give
\[
 \|P\|_\infty\le \sup q_x^{-2}\frac{\sqrt{S_{\max}}\,\max |A|}{S_{\min}\min|H|}=P_0,
 \qquad
 \|P'\|_\infty\le dP_0\left(10+7\frac{S_{\max}\max|H|}{S_{\min}\min|H|}\right).
\]
The three relevant polynomial degree bounds are $2d$ for $n$, $8d$ for $A$ and $7d$ for $SH$. Applying the scalar derivative inequality to every fixed projection yields the Euclidean vector bound for $n'$. Directed meridian quadrature gives $q_x^{-2}<1.727567022$. Rational calculations give $P_0<.056897945$ and $\|P'\|_\infty<189.935390$.

Since $|f|\le w^2/2$ and $|f'|\le4w$, the whole-family additional position norm is below $.000000108525$ and the additional intrinsic derivative norm relative to the previously certified R436 background is below $.000505994$. Combining these with the actual 38f bounds yields total intrinsic perturbation below $.086852266$. The same short-chord projection and long-chord perturbation arguments as for the 38f parent prove embeddedness for all time. The exact zero equatorial trace preserves all six material witness positions. The static marking centers lie outside this support, and the endpoint image witness remains strictly separated. Specifically,
\[
 D<3.695445363,\qquad \delta_{\rm mat}/D>.05012116644,\qquad
 \delta_E>0,
\]
with endpoint image-witness distance greater than $.15772848767$. These conclusions concern the specified exact analytic position. No lower reach bound for it has been derived.

The independent numerical spatial observer evaluates both trigonometric polynomial parts of $P$, their first and second angular derivatives and the quotient rule in Cartesian coordinates, then includes all six spatial jets of $fP$. A disjoint 777-angle seam check had error below $10^{-9}$. On the nine retained material times and eleven complete spatial grids the full Gram peak was **1641.40648968 ppm**, the largest absolute principal curvature was **2.675261725** and the largest absolute Gauss difference anywhere was **.23279081593**. The parent full-grid peak discrepancy .23279365491 and its negligible reduction locate the remaining mismatch away from the now exact equator.



## 二、同一几何赤道的度量长度障碍

# The existing equatorial curve is too short for one ppm in the fixed 53d metric

On 38f43166 the entire material equator has the same geometric image in its co-rotating frame at every time. The exact d990fc2e Gaussian correction vanishes there together with its first jet. Thus both physical families have exactly the same equatorial trace and speed. The fixed 53d target is rotational, with constant longitudinal component $G_g$ on this circle. Its prescribed length is $L_g=2\pi\sqrt{G_g}$.

For the true physical trace $C(u)$, define $G_X=|C'(u)|^2$ with the original material label. The independent directed consumer encloses the actual spatial jets throughout the Bernstein time hull and uses exact full-period trigonometric quadrature. With 762 full-circle ordinates and the exact threefold reduction, it gives
\[
 2.20701030216<G_g<2.20701118077,\qquad
 -6.466545\cdot10^{-6}
 < \frac{1}{2\pi}\int_0^{2\pi}\!G_X/G_g\,du-1
 < -5.70837318\cdot10^{-6}.
\]
At the marked body longitudes $0$ and $\pi/3$, the signed relative metric discrepancy is below −16.49192760 ppm and −21.50006092 ppm respectively. Because $G_X$ is the squared tangent speed of the trace, changes of any transverse first or second derivative that leave this parametrized trace fixed cannot restore the one-ppm target.

There is a stronger obstruction for **every reparametrization of the same geometric equator**. Cauchy–Schwarz on the full material period gives
\[
 \frac{L(C)}{L_g}
 =\frac1{2\pi}\int_0^{2\pi}\sqrt{G_X/G_g}\,du
 \le\sqrt{\frac1{2\pi}\int_0^{2\pi}G_X/G_g\,du}
 < .999997145810.
\]
A $C^1$ circle diffeomorphism of degree $+1$ or $-1$ preserves the geometric length by change of variables. If its reparametrized metric met the topic's full relative spectral Gram bound $10^{-6}$, testing the longitudinal coordinate ray would give $G_{\rm new}/G_g\ge 1-10^{-6}$ everywhere. Integration forces $L(C)/L_g\ge\sqrt{1-10^{-6}}>.9999994999998$, contradicting the directed upper bound. The contradiction applies on every time slice. It excludes retaining the same equatorial geometric curve while changing only its longitude parameter or off-equator geometry; it leaves ambient changes to that curve available. Such changes can use the strictly positive margin in the material displacement proof.

The finite quadrature computes the mean of $G_X$, a trigonometric polynomial of degree at most twice the largest Cartesian frequency of the aggregate. It does not assume that the speed itself is a finite polynomial. The displayed length bound follows from the exact Cauchy–Schwarz inequality, independent of any square-root quadrature.



## 输入、源与再生

[明确d990定义和自身几何note](../notes/2026-12-02-fdae-fixed-exact-equatorial-gauss-patch.md)给w=1/512的有理定义、前置38f两张有向记录、源及命令；[独立长度证note](../notes/2026-12-02-fdae-fixed-equator-length-obstruction.md)给全时间真实曲线的精确三角均值消费者和实际输入身份。两者均从[R9020](R9020-equatorial-trace-kernel-and-uniform-gauss-bound.md)的具体38f再生，不改变目标度量。所有有向界覆盖完整实际时间控制包；所列九时十一网数值仍只作观察。

解除这个限制需要实际改变赤道曲线像。后续采用真实尺度与弧长/横向坐标更新，并重新计入原材料证点的移动；这没有把现有严格长度排除结果改成一般不存在结论。

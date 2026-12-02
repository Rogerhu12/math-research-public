# R935. Complete null geodesics and the time dependence of a closed sphere's second form

For a symmetric Codazzi tensor on a closed sphere, a dense open set of rank-one points is incompatible with rank at most one everywhere. This yields a restriction on the time representation in the [fixed-material mean-curvature equation](R940B11-one-mean-curvature-field-on-the-fixed-material-sphere-and-recovery-of-the-full-position.md). A separate integral applies to one temporal Fourier harmonic of its second form on a strictly star-shaped reference. The hypotheses here concern second forms or signed mean curvatures in fixed material coordinates. The [single Cartesian harmonic theorem](R940B-one-temporal-Fourier-harmonic-on-a-closed-isometric-surface.md) concerns position maps.

## Complete null leaves on the sphere

Let $g$ be a $C^2$ metric on $S^2$ and let $B$ be a $C^1$ symmetric Codazzi tensor. If $\det_g B=0$ everywhere, its nonzero set $U$ cannot be dense. In particular, if $B$ is real analytic in a connected real analytic atlas, it vanishes identically.

On $U$, write $B=\lambda e^\flat\otimes e^\flat$, where $e$ is a local unit eigenvector, $\lambda=\operatorname{tr}_g B\ne0$, and $v$ is a perpendicular unit vector. The eigenline and null line are $C^1$. Raising an index and comparing $(\nabla_v B)e$ with $(\nabla_e B)v$ gives
\[
 \nabla_v v=0,\qquad v\lambda=-\lambda\langle\nabla_e v,e\rangle .
\]
The null curves are intrinsic unit-speed geodesics. Fix one and orient the eigenframe along each compact subarc. The perpendicular direction $e$ is parallel there. A family of nearby null geodesics, formed by varying the starting point along a transverse arc initially tangent to $e$, has perpendicular Jacobi amplitude $J$. Starting with $J(0)=1$ it satisfies
\[
 J'=\langle\nabla_e v,e\rangle J,\qquad
 J''+K_gJ=0,\qquad \lambda J=\lambda(0).
\]
The first equation follows by commuting the two variation derivatives, and the second is the transverse Jacobi equation. One local variation can be propagated along any compact subarc remaining in $U$ by smooth dependence of the geodesic equation on its initial conditions; $C^1$ dependence suffices. This local calculation also occurs in the [increasing-radius clamped annulus argument, R827](../../visible-flex-larger-amplitude/results/R827-clamped-rank-one-Codazzi-rigidity-and-finite-tilt-determinant-cost.md).

On a finite maximal time interval for the null curve in $U$, the full material geodesic continues to its endpoint by compactness. Its Jacobi solution stays bounded there by the linear equation with continuous bounded curvature. Consequently $|\lambda|\ge|\lambda(0)|/\sup|J|>0$, so the endpoint also belongs to $U$. A zero of $J$ would instead force $|\lambda|$ to diverge, contrary to boundedness. The null eigenline extends locally through the endpoint and its unit integral curve is the same extended geodesic. This contradicts finite maximal time. Thus every regular null leaf is a complete geodesic, contained in $U$ for all real arclength. Regular leaves, including different passages of a single leaf, cannot meet transversely because they have the same unique null line at every common point.

Suppose now that $U$ is dense. Take the closure of the graph of its null directions in the projective unit tangent bundle of $S^2$. The closure projects onto the whole sphere by compactness of this bundle. Each fiber consists of one direction. Indeed if two distinct limiting lines occurred at $p$, the unit geodesics in these directions would intersect transversely at $p$. Choose small arcs through the crossing. Every sufficiently close pair of geodesic arcs in the $C^1$ topology must intersect transversely inside a common coordinate disk, by persistence of a transverse intersection of two curves. Approximate each initial point and direction by regular null data and use continuous dependence of the short arcs. Both approximating arcs remain regular throughout by completeness of their null leaves. Their transverse intersection is impossible even if they lie on the same global leaf. Therefore the closed graph projects continuously and bijectively from a compact space onto $S^2$. Its inverse gives a continuous line subbundle of $TS^2$. The two unit orientations of this line constitute a two-sheeted covering, which splits over the simply connected sphere. Choosing an orientation would give a continuous nowhere-zero tangent vector field on $S^2$, contrary to Euler characteristic two.

Real analyticity is used solely to infer that the nonzero set of a nonzero tensor is dense. A smooth tensor with a nonempty open zero set is outside that implication. For example a sphere metric containing an open flat cylindrical band $ds^2+d\phi^2$ admits $f(s)\,ds^2$ extended by zero for any smooth $f$ compactly supported in the band. This tensor is Codazzi, and its nonzero null leaves are disjoint closed geodesics wholly inside the band.

## Polynomial dependence on time

Let $g$ be a fixed metric on a closed sphere. Suppose that on an open time interval the oriented second forms of isometric immersions satisfy
\[
 B(t)=B_0+tB_1+\cdots+t^d B_d
\]
with spatially real analytic coefficient tensors. By the fixed linear Codazzi equations every coefficient is Codazzi. The determinant equation $\det_g B(t)=K_g$ is a pointwise polynomial identity, so for $d>0$ its coefficient of $t^{2d}$ gives $\det_g B_d=0$. The preceding theorem implies $B_d=0$. Descending over $d$ makes the second form constant. The fundamental theorem on the connected simply connected material gives congruent immersions, up to their ambient poses.

It suffices to assume a spatially real analytic metric and a finite polynomial of smooth, spatially real analytic signed mean-curvature coefficients $H_j$. Each coefficient satisfies the linear conformal-Killing compatibility, since the original family does at every time. On the sphere the fixed linear Codazzi solution is unique for a prescribed trace: a homogeneous trace-free solution is a holomorphic quadratic differential and is zero. Thus $B_j=H_jg+\mathcal L_gH_j$ and the full second form has the same polynomial representation. The elliptic system for the trace-free part has analytic coefficients and analytic right-hand side, so each $B_j$ is spatially analytic. Equivalently, one can assume this analyticity of the second forms from the outset. A finite polynomial approximation with increasing degree is a different hypothesis. This theorem provides no numerical residual floor for a fixed degree.

## One harmonic of the second form at a strictly star-shaped pose

Let a smooth isometric family on a connected closed oriented surface have second forms
\[
 B(t)=B_*+A\cos t+C\sin t
\]
on an open interval. Suppose at one phase that its reference pose $X$ has a strictly signed support function $(X-a)\cdot n$ for one $a\in\mathbb R^3$. Shift the phase to zero by rotating the coefficients $A,C$. Then every pair of its immersions is congruent. This statement needs no spatial analyticity.

The time-independent Gauss equation gives, from its second frequency, $\det_g A=\det_g C$ and $\operatorname{cof}_g A:C=0$. These common determinants are nonpositive. If $A$ were definite at a point, a real change of orthonormal coordinates followed by rescaling sends its matrix to $I$ or $-I$. The mixed-determinant identity would then give zero trace for the transformed $C$, forcing $\det C\le0$ at the same point, a contradiction.

At the chosen phase let $\zeta$ be the actual infinitesimal rotation field so that $\partial_t dX=\zeta\times dX$. It is obtained from the time derivative of the unique rotation carrying the reference oriented tangent map and unit normal to the new ones. Commuting spatial derivatives gives $d\zeta\wedge_\times dX=0$, where the wedge uses the ambient cross product. Expanding this equation on an oriented orthonormal tangent frame shows that both angular derivatives of $\zeta$ are tangent. Differentiating the normal second form gives, up to its global normal sign convention,
\[
 B'(0)_{ij}=n\cdot(\partial_i\zeta\times X_j).
\]
Thus the determinant of $d\zeta$ as a tangent endomorphism is $\det_g B'(0)=\det_g C$. The identification differs by a tangent quarter-turn and possibly a global sign, both of determinant one in dimension two. For the scalar one-form $(X-a)\cdot(\zeta\times d\zeta)$ the terms differentiated on $X$ cancel by $d\zeta\wedge_\times dX=0$. Stokes' theorem therefore gives
\[
 0=2\int_M (X-a)\cdot n\,\det_g C\,dA_g .
\]
Strict support sign, continuity and $\det_g C\le0$ force $\det_g C=\det_g A=0$ everywhere. The mixed determinant already vanishes, so every real combination of $A,C$ has rank at most one. This applies to the difference of the second forms at each pair of phases. The [compact rank-one difference theorem in R940B11](R940B11-one-mean-curvature-field-on-the-fixed-material-sphere-and-recovery-of-the-full-position.md) now proves congruence.

On a sphere, uniqueness and linearity of $\mathcal L_g$ transfer this conclusion to one harmonic of $H(t)$ as well. A signed mean curvature with time numerator of degree at most two and a common strictly positive scalar quadratic denominator on the entire real line also reduces to this case. An affine change of time normalizes the denominator to $1+t^2$. Its scalar basis is $1,(1-t^2)/(1+t^2),2t/(1+t^2)$, the latter two functions being one cosine and sine after reparametrization. A spatially varying denominator, higher temporal harmonics, a general rational time dependence or a smooth unrestricted family has different equations.

On an axially profiled, horizontally stretched sphere one can test the support sign directly before applying this last corollary. For $z=\tanh x$, $\rho=\sqrt{1-z^2}\,V(x)$, the outward support is positive exactly when $1-z\,\partial_x\log V>0$ in the interior (the regular poles have positive support). This follows from $\rho-z\rho_z=V(1-z\,\partial_x\log V)/\sqrt{1-z^2}$ and the gradient of the implicit elliptic level equation. For the octic $V^2=U(t)=b+(1-b)t+a t(1-t)+d t(1-t)(2t-1)$, $t=z^2$, the support numerator is
\[
 U-t(1-t)U'=b+(1-b)t^2+2t^2(1-t)\{a+d(3t-2)\}.
\]
For release by a nonincreasing positive cap density $\gamma$ with running average $M(t)=2\int_{-\infty}^te^{-2(t-y)}\gamma(y)\,dy$, the added term in $1-z\,\partial_x\log V$ is $z^2(M/\gamma-1)\ge0$. Other spatial profile changes must also enter the support test on the actual material used.

For the actual frozen continuous fifth-work ring, the archived static coefficient is $a=3602879701896397/9007199254740992\in(.400,.401)$ and the certified static rectangle has $b>.346$, $b<1$, $0<d<.361$. The former was read verbatim in [the restored material job](https://github.com/Rogerhu12/math-research-public/actions/runs/46925676922/job/143619636414), the latter in [the original simultaneous mode certificate](https://github.com/Rogerhu12/math-research-public/actions/runs/46736333906/job/142961103274). Consequently
\[
 U-t(1-t)U'\ge .346-.322(8/27)>.25,\qquad
 U\le 1+(.401+.361)/4<1.191 .
\]
Here $\max 2t^2(1-t)=8/27$. The two nonzero central profile coefficients of [the frozen secant](https://github.com/Rogerhu12/math-research-public/actions/runs/46900414182/job/143528132126) have total absolute value below $.0021$. Each logarithmic basis function $(1-t)T_i(2t-1)/(1+i)^2$ satisfies
\[
 \left|z\partial_x\frac{(1-t)T_i(2t-1)}{(1+i)^2}\right|
 \le \frac{2t(1-t)(1+2i^2)}{(1+i)^2}\le1
\]
by $|T_i|\le1$, $|T_i'|\le i^2$ on $[-1,1]$. The positive cap density in the archived ring is nonincreasing: its logarithmic derivative is $2[\operatorname{logistic}(2Nt)-\operatorname{logistic}(2N(t+\mathrm{width}))]\le0$ in its own log-radius variable, since the recorded width is positive. Thus on the actual profile $1-z\,\partial_x\log V>.25/1.191-.0021>.20$. Its two-cap reference is strictly star-shaped. The single-harmonic and common positive quadratic-denominator conclusions of this section therefore apply to that material with this initial pose, independently of the finite scalar residuals returned by its Gauss solver.

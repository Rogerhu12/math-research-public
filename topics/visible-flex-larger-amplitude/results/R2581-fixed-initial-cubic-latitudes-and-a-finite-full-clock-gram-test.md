# R2581. A fixed-denominator Cartesian latitude correction with whole-time angular error below binary64 machine epsilon

**Proved on the full R2151 movie.** There is an explicit family of actual positions on the original closed material sphere for which the angular Gram error is short and has magnitude less than $1.65\,10^{-16}$ relative to the original angular metric at every material label and clock. Its time dependence is rational with a single denominator per native time slab that is independent of both material coordinates. The two remaining Gram entries, with their signs, therefore admit a finite polynomial time test. The result supplies a way to compute those two entries. Their refinement to solver tolerance is still open.

Let $Z=L_tF_t$ with the R2160 horizontal pole alignment. Write $u=Z_q$ on a shoulder and $u=Z_q/r$ in a native disk. Let $u_0$ be this vector at time zero, $G_0=|u_0|^2$, $\theta=(|u|^2-G_0)/G_0$. R2159 ensures $G_0>0$ in these regular frames, including the polar limit. R2259 and R2569 give, with $\epsilon=7.400849\,10^{-9}$,
$$
 |\theta|\le 2\epsilon/(1-\epsilon)<1.48018\,10^{-8}.
$$
At each latitude retain the mean of $Z$ and prescribe the physical angular tangent by
$$
 (Y_1)_q=(1-\theta/2)\,Z_q .
$$
The two vertical mirrors make all three means of this tangent zero, so the formula gives a single actual periodic position by centered integration. It is invariant under switching from $Z_q$ to the regular disk frame because $\theta$ is a ratio of the same two squared lengths. At the aligned poles $\theta=O(r^2)$ with its differentiated native expansions. Hence $Y_1-Z$ is $O(r^3)$ horizontally and $O(r^4)$ vertically, with the complete polar two-jet zero. The common transverse jets and the waist reflection pass through the construction as in R2160. Compactness on the native pieces gives strong spatial-$C^2$ time continuity. The initial map remains $F_0$. Direct expansion in each physical angular direction yields
$$
 \frac{|(Y_1)_q|^2}{g_{0,qq}}-1=(1+\theta)(1-\theta/2)^2-1
 =-\tfrac34\theta^2+\tfrac14\theta^3 .
$$
It is nonpositive and its magnitude is below the displayed threshold. At a pole use the normalized limiting frame, in which the residual is zero. For an explicit displacement bound use $Y_1-Z=-\frac12\mathcal I[\theta Z_q]$, R2160's $L_0\le4\cdot57D_0$, and the same alignment and target-length inequalities as in R2569. This gives $\|Y_1-F_t\|_\infty<3.51\,10^{-6}$ on the whole sphere. It retains both quotient displacement witnesses to this accuracy. Immersion, reach and the full metric of this specific changed sphere require transverse derivative estimates.

A second finite expression $P_2=1-\theta/2+3\theta^2/8$ gives angular error $(5/8)\theta^3-(15/64)\theta^4+(9/64)\theta^5$, whose absolute value is below $2.04\,10^{-24}$. More generally the Taylor polynomials of $(1+\theta)^{-1/2}$ converge with their first two scalar derivatives on the compact interval above. The native differentiated pole expansions and the bounded regular-chart derivatives therefore give strong spatial-$C^2$ convergence, uniform in time, to the R2160 angular-exact surface. This convergence concerns one Gram entry.

**Fixed material integrations and a full-clock norming test.** Each component of $Z_q$ has angular Fourier degree at most 57. At a fixed radius express the three components of $|u|^2u$ in frequencies $|m|\le171$. For each $m$ compute once from the initial sphere
$$
 J_m(x,q)=\mathcal I\!\left[\frac{e^{imq}}{G_0(x,q)}
             -\left\langle\frac{e^{imq}}{G_0(x,q)}\right\rangle_q\right].
$$
The physical angular velocity in the regular frame is $(3u-|u|^2u/G_0)/2$. Thus its full primitive, and both transverse derivatives, use only these fixed objects, their corresponding transverse derivatives, and the current finite Fourier coefficients. On disks the final primitive is multiplied by $r$. Subtracting each single-mode mean changes no sum because the complete velocity has zero mean. For verified evaluation, a trigonometric polynomial $B$ approximating $p/G_0$ has the direct certificate $\|p/G_0-B\|_\infty\le\|p-G_0B\|_\infty/\min G_0$. The numerator has finite Fourier support. Differentiating $G_0 B=p$ gives successive checks with the same denominator and the preceding approximation error included. This also applies to the signed small numerator $(|u|^2-G_0)u$.

In a native slab the old physical degree-25 Bernstein word and the 17- and 97-node cardinal corrections have one rational time denominator $D(t)$ independent of space. The common numerator and denominator have degree at most $25+16+96=137$, by using the products of the three individual denominators. The denominators are nonzero on the true intervals as in the R2150/R2259 time evaluation. If $a_t=A(t)/D(t)$ and $b_t=B(t)/D(t)$ are the pole's horizontal derivatives, their numerators are nonzero throughout by R2547. All coordinates of $Z$ have a new common denominator $H=DAB$ and numerator degree at most 411. Its sign can be fixed on each slab. The displayed material integration divides only by the **fixed** $G_0$. Hence $H^3Y_1$ and $H^3dY_1$ are polynomial in time of degree at most 1233. For each material point and each fixed initial unit vector $w$,
$$
 H^6\big(|dY_1w|^2-1\big)
$$
is polynomial of degree at most 2466. The same denominator and degree work on the complete sphere. Suppose exact bounds at $N+1$ Chebyshev–Lobatto time nodes on some subinterval give whole-sphere relative spectral error $e$ there, $N>2466$, and $0<h\le|H|\le k$ on that interval. The trigonometric polynomial norming bound after the cosine substitution gives a whole-time error at most
$$
 (k/h)^6\sec\!\big(2466\pi/(2N)\big)e .
$$
Indeed apply the norming inequality at each fixed material point and direction and then take their supremum. The ratio can be enclosed and tightened by subdivision since $H$ is a nonvanishing scalar polynomial in time. The geometry and initial metric stay fixed in this test.

**Real changes available for the two transverse entries.** A symmetry-compatible angular trial $W$ may also be added through $\Pi_0 W=(I-uu^\top/G_0)W$. If $w=\|W\|/\sqrt{G_0}$ on a regular circle, $\|\Pi_0\|\le1$ whenever $|\theta|<1$, and $u\cdot\Pi_0W=-\theta\,u\cdot W$. The resulting angular error differs from the cubic formula by at most $2|1-\theta/2|\,|\theta|\sqrt{1+\theta}\,w+w^2$. This allows actual directional controls while retaining a quantitative angular budget. Its centered primitive is a real position whenever the mirror parities are enforced, and its full Gram depends quadratically on the controls for a fixed $u$. The two difficult B-section experiments use the actual fixed B reference, compare the original and the updated complete spheres, and separately measure all three remaining numerical entries. The all-time numerical bound above pertains to R2151.

[R2160's original full-sphere tangent normalization](R2160-a-closed-global-angular-normalization-on-the-physical-fine-sphere.md) · [R2259's fixed material Gram certificate](https://github.com/Rogerhu12/math-research-public/actions/runs/48908561029).

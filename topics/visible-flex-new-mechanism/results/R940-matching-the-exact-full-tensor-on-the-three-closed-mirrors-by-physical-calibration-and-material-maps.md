# Matching the full tensor on three closed mirrors by physical calibration and material maps

## The optimum on the mirror network is attained

**Proved.** Under the hypotheses of the [mirror comparison result](./R940-sharp-common-spectrum-on-all-three-mirrors-and-physical-arc-lengths-after-arbitrary-material-changes.md), the infimum there is a minimum, even in the stated spatial $C^2$ class. Consequently, if all twelve lengths are constant in time, there are material diffeomorphisms continuous in spatial $C^2$ with one fixed smooth metric giving **equality of the full two-dimensional tensors** on the whole network $E$ for every time.

### Exact transverse prescription

Use the edge arclength map $\Psi_t$ and the smooth comparison $h$ constructed there. For $G_t=\Psi_t^*g_t$ and each edge let
$$
                      q_t(s)=(G_t)_{\perp\perp}(s)/h_{\perp\perp}(s).
$$
This is positive and $C^1$ along the closed edge. Its endpoint derivatives vanish by the crossing reflections. Its endpoint values lie in $[1-\rho,1+\rho]$ by the tangential comparisons on the two adjacent edges. Take $r_t(s)$ to be a smooth convex interpolation of these two endpoint values, constant near the ends. Choose the interpolation equivariantly. Then
$$
                  w(s)=\tfrac12\log\big(r_t(s)/q_t(s)\big)
$$
is $C^1$, with both its value and derivative zero at both ends. We suppress $t$ temporarily.

Extend $w$ by zero outside $[0,\ell]$ and take a smooth even compactly supported probability density $\psi$ on $(-1,1)$. In the normal product chart of the edge take a transverse vector field with component
$$
             V(s,y)=y\int w(s-yz)\psi(z)\,dz .
$$
Off the axis $y=0$ this is smooth. Along it the field vanishes, $V_y=w$, $V_{sy}=w'$ and $V_{ss}=V_{yy}=0$. Indeed the second derivatives off the axis can be written as
$$
\begin{aligned}
 V_{ss}&=\int w'(s-yz)\psi'(z)\,dz,\\
 V_{sy}&=\int w'(s-yz)\big(\psi(z)-(z\psi(z))'\big)\,dz,\\
 V_{yy}&=\int w'(s-yz)\big(-2z\psi(z)+(z^2\psi(z))'\big)\,dz .
\end{aligned}
$$
These identities follow by integration by parts, first on smooth approximants to $w$. The right sides give the indicated continuous traces. Direct differentiation on the axis gives the same values for the derivatives there. Thus the field is $C^2$.

Multiply by a smooth even cutoff in $y/[s(\ell-s)]$, equal to one near zero and supported in a sufficiently small interval. This keeps the nonzero regions of all twelve fields disjoint. Near an endpoint write $d=\min(s,\ell-s)$. On the support $|y|=O(d)$, and the uncut field and its first two derivatives are respectively $o(d^2),o(d),o(1)$, by $w=w'=0$ at that endpoint and the formulas above. Cutoff derivatives of orders one and two are $O(1/d),O(1/d^2)$. Hence extension by zero at both vertices is $C^2$. The construction is continuous in the spatial $C^2$ topology as a function of $t$, using uniform continuity of $w'$ on the compact time family. It respects the reflections since $V$ is odd in $y$.

The time-one flow fixes every point of the network and multiplies the transverse derivative by $\exp w(s)$. This makes the transverse ratio exactly $r_t(s)$, everywhere in $[1-\rho,1+\rho]$. The mixed entry vanishes and the tangential ratio remains optimal. In particular when $\rho=0$ the full tensors coincide on $E$. Compactness gives a uniform open neighborhood of $E$ on which the relative spectral error is strictly below any prescribed positive bound in this last case.

## Three independent physical changes

Suppose the embeddings are equivariant for the corresponding world reflections. In each coordinate plane choose the arc $e_{ij}$ between the positive coordinate axes $i,j$. The other arcs are its reflected copies. Let $T$ denote its original unit tangent and $ds$ its physical length element, with time suppressed. Consider the actual diagonal map
$$
 D_z=\operatorname{diag}(\exp z_1,\exp z_2,\exp z_3),\qquad
 f_{ij}(z)=\log\int_{e_{ij}}\sqrt{e^{2z_i}T_i^2+e^{2z_j}T_j^2}\,ds.
$$
The equations $f(z)=\log L^*$ prescribe the three lengths $L^*_{ij}$ simultaneously. Every row of $J=f'(z)$ is supported on its two indices with strictly positive entries summing to one. Strict positivity follows from the two nonzero endpoint coordinate changes along each arc. Such a matrix is always invertible, since its determinant up to sign is a sum of two positive products. This applies also to the average derivative along any line segment, so $f$ is globally injective.

Use the max norm. If all six nonzero entries at zero are at least $\mu>0$, then
$$
                 \|J(0)^{-1}\|_\infty\le C=2/\mu-1 .
$$
Indeed for rows $xz,yz,xy$ carrying first listed weights $a,b,d$, respectively, solving $J(0)(x,y,z)^\top=(u,v,w)^\top$ gives
$$
 z=\frac{du/a+(1-d)v/b-w}{d(1-a)/a+(1-d)(1-b)/b},\qquad
 x=\frac{u-(1-a)z}{a},\qquad y=\frac{v-(1-b)z}{b}.                       \tag{1}
$$
In the row for $z$ only the coefficient on $w$ is negative, with modulus at most $(1-\mu)/\mu$. The row sums to one. Permuting axes proves the other two bounds.

For each component the Hessian is positive semidefinite and
$$
                 0\le f_{ij}''(z)[h,h]\le2\|h\|_\infty^2.
$$
At a fixed point on the arc put the two probabilities proportional to $e^{2z_k}T_k^2$. The logarithm of the integrand has first derivative the mean of $h$ and second derivative twice its variance in these probabilities. After integration, using the normalized integrand as the point distribution, the second derivative of the logarithm is twice the mean of the conditional variances plus the variance of the conditional mean. This is bounded by twice the total variance. Cauchy–Schwarz in each positive semidefinite Hessian gives the corresponding mixed derivative bound.

Consequently for $M=\|J(0)^{-1}(\log L^*-f(0))\|_\infty$ a sufficient test for a root with $\|z\|_\infty\le r$ is
$$
                   M+Cr^2\le r,\qquad 2Cr<1.                           \tag{2}
$$
The map $z\mapsto z-J(0)^{-1}(f(z)-\log L^*)$ is a contraction of that closed ball into itself. The result varies continuously with the original family and target. Uniqueness enforces the required exchange symmetry when the targets for $xz,yz$ agree. This proof uses true lengths, without replacing the physical change by its linearization.

## Certified calibration of the entire forty-span motion

**Proved by interval arithmetic.** Start with [the actual forty-span motion](./R940-a-four-direction-test-and-the-true-endpoint-budget-on-the-40-span-closed-motion.md) and denote the initial length of the first-quadrant waist by $L_w$. There is a unique continuous family $D_{z(t)}$ as above for which the two meridian quarter-arcs always have physical length $2.286706$ and the waist quarter-arc always has length $L_w$. It satisfies
$$
                        \|z(t)\|_\infty<.0000332
$$
for the full 142-link motion. The transformed positions are spatially $C^2$ embeddings, continuous in that topology, with the original reflection and time exchange symmetries. The exact material correction proved above then gives a family whose induced tensors on the entire mirror network agree with the restriction of one fixed smooth metric, for every time.

Before material correction the globally certified relative error against the old smooth metric is below $146$ ppm since $(1+79\cdot10^{-6})e^{2(.0000332)}<1.000146$ and $(1-79\cdot10^{-6})e^{-2(.0000332)}>.999854$. **After** material correction the exact agreement proved here is on the whole mirror network, with a time-independent open neighborhood passing one ppm. We have no one ppm bound on the remaining material regions and do not transfer the old global estimate through this reparametrization.

### Interval computation of lengths and gradients

Use the [corrected verification program](https://github.com/Rogerhu12/math-research-public/blob/bf04ff3c153827a8428e4c92bcafa3083dab994f/topics/visible-flex-new-mechanism/scripts/r940_all_odd_remainder_intervals_in_the_physical_three_mirror_length_calibration.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/bf04ff3c153827a8428e4c92bcafa3083dab994f/.github/workflows/angular-projection-at-seventeen-spheres.yml) at bf04ff3c153827a8428e4c92bcafa3083dab994f, [run 49393235707, job 152022810151](https://github.com/Rogerhu12/math-research-public/actions/runs/49393235707/job/152022810151). The earlier run 49262526848 dropped all odd powers from the mean. This was justified for integration along a meridian at fixed angle. It omitted the possible variation of the angular Taylor remainders on the waist. The corrected calculation includes these contributions and retains the bounds below. Use the same 102 radial cells and 240 angular cells. For each edge write $V_t$ for its unscaled velocity with respect to the local coordinate $u\in[0,1]$ in a cell. Use
$$
             I(F)=\sum_{\rm cells} s_0\int_0^1 F(u)\,du
$$
where $s_0$ is the common physical scale of the input. Compute the two scalar quantities
$$
             H_i(t)=I\big(V_{t,i}^2/|V_0|\big),\qquad
             H_j(t)=I\big(V_{t,j}^2/|V_0|\big)
$$
for the edge in plane $ij$. Their sum at zero is the true initial length $L(0)$.

The polynomial calculation uses $s=2u-1$. For the meridians take the quartic radial derivative from the control differences as in the [arc verifier](./R940-sharp-common-spectrum-on-all-three-mirrors-and-physical-arc-lengths-after-arbitrary-material-changes.md). For the waist use twice the derivative in the local angle $s$ of the zeroth radial control. For $R=|V_0|^2$, $m=R(0)$ in the centered variable, $T=R/m-1$, enclose $|T|\le d<1/8$ by subdivision if needed. Use the degree-$h$ binomial expansion for $(1+T)^{-1/2}$. The error is at most $d^{h+1}/(1-d)$ for every $h\ge0$. Multiply by $s_0/\sqrt m$ and the corresponding velocity product before integrating. For the product polynomial with coefficient intervals $P_j$, the enclosed mean on $[-1,1]$ is
$
        \sum_{j\ \mathrm{even}}\frac{P_j}{j+1}
        +[-1,1]\sum_{j\ \mathrm{odd}}
           \frac{\sup P_j-\inf P_j}{2(j+1)} .
$
This holds even when a representative of each coefficient interval depends arbitrarily on the angle. In the odd terms only the midpoint cancels and the mean of $|s|^j$ is $1/(j+1)$. The even terms use nonnegative monomials. The argument remains valid on recentered subcells because polynomial substitution with interval coefficients encloses the pointwise substitutions. The separate binomial tail uses the interval maximum modulus of the velocity product.

The temporal polynomial for each $H_i$ has degree two or six. The pair of temporal controls at indices $a,b$ of a degree $n$ velocity contributes at index $a+b$ with weight $\binom n a\binom n b/\binom{2n}{a+b}$ for each ordering. Summing the integrals gives interval time coefficients. Bisect each link four times and use the coefficient hull on each of the resulting 1136 time pieces in the first half. The second half is the axis exchange with reversed time.

Let $\eta=79\cdot10^{-6}$ and $R_*=\sqrt{(1+\eta)/(1-\eta)}$. The input whole-surface comparison implies $R_*^{-1}\le |V_t|/|V_0|\le R_*$. Writing $y=|V_t|/|V_0|$ and using $y=(1+y^2)/2-(y-1)^2/2$ gives
$$
 L(t)\in \frac{L(0)+H_i(t)+H_j(t)}2
              -\left[0,\frac{(R_*-1)^2}2 L(0)\right].
$$
The first nonzero entry in the row for this edge is $I(V_{t,i}^2/|V_t|)/L(t)$. Therefore it belongs to $[R_*^{-1},R_*]H_i(t)/L(t)$.

| First-half arc | Length interval | First listed share interval |
|---|---:|---:|
| $xz$ | $(2.28666916,2.28673920)$ | $(.46024,.49321)$ |
| $yz$ | $(2.28667877,2.28672462)$ | $(.46103,.49773)$ |
| $xy$ | $(1.53437646,1.53440358)$ | $(.49996,.81372)$ |

The initial waist length satisfies $1.534403576268008<L_w<1.534403576268010$. The simultaneous enclosures on each of the 1136 pieces, substituted in (1), give $M<.00003311968<.00003312$ for the stated targets. This uses the separate boxes before taking the overall ranges in the table. Take $\mu=.186$, $C=10$ as an upper bound and $r=.0000332$ in (2). Then $M+Cr^2<.000033132<r$ and $2Cr<.001$, proving the assertion.

## The physical diameter, reach and two displacements after calibration

The family with all three lengths calibrated, including the material diffeomorphisms above, has initial diameter $D<2.986560$, has reach greater than $.298719>.10002D$ at every time, and achieves both
$$
                         \delta_{\rm mat}>.30015D,\qquad \delta_{\rm E}>0
$$
at one time. These are properties of the entire sphere. The exact tensor matching is still restricted to $E$.

Indeed use $r=.0000332$ and the [stronger whole-time geometry](./R940-a-four-direction-test-and-the-true-endpoint-budget-on-the-40-span-closed-motion.md#stronger-geometry-at-every-time) of the unscaled input to this calibration. The largest singular value is at most $e^r$ and the smallest is at least $e^{-r}$. Applying the two-sided chord criterion under this linear map multiplies the reach lower bound by at least $e^{-3r}$. The chord length gains a factor at least $e^{-r}$ and its normal component gains a factor at most $e^r$. Thus
$$
                 D<2.98646e^r<2.986560,\qquad
                 \operatorname{reach}\ge .298749 e^{-3r}>.298719 .
$$
The material maps change neither quantity.

They fix the six axis labels. The initially short axial half-chord of length $Y_0$ grows to $X_0$ on the original forty-span motion and has length $X_1$ at the penultimate vertex. With the [interval endpoint values](./R940-a-four-direction-test-and-the-true-endpoint-budget-on-the-40-span-closed-motion.md), the transformed final value exceeds the transformed initial value by at least $X_0e^{-r}-Y_0e^r$, and exceeds the transformed penultimate value by at least $X_0e^{-r}-X_1e^r>.00070$. For all half-chord values in the last $5\cdot10^{-7}$ below the final value, the gain exceeds
$$
           X_0e^{-r}-Y_0e^r-5\cdot10^{-7}>.896425>.30015D.
$$
This gain is a lower bound on the largest marked displacement after any rigid alignment, by the triangle inequality for the two marked points.

In that interval choose a value outside the critical values of the initial radial distance, which have measure zero by Sard's theorem away from zero. Continuity gives a time attaining it on the last link. Reflection symmetry makes the corresponding axis point critical for the radial distance on the new surface. Both surfaces have unique inversion center zero since a bounded set cannot be invariant under a nonzero translation. Hence any congruence must preserve radial critical values. This contradiction gives positive image displacement at the same time.
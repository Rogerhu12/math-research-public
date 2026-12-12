# A finite-perimeter definite region of the peak sphere is umbilic without any sign hypothesis

**Proved.** On the [selected sphere](./R940-one-saturated-equilibrium-testing-superlacunary-directions-in-the-physical-octant.md) let $E$ have locally finite perimeter in an open chart and suppose $K\ge\delta>0$ a.e. on $E$. Then $K=k^2$ a.e. on $E$, and the two sets on which $S=+kI,-kI$ within $E$ also have locally finite perimeter. There is no sign assumption and no interior assumption on $E$.

In particular where $K_+$ is locally BV the only possible positive curvature is $k^2$ up to null sets, with both signed parts of this phase locally of finite perimeter. Where the **signed trace** of $S$ is locally BV, every connected open patch is round, without a trace gap or an assumption excluding doubly saturated saddles.

## A planar separation estimate

Let $u$ be $C^{1,1}$ with $|D^2u|\le M$ in a plane chart. Write $E=E_+\cup E_-$ up to null sets with $D^2u\ge aI$ on $E_+$ and $D^2u\le-aI$ on $E_-$ a.e., $a>0$. For disks with $4B$ compact in the chart we prove
$$
     \min(|E_+\cap B|,|E_-\cap B|)\le C(a,M)|4B\setminus E|.       \tag{1}
$$

First, for every $\theta>0$, if both fractions in a disk are at least $\theta$ then the missing fraction in its double is bounded below by $c(a,M,\theta)>0$. Otherwise rescale to the unit disk, subtract the affine jet at zero, and take a subsequence on the double disk with $u_j\to u_*$ in local $C^1$, Hessians weak star bounded, and missing area tending to zero. Then $\det D^2u_*\ge a^2$ a.e. Indeed the determinants converge distributionally by
$$
  \det D^2u=\partial_1(u_1u_{22})-\partial_2(u_1u_{12}),
$$
valid by smoothing. The negative part on the omitted sets tends to zero in $L^1$.

Here $u_*$ is uniformly convex or uniformly concave throughout the double disk. We supply the justification. Set $P=Du_*$, $A=(\det DP)DP^{-1}DP^{-T}$, uniformly positive definite and bounded. For any fixed slope $q$ and $0<\varepsilon<1$, choose $C_0$ independent of $\varepsilon$ so that
$$
  v=C_0-\log\sqrt{|P-q|^2+\varepsilon^2}\ge 1.
$$
Then $\operatorname{div}(A Dv)\le0$ weakly. For smooth target functions $g$ the divergence of $(\operatorname{cof}DP)^T Dg(P)$ equals $(\det DP)\Delta g(P)$ by expansion and cancellation of mixed derivatives, also for Lipschitz $P$ by smoothing. Apply this to the negative regularized logarithm, whose Laplacian is nonpositive. Test with $\chi^2/v$ for a smooth compact cutoff, using Lipschitz approximation. Ellipticity and Cauchy-Schwarz give $\int\chi^2|D\log v|^2\le C\int|D\chi|^2$. On each compact interior disk $\log v$ is also uniformly $L^2$ bounded by Poincaré, since some subdisk has $|P-q|$ bounded below (otherwise $P$ is constant). No compact connected subset of this slope fiber has positive diameter. Indeed its projection would contain an interval on one axis, while the supremum of $|\log v|$ along the perpendicular slices through the set tends uniformly to infinity. This contradicts the one-dimensional bound of squared supremum by the integral of function and derivative squares on slices in a slightly larger interior disk. Such slices have lengths bounded below. The [slope fiber lemma](./R940-in-a-nonnegative-graph-with-full-curvature-support-each-slope-is-isolated-convex-or-continues-in-a-fiber.md) now gives local convexity or concavity everywhere. Opposite types cannot overlap, so connectedness and the determinant bound give one sign with uniform eigenvalue gap $a^2/M$ (using the operator norm bound).

Reverse signs if necessary so the limit is uniformly convex. We must still exclude mixing in the sequence. Use the disk $D$ of radius $3/2$. For all large $j$, **every** $q=Du_j(x)$ with $x$ in the unit disk has gradient degree one in $D$ and $u_j-q\cdot y$ has an interior minimum there. Indeed on $\partial D$ the outward radial directions from $x$ have strictly positive pairing with $Du_j(y)-q$, uniformly by strong monotonicity of the limit and $C^1$ convergence. Homotope to $y-x$ for degree. The strict uniform value increase from $x$ to the boundary follows by uniform convexity as well.

Almost every such slope avoids the images of the exceptional nondifferentiability and singular sets, by the Lipschitz area formula. It has finitely many preimages by isolation, boundary avoidance and compactness. Each contributes the sign of its determinant. The minimum contributes $+1$ and cannot be a negative definite point. Thus the number of negative definite preimages in the unit disk is at most the number of negative determinant preimages in $D$. Integrating the counts gives
$$
          a^2 |E_{j,-}\cap B_1| \le M^2 |D\setminus E_j|\to0 ,
$$
a contradiction. This proves the fixed-fraction assertion.

For (1), suppose $E_-$ is the minority in $B=B(x,r)$ and the missing fraction in $B$ is less than $1/4$, the other case being immediate. If $E_-$ has fraction at least $1/32$ in $2B$, so does $E_+$ and the assertion applies there. Otherwise each density point of $E_-$ in $B$ has fraction at most $1/8$ on its centered disk of radius $r$. Stop at a smaller radius where the fraction is $1/4$. Either $E_+$ occupies at least $1/8$ of this disk or the omitted area is already large. In either case the double disk has missing area comparable from below to its area. Select disjoint double disks whose fivefold enlargements cover the density points, by the ball covering lemma. All selected double disks lie in $4B$, proving (1) by summation.

## Perimeter and the selected immersion

It follows that
$$
 \min(|E_+\cap B|,|B\setminus E_+|)
    \le C\min(|4B\cap E|,|4B\setminus E|)
    \le C' r\, |D1_E|(4B).
$$
The last inequality is the $L^1$ Poincaré inequality on disks, obtained for BV functions by convolution and exhaustion from inside. For the first use (1) and add the missing area. Cover a compact subchart by grid disks of radius $r$ with bounded overlap even after quadrupling and such that every point lies in a half disk. On each disk the integral over pairs of $|1_{E_+}(x)-1_{E_+}(y)|$ is at most twice its area times the minority area. Thus the $L^1$ norm of the gradient of the indicator mollified at $r/2$ is bounded uniformly, since the differentiated kernel is bounded by $C r^{-3}$. Passing in distributions proves locally finite perimeter, also for $E_-$.

On a graph of the selected immersion $K=\det D^2u/(1+|Du|^2)^2$. The determinant lower bound on $E$ and the local Hessian bound give exactly the alternatives above with uniform $a>0$. The graph coordinate change is locally bi-Lipschitz and preserves local finite perimeter by smooth approximation of the indicator and change of variables. On each part the definite sign determines one fixed signed extreme by [saturation](./R940-actual-principal-curvature-saturation-almost-everywhere-with-no-exception-for-other-contacts.md). Apply the [finite-perimeter signed theorem](./R940-no-locally-finite-perimeter-choice-of-curvature-sign-on-a-nonround-pressure-patch.md) on each to conclude.

For clarity, a locally BV scalar has locally finite perimeter superlevels at almost every threshold. On compact subdisks smooth it with bounded $L^1$ gradient and apply the ordinary level integration formula to the smoothings. The superlevel indicators converge in $L^1$ at every threshold with null level set, hence the claim by lower semicontinuity, Fatou and countable exhaustion. Apply this at positive thresholds decreasing to zero first to $K_+$ for the positive-curvature assertion. The resulting gap lets one use a single threshold in $(0,k^2)$ for the entire positive phase. For the trace assertion apply it to both $\pm\operatorname{tr}S$. On each strictly positive superlevel of either scalar the corresponding signed extreme is present a.e., so the signed theorem forces its trace there to be $\pm 2k$. Thus the trace takes only $-2k,0,2k$ a.e. A single finite-perimeter positive threshold of the trace in $(0,2k)$ selects the positive extreme there and the negative one on the complement, including the zero-trace set by saturation. The same signed theorem gives roundness.
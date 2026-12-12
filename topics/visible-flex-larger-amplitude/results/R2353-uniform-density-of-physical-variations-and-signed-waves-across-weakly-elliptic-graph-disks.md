# R2353. Uniform density of physical position variations and signed saddle waves across weakly elliptic graph disks

**Proved, under explicit geometry hypotheses.** Let $F:M\to\mathbb R^3$ be a $C^2$ immersion of a closed surface. Suppose the complement of its open set $K<0$ is a finite union of pairwise disjoint closed disks $D_j$. Assume each $D_j$ has a neighborhood on which, after a rigid motion, $F=(x,y,z(x,y))$ is a single planar graph. In this projection the disk has a single Jordan boundary of planar Lebesgue measure zero. On the disk $D^2z$ is positive semidefinite and is positive definite almost everywhere, or is negative semidefinite and negative definite almost everywhere. No uniform lower bound on the curvature at the disk boundary is required.

For an ambient vector field $V$ along $F$ let
$$
 L_F V(u,v)=\langle dF(u),dV(v)\rangle+\langle dV(u),dF(v)\rangle .
$$
On small saddle charts let $P_\pm=v_\pm^{\otimes2}$ be the two unit covector squares annihilating the two asymptotic tangent lines; only their local labels matter. Finite sums
$$
 L_F V+\sum_\nu (a_\nu P_{+,\nu}+b_\nu P_{-,\nu})
$$
are dense in all continuous symmetric covariant two-tensors in the uniform spectral norm. Here $V:M\to\mathbb R^3$ can be smooth, and $a_\nu,b_\nu$ are arbitrary signed smooth functions compactly supported in the respective saddle charts. For $C^2$ data the dyads themselves are continuous. The density also holds uniformly in time for a compact spatial-$C^2$ continuous movie satisfying the hypotheses at every time, as specified below.

### Any separating measure vanishes in the open saddle set

If the range were not dense, Hahn–Banach and the representation of functionals on continuous sections would give a nonzero symmetric contravariant tensor-valued finite Radon measure $\sigma$ which pairs to zero with the range. Its components below include the coordinate density. Annihilation of $L_F V$ extends to all $C^1$ fields by approximation. Taking $V=\phi n$ on a normal chart gives $B:\sigma=0$ as a scalar measure, where $B$ is the second form. Local signed wave tests give $P_\pm:\sigma=0$ on the saddle set. There the two dyads span the plane annihilated by $\operatorname{cof}B$ in an orthonormal frame, and $(\operatorname{cof}B):B=2\det B\ne0$. The three tests are independent. Inverting their continuous coefficient matrix locally proves that $\sigma$ vanishes on the open saddle set, including its singular measure part. Its support lies in the stated disks.

### Equilibrium and a compactly supported Airy potential

Treat one disk in its graph coordinates. Its neighborhood can be reduced to exclude the other disks. The projected measure is compactly supported on the disk and extends by zero to the plane. A horizontal test $V=(\phi,0,0)$ or $(0,\phi,0)$ in the equilibrium identity gives
$$
 \partial_j\sigma^{ij}=0 .
$$
Cutoffs equal to one near the disk justify this identity on the whole plane. The vertical test $V=(0,0,\phi)$ then gives $(D^2z):\sigma=0$ on the graph neighborhood, by the product rule. The products with $D^2z$ are defined since $z$ is $C^2$.

There is a real $w\in H^1(\mathbb R^2)$ supported in the closed disk such that $D^2w=\operatorname{cof}\sigma$ in distributions. Here the two-dimensional cofactor is the linear map sending the entries $(s,t,u)$ to $(u,-t,s)$. For details mollify the extended divergence-free measure by a smooth compactly supported approximate identity. Each row of $\operatorname{cof}\sigma_\epsilon$ is curl-free, and the resulting matrix is symmetric. Twice integrating closed one-forms on the plane gives a smooth $w_\epsilon$ with this Hessian. Subtract its affine value on the unbounded complementary component of the support. The resulting functions are supported in a common ball for all small $\epsilon$. For a compactly supported smooth $v$,
$$
 \|v\|_2^2\le \|\partial_x v\|_1\,\|\partial_y v\|_1 .
$$
Indeed $|v(x,y)|$ is bounded both by the integral of $|\partial_xv|$ on its horizontal line and by the integral of $|\partial_yv|$ on its vertical line; multiply the two inequalities and integrate. Applying this to each component of $\nabla w_\epsilon$ bounds the gradients in $L^2$ by the total variation of the original measure. Poincaré on the common containing ball gives a weakly convergent subsequence in $H^1$. Its limit has the asserted Hessian. Every exterior point has a path to infinity avoiding the disk and a neighborhood disjoint from the disk along the bounded part of that path. For all small $\epsilon$ the normalized $w_\epsilon$ is zero on a neighborhood of that point. Thus the limit is supported in the disk. The single-boundary assumption is used here.

### The energy also excludes stresses on the parabolic boundary

Put $A=\operatorname{cof}D^2z$ on the projected chart. Its rows have zero distributional divergence. Moreover
$$
 \operatorname{div}(A\nabla w)
 =A:D^2w=(D^2z):\sigma=0 .
$$
For the first equality, approximate $z$ by smooth functions in $C^2$ on compact subcharts. Their cofactor matrices are divergence-free and converge uniformly to $A$. On the left $\nabla w\in L^2$ allows passage to the limit in distributions; on the right $D^2w$ is a finite measure. The second equality uses $(\operatorname{cof}H):(\operatorname{cof}S)=H:S$ for symmetric two-by-two matrices, also valid componentwise against measures.

The support of $w$ is compact in the graph chart, so testing by $w$ itself using $H^1$ approximation gives $\int \nabla w\cdot A\nabla w=0$. Its gradient is zero almost everywhere off the disk, and the boundary has zero planar area. Inside, $A$ has the indicated fixed semidefinite sign and is definite almost everywhere. Hence $\nabla w=0$ almost everywhere. The Hessian vanishes as a distribution on the entire chart, including its boundary, so the original measure is zero there. Applying this argument on every disk contradicts the existence of a nonzero separating measure and proves density. The proof allows stress concentrated on the parabolic boundary from the outset.

### Uniformity on a whole movie

Let $F_t$ vary continuously in spatial $C^2$ on a compact time interval. Impose the disk hypotheses for each fixed $t$ and let $H_t$ be any continuous target in the spatial uniform norm. For any $\epsilon>0$, at a given $s$ choose a finite approximant with error $<\epsilon/2$. On its finitely many compact wave supports, saddle curvature stays strictly negative for all nearby times. Continue the two local dyads continuously there by following their distinct lines, shrinking or subdividing the initial charts if necessary. Keep the same physical field $V$ and scalar coefficients. The error is then $<\epsilon$ on a time neighborhood of $s$. A finite such cover and a nonnegative time partition of unity produce a single continuous choice of physical fields in spatial $C^2$ and signed wave tensors with uniform error $<\epsilon$ over the entire movie. At any prescribed initial time with $H_0=0$, use the zero approximant on a neighborhood of zero and take all other partition supports away from zero, fixing the initial position variation exactly.

For R2151 the graph, sign and topology hypotheses concern the *actual* nonnegative-curvature locus; they have not been verified by this theorem. Signed linear density gives no bounds on the physical derivatives, positivity of the wave amplitudes, or finite-scale metric and curvature of a corrected movie. [R2349](R2349-a-short-fixed-input-movie-and-the-positive-two-wave-decomposition-on-its-saddle-patches.md) gives positive coefficients for a short deficit on one saddle patch; [R2242](R2242-a-finite-scale-metric-and-curvature-test-for-double-waves.md) gives the additional finite-scale conditions for actual waves.

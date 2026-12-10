# Exact simultaneous tensor interpolation on both true receiving rims

Fix the actual closed-angle body and choose the two strictly positive cuts of the [relative spectrum construction](R634-the-full-relative-spectrum-and-all-axial-tensors-on-both-real-wings.md). On each rim the difference from the rotational shape is everywhere nonzero. Given **any finite sets of material points** on these two circles and $\epsilon>0$, two complete genuine positive disks of the same metric exist with the following properties, simultaneously.

* At every specified point and all six mirror points on each rim the **entire second fundamental form** equals the incoming one.
* On the full rim the logarithms of the sizes of the relative traceless coefficients agree to within $\epsilon$. Equality holds outside arbitrarily short angular neighborhoods on one side of the prescribed non-axial points and their dihedral images.
* The upper and positive lower principal-curvature bounds on the complete disks can be taken independent of the number, placement and separation of these points and of $\epsilon\le1$. They depend on the fixed cuts and body. They give no uniform Hölder bound at the rims.

This includes matching full tensors on arbitrarily fine angular grids with one genuine disk per side at each stage. We can even prescribe arbitrary lifts of the target phases at representatives in the **open** fundamental sector, keeping the endpoint normalization. The phases elsewhere are outputs of these nonlinear disk solves.

## A uniform argument representation

Use a conformal disk with pole at zero. Write $W=e^{2\omega}((A-C)/2-iB)$ in its regular Cartesian orthonormal frame and $Q=W-W_0$ with $W_0$ the rotational solution. On the rim the physical relative polar coefficient is $e^{-2\omega+2i\theta}Q$. In the branch of the relative spectrum theorem the input is the smooth real even threefold function $f=\log |Q|$ on the rim, with sign at the first mirror fixed. The disk has just one zero of $Q$, a simple zero at the origin. The actual target gives $f_0$. All the following estimates are uniform when $\|f-f_0\|_\infty\le1$. In fact the rim trace of the shape is bounded by the determinant relation and the bound for $|W|$. At an interior maximum the trace squared is at most $\sup(4K-\Delta_g K/K)$ by the [positive disk estimate](R371-global-full-curvature-charts-on-positive-rotational-disks.md). Thus both eigenvalues are bounded above and bounded away from zero since $K>0$ on this compact disk.

Use the conformal Codazzi equation
$$
 W_{\bar z}= e^{2\omega}\partial_z h(z,W),\qquad
 h(z,W)=\sqrt{K(z)+e^{-4\omega}|W|^2}.
$$
On subtracting the rotational equation, put all derivatives of the unknown into the differential of $h$ with respect to $W$ at the unknown field. The remaining coefficients use derivatives of $\omega,K,W_0$ only. In particular
$$
 |Q_{\bar z}|\le \tfrac{\nu}{2}(|Q_z|+|Q_{\bar z}|)+C|Q|,
 \qquad \nu=\sup e^{-2\omega}|W|/h <1
$$
with a common strict margin by the eigenvalue bounds. Hence
$Q_{\bar z}=\mu Q_z+cQ$, $|\mu|\le k=\nu/(2-\nu)<1$, $|c|\le C'$ measurably, by splitting the left side between the two summands in proportion to their upper bounds (zero coefficients at simultaneous zeros). In particular neither bound involves derivatives of the rim data.

There is a common positive Hölder exponent and a common bound in that norm for $S$ solving $S_{\bar z}-\mu S_z=c$, and for a quasiconformal disk homeomorphism $\chi$ solving $\chi_{\bar z}=\mu\chi_z$, normalized by $\chi(0)=0$, $\chi(1)=1$, and its inverse. Indeed extend $\mu,c$ by zero for $S$, solve for $S_{\bar z}$ by the Beurling transform inverse on $L^p$ with $p>2$ sufficiently close to two and $k\|\mathcal B\|_p<1$, and take the Cauchy transform. The derivative is supported in the unit disk in its $\bar z$ component and the transform has a uniform Hölder bound by the $L^p$ estimate. For $\chi$ use the measurable Riemann mapping theorem followed by conformal normalization, and the normalized disk Hölder estimate in both directions. These are the [Ahlfors–Bers theorem and integral estimates](https://doi.org/10.2307/1970141) and [Mori's theorem](https://arxiv.org/pdf/1309.6748). The common constants can be arbitrarily large.

By the chain rule for the Beltrami equation, $(e^{-S}Q)\circ\chi^{-1}$ is holomorphic. Dividing by the coordinate removes exactly its unique simple zero. The resulting nonvanishing function has a holomorphic logarithm $L$ continuous to the circle. Thus
$$
 Q(z)=e^{S(z)}\chi(z)\exp L(\chi(z)).
$$
Let $\psi$ be the increasing boundary argument lift of $\chi$, starting at zero. Write $\mathcal H g(t)=(2\pi)^{-1}{\rm pv}\int g(v)\cot((t-v)/2)\,dv$. On the boundary the real part of $L$ is $(f-\Re S)\circ\psi^{-1}$. Its imaginary part is the conjugate function plus a constant. In the continuous argument of $Q$ from $0$ to $\theta$ the constant cancels. For any fixed smooth $f_0$, the conjugate function of $(f_0-\Re S)\circ\psi^{-1}$ is uniformly bounded by the common Hölder bounds (subtract the value at the singular point in the integral). We therefore have
$$
 \arg Q(\theta)-\arg Q(0)=
 \mathcal H[(f-f_0)\circ\psi^{-1}](\psi(\theta))-
 \mathcal H[(f-f_0)\circ\psi^{-1}](0)+O(1).
$$
The remainder is uniform for the stated supremum ball. This representation concerns each genuine nonlinear solution separately. Continuity of its lifted **total** argument in smooth data follows directly from the smooth dependence of the disk and nonvanishing on the rim. No continuous choice of its auxiliary measurable coefficients is needed.

## One-sided adjustments and simultaneous exact equations

Represent the non-axial prescribed orbits by distinct $\theta_1,\ldots,\theta_m$ in $(0,\pi/3)$. Make disjoint open intervals of arbitrarily small total length about these representatives and their dihedral images, away from every mirror. At $\theta_j$ choose the interval to the right of length $b_j$ within it. Take $g_{j,\delta}$ smooth, between 0 and 1, supported in $(\theta_j+\delta,\theta_j+b_j)$, equal to one on $[\theta_j+2\delta,\theta_j+b_j/2]$, copied by the symmetries. Use inputs
$$
 f=f_0+\eta\sum_{j=1}^m t_jg_{j,\delta},\qquad
 -1\le t_j\le1,\quad 0<\eta<\min(1,\epsilon).
$$
For each fixed small $\delta$ this gives a continuous cube of actual disks. All lifted arguments use the branch fixed at the first mirror. In particular the input modulus at every specified point is unchanged.

At $0$ all the step contributions to the conjugate integral are bounded independently of $\delta,t$. At $\psi(\theta_j)$ the same holds for all copies except the step immediately on its right. Indeed separation by a fixed positive angular distance gives separation after $\psi$ by the inverse Hölder bound. The full image of the right interval can be made shorter than $\pi/2$ by taking $b_j$ small using the direct uniform bound. Its own conjugate integral is negative, and tends uniformly to $-\infty$. To check this, the image plateau starts within $C(2\delta)^\alpha$ of $\psi(\theta_j)$ and ends at least $c(b_j/2)^{1/\alpha}$ away, for common constants $c,C>0$, $0<\alpha<1$. On the plateau the absolute integral dominates $(2\pi)^{-1}\int dv/v$ between these limits in distance from the singular point. The two transitions have the same sign. Distances can be taken on lifted arcs by the small-image bound. This argument allows the angular homeomorphism to depend on **all** the parameters.

Subtract the chosen target phase lift at each representative from its continuous output phase. On the $t_j=-1$ face the $j$th difference is positive and on $t_j=1$ it is negative, for one sufficiently small $\delta$ working on all faces. Hence the difference vector vanishes somewhere on the cube. For example, project the sum of the parameter vector and the difference vector back onto the cube coordinatewise and apply the fixed point theorem. A fixed point cannot lie on a face by the strict signs and must solve every equation. At the resulting disk $Q$ agrees exactly with the incident value at the representatives. The same is true on their full orbits by symmetry and at the mirrors by the branch sign and the one interior zero, as in the relative spectrum construction. Gauss fixes the trace from the traceless coefficient in the positive convention. Thus every tensor claimed above agrees. Apply the argument separately on the two actual disks with the *same* incident annulus.

## What passes to limits

There is also convergence back to the unadjusted receiving disk in the open interior if $\epsilon\to0$, even with growing finite sets. The preceding uniform factorization proves this. Take any subsequence, extract uniform limits of $S$ and of the normalized homeomorphisms in both directions. The smooth part $(f_0-\Re S)\circ\psi^{-1}$ then converges in a smaller positive Hölder exponent, so its conjugates converge uniformly. The other part of the real boundary value tends uniformly to zero. Its analytic Schwarz integral tends to zero locally uniformly in the disk when the imaginary constant is fixed at the origin. To determine that constant by the value at the first mirror, keep a fixed arc about that mirror free of adjustments, or impose the following harmless additional choice. For each finite set make the intervals so short that the sum of their upper image lengths divided by their lower image distances to $0$ is at most one, using the same two Hölder bounds. This is possible for each set before choosing $\delta$. Then the additional conjugate term at $0$ is $O(\epsilon)$ as well. The constants are fixed modulo $2\pi$ and the limiting $Q$ is continuous up to the boundary with modulus $e^{f_0}$ and the same sign at the mirror. On compact interior subsets one has uniform elliptic regularity from the interior estimates in R371, and the limit solves Codazzi. The limiting factorization gives the one simple zero and a Hölder trace. The usual fixed-modulus boundary regularity in the relative spectrum proof gives smoothness, and uniqueness identifies this limit with the original receiver. Thus the entire sequence converges locally in the interior, with every fixed derivative.

The upper curvature bound does not turn this convergence into uniform phase convergence on the boundary. The argument changes can concentrate at arbitrarily small scales. In particular the finite interpolation theorem alone supplies no full Cauchy match.

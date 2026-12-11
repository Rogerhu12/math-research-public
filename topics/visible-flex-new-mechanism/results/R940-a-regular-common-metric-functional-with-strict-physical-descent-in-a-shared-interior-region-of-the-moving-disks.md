# Freeing the initial shape gives a regular simultaneous objective with interior descent

**Proved.** Allow variations of the initial shape as well. We give a common-metric objective with smooth area tests and one boundary pairing per edge of an ordered list of clocks. If the actual shapes have a common region of local variation in marked harmonic charts, any positive value can be decreased there. There is no need for freedom close to the boundary, a special jet at a pole or a radial target. The area and conformal terms are varied in the same objective.

In particular this is an alternative to the [waist test with a fixed initial shape](./R940-a-waist-variation-detects-one-common-unrestricted-metric-on-the-entire-moving-closed-sphere.md). It also gives a quantitative expression for the area discrepancy in terms of an analytic family of scalar loads. As in that test the issue of attaining a minimum with the required local freedom remains substantive.

## Clocks and admissible variations

Use the marked physical disks and regularity hypotheses of the waist test, but allow the initial disk to change. The argument for the upper disk alone needs no physical symmetry. In the symmetric version, keep the physical half-turn acting as a half-period shift on the marking and repeat the perturbation on the rotated patch. Mirror the lower disk to maintain the closed family. All perturbations used here have support in the interior.

List distinct clocks $t_0=0,t_1,\ldots$ dense in $[0,1]$ (the order need not be chronological). There is also a finite version for any list of distinct clocks, with conclusion only for those clocks. Assume there is a nonempty open set $\Omega\Subset\mathbb D$ so that each listed disk admits small physical graph variations at all points marked by $\Omega$ in its own harmonic chart. The necessary variations are the two signs of the scaled smooth bumps of the [mixed boundary derivative](./R940-a-positive-conjugate-boundary-area-has-a-nonzero-holomorphic-shape-stress-and-can-be-decreased-in-every-free-patch.md), continued over sufficiently short time neighborhoods by continuous cutoffs bounded between zero and one. Require admissibility with fixed small spatial amplitude when the time support shrinks. This is a condition on the actual family and its constraints. In particular a bound on the initial diameter must have slack or otherwise permit the indicated movements. The supported perturbations fix the boundary marking. The comparison formulas below themselves only need harmonic solutions on the varied disks.

## Functional and scalar loads

Write $U_i$ for the harmonic pairs and $\mu_i$ for the area measures carried to the target disk by $U_i$. Take positive weights $w_i$ summing to one and $\bar\mu=\sum w_i\mu_i$. For a signed measure $\nu$ on the closed disk set
$$
 \mathcal K(\nu,\tau)=\iint \exp(z\cdot v)\,d\nu(z)\,d\tau(v).
$$
It is positive definite on finite measures: expansion in two real coordinates sums products of corresponding monomial moments divided by the multi-index factorial. Absolute convergence follows by compact support. Vanishing of the square gives vanishing on all polynomials and hence on continuous functions. Define
$$
 \mathcal A=\tfrac12\sum_i w_i\mathcal K(\mu_i-\bar\mu,\mu_i-\bar\mu),
 \qquad
 \mathcal B=\sum_{i\ge0} c_i I(t_i,t_{i+1}),\qquad
 \mathcal L=\mathcal A+\mathcal B
$$
with summable strictly positive edge weights $c_i$, omitting nonexistent edges. Here $I$ is the [conjugate boundary area](./R940-two-harmonic-conjugates-give-a-single-sharp-boundary-test-and-a-uniform-reconstruction-bound-for-arbitrary-marked-disk-metrics.md). By positivity and connectedness of the list, zero is equivalent to equality of all marked metrics in the harmonic charts. For the infinite list use continuity to recover the whole interval. Equivariant registration and gluing for the closed mirror family follow as in the waist test.

Define real analytic functions
$$
 \Phi_i(z)=\int e^{z\cdot v}\,d(\mu_i-\bar\mu)(v).
$$
They have locally uniformly bounded derivatives of every fixed order, and
$$
 \sum_i w_i\Phi_i=0,\qquad
 2\mathcal A=\sum_i w_i\int\Phi_i\,d\mu_i .
$$
Both identities are exact. In particular if $\mathcal A>0$ there must be a negative $\Phi_i$ somewhere in any prescribed common nonempty open set. Otherwise positivity of all weights gives vanishing of each function on the open set, hence everywhere by real analyticity, contradicting the second identity. This is where the ability to vary the comparison shape matters.

## The area derivative and its sign

First vary only one disk, as a comparison of values of the discrete functional. Write $h,U$ for that disk's metric and harmonic chart. The area contribution from a measure increment $\Delta$ is exactly
$$
 w_i\int\Phi_i\,d\Delta +\tfrac12 w_i(1-w_i)\mathcal K(\Delta,\Delta).
$$
Use the zero-Dirichlet adjoint $-\Delta_h Z=\nabla\Phi_i(U)$. In the convention $D\mathcal L[\gamma]=\int S:\gamma\,dA_h$, with raised indices in the pairing, the area stress is
$$
 S_A=w_i\left(\tfrac12\Phi_i(U)h+
          (\operatorname{sym}dU^TdZ)^{\circ_h}\right).
$$
In fact the area derivative gives its first term, and testing the harmonic difference equation against $Z$ gives the second. Its trace is $w_i\Phi_i(U)$. The edge stresses at $i$ are traceless, by the mixed boundary derivative and symmetry of $I$ in its two arguments. At any listed clock only one or two such derivatives enter. Thus the trace of the full stress is exactly $w_i\Phi_i(U)$.

For details of the local error estimate, use a tangent-plane graph at an interior point. For the two changes $\pm a r^2\psi((y-y_*)/r)$ the metric change $\gamma$ is $O(r^2)$ in the patch of radius $r$ and zero outside. The full change in $U$ has energy norm $O(r^3)$ by its subtracted equation with zero trace. Against each smooth function $P$ the measure increment is therefore bounded by $C r^3\|P\|_{C^1}$ using the Dirichlet inequality and the $O(r^4)$ integrated area change. Applying this bound twice to the smooth kernel with its mixed derivatives gives $\mathcal K(\Delta,\Delta)=O(r^6)$. The Taylor error of the linear measure test is $O(r^6)$ using bounded second derivatives, the energy estimate and $\|\gamma\|_2=O(r^3)$. When eliminating the harmonic difference by the adjoint the products involving $\gamma\, d(U_{\rm new}-U)$ and $\gamma^2 dU$ cost $O(r^5)\|dZ\|_2$. The adjoint gradient is continuous at interior points: in the local conjugate chart of the mixed boundary derivative this is a Poisson equation with bounded continuous source on a smaller chart, and the localized logarithmic potential has continuous gradient by integrability of its gradient kernel. Thus the full expansion has remainder $o(r^4)$, including the edge terms by their mixed Dirichlet estimates.

If $\mathcal A>0$, select a negative scalar load in $\Omega$. The continuous full stress has a negative direction there. The two physical changes have sum of metric increments $2a^2r^2 d\psi^{\otimes2}$ in the rescaled variable. A cutoff sine in the negative direction divided by its frequency gives a strictly negative leading sum after rescaling by $r^{-4}$, first choosing the finite frequency then $r$ sufficiently small, as in the mixed derivative proof. This decreases $\mathcal L$ for at least one sign. All terms of the objective have been included, even if the boundary component by itself increases. The same argument works at reflected points by invariance of the kernel, the marking and the boundary pairing.

## The remaining case

Suppose $\mathcal A=0$ and $\mathcal B>0$. Take the **first** index $i$ with $I(t_i,t_{i+1})>0$ and vary disk $i$. The preceding edge, if present, has zero stress by the mixed boundary identity. The area loads all vanish. The only first-order term is the stress of the positive edge, nonzero except at isolated points and traceless. Use any patch in $\Omega$ to get the same signed decrease. This explains why the list can use only nearest neighbors in its enumeration. There is no cancellation between stresses of two positive edges in this step.

To realize the discrete change in a continuous family, continue the graph choice near the selected time, including a one-sided neighborhood if needed, with a cutoff equal to one there and supports shrinking to it. The initial comparison can change. For every other listed clock the perturbation is eventually absent. The measures have uniformly bounded masses, hence dominated convergence works for the single and double sums in $\mathcal A$. For the edges, the conjugate formula by signed area is bounded using the sum of the energies of the two conjugates in common disk coordinates with uniformly comparable metrics. Each conjugate has the same energy as its harmonic pair, which is bounded by a fixed extension of the circle trace. This proves domination of the edge sum. In using the boundary formula for any perturbed chart it suffices to take the signed area of the conjugate difference, defined also for energy solutions by integrated Jacobian. For the selected edge with the other disk fixed this is the same mixed functional: each self-area is $\pi$ because the integrated Jacobian of the conjugate equals that of the harmonic pair, and the cross pairing uses the two fixed traces as in the boundary proof. Thus the changes converge to the strictly negative discrete change. Some admissible continuous family realizes a decrease.

This proves that every minimum with the stated freedom has an exact common metric. The argument does not assert that the set of freely variable smooth families is compact, nor that the deteriorating spatial scales of small improvements can be ignored. The full reach, displacement and material requirements refer to the actual family at attainment.

# The fixed comparison pole is incompatible with the required reach

This concerns the specific common tensor in the [cubic material calculation](../notes/R940-one-cubic-time-physical-path-and-a-full-material-fourier-tensor-at-seventeen-clocks.md). It excludes an exact realization of that fixed tensor with the required reach, and a sequence of realizations with uniform reach and metric error tending to zero. A curvature comparison alone does not give a numerical lower bound for the error of a single approximate realization.

## The actual metric at the pole

Write $r=1-y$, $L=2.335$ and $\omega=\pi/4$. The reference metric of the calculation has radial factors
$$
 J=\omega Lr+a_3r^3+O(r^4),\qquad D=L+O(r^3).
$$
The additional normalized common tensor is a quintic radial spline whose free coefficients vanish through order two at the pole. All its components are $O(r^3)$. This changes no second-order Cartesian metric jet. In angular coordinate $\alpha=\omega x$, the Gauss curvature at the pole is consequently
$$
 K_{\rm pole}=-\frac{6a_3}{\omega L^3}.
$$
The scalar coefficient $a_3$ comes from the actual saved comparison profile. It is independent of the subsequent four physical control positions and of every free common-tensor coefficient in this basis.

We recomputed the last-span quintic B-splines by exact rational Cox–de Boor operations, using the decimal configuration and the binary64 coefficients saved in the actual input. The non-base cubic coefficient is exactly
$$
 Q_3=\frac{864943778389828515625}{27237770546336759808}.
$$
The formula used for the full cubic coefficient is
$$
 \frac{a_3}{\omega}
  =10C-\frac{CK_0L^2}{2}-6L+\frac{Q_3}{\omega}.
$$
A strict enclosure of $\pi$ followed by outward conversion gives
$$
 -17.644230670712936
 \le K_{\rm pole}\le
 -17.644230670712930.
$$

The reproducible [script](../scripts/r940_enclose_the_fixed_polar_metric_curvature_and_compare_it_with_the_required_reach.py) and [parameters](../computations/20261211-fixed-polar-metric-curvature-versus-the-waist-diameter.json) for run 48720054482 reads the actual last \`pole-cubic-1.npz\` from the physical solve. Its output \`fixed-pole-curvature.json\` has SHA-256 \`1084de98ddf583a4d4a9ae2111d9d9d546a90fd286f5ded09973e8b4217d9d0b\`. The earlier double-precision polynomial fit gave $-17.6442306565$. The rational coefficient evaluation removes that fitting error.

## The geometric obstruction

The two opposite long-axis waist points already give
$$
 D_0\ge 2p>2.818849714060799.
$$
Any $C^2$ embedded surface with reach at least $D_0/10$ has
$$
 |\kappa_i|\le\frac{10}{D_0},\qquad
 |K|\le\frac{100}{D_0^2}\le 12.585085069367393.
$$
The principal-curvature bound follows by taking the limiting nearest-point normal tube at each point. It applies at the regular pole as well. The two intervals have a gap greater than $5.05914560134554$. Thus this exact common metric cannot occur on a surface meeting the required reach, even if the interior physical fields and their time interpolation are completely changed while retaining these waist points.

The same conclusion applies to a hypothetical sequence on this fixed material sphere with relative Gram error tending uniformly to zero and a uniform reach of at least $2p/10$. The induced distances converge uniformly to those of the fixed metric. Each induced metric has Alexandrov curvature bounded below by $-100/(2p)^2$. For a $C^2$ embedding this follows either from the continuous Gauss curvature or by $C^2$ approximation and passage to the intrinsic length metric. The lower triangle-comparison bound is preserved under compact metric convergence. The fixed metric would inherit that lower bound. Its smooth punctured pole neighborhood has Gaussian curvature tending to the strictly smaller displayed value, a contradiction. No convergence of the derivatives of the approximate first fundamental forms is assumed in this argument.

For a single finite error, the relevant quantitative test is a ball-area comparison. If
$$
 (1-\epsilon)g\le \widetilde g\le(1+\epsilon)g
$$
and the actual closed surface has reach at least $R$, every material disk $U$ whose points can be joined to its pole by $g$-paths of length at most $s$ satisfies
$$
 (1-\epsilon)\operatorname{Area}_g(U)
 \le 2\pi R^2\left(\cosh\frac{\sqrt{1+\epsilon}\,s}{R}-1\right).
$$
Indeed the image of $U$ is in the corresponding intrinsic ball of the actual surface. Its area is bounded by the complete-surface comparison with curvature at least $-R^{-2}$. This inequality gives a direct route to a finite-error bound when the full fixed coefficients are supplied.

## The physical continuation that exposed the obstruction

The [script](../scripts/r940_impose_the_same_actual_polar_gaussian_jet_on_the_cubic_material_tensor_family.py) and [parameters](../computations/20261211-common-pole-curvature-and-actual-cubic-world-positions.json) for run 48715964381 continued the actual cubic physical family and the same common tensor, with a penalty intended to impose the pole determinant at all its training clocks. A later direct basis check found that the saved mixed coefficient is twice the actual off-diagonal Hessian entry. Thus this old penalty used the wrong mixed normalization. Its diagnostic determinant mismatch below is the old algebraic penalty residual, and must not be read as a physical Gaussian-curvature mismatch. The common comparison tensor and the rigorous obstruction above are unchanged. Both reported stages saved their complete arrays. At the second stage the independent 17-time comparison found relative spectral error $0.0359903223721$, largest sampled focal quantity $1.14401735455$, and initial enclosing radius $1.48265170611$. The sampled determinant mismatch at 1,025 times was $0.00128269234$. These are diagnostic values for an unsuccessful solve.

Its last physical output \`pole-cubic-1.npz\` has SHA-256 \`ec4356de7255cebd02248440468f33a022a3ca6e68440693f8aed8bcb8b29628\`. It is a reproducible continuation input, but its comparison pole jet must be changed before seeking a feasible exact solution. The separate analytic parametrization that would enforce this same impossible determinant was therefore not launched.

The [area-potential formulation](./R940-a-shared-area-potential-gives-the-common-metric-and-a-direct-cartesian-hessian-solver-on-the-entire-cap.md) permits the common profile curvature to change during the search. The horizontal-support version uses the actual cap pole curvature $H^2/P^4$ in its profile and preserves the corresponding scalar pole jets. A successful new family still requires its own complete metric, normal-tube and fixed-input refinement checks.

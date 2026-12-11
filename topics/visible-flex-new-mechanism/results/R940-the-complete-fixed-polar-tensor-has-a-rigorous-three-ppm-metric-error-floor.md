# A finite error floor for the complete fixed polar tensor

The [fixed pole curvature calculation](./R940-the-fixed-polar-jet-of-the-cubic-tensor-family-exceeds-the-reach-curvature-bound.md) ruled out exact realization and error tending to zero. The following calculation uses **every saved angular coefficient** of the same common tensor and gives a finite lower bound. No physical derivative convergence or inference of curvature from a small pointwise Gram error is used.

For the common tensor in \`pole-cubic-1.npz\`, any realization retaining the specified waist and satisfying $\operatorname{reach}\ge D_0/10$ must have maximum relative Gram error
$$
 \epsilon>3.0338182492\,10^{-6}.
$$
In particular this fixed tensor cannot pass the topic's $10^{-6}$ threshold. This obstruction concerns the saved common tensor. Its pole data and interior coefficients remain adjustable in a new search.

## A material disk and an intrinsic ball

Use polar coordinate $r=1-y$ and angle $\alpha=\pi x/4$. Let $j=J/(\pi/4)$. The complete saved comparison metric is
$$
 g_{\alpha\alpha}=j^2(1+A),\qquad
 g_{\alpha r}=-jD\,B/\sqrt2,\qquad
 g_{rr}=D^2(1+C).
$$
The sign of the mixed component will not matter below. The functions $A,B,C$ contain the constant mode and all eight sine and cosine modes in the saved common tensor. Each radial coefficient is an exact quintic polynomial on $0\le r\le0.003$.

Let $U$ be this whole polar disk. The opposite long-axis waist points force
$$
 \operatorname{reach}\ge R,\qquad
 R=\frac{2p}{10}>0.28188497140607993.
$$
If the actual induced metric $\widetilde g$ has relative error at most $\epsilon$, then
$$
 (1-\epsilon)g\le\widetilde g\le(1+\epsilon)g.
$$
The image of every point of $U$ is reachable from the pole along its own radial material curve. If $s$ bounds all these $g$-lengths, the image of $U$ is contained in the actual intrinsic ball of radius $\sqrt{1+\epsilon}\,s$. The complete embedded surface has Gaussian curvature at least $-R^{-2}$. The area comparison therefore gives the necessary inequality
$$
 (1-\epsilon)\frac{\operatorname{Area}_g(U)}{2\pi}
 \le R^2\left(\cosh\frac{\sqrt{1+\epsilon}\,s}{R}-1\right).
$$

## Exact integration with angular envelopes

All saved scalar coefficients are read as their exact binary64 rationals. The decimal knots are interpreted exactly. Cox–de Boor recursion gives the last-span radial polynomials without fitting. The reference $j$ is an affine function of $1/\pi$, which is enclosed by strict decimal rational bounds.

For each of $A,B,C$, sum the absolute values of its polynomial coefficients mode by mode to obtain nonnegative polynomial envelopes $a_e,b_e,c_e$. Put
$$
 z=A+C+AC-\tfrac12B^2,\qquad
 z_e=a_e+c_e+a_ec_e+\tfrac12b_e^2.
$$
On the complete disk, $|z|\le z_e<0.000243496<1/10$. Taylor's theorem gives
$$
 \sqrt{1+z}\ge1+\frac z2-\frac{z^2}{6}.
$$
The full angular mean of $z$ is obtained exactly by Fourier orthogonality. For example,
$$
 \langle AC\rangle=A_0C_0+\tfrac12\sum_{j\ne0}A_jC_j.
$$
Thus
$$
 \frac{\operatorname{Area}_g(U)}{2\pi}
 \ge\int_0^{0.003}jD
       \left(1+\tfrac12\langle z\rangle-\tfrac16z_e^2\right)\,dr.
$$
The last integrand is polynomial apart from its explicitly enclosed factor $1/\pi$.

For the path bound, keep the constant Fourier coefficient of $C$ and add coefficientwise absolute envelopes for every nonconstant coefficient. This gives a polynomial $C_u$ with $C\le C_u$. Since $D>0$ and $\sqrt{1+C}\le1+C/2$,
$$
 s\le\int_0^{0.003}D(1+C_u/2)\,dr.
$$
Both integrals are evaluated as exact rationals with a directed enclosure for $\pi$. The code separately verifies positivity of $j/r$, $D$ and the normalized metric on the whole disk.

The hyperbolic cosine is bounded above by its first sixteen rational even-power terms and a geometric tail. Its argument squared is the rational number $(1+\epsilon)s^2/R^2$. Every subsequent term ratio is bounded by the first omitted ratio, so this upper bound has no quadrature or transcendental-rounding uncertainty.

## Certified numbers

The exact [script](../scripts/r940_certify_a_finite_common_metric_error_floor_from_the_complete_fixed_polar_disk.py) and [parameters](../computations/20261211-fixed-polar-disk-area-floor-with-all-angular-tensor-coefficients.json) for run 48720512242 gives
$$
 \begin{split}
 s&<0.007005192522647631,\\
 \frac{\operatorname{Area}_g(U)}{2\pi}
 &>0.00002453777282813151.
 \end{split}
$$
At $\epsilon=10^{-6}$, the left side of the necessary area inequality exceeds its right side by more than
$$
 9.981300590590622\,10^{-11}.
$$
At $\epsilon=3.0338182492\,10^{-6}$ the margin is still strictly positive. Rational bisection of this same sufficient obstruction puts its zero between
$$
 3.0338182492073423\,10^{-6}
 \quad\hbox{and}\quad
 3.0338182494915604\,10^{-6}.
$$
Only the lower endpoint is used for exclusion. Larger disks may give a weaker estimate because the coefficientwise angular envelopes grow. They are not needed for the conclusion.

The input is the actual last physical continuation artifact \`pole-cubic-1.npz\`, SHA-256 \`ec4356de7255cebd02248440468f33a022a3ca6e68440693f8aed8bcb8b29628\`. The report \`polar-ball-area.json\` has SHA-256 \`acaf661af08ac70bc9b511b88bc04305f325254fa2ceda78e9e52b063974f0f2\`. The report also retains the other tested radii. The result uses the full fixed tensor and the mandatory waist diameter, so changing the physical interpolation or increasing its numerical resolution cannot remove this error floor while preserving that tensor.

The ongoing area-potential and horizontal-support calculations change the common profile while searching and impose compatible pole jets from the outset. They will need to freeze their own successful profile and fields for the required independent refinement.

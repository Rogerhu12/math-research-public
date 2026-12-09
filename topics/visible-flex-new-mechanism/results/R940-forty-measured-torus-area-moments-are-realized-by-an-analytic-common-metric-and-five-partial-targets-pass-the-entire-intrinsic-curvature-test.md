# Forty physical harmonic area moments realized by an actual analytic torus metric

Let $H$ be positive definite with determinant one, let $A>0$, and fix a marked degree-one chart $z$ on the torus. For the real trigonometric polynomial $u$, set $g=Ae^u H^{-1}/Z$ in that chart, where $Z=\int e^u\,dz$. This metric has marked period matrix $H$, total area $A$, and normalized marked harmonic area density $e^u/Z$. Fix the forty distinct nonzero frequencies in the actual 93-phase physical measurement. No pair is opposite. Let $\psi$ consist of their forty cosines followed by their forty sines.

For a given real 80-vector $m$, take $u=u_0+a\cdot\psi$. The gradient of $L(a)=\log\int e^{u_0+a\cdot\psi}-a\cdot m$ is the discrepancy between the proposed and prescribed moments. Its Hessian is their covariance under the positive density. On a Euclidean ball of radius $s$ about a trial coefficient let $B$ be the sum of absolute Fourier coefficients at its center. Then
$$
D^2L\succeq \tfrac12\exp[-2(B+\sqrt{40}s)]I.
$$
Indeed, $|\psi|=\sqrt{40}$. For a unit direction $d$, minimize $\int(d\cdot\psi-c)^2$ over constants. On unweighted Haar measure the minimum is $1/2$ by orthogonality. The normalized positive weight has the displayed exponential lower bound. If the norm of the enclosed gradient at the trial coefficient is smaller than this eigenvalue bound times $s$, the gradient points outwards throughout the boundary. The minimum on the compact ball therefore lies in its interior. The global strict convexity gives a unique root. This test certifies all eighty moment equations at once.

## Actual targets

Take the previous analytic metric as the reference. Translate the previously measured common positive physical mixture into the reference gauge, then interpolate its forty complex numbers with the reference moments by the fraction in the first column. The stored real and imaginary binary64 values define the prescribed vector exactly. The physical states used to choose that vector came from numerical harmonic solves. The analytic moment equations and the intrinsic tests below are directed continuum results. The alignment comparisons refer to the measured physical states.

| Fraction | Certified coefficient radius | Lower bound at a true point for $r^2|K|$, if above one | Whole curvature and positive mass | Constructed upper for 93-phase harmonic mismatch |
|---:|---:|---:|---|---:|
| 1 | $2^{-31}$ | 1.23357445 | Fails the curvature gate | .00105826637 |
| 3/4 | $2^{-32}$ | 1.11478581 | Fails the curvature gate | .00112349012 |
| 1/2 | $2^{-33}$ | 1.00389307 | Fails the curvature gate | .00119704532 |
| 1/4 | $2^{-34}$ | | Passes, positive mass above 19.98045 | .00139536957 |
| 1/8 | $2^{-34}$ | | Passes, positive mass above 20.50552 | .00154573267 |
| 1/16 | $2^{-34}$ | | Passes, positive mass above 20.82366 | .00162091421 |
| 1/32 | $2^{-34}$ | | Passes, positive mass above 20.99581 | .00165850499 |
| 1/64 | $2^{-34}$ | | Passes, positive mass above 21.08252 | .00167730038 |

These are separate choices of the fixed intrinsic tensor on the same physical data. For the full prescribed vector the physical mismatch lower was .00102241628. At one quarter it was .00139536943. The original reference comparison gave .00169609541. The first three failures occur in the specified 80-parameter exponential family with the remaining log-density coefficients fixed. Varying other Fourier coefficients of the **area density itself** preserves these forty moments when the added frequencies lie outside the measured set and the density stays positive. Those physical inputs require their own curvature check.

To transfer the tests from the computed center to the exact root, let $e=\sqrt{40}s$ and $d=s\sqrt{\sum_k [(2\pi)^2 k^THk]^2}$. The log exponent varies by at most $e$, and $P=-\Delta_Hu$ varies by at most $d$. The curvature formula $K=ZP e^{-u}/(2A)$ gives an upper factor $e^{2e}$ after allowing the change in $P$, and the reverse bound has factor $e^{-2e}$. The argument lowered the center acceptance threshold accordingly and transferred actual pointwise failures separately. The positive curvature mass is $\frac14\int |P|$. The transfer costs at most $d/4$. The radius used for all rows exceeds $2.63482161375/10$ by one last outward round. A failure at this diameter upper alone does not exclude a smaller actual required radius. It does exclude that chosen intrinsic curvature budget. The current certificate concerns continuum intrinsic data and finite physical comparisons. Global common isometry remains open.

[Exact exponential-moment source](../scripts/r940_realize_the_full_observed_torus_harmonic_moment_vector_by_a_positive_analytic_common_tensor_and_certify_its_entire_curvature.py) at `5121519771dec46ce7ec8304870219e52cea7a49`. Native run `48198300646`, job `147943751189`, artifact `16234388470`, SHA-256 `3c6f0fb87d103d4444c17a54c2fdbb885cd77478d724d54f697558399696196a`. The earlier configuration `52031427` was missing its directed Fourier import and produced no scientific result. The successful configuration was `0613af9ddf3ee8027602368e8d5e207f663a134b`.

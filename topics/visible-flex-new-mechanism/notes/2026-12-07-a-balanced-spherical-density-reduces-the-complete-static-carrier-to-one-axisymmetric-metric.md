# A balanced spherical density reduces the static carrier to one rotational metric

The new input is one actual complete static sphere with a positive-width periodic flat band and a genuine circular rigid seat. It is not yet a sphere with an intrinsic circle action. The purpose of this reduction is to solve that single full-surface condition before creating the loaded moving family. It does not assume that a local rigid seat supplies the missing cap metric.

## Exact balancing and the isometry group

Let \(X:\mathbb S^2\to\mathbb R^3\) be exact orientation-preserving conformal coordinates of a complete embedded sphere, with
\[
X^*e=\rho(n)g_{\rm round},\qquad \rho>0.
\]
Normalize its area measure by
\[
d\nu=\rho(n)\,dA_{\rm round}/\int\rho\,dA_{\rm round}.
\]
This positive nonatomic measure has a unique conformal barycenter in the hyperbolic three-ball. The barycenter is equivariant under Möbius transformations, and after moving it to zero the resulting measure has Euclidean first moment zero. These standard barycenter facts are described in the primary paper by [Cantarella and Schumacher, *Computing the conformal barycenter*, arXiv:2004.03958, Definition 5.1 and Theorem 5.9](https://arxiv.org/pdf/2004.03958); see also [Douady and Earle's original paper](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/6388-11511_2006_Article_BF02392590.pdf).

Here is the application to the carrier. Each orientation-preserving intrinsic isometry is Möbius in exact conformal coordinates and preserves \(\nu\). Equivariance and uniqueness force it to fix the conformal barycenter. In coordinates where this point is zero, every such Möbius transformation belongs to \(SO(3)\). Conversely, a round rotation preserving the balanced density preserves \(\rho g_{\rm round}\). Thus the complete orientation-preserving isometry group is exactly
\[
 \{R\in SO(3):\rho(Rn)=\rho(n)\text{ for every }n\}.
\]
In particular, a nontrivial effective intrinsic circle action exists if and only if, in these balanced coordinates,
\[
 \rho(n)=f(a\cdot n)                                      \tag{1}
\]
for some unit axis \(a\) and one positive scalar function \(f\). An arbitrary unbounded Möbius search is unnecessary for this symmetry test: balancing fixes its three noncompact parameters, leaving a search over the rotation axis. This avoids making a small least-squares residual by concentrating an asymmetric region into a tiny spherical cap.

For completeness, the barycenter can also be viewed as the unique minimizer of the hyperbolic Busemann potential
\[
 \Psi(v)=\int_{\mathbb S^2}
 \log\frac{|n-v|^2}{1-|v|^2}\,d\nu(n).
\]
For positive continuous density, the logarithmic numerator has a uniform finite lower bound as \(v\) approaches the boundary, while the denominator makes \(\Psi\) proper. Along hyperbolic geodesics its Hessian is the average of the positive semidefinite forms \(I-V_n\otimes V_n\). Full support makes that Hessian positive definite. The zero condition at the origin is \(\int n\,d\nu=0\). These observations explain the normalization used here; the numerical routine still reports its actual finite residual.

## The already exact band fixes the material clock

Write the desired band metric as
\[
g=dv^2+A(v)^2ds^2,\qquad s\in\mathbb R/L\mathbb Z,
\]
and put \(\sigma=2\pi/L\), \(u(v)=\int_0^v A(\xi)^{-1}\,d\xi\). The exact conformal sphere coordinates on the band can be written
\[
 n(s,v)=\bigl(\operatorname{sech}(\sigma u)\cos(\sigma s),
 \operatorname{sech}(\sigma u)\sin(\sigma s),\tanh(\sigma u)\bigr).
\]
In this chart,
\[
 g=\frac{A(v)^2\cosh^2(\sigma u(v))}{\sigma^2}\,n^*g_{\rm round}.
                                                               \tag{2}
\]
For the central flat band \(A=1\), the density is
\(1/[\sigma^2(1-z^2)]\). Formula (2) prescribes true band jets for a later global coordinate or shape solve; it must not be replaced by a triangle interpolation on the hard band.

The full negative-curvature shoulders make the flat band a maximal intrinsic flat component. A connected circle action preserves it. Its action on the finite flat cylinder is translation in \(s\); an element with zero translation fixes an open set and, as a Möbius transformation in exact global coordinates, is the identity. Hence an effective circle action makes one full material circuit exactly once, up to orientation. A required arc shift \(h\) corresponds to round angle \(2\pi h/L\). No separate guessed material trajectory is needed.

A rigid replacement on a true constant-curvature seat has time-independent pulled-back metric when it is carried by that actual local rigid motion. The outside carrier's metric is preserved by (1). The seam must match the real seat through two jets. This gives the common-metric construction only after the complete condition (1), the genuine replacement, and the global geometric bounds have all been established.

## A scalar uniform error gives an all-time metric bound

Suppose the coordinates are exact, the hard band is fixed as in (2), and there is a positive axisymmetric target density \(\bar\rho\) with the uniform bound
\[
 |\log\rho(n)-\log\bar\rho(a\cdot n)|\le\eta
 \quad\hbox{on all of }\mathbb S^2.
\]
For every rotation \(R_t\) about \(a\), the fixed target metric is
\(g_*=\bar\rho(a\cdot n)g_{\rm round}\). The pulled-back carrier metric under
\(X\circ R_t\) lies between \(e^{-\eta}g_*\) and \(e^\eta g_*\), simultaneously for all time. Its relative Gram spectral error is at most \(e^\eta-1\). On an exactly prescribed band, the target and actual band metrics agree, so a fixed rigid replacement metric can be joined to \(g_*\) there.

This is a uniform continuum implication, not a conclusion from sampled density values. Finite chart distortion, interpolation error, unresolved physical geometry and the fixed-metric refinement requirement all remain separate obligations. An axis fit with a small sampled RMS does not establish (1).

## Actual input and immediate computation

The retained single carrier is original run **47814749864**, job **146613939784**, scientific source blob **4fd1f50fadc87a7fe07a8ec5da3543dcb7ef35a6**. Artifact **16057786721**, **10,787,071 bytes**, SHA256 **fd4e8d06fec146247dee811c1d4afd2f64bb6f0affee51808115d31e543622b2**, contains the complete 116,994-vertex and 233,984-face sphere, its true two-jets, actual hard rows, pole jets and soft-only deformation mask. It is the input to a new whole-sphere coordinate and balanced-density diagnosis. Its original construction and shoulder integrations are not repeated.

The six-dimensional two-image registration on the earlier entropy-Wells field is [already completed and recorded](2026-12-07-whole-sphere-uniformization-separates-physical-shape-from-material-registration.md). The present input, equation and purpose are different: produce a rotational intrinsic metric on one complete static carrier while preserving the actual broad rigid seat.


## First actual complete spherical coordinates, 2026-12-07

**Finite numerical evidence; no intrinsic circle action is established.** The first
native calculation is run **47819206143**, job **146629050122**, triggered by
**fe52d28680ec5c096aab6176cd95eff6c09b3d49**. The source blob is
**60197ca56093190d6b109bb468a1cc30a71278aa** and configuration blob
**bd4b6214821940a6418631d3354d675a514ed2d9**. It restored the original complete
physical carrier, without reintegrating the shoulder or changing a physical point.

All 233,984 triangles of the 116,994-vertex radial sphere were positively oriented
and the degree was 1. The actual minimum world edge singular value was
1.0609122949e−7, and the minimum triangle singular ratio was 5.2109885033e−7.
The conformal-distortion diagnostic therefore uses an SVD directly, without
forming a squared-condition Gram matrix. The radial map had maximum element
Beltrami magnitude .776237787 and area weighted RMS .334136244.

The first FLASH map also had degree 1 and no nonpositive spherical triangle.
Its maximum/RMS Beltrami magnitudes were .867303091/.026821692. Eighty accepted
orientation-preserving harmonic updates, with 37 rejected step sizes, reduced
the energy 12.5937503142 to 12.5843543373 and the maximum/RMS distortion to
.433984496/.018027512. These are measured finite coordinate errors, not exact
conformal coordinates.

Four actual Mobius updates balanced the physical vertex-area measure. Its mean
norm fell from .3227541355 to **1.0576951051e−15**; the final three Hessian
eigenvalues were .597166991, .634500760 and .768332249. The largest vertex mass
was .000249171, below one half. The final balanced map still had degree 1 and
no flipped face; its maximum/RMS element distortion was
**.410874225/.016314964**. The small discrete barycenter residual does not
remove the coordinate or quadrature errors.

The subsequent first axis test stopped before any axis fit completed: a fixed
192-nearest-face-center shortlist missed two query rays. It did not show a
hole in the positive degree-one spherical mesh. The preserved chart is now
used unchanged by a separate source which expands the shortlist and, if
necessary, examines all actual triangles. A failed containment test cannot be
replaced with a nearest-face sample. FLASH, the eighty harmonic steps and the
completed barycenter calculation are not repeated.

The original receipt records **270.118158060 seconds** including imports and
the failed lookup. Its partial artifact is **16059858206**, **12,874,315 bytes**,
SHA-256
**7ca5c9401b11bda812c9fad40062920c086b76e3656cb2bbe05e04978d157977**.
It contains the original physical mesh, all raw and corrected spherical
coordinates, the entire harmonic history, the balanced chart and the actual
barycenter history. The complete physical carrier itself remains unchanged.


## The unstarted axis fit is now actually completed

Run **47821303691**, job **146636215361**, trigger
**d62c967d7f4796dd3816ad42f9ae5859c8296e47**, restored every saved physical and
balanced spherical vertex unchanged. Its source blob is
**1f5970e4f80b2fe3c0ea16027704efc1a2d2024a**, configuration blob
**65788158da47fd2543f0e1e67d57ae9e1bb94448**. The containing-face search needed
at most 3072 candidates; no nearest-face substitute was used. The run made
zero FLASH calls, zero harmonic updates and zero barycenter updates.

Nineteen finite axis starts were evaluated on 24 Gaussian latitudes and 64
longitudes. Three actual BFGS fits were independently evaluated on 72 Gaussian
latitudes and 193 longitudes:

| Fit | Actual iterations | Solver status | Held log-density RMS | Held maximum absolute deviation |
|---|---:|---|---:|---:|
| 1 | 1 | precision loss | .094190395 | .396759053 |
| 2 | 11 | precision loss | .094252985 | .395812983 |
| 3 | 9 | success | **.094171364** | **.396524231** |

The last fitted axis in the saved balanced coordinates was
(.5710102341,.4575675119,−.6816005316); its largest measured within-latitude
log-density range was .737407735. The vertex log-density range was
[1.8064127582,3.3519277506]. These fits do not certify a global axis optimum.
The previously measured conformal errors also remain, so the residual cannot
be read as an exact metric lower bound.

The physical shape never changed. This completes its first spherical
representation and rotational-density diagnostic, and the same fixed
carrier diagnostic is not continued merely by increasing its budget.
The next task changes the actual soft physical shape, jointly with sphere
coordinates and a radial metric whose genuine flat collar is preserved.

The fit itself took **3.337454302 seconds**; the native receipt including imports
records **3.906036062 seconds**. Artifact **16059907816** is **6,361,687 bytes**,
SHA-256
**ad6f40513a57d167fcdaf68454c806e7157759a4d34555a397419cc5a38fe908**.
It retains the actual fit starts, all three held residual arrays, the balanced
sphere, vertex densities, fitted axis and unchanged physical mesh.

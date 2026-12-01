# R1271. Exact transverse integration of the volume of the frozen Run163 Cartesian word

**Proved for the represented finite word.** For any two rational phases of the same Run163 F3 word, the program accompanying this paper eliminates the complete transverse circle algebraically and encloses the remaining one-dimensional integrals. The output is an interval for each continuous surface's oriented volume integral. If the two surfaces are embeddings and their absolute-volume intervals are disjoint, their unmarked images have strictly positive Hausdorff distance modulo all Euclidean isometries. Establishing those embeddings and obtaining an actual F3 word are separate matters. No calculation of a Run163 candidate was made in preparing this result.

[R625](R625-second-volume-moment-quotient-bound-and-fixed-caps.md) and [R716](R716-asymmetric-fixed-caps-and-centred-volume-moment.md) give volume-moment witnesses for other assemblies, including the correction for a moving centroid. R761 proves a volume gap for its own field. The numerical audits of earlier runs and Run163's own quadrature also report volumes. Here the new object is the complete longitudinal integrand of the *actual* Run163 finite spline/Hermite word, with all eight cardinal projections and both warps. Its method of evaluation neither triangulates the torus nor samples in the transverse angle.

## 1. The surface and its six transverse basis functions

Use $u\in\mathbb R/\mathbb Z$, $\theta=2\pi u$, $q=\theta+({\rm ECC}/4)\sin(4\theta)$, and material angle $v\in\mathbb R/(2\pi\mathbb Z)$. This is a positive material change of longitude, independent of time $t$. Let $F=F_t$ be exactly the position of the Run163 geometry source of 15794 bytes, Git `4000c94cf90a49e3304635703218354391d4a812`, with the certified input identification in §4. Fix $t$ throughout this section. In the following formula a vector independent of $u,v$ can be left out. On a closed doubly periodic surface this only changes the integral by a constant vector paired with $\iint F_u\times F_v\,du\,dv=0$. Indeed $2F_u\times F_v=\partial_u(F\times F_v)-\partial_v(F\times F_u)$. The program omits the common phase origin of the base field on precisely this ground.

The base position has the form $G(u)+C(u)\cos v+S(u)\sin v$. Here $G$ is the actual developed Hermite primitive, with the three stored primitive columns contracted by $(1,{\rm ECC}\cos(\pi t),-{\rm ECC}\sin(\pi t))/2$. With the two actual orthonormal directors $L,N$ of the source and its angle $\psi$, the two oscillatory vectors are
$$
 C=\rho(L\cos\psi+N\sin\psi),\qquad S=\rho(-L\sin\psi+N\cos\psi).
$$
The base directors use the physical finite heading Hermite table. The proof makes no analytic Bishop assumption. The phase origin is the sole omitted translation.

The two independent additions to the base position use the fixed $80\times80\times3$ coefficient tensor with its *initial* longitudinal warp, and the $176\times176\times3$ tensor $\sum_{\ell=0}^7 tT_\ell(2t-1)c_\ell$ with the *moving* warp. For either tensor let $U(q,v)=\sum_{ij}d_{ij}B_i(\omega(q))B_j(v)$, with the angular hierarchy and material arguments of the corresponding tensor. Its contribution is exactly
$$
 U(q,v)-\sum_{h=0}^3L_h(q)\left[
 \frac{U(q_h,0)+U(q_h,\pi)}2+
 \frac{U(q_h,0)-U(q_h,\pi)}2\cos v\right],
 \quad L_h(q)=\frac{1+2\cos(q-q_h)+\cos(2q-2q_h)}4,\quad q_h=h\pi/2.     \tag{1}
$$
Thus the second term changes the constant vector and the cosine vector; it must be included before computing a determinant. The remaining $v$ dependence is a periodic piecewise cubic. At F3 every knot of either transverse hierarchy is among the 256 equally spaced knots, including the wrap. Partial occupancy of the finest generation changes the coefficients but introduces no other knot.

Set $h=2\pi/256$, $v_j=jh$ and $v=v_j+h\xi$ on panel $j$, $0\le\xi\le1$. On this panel,
$$
 F(u,v)=\sum_{i=0}^5 a_i(u)\phi_i(\xi),\qquad
 (\phi_0,\ldots,\phi_5)=(1,\xi,\xi^2,\xi^3,\cos(h\xi),\sin(h\xi)).       \tag{2}
$$
The polynomial coefficients of a program B-spline on this panel can be obtained with exact rational arithmetic. If its values and $\xi$ derivatives at the two ends are $b_0,d_0,b_1,d_1$, they are
$$
 b_0,\quad d_0,\quad3(b_1-b_0)-2d_0-d_1,\quad2(b_0-b_1)+d_0+d_1.
$$
These data are dyadic or rational because the spline argument in normalized circle coordinates is affine on this grid and the cubic coefficients are rational. Add the corrected constant vector to $a_0$. If $C,S$ now denote the corrected vectors, then
$$
 a_4=C\cos v_j+S\sin v_j,\qquad a_5=-C\sin v_j+S\cos v_j .
$$
Identical linear operations on the actual $u$ derivatives give $a'_i$. In particular the $q$ derivative of each cardinal in (1) is multiplied by $2\pi(1+{\rm ECC}\cos4\theta)$. The entered displacement at time zero is part of the actual initial surface.

## 2. A single set of ninety moments covers all panels, coefficients and phases

Let
$$
 D_{ikj}=\int_0^1\phi_j(\phi_i\phi'_k-\phi_k\phi'_i)\,d\xi,
 \qquad 0\le i<k\le5,\qquad 0\le j\le5.
$$
These ninety scalar constants depend only on $h$. The complete local flux is
$$
 \int_0^1 F\cdot(F_u\times F_\xi)\,d\xi
   =\sum_{i<k}\sum_j D_{ikj}\ a'_j\cdot(a_k\times a_i).                    \tag{3}
$$
Expand the determinant in its three factors. Pair the $(i,k)$ term with its $(k,i)$ term; terms $i=k$ vanish. The indicated sign follows from $\det(a_i,a'_j,a_k)=a'_j\cdot(a_k\times a_i)$. In this formula $h$ from $dv$ has already canceled the $1/h$ from $\partial_v$. Multiplying by an additional panel width would give an incorrect volume.

A finite recurrence computes every moment. Represent each $\phi_i$ by $\xi^d e^{imh\xi}$ with its complex coefficient, using $m=0,\pm1$. Differentiation gives the two elementary power and frequency terms. Multiply the three finite expressions. For each term use
$$
 J_{d,0}=\frac1{d+1},\qquad J_{0,m}=\frac{e^{imh}-1}{imh},\qquad
 J_{d,m}=\frac{e^{imh}-dJ_{d-1,m}}{imh}\quad(d>0,\ m\ne0).              \tag{4}
$$
Integration by parts proves (4). Only $|m|\le3$ occurs. All inputs of (3) are real, so taking the real part of the computed moments preserves the exact constants. Cancellation in a small-frequency recurrence may widen a numerical enclosure. Complex ball arithmetic encloses that cancellation rather than assuming accurate trailing digits.

For each $u$ sum (3) over the 256 panels and divide by 3. Its integral for $0\le u\le1$ is the oriented flux
$$
 V(t)=\frac13\iint_{\mathbb T^2} F_t\cdot(F_{t,u}\times F_{t,v})\,du\,dv.  \tag{5}
$$
Equation (5) is meaningful for any such periodic $C^2$ word. For an embedded torus the divergence theorem identifies its absolute value with the volume of the bounded complementary component, for either orientation. If two such absolute values differ, no element of $E(3)$ takes one boundary to the other. A sequence of approximate congruences of compact nonempty surfaces with Hausdorff errors tending to zero would have bounded translations; compactness of $O(3)$ then gives an exact congruence on passing to a subsequence. Thus the quotient Hausdorff distance is strictly positive. Equal or overlapping volume enclosures give no converse.

## 3. Enclosure of the remaining longitudinal integral

The executable uses arbitrary-precision real and complex balls in python-flint 0.9.0. NumPy reads the original NPZ members; its floating point arithmetic is not used for the flux. Each input float is converted by its exact binary rational value before the algebra above. The parameters read from the archive include the actual $A,K_{\rm heading}$ and heading jets. For each of the two rational times, divide $[0,1]$ at every actual knot/deck crossing of $w/\pi=4u-t/2$. Further divide each resulting span into the declared positive number of equal rational pieces. On one such piece $I$, use the two exact end values of normalized Hermite coordinate to enclose the true value and $u$ derivative by de Casteljau and its differentiated control polygon. Apply the actual orthogonal deck and position increments. Use the computed derivative of the stored, closed heading, and the actual elementary $\sin,\cos,\operatorname{asinh}$ frame. No unchanged coordinate is silently discarded when the surface is moved to the common origin described in §1.

The normalized longitudinal warp and its derivative are
$$
 \omega=u+\frac1{8\pi}\arctan
 \frac{(1-B)\sin w\cos w}{B+(1-B)\sin^2w},
 \qquad \omega_u=\frac12\left(1+\frac{B}{B^2+(1-B^2)\sin^2w}\right).
$$
Use $t=0$ for the frozen tensor evaluation, including its anchor values, and the selected $t$ for the other tensor. All denominators have a strictly positive lower bound on the entire input. For the base surface use $V^2=1-A^2+A^2\sin^2w$, and for $\psi_u$ use the separate $B^2+A^2\sin^2w$. If a spline segment or periodic support might meet the interval, enclose the function and its first derivative on *each* intersecting polynomial branch and take a hull, including zero for a possible exterior part. The normalized warp differs from $u$ by less than $1/16$; for the coarsest grid of eight, or any finer grid, only point-support centers translated by $-1,0,1$ can contribute. This accounts for all deck crossings.

Apply (3) to the interval enclosures of all $a_i(I),a'_i(I)$ with the same constants (4). The result multiplied by $|I|/3$ and summed over the panels encloses the true contribution of this full longitudinal cell. Sum the outward endpoints as exact rationals. The simple range enclosure can be too pessimistic on a coarse span. For this one fixed finite word, the elementary-function and polynomial branches have bounded operations on compact ranges and the physical first jets agree across each branch join. As the longitudinal cells shrink and ball precision increases, the overestimates of the integrand shrink uniformly. Formula (4) uses only finitely many fixed nonzero denominators. Hence for any given positive absolute-volume gap at the specified times there are finite subdivision and precision choices that separate the resulting two intervals. A fixed chosen budget may finish with overlap; this is recorded as an unresolved witness, with both enclosures preserved.

The library documentation describes the real ball bounds, unions, intersections, and matrix multiplication used here. This use does not rely on a non-rigorous floating quadrature error estimate. [python-flint real balls](https://python-flint.readthedocs.io/en/latest/arb.html) and [real ball matrices](https://python-flint.readthedocs.io/en/latest/arb_mat.html).

## 4. Executable and actual-original provenance

The complete independent reader is `scripts/run163_periodic_torus/run163_transverse_volume_certificate.py`, 19863 bytes, Git `f7eb9df554f68bd858da778d446b173de6013e78`, SHA256 `cdff5a0807e03275c48c0076e28950dc1ef1dbcdf8ac9b67ef53727d222c6705`. It does not modify the eight-file Run163 scientific delivery (`d0378b86dddbb7a24016cf76a38debf1a76d9113`). Its inputs are the complete original selected frozen D3 NPZ, actual F3 complete NPZ and original frozen-metric JSON. An external JSON binding gives the actual `source_commit`, `original_root_run`, `archive_run`, `archive_id`, `archive_sha256`, and member SHA256 fields `frozen_npz_sha256`, `f3_npz_sha256`, `frozen_json_sha256`. The producer of this binding must take the archive metadata from the actual public API and match the downloaded whole archive digest before extracting its members. The standalone numerical reader checks the three actual member digests against it. It checks the scientific eight-file identities, the selected seed, original D3/F3 status and step counts, whole stored-word and primitive hashes, matching frozen binary coefficients and primitive arrays, and the complete metric coefficient descriptor.

The `integrate` command requires those three paths, the binding, two original rational times, the chosen bit precision and count of longitudinal subdivisions per actual span, and an explicitly named output partition. For example the argument pattern is

```text
integrate --binding ACTUAL.json --frozen-npz frozen_input.npz --f3-npz complete.npz \
  --frozen-json frozen_metric.json --times 0 1 --bits PRECISION \
  --subdivisions DIVISIONS --part INDEX/PARTS --out PART_DIRECTORY
```

Partition indices run from 0 through `PARTS-1`. All partitions share the same scientific binding, times, precision, original budget and program hash. Each stores every returned cell's two rational endpoints and its integral enclosure, with resumable identity. The `combine --parts ... --out ...` command reads every complete partition and every cell, checks exact sub-sums and the complete rational cover of the full longitude, and produces the two absolute intervals and their nonnegative separation lower bound. Both times are covered on every partition. The original full time-series, fit and mesh budgets continue independently.

No actual parent or synthetic fallback was used to prepare this reader or proof. Disjoint intervals would verify the image-change component of the task for this finite field after its two embeddings are established. A single finite separation does not give convergence to a common-metric motion or a separation bounded away from zero for a limiting family.


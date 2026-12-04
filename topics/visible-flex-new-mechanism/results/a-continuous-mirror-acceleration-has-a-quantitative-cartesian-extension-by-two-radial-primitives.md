# A continuous mirror acceleration has a quantitative C² extension by two radial primitives

This result concerns one actual Cartesian position correction. It gives a bound which does not involve derivatives of a continuous prescribed angular second derivative. It replaces the unbounded radial Taylor propagation diagnosed in [the returned complete mirror lift](../notes/2026-12-04-47235882272-every-quarter-chord-fits-the-frozen-radius-and-the-real-collar-defect-is-separated.md). The corresponding finite implementation is in [the original-material rolled bridge](../scripts/r938_rebuild_the_rolled_quadrants_in_original_disk_labels_with_a_uniform_second_jet_extension.py), source blob 7d70eab6396e64b6b632cb92f1ee10f32ce99eb5. A position extension by itself does not establish a metric, an embedding, or a normal-tube radius.

## The exact operator

Let C:I→R³ be continuous, let A be any twice continuously differentiable primitive with A''=C, and fix λ>0. On the region s±λh∈I define

$$
Z_\lambda(s,h)=
\frac{A(s+\lambda h)+A(s-\lambda h)-2A(s)}{2\lambda^2}.
\tag{1}
$$

Affine choices in A cancel. This is a C² function because it is a linear combination of C² compositions. Its entire second jet on the mirror h=0 is

$$
Z=Z_s=Z_h=Z_{ss}=Z_{sh}=0,\qquad Z_{hh}=C(s).
\tag{2}
$$

In particular the actual mirror position, radial tangent, transverse tangent and radial second derivative remain unchanged. If a base Y has angular second derivative Yhh(s,0), choose C to be the prescribed difference; then Y+Z realizes the desired angular second derivative without substituting an independent second fundamental form into the reader.

For a=λh, the exact derivatives are

$$
Z_s=\frac{A'(s+a)+A'(s-a)-2A'(s)}{2\lambda^2},
\qquad
Z_h=\frac{A'(s+a)-A'(s-a)}{2\lambda},
$$

$$
Z_{ss}=\frac{C(s+a)+C(s-a)-2C(s)}{2\lambda^2},
\quad
Z_{sh}=\frac{C(s+a)-C(s-a)}{2\lambda},
\quad
Z_{hh}=\frac{C(s+a)+C(s-a)}2.
\tag{3}
$$

Thus no derivative of C occurs in the six physical derivatives used for first and second fundamental forms.

## Bounds, including continuity at a radial switch

Write M=sup|C| on a compact interval containing all arguments. If ω(ρ)=sup{|C(x)−C(y)|:|x−y|≤ρ}, then

$$
|Z|\le \tfrac12Mh^2,\quad
|Z_h|\le M|h|,\quad
|Z_s|\le M|h|/\lambda,
$$

$$
|Z_{hh}|\le M,\quad
|Z_{sh}|\le M/\lambda,\quad
|Z_{ss}|\le 2M/\lambda^2.
\tag{4}
$$

For sharper local estimates,

$$
|Z-\tfrac12h^2C(s)|\le\tfrac12h^2\omega(|a|),
\qquad |Z_h-hC(s)|\le |h|\omega(|a|),
$$

$$
|Z_s|\le \frac{|h|}{2\lambda}\omega(2|a|),\qquad
|Z_{ss}|\le \frac{\omega(|a|)}{\lambda^2},
$$

$$
|Z_{sh}|\le \frac{\omega(2|a|)}{2\lambda},\qquad
|Z_{hh}-C(s)|\le\omega(|a|).
\tag{5}
$$

For example, the first bound follows from the positive triangular-kernel identity

$$
Z(s,h)=\frac{h^2}{2}
\int_{-1}^{1}(1-|t|)\,C(s+\lambda ht)\,dt.
\tag{6}
$$

The kernel has integral one. The formula for Zs can be written as an integral of C(s+t)−C(s−t), which gives its bound in (5). The other estimates follow directly from (3).

Equations (3) and (5) remain valid where C is only continuous across a radial knot. They prove the complete two-jet limit (2) uniformly on every compact mirror interval; one does not assume C' or C'' exists there. Taking λ larger reduces the crude radial and mixed derivative bounds but samples a wider radial interval λ|h|. This is a concrete geometric tradeoff rather than a free regularity improvement.

## Compact angular support with explicit Hessian constants

Let χ be an even C² cutoff supported on [−1,1], identically one near zero, with zero two-jet at the ends of its support. Let cj=sup|χ^(j)| for j=0,1,2, and use a constant angular width w>0. Define

$$
H(s,h)=\chi(h/w)Z_\lambda(s,h).
\tag{7}
$$

It retains (2) and is zero through order two outside |h|≤w. The product rule and (4) give

$$
|H|\le c_0Mw^2/2,\qquad
|H_s|\le c_0Mw/\lambda,\qquad
|H_h|\le Mw(c_0+c_1/2),
$$

$$
|H_{ss}|\le 2c_0M/\lambda^2,\qquad
|H_{sh}|\le M(c_0+c_1)/\lambda,
$$

$$
|H_{hh}|\le M(c_0+2c_1+c_2/2).
\tag{8}
$$

These are actual Cartesian bounds. They do not imply a small geometric principal curvature if the base tangent metric becomes nearly singular. Such a geometric conclusion additionally needs the tangent eigenvalue lower bound and the connection correction stated in [the full-position step estimate](full-latitude-polynomial-metric-gates-and-second-derivative-control-for-a-physical-mirror-bridge.md).

Four disjoint angular collars can be handled independently. Vector reflection parities must be imposed on the same position; at a mirror, C must have the components required by those parities. This is why the current implementation sets the forbidden transverse Cartesian component of C to zero.

## True hard germs and an explicit limitation of corner windows

Suppose C has been continuously extended by zero beyond both ends of [0,L]; this requires C(0)=C(L)=0. Integrate that extended C twice and use (1) on the whole real line. A constant or affine continuation of A follows automatically on the exterior.

If C vanishes on true end intervals [0,b] and [L−b,L], choose a C² radial cutoff q equal to zero on smaller end intervals and to one wherever C may be nonzero. Then qC=C, so qH preserves the exact prescribed mirror second derivative everywhere while giving identically zero full corrections near both hard rims. Its new derivative bounds are obtained from

$$
(qH)_{ss}=qH_{ss}+2q'H_s+q''H,\qquad
(qH)_{sh}=qH_{sh}+q'H_h.
\tag{9}
$$

In particular a narrow radial window still has its explicit q' and q'' cost. The construction eliminates C'' from the extension; it does not make an arbitrarily short cutoff harmless.

An alternative window depending on s and h needs its own full product-rule bounds. In particular, a rounded distance sqrt(h²+η²) is positive at h=0. If the window has not reached one there, the actual mirror second derivative is q(s,0)C(s), not C(s). The current finite rolled-bridge reader therefore independently reports all six actual mirror discrepancies and all fixed-metric axis errors; the parent axis certificate is not silently inherited through a window.

## What is not implied for an arclength remapping

The operator is C² for continuous C. It need not have a continuous mixed derivative Zssh. A finite quadrature length computed from |Yu| and differentiated twice in s may require exactly that extra derivative at its quadrature nodes. One cannot call that finite length C² solely because Y is C².

There are separate valid routes: use a continuum length argument with an integration-by-parts identity and its stated hypotheses; assume and verify sufficient additional regularity of C; or use a higher-order positive smoothing construction and derive its actual derivatives. The already proved [continuum full-speed construction](R938-a-quarter-latitude-can-attain-its-full-prescribed-speed-while-keeping-both-physical-mirrors-and-both-spindle-rims.md) and the current finite primitive-spline implementation have different hypotheses and error terms. Neither is replaced by (1).

No scientific numerical solve was performed for this lemma. It is an exact identity and set of bounds for a single position, intended to keep the next full-metric and normal-ball computations tied to that same position.

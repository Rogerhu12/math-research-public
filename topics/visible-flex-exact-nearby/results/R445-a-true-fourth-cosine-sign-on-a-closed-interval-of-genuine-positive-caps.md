# R445. A strict fourth-cosine sign on a closed material interval of genuine positive caps

For the frozen true R407 donor and the true regular R422 metrics,
\[
 d_2(0,s)=\frac1\pi\int_0^\pi
       \bigl(C_{g_{0,s}}[Q_*]-C_*\bigr)\cos(4\theta)\,d\theta
       >0.0000039461,\qquad 0\le s\le1/16.
\]
On this entire interval the BVP on the positive disk with corrected R427 finite boundary primitive \(\widehat Q_{192}\) has
\[
 |a_*C_{g_{0,s}}[\widehat Q_{192}](\theta)-P(0,s,\theta)|\le .000066
\]
at the rim in the R405 trace sense. Here \(P\) is the quadratic material interpolant of the three selected root pressures at \(-1/8,0,1/8\). The exact cap has the R422 common meridian and shape budgets. The proof covers a closed interval of the \(t=0\) face. Simultaneous cancellation of the first two moments and equality of the full circular function remain open.

## Global comparison

Use the [R438 polar and exterior comparison](R438-a-continuous-two-pulse-strip-from-the-moving-annulus-to-the-regular-pole.md) and its [3663-leaf inward continuation](../notes/2026-12-06-e68bc6c3-matching-inner/inner-to-root-overlap.md) on this same strip. They cover the entire domain outside the inner overlap circle. Both R405 pressure signs have true characteristic solutions on the [root collar](../notes/2026-12-06-e68bc6c3-matching-parametric/root-strip.md). The [root radial adjustment](../notes/2026-12-06-e68bc6c3-matching-inner/root-correction.md) vanishes on a neighborhood of the rim and adds at least \(4.0719024\,10^{-7}\) to each desired crossing. The [overlap terms](../notes/2026-12-06-e68bc6c3-matching-inner/overlap-terms.md) include the exact mean convention, both full-circle angular traces, and both the original and additional annular weights. For the upper root branch the resulting crossing threshold is \(1.288918875\,10^{-6}\), rounded upwards. For the lower one it is \(1.289842521\,10^{-6}\), rounded upwards.

For fixed \(s,\sigma\) write \(H\) for the R405 solution, \(\bar q\) for its Hermite scalar trial and
\[
 r=f(y,\theta,\partial_\theta\bar q)-\partial_y\bar q,\qquad
 f(y,\theta,p)=\frac{a^4K+p^2}{a^2(P+\sigma(.000066-.0006y))}.
\]
On any cell, adding a scalar primitive with derivative \(\inf_\theta r\) to the trial gives a Hamilton--Jacobi subsolution; using the supremum gives a supersolution. Their angular derivatives equal that of \(\bar q\). Thus endpoint bounds propagate by scalar residual integrals. The transported angular derivatives and signed elliptic inequality required for \(H\) are certified separately by the root collar. The exact boundary primitive and the initially selected scalar trial differ uniformly by less than \(10^{-13}\).

## Enclosure of the signed scalar increments

There are 436 physical root cells and 384 Fourier indices in \(x=2\theta\). On each cell choose a reference affine in the radial coordinate and quadratic in \(v=32s-1\), independently for each pressure sign. At each of the three narrow parameter anchors \(0,1/32,1/16\), choose its two endpoint values by evaluating \(f(y,0,0)-\bar q_y(y,0)\) on the midpoint metric and selected pressure. These finite binary reference numbers are freely chosen. Their checked absolute maximum is below .000069978. The checker applies the exact interpolation through them and pays numerical evaluation error. Subtract this reference \(c(y,s)\) before estimating \(r\). The numerator is
\[
 N=a^4K+\bar q_\theta^2-a^2(P+\sigma(.000066-.0006y))(\bar q_y+c).
\]
Its angular, radial and parameter degrees are at most \(768,15,10\) in the cosine mesh representation of the root-collar proof. The new reference term has radial degree at most \(6+3+1=10\) and parameter degree at most \(4+2+2=8\). The narrow physical metric uses three tables with the \(1.5\,10^{-9}\) shooting offset and the earlier uniform fixed-\(y\) third parameter derivative enclosures. All these statements hold for each fixed offset in the tube. Pointwise substitution of the genuine shooting offset for each \(s\) is valid.

Use 4096 periodic angular nodes, 40 radial cosine intervals and 32 parameter cosine intervals. The centered tensor-product polynomial enclosure uses the root-collar product of the three secant bounds, including the certified Fourier norms, Hermite arithmetic errors, metric remainders and binary rounding pads. All 384 nonconstant angular terms are retained. In the scalar numerator the varying fields are \(a,K,P,\bar q_\theta,\bar q_y+c\). The latter includes the exact selected mean derivative \(a m\). Shape and interval bounds on \(a,P\) give a strictly positive denominator. After dividing, let \(\ell_i,u_i\) be bounds for the *integrated* residual with its reference subtracted on cell \(i\). The source includes a pad of \(1.3\,10^{-13}\) times one plus the largest reference magnitude and residual bound per cell. This also covers forming the restored affine mean and its three radial increments.

Let \(v_j=-1,0,1\), \(c_{ij}=\int_i c(y,v_j)\,dy\), and \(\lambda_j(v)\) the three quadratic cardinal functions. For the upper branch the lower scalar difference from the inner to outer circle is bounded by
\[
 -2\,10^{-13}
 +\sum_{i<396}(\ell_i-u_i)+\sum_{i=396}^{435}\ell_i
 +\inf_{|v|\le1}\sum_j\lambda_j(v)\sum_{i=396}^{435}c_{ij}.
\]
Indeed all references before the first circle cancel at the same material parameter. For the lower branch reverse the two circle extrema, replace the late \(\ell_i\) by \(-u_i\), and negate the late reference term before taking its infimum. Compute each quadratic lower bound from its three Bernstein controls. The final sums use outward \(10^{-30}\) integer arithmetic.

| Pressure branch | Scalar gain lower bound | Crossing surplus lower bound after all costs |
|---|---:|---:|
| \(-\), upper potential | \(1.62328339620\,10^{-6}\) | \(3.3436452163\,10^{-7}\) |
| \(+\), lower potential | \(1.62502720319\,10^{-6}\) | \(3.3518468290\,10^{-7}\) |

For the upper branch the minimum of the root-minus-outer potential on the outer circle exceeds its maximum on the inner circle by the first surplus. For the lower branch its minimum on the inner circle exceeds its maximum on the outer circle by the second surplus. The strict gaps permit the two scalar shifts and the R405 minimum/maximum joins through the root overlap. The R438 joins then continue the barriers to the regular pole. R405's strict-cut passage preserves the upper and lower pressures at the fixed rim. The root adjustment is identically zero there.

## The true frozen moment

The selected \(P(0,s)\) coefficient at \(\cos4\theta\) has \(s\)-derivative at least .00000617572012878 throughout this interval. This follows by differentiating its exact quadratic interpolant at \(8s\in[0,1/2]\) and checking both endpoint derivatives. Thus the center lower bound \(.0031321672257850816\) for its normalized pressure moment divided by \(a_*\) holds throughout the strip. The common absolute pressure-width cost is \(.000036542415071587\). [R427](R427-curvature-weighted-moment-transfer-on-the-two-pulse-rectangle.md) applies simultaneously to every individual metric of the R422 rectangle with the same two primitives. Both the oscillation bound \(.000000090968+.00000001823609\) and the factor 97 are uniform, so the true-input cost is at most \(.00001059279673\) throughout this closed strip. The [fixed negative donor](../notes/2026-12-05-a95a6ced-negative-rim-circular-moments.md) has normalized moment at most \(.0030810858835361703\). These bounds give the stated strict sign.

The [cell checker](../notes/2026-12-06-e68bc6c3-matching-inner/scalar-relative.mjs), [exact aggregation](../notes/2026-12-06-e68bc6c3-matching-inner/scalar-overlap.mjs) and [receipt](../notes/2026-12-06-e68bc6c3-matching-inner/scalar-overlap-receipt.json) reproduce the two final inequalities and the rim pressure derivative. Prepare the input as in the root collar and [root-correction proof](../notes/2026-12-06-e68bc6c3-matching-inner/root-correction.md). One chunk per sign suffices, or split into adjacent parts with filenames recording the sign, start and end.

~~~sh
mkdir -p "$WORK/scalar-parts"
for sg in -1 1; do
  node scalar-relative.mjs "$WORK/param-root" "$WORK/root-low-geometry.json" "$sg" 436 4096 40 32 0 > "$WORK/scalar-parts/s$sg-0-436.json"
done
node scalar-overlap.mjs "$WORK/scalar-parts" "$WORK/param-root"
~~~

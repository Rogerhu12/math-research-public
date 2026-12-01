# Identifiable curvature marks after a complete Cartesian correction

This note concerns the exact four marked centers used by R447, with material curvature exponents 1/6, 1/3, 1/2 and 2/3. It supplies a missing geometric check when the complete solver moves the marker neighborhoods. It does not freeze those neighborhoods, and it does not transfer the original endpoint chord calculation to a changed field.

## Local persistence lemma

Let a neighborhood of a marked center, in smooth material coordinates y with y=0 at its center, have position
\[
 F(y)=B(y)+b(y)a(y)+Z(y),\qquad
 b(y)=c|Ly|^{2+\gamma}(1+O(|y|^2)),
\]
where 0<gamma<1, c is nonzero, L is invertible, B and a are smooth, and Z is C^{2,1}. Assume F is an immersion at 0 and its unit normal N satisfies N(0) dot a(0) nonzero. Then the pointwise Hölder exponent of its second fundamental form at the center is exactly gamma. In particular a C^{2,1} complete correction does not erase or change the mark under this nonorthogonality condition.

Here is the direct calculation. The value and first two derivatives of b at zero vanish. Its Hessian is homogeneous of degree gamma to leading order, is nonzero on every nonzero ray, and is bounded by a constant times |y|^gamma. All additional differentiated terms b Da, Db Da and b D²a are O(|y|^{1+gamma}) or smaller. The immersion normal and inverse first form are Lipschitz locally. Taking the normal component of the second derivative therefore gives
\[
 II_F(y)-II_F(0)
 =c\,(N(0)\mathbin{\cdot}a(0))\,D^2(|Ly|^{2+\gamma})
  +O(|y|).
\]
The C^{2,1} background contributes only O(|y|). Since gamma<1, it cannot cancel the nonzero leading term. The displayed expression gives both an upper Hölder bound with exponent gamma and a nonzero leading coefficient along a ray, which excludes every larger exponent. Passing to an actual tangent-plane graph, or multiplying by the invertible first form to obtain the shape operator, preserves this conclusion: the coordinate changes and frame factors have Lipschitz first derivatives, with an invertible limiting transformation. A Euclidean congruence preserves this exponent.

For R447, the scalar bump is
\[
 10^{-7}q^{1+n/12}(1-q)^6,\quad q=|y|^2/(.003)^2,\quad n=1,2,3,4.
\]
Thus gamma=n/6. The native surface is C^{2,1} away from these four centers, including the piecewise quintic patch boundaries. A finite periodic quintic / Fourier / Legendre Cartesian correction composed with the stated regular meridian coordinate remains C^{2,1} there. No additional points with these four exponents arise. Whenever the four normal conditions hold, a congruence of two embedded endpoint images must send each center to the center with the same exponent.

## A changed identified chord implies positive delta_E

If one of the six distances between the four identified centers differs between two endpoint images, those images are not congruent under E(3), including orientation reversing isometries. For compact nonempty endpoint images, their Hausdorff distance modulo E(3) is then strictly positive. Indeed, any sequence of isometries with distances tending to zero has bounded translation parts; its orthogonal parts have a convergent subsequence. The limit would give a congruence, a contradiction.

This argument proves positivity only. It does not claim that half a marker-chord difference is a numerical lower bound for Hausdorff distance: approximate image matching need not match the marked centers exactly. Quantitative stability of the marks would be an additional requirement.

## Directed consumer for the actual correction tensor

Source: scripts/3f95_root_r447_mark_persistence.cjs, commit 87a51e50296c3726dbb4a028b6cfe2f68589f139, SHA-256 1a69ff0d4870a5051d7d8208bfc31dc4f84c6d1f28da03ec512f3de7932a648d.

The runner-local input contains the literal binary64 correction tensor and its original span, angular, time and rotation parameters. A second input is the actual complete initial-metric rank receipt. The CLI checks coefficient SHA-256, discovery archive SHA-256, original b11c metric, and complete initial-form positivity. It does not accept a receipt for a different field.

At each native R447 center the aligned material tangents are e_r and r e_theta. With delta denoting the full correction, the consumer bounds
\[
 v=e_r+\partial_r\delta,\qquad
 w=e_\theta+r^{-1}\partial_u\delta,\qquad
 D=(v\times w)_z.
\]
A sign-separated interval for D proves immersion and nonorthogonality with the native mark normal there. It also bounds |D|/|v cross w| from below. Eight closed time cells cover the original entire interval. The correction uses the directed six-jet evaluator and canonical exact-integral arc enclosure, including every actual coefficient and the original literal phase endpoint.

Both endpoint center positions then include the actual correction value, not merely its derivative or a norm bound. All six chord intervals are compared. The result separately reports unresolved normal cells, changed identified chords, and the conditional delta_E conclusion. It explicitly leaves endpoint embedding and the complete normal tube unproved.

The native center formula includes both rational original constants and their binary64 values in outward enclosures. This statement concerns the analytic R447 center/frame definition and the canonical exact-integral correction. It does not certify floating ODE evaluation, floating frame construction, or operation-level errors of the numerical Arc routine. These distinctions are printed in the receipt and cannot be removed by relabeling an archive.

The source was first actually evaluated in V8 on a zero-correction algebra fixture. All four normal projections remained positive and the upper/lower argument-zero chord change was enclosed around 33/16000000. This checks the unmodified-center reduction only. A separate nonzero archived-field execution is required before applying the result to a production candidate. No optimizer step or whole-surface completion is inferred from that fixture.

## Actual nonzero archived-field execution

Run 46603360194, job 142489847063, executed the unchanged consumer above on the genuine nonzero tensor 0585aa8e399edcc8187a3129a253f7be41d7d4de219ca338f08727ba259e11cf, archive 8951d3d54da6c7f09f7133f3c64c3336f4834fc929b09c61c0f244acc8b1a442. The actual R447 native physical input is 0d57aa078722ddc8b0f5c5e89859d3dfbf16a02efdbdd091d932ac515743f0ad, with f16 coefficients 8ac9e49a0b6ce3a146817e7a418dd76bacf3f397897d4b31f7d9825e51a65e4a. Its immutable initial metric is eab8b5d73848c9572394128dfe2d6e7846f319c36c1c0fee3cc0a9f9f8aaec55. The full decoded run log has SHA-256 981b99f671ba7a8a09b93f3edfda71bc63f1cbb460cb4055e8e0888b96cd5c00. All identity checks passed. The computation took zero optimization steps; this is a distinct complete physical test field, not a production descendant.

All 32 closed marker/time cells passed with no unresolved cells. The four absolute native-normal projections have lower bounds, respectively, 0.99999009, 0.99998437, 0.99998327, 0.99998557. Thus all four distinct curvature exponents persist for this actual tensor over the full time interval in the stated analytic-native / canonical-arc interpretation.

Every identified endpoint chord changes. The following decimal intervals were rounded outwards from the exact 2^-128 integer endpoints. Their units are 10^-6 times the position unit.

| Identified marks | Chord change lower | Chord change upper |
|---|---:|---:|
| 1, 2 | -4.789030817 | -4.789030815 |
| 1, 3 | -2.817304071 | -2.817304069 |
| 1, 4 | 2.056744249 | 2.056744251 |
| 2, 3 | 5.034432387 | 5.034432389 |
| 2, 4 | -5.239608613 | -5.239608611 |
| 3, 4 | -4.237069730 | -4.237069728 |

This proves noncongruence if these complete endpoint images are embedded, as in the lemma. Their complete endpoint embedding and reach have not been established by this consumer; the receipt states those exclusions. In particular the chord intervals are not promoted to quantitative Hausdorff lower bounds. Future optimized tensors must pass their own identity and directed marker calculations.

The runner performed actual pulls at 08:02:38 UTC: public 044f9c1612919dc3ae442f30a2179a1e23cec92e and private 038d1541f71f5dfb75a469abaac853aba98cd701. The three README blobs and this topic's own queue entry were verified unchanged. Only bounded observations and reproduction source are recorded here, without generated coefficient arrays or a full certificate archive.

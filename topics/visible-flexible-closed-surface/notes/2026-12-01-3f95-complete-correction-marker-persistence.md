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

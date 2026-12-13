# Two actual interior vertices of the 43-chord gap exceed the reduced curvature limit

**Proved.** Use the [43-link transfer](../notes/R940-physical-middle-corrections-and-cubic-paths-on-the-refined-disks.md#eight-surviving-focal-boxes-on-the-43-chord-first-interval), numbered by vertices 0 through 43. Even at radius $.298769$ the two unresolved groups each contain a true focal excess. Specifically, on the full-sphere poses at vertices 32 and 41 the reach, if embedded, is respectively **below .298367765 and .297392152**. This rules out paying the eight remaining cells by subdivision at that radius. It does not use a lower bound on the initial diameter.

Use [the directed knot and adjacent box checks](https://github.com/Rogerhu12/math-research-public/blob/f5624b7f15625babaec982f009f2de9b4bce542e/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/f5624b7f15625babaec982f009f2de9b4bce542e/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49057817277, archive 16656950128 SHA-256 270bf439a936742ed9031eefe9e5dbaff4f44722e59a1e02df088f82603db803, disks.json SHA-256 fed04e1fcb1f9a8c4a3464432b71fb1a3813c5150013f646fe934c5ca40be81e. Use the same four arc files and exact binary64 time and position corrections, including the displacement at the initial vertex. At material coordinate $v=.019$ take
$$
           \phi=\frac{\pi}{480}\left(j+\frac12+\frac{q}{2048}\right).
$$
The following numbers bound one signed principal curvature multiplied by $.298769$.

|Vertex|Angular panel $j$|$q$|Strict lower|Strict upper|
|---:|---:|---:|---:|---:|
|32|3|549|1.00134476810520|1.00134476810521|
|41|11|506|1.00462974185097|1.00462974185099|

To reproduce the proof take the first radial Bernstein coefficient of every field on panel 15 starting at the indicated knot. Evaluate the angular Taylor enclosure at $q/1024$ in its normalized coordinate, using the same interval remainder as on the parent panel. The space and time operations are linear up to the following point evaluation. With the common scale $s$ removed let $U,V$ be the scaled material derivatives, $D,E,Z$ the three regularized second fields, and $N=(V\times U)/|V\times U|$. Write $a=U^2,b=U\cdot V,c=V^2$ with squares denoting dot products. The entries of the second form in these coordinates are
$$
 p=N\cdot D,\qquad h=N\cdot E/(1-v),\qquad r=N\cdot Z .
$$
The middle division undoes the factor $1-v$ after the tangential subtraction in the mixed derivative. The other subtractions are tangential too. Therefore with $m=(pc-2hb+ra)/(2(ac-b^2))$ the table is the enclosure of
$$
      \frac{.298769}{s}\left(m+\sqrt{m^2-(pr-h^2)/(ac-b^2)}\right).
$$
Both determinants of the first form are positive. The two lines marked ACTIVE_JOIN are evaluated in directed balls at 184-bit precision. The search over integers only locates the feet and no claim that either is a maximum is needed. The tangent limit of the normal-chord inequality bounds reach by the reciprocal absolute curvature, giving the two assertions. Consequently any repair retaining the radius must at least move both of these vertices, even if all the clocks on the adjacent links are changed.

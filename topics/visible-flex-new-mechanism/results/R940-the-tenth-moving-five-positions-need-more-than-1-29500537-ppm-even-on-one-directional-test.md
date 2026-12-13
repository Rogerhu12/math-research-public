# The tenth moving five positions need more than 1.29500537 ppm even on one directional test

**Proved.** On the [tenth moving-middle correction](../notes/R940-physical-middle-corrections-and-cubic-paths-on-the-refined-disks.md#releasing-the-middle-embedding-at-the-tenth-adaptive-correction), with material labels fixed, every common metric must pay strictly more than $1.29500537$ ppm relative Gram error. This holds for positions 9 and 36 alone. Their physical images and material labels are part of this statement. It does not apply to the eleventh coupled correction or to unrelated registrations.

Use [the exact point evaluator](https://github.com/Rogerhu12/math-research-public/blob/4dfc4e5ddd48293052f3fd1d06adb4331b846eb4/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/4dfc4e5ddd48293052f3fd1d06adb4331b846eb4/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49044954774, first input with form moving. The tenth output was local-0.npz from run 49029054373 with SHA-256 50f369eb91825d39edc261fea5f527faf170ee86beeb46d587cbbcd248eeb59e. Two lines tagged RAY completed before the independent frozen-middle input stopped on an assertion at its radial knot. Only the completed first input is used. To reproduce separately restrict tests in the input JSON to its first entry. The material point is
$$
   v=.0221328,\qquad \phi=\frac{270\pi}{10080}.
$$
Use all ten Cartesian corrections, including the symmetric central change. The construction of the fields is the same [directed Taylor and Bernstein evaluation as on the full nine-level disks](./R940-ninth-level-five-entire-embeddings-strictly-below-2-648-ppm-on-the-unchanged-middle.md), with both the correction count and the angular partition set by this input. For clarity the analytic sheet is on panel 135 of 2520 using normalized argument $-1$. For a level of $m$ angular intervals the local panel is $\lfloor270m/5040\rfloor$ on the direct side and $\lfloor(5040-270-1)m/5040\rfloor$ on the reflected side. The latter evaluates the reflected initial embedding for 36 and the reflected label 9 for 27, reversing the normalized angular variable and exchanging the two horizontal components. The local cubic polynomials can be evaluated even when their panel ends strictly inside a Taylor panel since only this single angular value is used. In the radial direction form the union of the knot sets, restrict the analytic and cubic terms to the containing span and evaluate the Bernstein data of the actual Gram there. All of these are away from the polar singularity. The input decimal coordinate and knot values are interpreted as written, with binary64 control entries representing exact dyadics. The two Grams use the same frame factors.

Let $A$ be the form at 9 and $B$ the other form. For any candidate metric $g$ with budget $e<1$ one necessarily has
$$
      -e(A+B)\le A-B\le e(A+B),
$$
by combining $(1-e)A\le (1+e)B$ and its reverse with the labels switched. Write $A+B=(a,b,c)$, $A-B=(p,t,w)$ in symmetric entry order. Put
$$
 D=ac-b^2,\qquad m=\frac{pc-2tb+wa}{2D},\qquad
       \lambda_\pm=m\pm\sqrt{m^2-(pw-t^2)/D}.
$$
The checker uses 184-bit ball arithmetic, verifies $a,D>0$, and obtains the following intervals widened outward in ppm.

|Other label|$10^6\lambda_+$|$10^6\lambda_-$|
|---|---:|---:|
|36|$(1.29500537762,1.29500537763)$|$(-.70217707781,-.70217707780)$|
|27|$(.79011427320,.79011427321)$|$(-.11844420182,-.11844420181)$|

The first positive eigenvalue supplies the lower bound. The weaker test from 27 cannot supply this value at the given point. The difference from the previously recorded sampled lower number is expected because that calculation bounded the denominator by a matrix norm in the middle frame.
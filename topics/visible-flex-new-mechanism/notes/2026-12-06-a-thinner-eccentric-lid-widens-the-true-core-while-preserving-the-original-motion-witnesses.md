# A thinner eccentric lower body leaves a larger actual core aperture

This is a new physical lower body, not another evaluation of the previous \(c=.11\) or \(c=.19\) windows. Its eccentricity remains the fixed nonzero value \(c=.05\). The upper material witnesses remain at the old radius \(q_0=.865766\); the new hard cover is deliberately larger. The complete bridge, its \(C^2\) seams, its common metric and its continuous normal tube remain to be constructed.

## Exact new parameters

All listed decimals denote rational numbers exactly.

| Parameter | Value |
|---|---:|
| Whole prescribed saddle radius \(q\) | .8662 |
| Unchanged material witness radius \(q_0\) | .865766 |
| Upper pole height \(H\) | 2.15 |
| Desired rolling radius \(r\) | .4997 |
| Inner-core offset \(R\) | .4999 |
| Actual round opening \(a\) | 1.04 |
| Lower planar support radius \(\ell\) | 1.041 |
| Lower meridian roll radius \(r_s\) | .5002 |
| Curvature ramp length \(\tau\) | .0005 |
| Vertical side length \(e\) | .002 |
| Real lower center separation \(c\) | .05 |
| Smooth support transition width | .0002 |

The stationary lower body is the same explicitly defined two-circle support construction, two curvature-smoothed quarter rolls, vertical side and bottom flat used in [the preceding hard-window proof](../results/R940-two-eccentrically-widened-horizontal-lids-admit-a-whole-axis-path-of-inner-balls-to-a-moving-saddle-disk-and-strict-hard-size-and-motion-budgets.md), with these new parameters. In particular \(a>2r\), \(\ell>a\), and \(r_s>r\); the real open planar collar and the full static rolling-radius margin survive.

The original four upper witness labels are unchanged. Their exact marked displacement lower bound is
\[
 2q_0^2=1.499101533512.
\]
The existing all-\(O(3)\), all-translation witness argument applies with \(A=q_0^2\), \(x=q_0-q_0^3/3\), \(T=H+r_s+e\), and \(L=\ell+r_s\). The two sufficient inequalities
\[
 T>2A,\qquad (T-2A)x^2+2AxL>4A^3
\]
are rechecked with directed arithmetic using the new lower body. The proposed hard-diameter certificate is \(D<4.993\), which would give both \(D<10r=4.997\) and \(0.3D<2q_0^2\). The larger cover radius is not substituted for the old material radius in this calculation.

Finite exploration on the full radial/angle grid found upper diameter approximately \(4.9856724441\), minimum hard cross-clearance approximately \(.0507644993\), and a core-rim height gap approximately \(.0542483570\). These values only select the new input. The directed computation below independently certifies the stronger whole-domain statements \(D<4.993\), all six cross-order gaps \(>.04\), and both complete core-rim height gaps \(>.05\), if it closes every unresolved box. At this publication it has not yet returned.

## A true upper bound on the reflected core floor

For the actual quarter roll, let \(\gamma\) be its tangent angle and \(w,d\) its horizontal and vertical travel. The curvature obeys \(0\le\kappa\le1/r_s\), with total arclength \(L=\pi r_s/2+\tau\). For every intermediate angle,
\[
\begin{aligned}
 w-r_s\sin\gamma
 &=\int(1-r_s\kappa)\cos\gamma\,dl\in[0,\tau],\\
 d-r_s(1-\cos\gamma)
 &=\int(1-r_s\kappa)\sin\gamma\,dl\ge0,\\
 r_s\le g&=w(L)=d(L)\le r_s+\tau.
\end{aligned}
\]
The upper reflected core meridian has
\[
 \rho=a-w-R\sin\gamma,\qquad z=2g-d+R\cos\gamma.
\]
For \(\rho\le a\), the first inequality yields
\[
 \sin\gamma\ge \frac{(a-\rho-\tau)_+}{r_s+R}.
\]
Therefore the actual floor height, including its horizontal continuation for \(\rho\ge a\), satisfies the explicit upper bound
\[
 \boxed{\quad f_{\rm actual}(\rho)\le
 r_s+2\tau+
 \sqrt{(r_s+R)^2-(a-\rho-\tau)_+^2}\quad}.
\]
On the radial domain where the true meridian exists the radicand is nonnegative; on both tested saddle rims this follows also from their strictly larger minimum horizontal radius. This bound uses the actual curvature-smoothed roll, not a circular surrogate or an unproved numerical quarter integral.

For a saddle-core rim at radius \(q_*\), set \(v=\cos2u\), \(x=q_*-q_*^3/3\), \(A=q_*+q_*^3/3\), and \(h=2Rq_* /(1+q_*^2)\). Its exact coordinates satisfy
\[
 \rho^2=(h+xv)^2+A^2(1-v^2),\qquad
 z=H+q_*^2v-R(1-q_*^2)/(1+q_*^2).
\]
Subtracting the boxed upper bound gives a sufficient lower bound for the true whole-rim gap. The directed job covers both \(q_*=.865766\) and \(q_*=.866166\), the latter being the actual outer radius of the existing nonanalytic \(C^2\) Face. It uses the exact Enneper rim formula at that radius; transferring its margin to the nonanalytic Face still requires that Face's actual position/normal error enclosure.

The actual neck radius is \(p_0=a-g-R\). The elementary quarter bounds alone give
\[
 .0394\le p_0\le .0399,
\]
compared with the previous actual value about .00754939. This is a materially wider true core, as well as a larger upper-floor gap.

## One directed cover, retaining every passed box

Source:
`scripts/r940_certify_a_thinner_eccentric_lid_with_a_wider_actual_core_and_keep_the_original_motion_witnesses.py`,
blob **dbbb85f3b50d56dc34f5a656088782e8f5efcf36**.
Configuration:
`computations/20261206-a-thin-eccentric-lid-with-a-wider-real-core-and-the-original-two-motion-witnesses.json`,
blob **9287975d7f86aefd9b557ab8dd21d47129dfcd1b**.
Workflow **9b98e156d4d286bb51f4a2a6c5674b4301ebde21**,
unique trigger **307f5c2eaf03a7d67b8b13d43d78aa3094d22c4c**,
actual run **47628358711**.

The pinned runtime is Python-flint 0.8.0 at 100-bit precision and NumPy 2.3.5. The complete disk domain is \(p/q\in[0,1]\), \(v\in[-1,1]\). The same exact azimuth/phase elimination and six signed hard-piece orders as the preceding proven kernel are used, now on adaptive dyadic boxes. Only an unresolved box is split; no passed box is discarded or recomputed. The sum of the exact rational areas of all passed and remaining boxes must equal one. Both one-dimensional rim covers have an analogous exact length check. Nonfinite interval endpoints raise an error and cannot be classified as passing.

The hard-diameter enclosure includes the entire stationary lower convex body, the full upper disk and its mandatory inward \(r\)-balls. The all-axis inner-ball path follows the already proved general aperture argument, since \(q\le1\), \(r\le1/2\), \(a\ge2r\) and the new axial interval is nonempty. These facts constrain a future completion; they do not fill the unknown bridge or imply that its balls fit automatically.

The job retains all certified and unresolved boxes, periodic pending-cover checkpoints, both true-floor rim covers, exact cover accounting and the final JSON. A successful workflow exit will count as a positive mathematical certificate only if the final record also has zero unresolved boxes and `passed=true`.


## First actual run stopped on a nonfinite endpoint box

Original **47628358711/J146014905299** stopped at its first hard box \((7,3,15,4)\) with an explicit nonfinite-arithmetic exception. It certified **zero** boxes and saved no scientific artifact. It is not a failed geometric window or a positive interval certificate.

The repair evaluates the monotone function \(\sqrt{\max(0,t)}\) separately on the exact directed lower and upper endpoints and then takes their enclosing union. Calling square root directly on an Arb ball formed by max/union can still include a tiny negative lower endpoint after outward radius rounding. The complete finite check remains mandatory. Four actual boundary boxes from the older 100-by-300 cover are diagnosed as a concrete check of that older kernel; its full search and cover are not rerun.

Corrected source **85861fdbc46ce6249f6782ec2fce6fb4151e8146**, configuration **0c2eea408d8525e0b86c9649573e880591ef6610**, workflow **6f9ad8dfede29b93b1ecc551249578dd15ba9148**, unique repair trigger **25abfc3ca794b7a519d6a328a0e6ffb1da5b2d39**. The new input and initial pending cover are now written before scientific iteration. All geometry parameters and proof targets are unchanged. The zero original passed-box count means no paid box result is being recomputed.


## Complete finite certificate returned

**47629003330/J146016953244** returned a complete finite proof: 316 evaluations, 222 retained hard boxes, zero unresolved, exact area one; each rim has 57 passed intervals and zero remaining. Actual D≤4.992856227711459, every hard cross gap≥.04013042199080609, and the two actual floor gaps≥.05085228113636633/.05027872723604436. Full actual source/config pins, all artifact hashes, the intermediate exact-input comparison repair and the old-kernel correction are in the [formal result](../results/R940-a-complete-thin-eccentric-hard-window-widens-the-actual-core-with-all-finite-directed-bounds.md), commit 4071229f. The larger core is now a valid hard input; the unknown bridge remains open.

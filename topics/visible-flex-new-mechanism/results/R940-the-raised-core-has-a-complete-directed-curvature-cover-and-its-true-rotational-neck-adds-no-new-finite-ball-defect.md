# The raised core has a complete directed curvature cover, and its true neck adds no new finite ball defect

This advances the [actual four-piece construction](../notes/2026-12-06-a-raised-radial-core-and-two-real-normal-fans-pass-the-complete-four-piece-finite-geometry-gates.md) without repeating its physical field calculation. There are two distinct results: a directed enclosure of every material angle and every normal in both complete fans, and the explicit addition of the lower inner quarter and innermost reflected neck to the retained physical fields. The latter pair tests remain finite in the nonangular variables.

The assembled input still has \(C^1\) fan seams. The curvature conclusion below is not a continuous nonlocal reach certificate or a fixed-metric motion. In particular it does not assert that the literal vertical curtain admits the required motion.

## Complete curvature and rim-height certificate

Keep exactly
\[
q=.865766,\quad H=2.15,\quad R=.4999,\quad r=.4997,\quad
a=1.04,\quad r_s=.5002,\quad \tau=.0005.
\]
The actual raised radial floor is defined by
\[
y=f'/\sqrt{1+(f')^2}=y_0+.16S((\rho-.55)/.6),
\]
with the exact integral definition and planar material map in the preceding note. No parameter was fitted in this certificate.

| Complete quantity | Directed bound |
|---|---:|
| Upper fan: maximum core edge curvature over its entire normal arc | \(\le .5961426957510413\) |
| Lower fan: maximum core edge curvature over its entire normal arc | \(\le .999469290304434\) |
| Vertical curtain: maximum positive core curvature | \(\le .6537973410449923\) |
| Actual raised floor below the hard core at every rim angle | \(\ge .05380108630114654\) |
| Entire radial floor: positive core curvature | \(\le 1/(r_s+R)<.9999000099990003\) |
| Absolute physical curvature on every smooth piece of the assembled input | \(\le 1/R<2.000400080016004<1/r\) |

For the radial floor, \(S'\ge0\) gives \(-y'\le1/(r_s+R)\), while its angular curvature is \(-y/\rho\le0\). For a parallel piece the curvature is \(k/(1-Rk)\). For each fan one curvature is exactly \(-1/R\), and the other has this same expression with \(k=N\cdot C''/|C'|^2\). Every certified positive core curvature is below \(1/(2R)\). The prescribed hard disk has absolute curvature at most 2, and the true lower rounded pieces have curvature at most \(1/r_s\). The added neck below also obeys the stated bound. These facts prove the last row at all smooth points, rather than inferring it from a grid.

### The transverse fan parameter is fully covered

At a fixed material angle, let \(t=C'/|C'|\), \(T=t\times N_0\), and let the actual oriented fan angle satisfy \(0<\psi<\pi\). Then
\[
k(\theta)=A\cos\theta+B\sin\theta,\qquad
A=\frac{N_0\cdot C''}{|C'|^2},\quad
B=\frac{T\cdot C''}{|C'|^2},\quad 0\le\theta\le\psi.
\]
If \(B\le0\), or \(k'(\psi)\ge0\), the maximum is attained at an endpoint: two successive zeros of \(k'\) are \(\pi\) apart. Otherwise the full maximum is bounded by \(\sqrt{A^2+B^2}\). The interval program encloses this entire arc at once; it does not sample the transverse fan coordinate.

The true circular middle of the old quarter gives
\[
y_0=(a_e-\rho)/(r_s+R),\qquad y_0'=-1/(r_s+R).
\]
The tiny outer ramp is enclosed separately, with \(0\le y_0\) and \(-1/(r_s+R)\le y_0'\le0\); the outer flat continuation has both zero. The starting ramp integral uses a rational cosine Taylor bound with its directed remainder. The complete rim lies above \(\rho=.14\), outside the inner ramp. The step, its derivative and the height primitive are bounded on their actual monotone pieces. All square roots use exact outward endpoints and all intermediate bounds must be finite.

The true floor height is bounded by
\[
f(\rho)\le r_s+2\tau+
\sqrt{(r_s+R)^2-(a-\rho-\tau)_+^2}
+\tfrac52(.16)(.6)J((\rho-.55)/.6).
\]
Subtracting it from the exact hard-core rim height proves the positive gap. This is a full rim statement; comparison at every interior point of the core domain remains a separate task.

Run **47632122213**, job **146026831994**, trigger **f7ff43ccfc10f46239b50f5e27419897cc5f00aa**, evaluated **3,064** intervals and retained **1,660** certified leaves, with **zero unresolved intervals**, **zero nonfinite/wide intervals**, and exact normalized covered length **one**. Scientific computation took **.361557048 s** at 120-bit precision.

- Source scripts/r940_enclose_every_angle_and_both_complete_normal_fans_of_the_actual_raised_radial_core.py: blob **d6a57a6e652c00071fedf03590d657b82de9b85a**.
- Configuration computations/20261206-all-angles-and-complete-normal-fans-of-the-raised-core.json: blob **2e87c67d645fa724eb4d52db935c97d3400f4fef**.
- Workflow blob **72ff65204117310d7a47349cfb27798c5d0a733d**.
- Artifact **15980605296**, **50,324 bytes**, SHA256 **6985527e6c5b84a6bb928992fec97aa44653ed166d90d125a02d633c0a75dda6**.
- Complete cover complete-angle-cover.json: **14f44b28909e86a98c96480713b8c60b23fd8def8cfb964378a5293cfe790a16**.
- Returned certificate whole-rim-proof.json: **952cd28d26743bd63a31c8821a49c8e50541146435f8b369d4e96f42aa489f79**.

## The actual rotational neck is now present

Let \(w(l),d(l),\gamma(l)\) be the original smooth quarter, of full arclength \(L=\pi r_s/2+\tau\), with \(w(L)=d(L)=g\). Add the physical lower inner quarter
\[
F_l=((a-w(l))e_\rho,d(l)),\qquad
N_l=(\sin\gamma(l)e_\rho,\cos\gamma(l)),
\quad 0\le l\le L.
\]
The upper reflected inner chart is
\[
F_u=((a-w(l))e_\rho,2g-d(l)),\qquad
N_u=(\sin\gamma(l)e_\rho,-\cos\gamma(l)).
\]
It extends from \(l_{\rm cut}=.5599689012421656\) to \(L\), where the actual core radius at the cut is .14. This chart overlaps the exact unchanged inner part of the saved radial floor; it is not another nearby sheet. At \(L\), the lower and upper charts meet the same neck.

All six physical derivatives, actual cross-product normals, Gram matrices, curvatures and material coordinates were saved before the pair calculations. The principal curvatures are the true roll curvature and \(-\sin\gamma/(a-w)\). Since \(a-g>.5393\), both absolute values are below \(1/R\) throughout the neck.

### Only new pairs were calculated

The parent artifact **15979606790** and its two exact NPZ members were restored with archive and member SHA256 checks. No old four-piece point solve, geometry fit or cross-pair calculation was repeated. New pairs comprise neck versus retained four pieces, the original stationary body, new upper hard-disk points, and neck itself.

Every signed rotational-center radius is positive. The exact minimum over both azimuths is therefore the aligned radial distance. The remaining meridian and nonrotational material variables are sampled; this angular elimination does not make those finite tests continuous certificates.

| Actual calculation | First layout | Independent layout |
|---|---:|---:|
| Retained four-piece points | 20,736 | 84,700 |
| Newly saved full neck points | 81,446 | 458,150 |
| New meridian nodes | 422 | 1,190 |
| New hard-disk cross targets | 9,653 | 50,537 |
| Minimum hard/neck clearance among all six orders | .04989068781687778 | .04988828913049359 |
| Minimum neck/axis clearance | .03984998750598956 | .03984998750598956 |
| Maximum inward-center cone excess | 0 | 0 |
| Minimum/maximum physical neck curvature | −1.8533963917270955 / 1.9992003198720525 | same |

Every other new ordered-pair minimum is nonnegative up to at most \(2.23\,10^{-16}\) of roundoff. Exact zeros include joined physical points. This does not assert a positive uniform pair margin near the diagonal.

### Two continuous neck consequences

The neck cannot block the existing axial radius-\(r\) passage. Its outward-center radius decreases to \(a-g+r\), since its derivative is \(-(1-r\kappa_{\rm roll})\cos\gamma\le0\). Its gap from the axial radius-\(r\) balls is consequently at least
\[
a-g-r\ge a-(r_s+\tau)-r=.0396>0.
\]

The neck's inward \(r\)-balls add no diameter to the already certified convex hull of prescribed hard pieces and their inward balls. Write a lower-quarter inward center as \((\rho_c,z_c)\). Symmetry of the quarter curvature gives \(w\ge d\) throughout, and \(\sin\gamma\ge1-\cos\gamma\). Since \(a/H<1\),
\[
\rho_c+\frac aH(z_c+r)-a
=-w-r\sin\gamma+\frac aH[d+r(1-\cos\gamma)]\le0.
\]
For the reflected inner chart, its core radius is at most .14, so \(\rho_c\le.1402\). From
\[
\sin\gamma\ge\frac{a-\tau-.14}{r_s+R}>.8994,\qquad \cos\gamma<.438,
\]
one obtains
\[
z_c+r\le(r_s+r)(1+.438)+2\tau<1.439,
\quad \rho_c+(a/H)(z_c+r)<.837<a.
\]
Both sets lie above \(z=-r\), below \(z=H-r\), and inside the solid cone joining the existing inward-center circle \((a,-r)\) to the upper pole center \((0,H-r)\). Adding a radius-\(r\) ball preserves this convex-hull containment. This proves continuous diameter inheritance for the neck only; the four other new pieces still require their full diameter/tube argument.

Run **47632358224**, job **146027579726**, trigger **6add1df4ea927b76acfe43ff8de4f4e3b0fd1c90**, used **6.449607845 s** of scientific computation.

- Source scripts/r940_add_the_true_lower_inner_quarter_and_its_reflected_neck_to_the_saved_four_piece_core.py: blob **6c502e9ef2eb179525c8c80f10488f67ddaebb35**.
- Base source **43676d135239855d535a1c0d4c39c62ad83486bf**; parent physical source **aa609acad4012273d0f9cdd6fbc66858bd0b6a35**.
- Configuration computations/20261206-only-new-true-neck-pairs-against-the-retained-four-piece-core.json: blob **a1e76210b6c4d313571831c78ab2ef59e47c79cd**.
- Workflow blob **3e0bac4cb468bdb5de9d380ef42a8454ad7b4509**.
- Artifact **15980128276**, **67,509,105 bytes**, SHA256 **900d64090f749c5bd86acfa2d2ff7ef2f27288b291b7483f4b6cec926c84d776**.
- First new six-jet NPZ, 9,248,627 bytes: **433872e1228a87eee7c64f8d3f91cd8e882cd4de0e57c082bade9d9556b7b60d**.
- Independent new six-jet NPZ, 51,561,911 bytes: **58f4c8bbee78f2fd5f2ff8912a5c0dcf670f1735b6810a9788e95058510f64ee**.
- First/independent new-pair arrays: **097dc5edd7565400811033ec7b2d041e30970cada7a5f3e53215c90960a80185** / **b2c89750c3ee47605ae9c39fab11de4019c399c86ba2b07f1b8f74bfc029973e**.
- Complete returned JSON: **c5adc9ca9d1fa99f1906740e3517281c6f3546b68e175c8d8a4e4de5b5dbcc71**.

Work continues on full nonlocal geometry, an actual \(C^2\) replacement of the fan seams and curtain, and one fixed metric for the whole moving surface. The separate upper-band/eight-tongue construction changes these physical pieces explicitly; it does not inherit a common metric from this initial geometry.

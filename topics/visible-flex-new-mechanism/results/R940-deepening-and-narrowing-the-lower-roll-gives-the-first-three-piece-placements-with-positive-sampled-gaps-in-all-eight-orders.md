# A deeper lower roll admits three physical pieces on the independent grid

The two hard components are the horizontal-axis long cap centered at \((.32,0,3.04)\) and the static rolled shell with a lower off-axis support near \(P=(3.6,0,-2.6)\). Between them we place the reversed \(m=6\) minimal annulus with waist radius 3.34. On the shell the first support interpolation has width .065 and shrinks the lower opening by .37 while lowering it by \(L\). The second support interpolation has width .005 and uses \(P\). Their formulas fix the actual surfaces at every azimuth. The three pieces are still disconnected. A single complete \(C^2\) surface requires two additional joining collars.

Run **47604353583**, job **145939465948**, reused the sixteen stored physical placements from 47603150198. It formed twelve choices of the new lower shell, solved 33 new constrained rigid-placement problems and inspected a separate middle grid of 29 radial stations and 337 angles, the complete saved inner meridian, and 385 by 257 outer support parameters. It did not re-solve the shape or the two-shooting-mode equations. All relevant comparisons reduce exactly in the phase variable to projected two-dimensional distances. The spatial coverage in this run is finite.

For opening \(b=3.90\), outer cut \(q=.16\) and inner cut \(q=.01\), two actual poses have positive values in every measured order. The columns give distances from a signed center to the opposite surface minus one. The first four compare the minimal annulus to the inner handle, the rest to the static shell. Within each pair the opposite piece supplies the signed center first.

| Lowering | Inner − | Middle − | Inner + | Middle + | Outer − | Middle − | Outer + | Middle + |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| .30 | .845848 | .149327 | .0078820 | 1.368831 | .0104225 | .137928 | .0086373 | .118965 |
| .45 | .845848 | .149328 | .0078832 | 1.368831 | .0104225 | .137928 | .0086373 | .136316 |

Both finite initial hull estimates were 9.984849. The four independent hard-to-hard samples gave gaps above .17417. The terminal tip and the strict lower support already give diameter \(>10.36\), and a preserved hard pair gives marked half-chord \(>3.12405\). The other 31 placements did not pass all eight signed tests on the independent grid. A true positive result on all spatial points still requires directed coverage of the middle and both hard pieces. The successful placements depend on the altered full shell, which changes the former negative lower-ball interaction by a macroscopic amount.

The off-axis support interpolation changes especially rapidly in the physical azimuth. In the new independent directed calculation its transition has its own coordinate \(a=(h_K-P\cdot n)/.005\in[0,1]\). At a fixed meridian normal \(n=(\sin\gamma\cos\phi,\sin\gamma\sin\phi,\cos\gamma)\), let \((R,Z)\) be the centered, already deepened support. Then
\[
 \cos\phi=\frac{R\sin\gamma+(Z+2.6)\cos\gamma-1.01-.005a}{3.6\sin\gamma}.
\]
Only the part satisfying \(|\cos\phi|\le1\) belongs to the transition. The centered and lower-sphere branches use their own exact feasibility inequalities, including the axial endpoints. This removes reliance on the width of a uniform azimuthal sampling panel. The continuous certificate uses the smaller lowering .30 first, with the exact Cayley rotation of the three binary coefficients derived from its recorded matrix. The search's floating rotation matrix is the numerical source for that choice.

Source commit **79c17f5bdf9482e73c3aca473030f7ab31417436**, source blob **18b87f52d435a0d8d74b0e4d8c906b75c4879e8a**, workflow trigger **4972c1c79b4da2c2bc4cadd3c96e877ac291d4bf**. Artifact **15968569237**, 41,023,872 bytes, SHA-256 **8f60d16cde098df78529219366734835917fc952c19041524eb568672d97a030** retains all 33 full poses, their sampled position and normal fields and ordered tests. The new directed input uses source **431e71f5f3d91bed498d31de46d2e786b69097bc**, trigger **b88b76760fe6efcc2650162ecc75ccf7367d0950**. A distinct mathematical issue persists at both middle rims. The circular Gauss–Codazzi data fix every jet of an unknown smooth radial continuation; analytic collars initially reproduce the supplied minimal patch. Infinitely flat departures and \(C^2\) limiting collars remain open.

[Exact lower-shell support](R940-a-single-static-lower-support-extension-of-the-wide-shell-retains-the-whole-opening-and-forces-a-far-terminal-surface-point.md) · [Earlier sixteen placements](R940-sixteen-physical-placements-of-a-complete-minimal-return-identify-the-two-sided-clearance-needed-at-a-wider-hard-opening.md) · [Intrinsic interface recurrence](R940-one-asymptotic-direction-on-a-full-material-circle-fixes-every-radial-jet-of-an-unknown-metric-continuation.md).

## Directed initial size and the four inner-handle comparisons

Run **47606207051**, job **145945247265**, restored the original certified 384-meridian dyadics and covered the middle at 16,384 angles and 80 radial cells with continuous derivative remainders. The exact member uses the recorded binary Cayley coefficients for its physical rotation. The full initial diameter of the **three open pieces** is at most **9.990718841553**. The largest component of this upper enclosure is the inner handle against the filled-roll convex bound. The roll-to-roll upper bound is 9.950038909913, the inner handle to the extra lower ball 9.453288078309, the rolls to that ball 9.752416610718, and all pairs involving the middle piece at most 8.614048004151. The old complete hard-pair ordered ball proof extends at \(b=3.90,\ d=.37,\ L=.30\): making the upper circle wider preserves the old low-window clearance, and the two sets of modified lower points are again below \(-1.1385\).

The four ordered middle/inner comparisons pass for every material point and every phase. For the initial size a horizontal meridian point with axial coordinate \(s=.32+x\), section radius \(y\), and axis height \(H\), and a vertical-axis circle of radius \(r\), height \(z\), have the exact farthest distance
\[
 \begin{cases}
 \sqrt{s^2+y^2}+\sqrt{r^2+(H-z)^2}, &(H-z)s\le yr,\\
 \sqrt{(s+r)^2+(H-z+y)^2},& (H-z)s>yr .
 \end{cases}
\]
After choosing the vertical circle's opposite azimuth, maximize \(r\sqrt{s^2+y^2-t^2}+(H-z)t\) over \(0\le t\le y\). The resulting maximum is monotone in each nonnegative input, so each complete monotone meridian interval admits a directed upper bound from its extremal coordinates. All dyadic bounds for the earlier quarter integrals are reused.

The first wide support-transition box included zero in its squared-radius enclosure. Forming the interval with lower endpoint zero and then taking its square root gave an indeterminate Arb value after outward rounding at that endpoint. The job stopped at this first mixed-support evaluation. Its six directed clouds and completed diameter/inner-order record remain available in artifact **15969591802**, 8,546,963 bytes, SHA-256 **6d871428ee89db70a6cb8402468972b431590661f8beaf05ab79759a879f35bc**. The follow-up takes the scalar lower and upper square roots separately before uniting them, and restores the saved clouds rather than rebuilding them. Run **47608131366**, trigger **11df9833d09e118289400a423a10250909cadc6d**, contains only the four outstanding outer comparisons. The initial size and the terminal hard support now give an unmarked endpoint lower bound greater than .1846 for the three-piece sets. A complete bridge must preserve its own full diameter bound.

The [smooth characteristic construction](R940-a-genuine-smooth-fixed-metric-bend-leaves-a-complete-negative-minimal-annulus-unchanged-and-departs-flat-at-its-inner-handle-rim.md) gives true one-sided isometric freedom at the handle-side middle circle while leaving the original full annulus literally fixed. It also describes the protected sectors in the opposite domains of dependence. It has not matched the distant cap opening.

## A usable initial region for both missing collars

Let \(H\) be the union of these three actual initial pieces. It is contained in \(\overline B(0,5.457)\). For the two filled centered rolls in the support upper enclosure, the disk-plus-ball bounds give radii no greater than
\[
 \sqrt{3.90^2+1.035^2}+1.116,\qquad
 \sqrt{3.53^2+1.335^2}+1.181 .
\]
The extra ball near \(P\) reaches at most \(\sqrt{3.6^2+2.6^2}+1.015<5.457\). For the inner shoulder the axial coordinate is at most 1.385 and its transverse radius at most 2.175, so its greatest norm is less than \(\sqrt{1.385^2+(3.04+2.175)^2}<5.40\). On the cylinder the two respective upper bounds are 2.845 and 1.065. On the nose, comparison of the exact quarter turn with its circle of radius 1.025 has meridian-coordinate error less than .040, and its starting section radius is below 1.065. Thus the greatest norm is bounded by \(\sqrt{2.885^2+3.120^2}+1.025<5.28\). The minimal piece has horizontal radius at most \(R<3.35\), height of absolute value less than .372 in its local frame, and the norm of the true pose translation is below .003. Its norm is below 3.38.

Consequently the **whole convex set**
\[
 \operatorname{conv}\bigl(H\cup\overline B(0,4.53)\bigr)
\]
has diameter at most the already certified 9.990719. Indeed its diameter is bounded by the maximum of the old size, \(2(4.53)=9.06\), and \(5.457+4.53=9.987\). A subsequent physical bridge may occupy this entire region at the initial phase without adding any diameter cost. Points near the high inner opening may use the convex hull of their marked hard rim and the ball; they need not lie in the ball itself. This says nothing about the new bridge's immersion, two-sided balls or metric.

## All eight directed comparisons close, and a closed completion with this same remote support is impossible

The resumed run **47608131366**, job **145951347334**, checked every remaining point of the actual asymmetric support in all four orders against the middle. Both pure support branches closed in 384 meridian leaves per order. The mixed transition closed in 2,444, 526, 591, and 2,488 leaves for \((s_{\rm middle},s_{\rm shell})=(0,-1),(-1,0),(0,+1),(+1,0)\), respectively. There were zero remaining or unvisited leaves. It restored the paid integer clouds from the earlier run. Artifact **15970441448**, 1,940,576 bytes, SHA-256 **bc0c43002d9c011182f37a76d59cfa5a33e0adb13f8f964aa287ff4394723fb9**, records the complete branch counts. The two hard pieces and the whole retained middle thus share a genuine open unit normal strip over all three material pieces and every phase. They also pass the full three-piece diameter and both displacement budgets.

Despite these facts the same remote point \(P=(3.6,0,-2.6)\) prevents **every thick closed completion**. In a closed embedding one of the tangent balls at the high flange point must belong to its bounded solid. Together with the verified ball about \(P\) in the convex hull of the retained shell, its farthest possible pair forces a diameter greater than ten times the available radius. The middle's true focal bound supplies the strict contradiction. In particular the convex initial region above is a valid pointwise size tool but cannot contain all of this candidate's required enclosed volume. These two results give a concrete separation between a full tube over disconnected pieces and the additional geometry of a closed surface. [Complete directed interior-ball argument](R940-interior-rolling-balls-exclude-the-distant-lower-support-point-from-every-thick-closed-completion.md).

The subsequent initial body removes the remote support. Its centered deep roll, fixed inner handle and middle rim keep the same bridge jets. The mandatory interior hull and opposed ball centers must be recomputed for that different object. Its unmarked endpoint difference also needs its own witness.

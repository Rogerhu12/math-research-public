# Seventeen complete thick spheres below 72 ppm with a physical sixth-level middle

**Proved.** Take the nine actual maps and their exchanges in the [area integral calculation](./R940-complete-area-integrals-for-the-seventeen-physical-maps-after-the-coupled-area-solve.md). The labels are
$$
       0,2,4,6,9,11,14,16,18,20,22,25,27,30,32,34,36
$$
in units of $1/36$ of the motion. For the single metric $g=X_{18}^*e$ at the new physical middle, let $E$ be the largest relative Gram error on the entire material sphere at these times. Then
$$
 \begin{split}
  65.55247920 &<10^6 E<72 ,\\
  D_0&<2.987224,\qquad \operatorname{reach}(X_i)\ge .298732 ,\\
  \delta_{\rm mat}(0,36)&>.30001431 D_0 .
 \end{split}
$$
All seventeen maps are $C^2$ embeddings. On this same middle one can alternatively impose **exact equality of all areas** at less than 72.021 ppm, keeping both the tube and marked ratios strictly above the required thresholds.

This moves the physical forms and the comparison metric relative to the [fourth-level result](./R940-one-repaired-fourth-field-gives-seventeen-whole-spheres-at-108-ppm-on-the-same-center.md) where the peak exceeded 96.15644537 ppm. It is not a fixed-input refinement of that result. The cut in error is verified at the same seventeen labels. The intervening motion and simultaneous unmarked test still have to be paid on these new data.

## Actual coefficient prescription and test

Use [the directed whole-domain verification](https://github.com/Rogerhu12/math-research-public/blob/b70f94c97eb34ad5e12475a450e8687d2142bba6/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/b70f94c97eb34ad5e12475a450e8687d2142bba6/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49023443156, archive 16651714797 SHA-256 c63e3576ffb0fd705aafacd99839bb2e841da3784334f00e08841731a730b930, disks.json SHA-256 2313a1b4fc710bf155448afa0c0a94d7f0b37f7d40ca1898a081b692fef90579. The two input files are pivot-3.npz, SHA-256 3ad625aa350f0408b60da92c38245fff10f91a4bc0d835a37107c69ffc2c0f6a, and local-0.npz, SHA-256 26e3edce00de500c7a6c47f5ae05843496fc3d7f45376748a7a4d597f8c9c2c6. They are the files of the coupled area solve. No solver rerounding is used. Each geometric coefficient stored as binary64 is an exact binary rational, and independent decimal constants have their indicated decimal values.

Apply **all six** correction vectors, including the actual middle components. Their angular counts are $24,40,80,120,40,60$. The map and regularity proof is the same as for the [third-level complete disks](./R940-seventeen-closed-poses-strictly-improved-on-the-same-center-to-127-ppm.md). The extra Cartesian tensor cubics are $C^2$, preserve the prescribed mirror parities, have zero polar two-jet, and are symmetric under axis exchange in the middle. The physical middle Gram is therefore a single invariant tensor for both halves. The union of all radial knots gives 104 panels. Every angular grid divides 480 per quadrant. All nine representative maps are checked, including label 18 for its geometric tests.

Use the Taylor enclosures in angle of order 17, with the last coefficient evaluated on the angular interval, and the exact radial Bernstein operations of the preceding disk proofs. Form the Gram difference $D_i=G_i-g$ before taking interval hulls. The two strict tests are positive definiteness of
$$
                         72\cdot 10^{-6} g\ \pm D_i .
$$
The repeated endpoint in the implementation is just a constant time segment with zero derivative difference. The common length scale is removed from all maps for these tests and the target radii divided by that same scale. On the regularized spatial fields check positive area, strictly rising height, strict cylindrical support for the horizontal projection of the normal, and both signed curvature matrices at the stated radius. At the pole the vanishing factors are removed analytically before testing, exactly as for the earlier levels. These tests give embedding and the whole normal tube by the [cylindrical criterion](./R940-a-cylindrical-radial-test-for-the-full-normal-tube-without-horizontal-convexity-or-a-bound-on-K-over-c.md), without a convexity assumption on horizontal sections.

There were **30,108,823** successful leaves with no unresolved cell, maximum extra radial depth 10, extra angular depth 6, and 480 angular parents accounted for in the four disjoint classes. The squared-radius comparison at label zero passed at $1.493612$. The actual waist intercepts there are enclosed by
$$
  1.33524413574491<x<1.33524413574492,\qquad
  .43903418725111<y<.43903418725113 .
$$
Their difference is greater than $.89620994849$. At the exchanged last position the material pair on the first axis has half-chord $y$ in place of $x$. Thus the triangle inequality on that pair alone gives the claimed material ratio after every rigid alignment. The reach ratio exceeds $.10000321$.

For the lower spectral witness evaluate label 2 at normalized radial parameter $.239743997$, angle $.6381360007$ radians. In the same two-dimensional tangent frame write $m=\operatorname{tr}(g^{-1}G_2)/2$ and $d=\det G_2/\det g$. The value $10^6(1-m+\sqrt{m^2-d})$ lies strictly between $65.5524792054$ and $65.5524792055$. The input and the witness therefore concern the same true central map.

## Keeping all areas fixed

For the second version put $b=2.022\cdot 10^{-8}$ and multiply each representative by $\sqrt{A_{18}/A_i}$, using the true integrals. The linked integration proof gives $|A_i/A_{18}-1|<b$. This fixes the middle. With $\epsilon=72\cdot10^{-6}$ the new spectral bound is at most
$$
          (\epsilon+b)/(1-b)<72.021\cdot10^{-6}.
$$
The tube ratio is bounded below by $.298732\sqrt{(1-b)/(1+b)}/2.987224>.1000032$. Equal multipliers at 0 and 36 preserve the marked ratio exactly. For example at label 2 the signed area change relative to the middle is positive, so the contracting spectral witness survives. No area adjustment at intermediate times is asserted. Exchange makes the two end images congruent, so the marked estimate alone gives no positive unmarked discrepancy at that endpoint.

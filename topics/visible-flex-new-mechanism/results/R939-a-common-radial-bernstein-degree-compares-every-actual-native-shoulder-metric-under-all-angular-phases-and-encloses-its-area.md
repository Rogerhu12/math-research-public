# Comparing the full lower native collar at arbitrary angular phases

The parent movie evaluates its boundary shift as `lower=ease(t)*pi/2`, with the physical taper identically zero on the complete lower hard piece. Extend that constant material shift through the native collar, matching the lower open rim, and retain the reflected lower half. The subsequent positive material maps are the identity on this piece. This specifies the correspondence for the collar calculation below. An implementation which reads an unlabelled hard point cloud in fixed array order sees identical spatial sets under that shift.

Write \(Y(s,u)\) for the actual Cartesian biquintic Hermite patch on a native material cell. The radial node \(s_i\) is common to all 4096 angle cells. The stored angular coordinate has exact rational period \(P\); multiplying its differential by \(P/(2\pi)\) changes both metric tensors by the same congruence. Relative spectral errors are unchanged. The quarter-turn label correspondence uses \(u\mapsto u+P/4\) in this coordinate.

Use Bernstein product convolution for each of the three scalar polynomials \(G_{ss},G_{su},G_{uu}\) and elevate the three bidegrees to \((10,10)\). If the top of a radial cell extends beyond the hard collar, restrict its polynomials by de Casteljau subdivision first. For each fixed radial Bernstein index \(m\), enclose the range of all angular coefficients of the three entries over all angle cells. Call the resulting intervals \(A_m,C_m,B_m\), in the order \(ss,su,uu\). For two arbitrary angles \(u,v\), evaluating only the angular Bernstein polynomials gives two matrices in these same three intervals. Their difference has entry bounds equal to the three interval widths. Put

\[
 a=\inf A_m,\quad b=\inf B_m,\quad
 h=\frac{\sup |C_m|}{\sqrt{ab}},\qquad
 d=\frac{\max(|A_m|/a,|B_m|/b)+|C_m|/\sqrt{ab}}{1-h}.
\]

Vertical bars on intervals in the numerator denote their widths. When \(a,b>0\) and \(h<1\), every such matrix dominates \((1-h)\operatorname{diag}(a,b)\). The upper bound for the relative operator norm follows by diagonal rescaling and the row-sum norm. Thus the two angularly evaluated matrices satisfy both Loewner inequalities with this \(d\). Taking the largest \(d\) over radial indices preserves both inequalities after the common radial Bernstein convex combination. Repeating over all radial cells bounds the complete collar for all constant material phase shifts, including phases between angular nodes. It also bounds the change between any two such phases. An arbitrary angle change with a varying derivative on the collar would require its own Jacobian.

For independent witnesses, evaluate both true tangent columns at a radial and angular node and at its quarter rotation. In the source table, a floating grid's entry numbered \(j+N/4\) may differ from the exact shifted parameter by a few ulps. The angular derivatives of both tangent columns are bounded by the differentiated Bernstein controls of their whole adjacent pieces. Multiplying these bounds by the maximum exact rational node discrepancy encloses the shifted tangents. The resulting two-by-two relative metric is enclosed directly in the Cholesky frame. A lower bound greater than the prescribed tolerance would exclude that fixed material identification.

For the four normalized waist quarter turns, assuming their grid parameters are exactly \(0,P/4,P/2,3P/4\), Cartesian positions are exactly the retained nodal values. Let \(A\) be the initial 0-to-half-turn chord and \(B\) the quarter-to-three-quarter-turn chord. At the terminal quarter shift the very same two material points have chord length \(B\). The triangle inequality gives
\[
 \inf_{Q\in O(3),\,b}\sup_p |F_1(p)-(QF_0(p)+b)|\ \geq\ |A-B|/2.
\]
Its two squared lengths are rational. This handles every global rigid placement and reuses only the unchanged physical waist and its specified material extension. Unmarked image displacement has a different requirement.

The same complete Gram coefficient bounds give the collar area without assuming exact rotational symmetry: interval-enclose \(\sqrt{G_{ss}G_{uu}-G_{su}^2}\) and multiply by each closed radial span and the actual angular period, then sum. An intrinsic spherical cap of material radius scale \(S\) and cut \(\alpha\) contributes exactly \(2\pi S^2(1-\cos\alpha)\). Adding the true free annular area and reflecting the entire half gives the full closed area. The finite free-annulus quadratures must be reported separately from any directed enclosure of the actual hard parts.

# Testing the diameter selected before discovering the outer-pole focal contact

On the eighteenth sphere the blind, higher-order curved mesh found its largest curvature on the outer-top part of the material chart. The following position test refers to the mathematical sphere itself.

For each selected material coordinate \((x,z)\), set \(a=(x,z)\), \(A=.12\), \(C=A^2/3\), \(R=.94\) with the archived constants, and
\[
 U=(x[1+g-C(x^2-3z^2)],\ z[1-g+C(3x^2-z^2)]),\qquad
 g=2RA/(1+A^2|a|^2).
\]
The chosen points lie outside the \(.0951\) material disk, where the rounded radial coefficient is the constant \(k=.08+.015/2\). Thus \(K=ka/|a|\) has derivative \(k(I-\hat a\hat a^T)/|a|\). In the core write \(\Delta=U(a)-U(K)\) and
\[
 b=-.003+A(K_x^2-K_z^2)+\frac{2RA^2k^2}{1+A^2k^2}
  +\frac{2A(K_x\Delta_x-K_z\Delta_z)}{1-A^2k^2}
  +.16|\Delta|^2.
\]
With the recorded twice-smoothed cap height \(h=b-2eP((b+e)/(2e))\), \(e=.00012\), the Euclidean height slope equals \(DU^{-T}d_ah\). This gives the original true rolling-offset position before the original angular vertical patch and all nineteen ambient transformations. The interval computation follows each of these formulas, including the twelve iterations in each protected ambient gain of the archived model. No change of the nominal angular shoulder or recalculation of a Green field enters this position test.

The material location also lies on the specified cap. At its outer plane the support body is a positive Minkowski sum. The polynomial atoms have support greater than .34. The ellipse and its rounded mixture satisfy this bound; the fourth-power diamond has minimum \((\eta^4/(1+\eta^4))^{1/4}>.34\), \(\eta=.35\). The implicit higher powers contain the disk of radius .35 by their defining inequality. Since each stored convex row has total weight above .999999 and all height increments are nonnegative, the rim has support at least \(.339[w(L)+(L-.04)^4/50]\). The signed compact controls vanish there. The entire radial path to a chosen label satisfies \(|U(sa)|\le |a|(1+2RA)+C|a|^3\) for \(0\le s\le1\), strictly below that rim bound. The pole belongs to the interior, so all these labelled points lie within the polar material disk.

For center \(P\) and neighbors \(Q_i\) the material values are the recorded binary64 numbers. Every world position is enclosed with 160-bit ball arithmetic. The neighboring coordinates use the floating jets only for selection. The [four inverse-chord inequalities](R940-four-neighbouring-position-chords-bound-the-reach-of-a-fixed-carrier-without-enclosing-any-surface-normal.md) consume just the enclosed positions, so the resulting radius bound is independent of a floating curvature estimate.

For the material center `(.01593119, -.38517176)` (display rounded), the coordinate intervals in units of (10^{-15}) are [16856022327978,16856022327981], [4199391051383314,4199391051383316], and [-273427746001668,-273427746001665]. For material steps .001, .0005, .00025, .0001, .00005 and .00002, the upper bounds on the reach, in units of (10^{-12}), are respectively 928659657661, 928653817751, 928652448698, 928652078671, 928652026816 and 928652012405. The recorded comparison with the floating midpoint computation gave a maximum coordinate error of (2.23\,10^{-15}).

Therefore the true reach is at most .928652012405. The earlier chosen diameter parameter 9.287864570762085 requires a radius of .9287864570762085, which fails at this polar contact. The [independent diameter lower bound](R940-five-directed-free-side-positions-and-one-antipodal-pair-give-a-narrow-necessary-radius-window-for-the-eighteenth-carrier.md) gives D₀ ≥ 9.285656508598. The necessary interval for the diameter parameter on the same true sphere is [9.285656508598,9.286520124050], of width .000863615452. Whether the reach requirement holds anywhere in that interval remains open.

Run 48052845519, job 147430702166, trigger `348329ea1bc1f3a2f36f48b95cb8e2c3b797a71e`, source `134137430d5dd7796aada9e49340f88189a54ed2`. Archive 16163183726 has 2,373 bytes and SHA-256 `51462e1e980f660879ee56c8df01df286acfe98adc42c4f9b01f099ab3b2867d`. Run 48051787044 selected the earlier static-cap source and supplied zero new interval tests. The corrected dispatch verifies the requested mathematical source.

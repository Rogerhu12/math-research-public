# Interior rolling balls put a closed-surface constraint on the complete convex hull

**Proved.** Let a compact connected embedded \(C^2\) surface \(\Sigma\subset\mathbb R^3\) have reach at least \(r>0\), and write \(D=\operatorname{diam}\Sigma\). For each retained point \(p\) with normal line \(\mathbb R N_p\), one of the two closed balls
\[
 \overline B(p-rN_p,r),\qquad \overline B(p+rN_p,r)
\]
lies in the convex hull of the **complete** surface. If a retained static subset has convex hull containing \(\overline B(P,R)\), every completion obeys
\[
 D\ge R+r+\min_{\sigma=\pm1}|P-p-\sigma rN_p|.                    \tag{1}
\]
The minimum permits either global orientation. When other pieces determine the interior normal, its actual sign gives a stronger bound.

This is a necessary condition for a closed completion. Separate rolling tests between points on open pieces do not supply the missing bounded interior and do not imply (1).

## Interior balls and the convex hull

An embedded connected compact surface separates a bounded region \(\Omega\) from the unbounded region. Choose its outward unit normal \(N\). The radius-\(r\) normal neighborhood supplied by reach has no smaller normal cut. For \(0<s<r\), the center \(p-sN_p\) lies in \(\Omega\), its nearest boundary point is \(p\), and its distance from the boundary is \(s\). Therefore \(B(p-sN_p,s)\subset\Omega\). Otherwise a path inside that ball from its center to an exterior point would cross the boundary at distance less than \(s\). Taking \(s\uparrow r\) gives
\[
 \overline B(p-rN_p,r)\subset\overline\Omega .
\]
This uses the usual two-sided normal-ball characterization of reach already used in the preceding whole-tube certificates.

Every linear functional attains its maximum on \(\overline\Omega\) at its boundary, so
\(\operatorname{conv}\overline\Omega=\operatorname{conv}\Sigma\).
Also \(\operatorname{diam}\operatorname{conv}\Sigma=D\): the distance between two convex combinations is at most the largest distance between their original points. The hull contains both balls in (1), whose farthest pair has distance \(R+r+|P-p-\sigma rN_p|\). This proves (1).

A useful direction-only version is
\[
 h_\Sigma(v)\ge p\cdot v+r-r|N_p\cdot v|,\qquad |v|=1.           \tag{2}
\]
It does not decide the interior sign. A horizontal normal at height \(z\) therefore forces the completed surface's maximum height to be at least \(z+r\).

For a consistently outward normal, interior and exterior open balls cannot meet. Applying this in both orders to \(p,q\), and writing \(d=q-p\), gives
\[
 |d+r(N_p+N_q)|\ge2r,\qquad |d-r(N_p+N_q)|\ge2r.
\]
Consequently
\[
 r^2|N_p-N_q|^2
 \le |d|^2-2r|d\cdot(N_p+N_q)|.                                \tag{3}
\]
A collection of open pieces must admit signs consistent with a global orientation before using (3). Individual open normal strips do not determine their global interior/exterior signs.

## The former distant lower support point is incompatible with the actual hard rim

Consider the pieces used in runs 47604353583 and 47606207051: the retained flat opening on the long horizontal cap, the reversed \(m=6\) minimal annulus with \(R_0=3.34\) and first retained latitude \(q=.01\), and the deeper static shell supplemented by
\[
 P=(3.6,0,-2.6).
\]
The [support construction](R940-a-single-static-lower-support-extension-of-the-wide-shell-retains-the-whole-opening-and-forces-a-far-terminal-surface-point.md) contains \(\overline B(P,1.01)\) in the convex hull of its retained surface. Its omitted upper disk is in the convex hull of its retained boundary circle. No assertion that the eventual enclosed region contains the *entire* filled old shell is needed.

The highest point on the cap's actual flat circular opening is
\[
 p=(.32,0,3.04+a),\qquad N_p=\pm e_x,\qquad
 a=(1.025+1.025)B_{\rm end}+.045 .
\]
Here \(B_{\rm end}\) is the exact common displacement of the normalized rounded quarter turn in the [hard-cap verifier](../scripts/r940_certify_the_whole_hard_diameter_marked_chord_and_every_signed_cross_pair_of_two_long_tilted_polar_handles.py).

The retained minimal latitude has principal absolute curvature
\[
 \kappa_*=\frac{\sqrt{(1-q)(11+q)}}{R(q)},\qquad
 R(q)=R_0\left\{\frac1{1-q}\left(\frac{11}{11+q}\right)^{11}\right\}^{1/12}.
\]
Every completion with reach \(r\) must have \(r\le\kappa_*^{-1}\).
For the exact listed values this upper bound is approximately \(1.0116660970\). The proof below only uses
\[
                         r<1.0117.                            \tag{4}
\]

Formula (1) gives, without choosing the interior sign,
\[
 D\ge\sqrt{(3.28-r)^2+(5.64+a)^2}+r+1.01.                       \tag{5}
\]
If reach were at least \(D/10\), use \(r=D/10\) in this inequality. Its right side is larger than \(10r\) throughout (4), as verified below. Thus **these retained pieces with the distant support point \(P=(3.6,0,-2.6)\) cannot be completed to a closed surface with reach at least one tenth of its diameter**, even with entirely free bridges and metrics.

The directed bound \(D_{\rm pieces}\le9.990718841553\), all four inner-cap-to-minimal rolling tests, and any successful outer tests remain valid facts about the pieces. They do not contradict this closed-completion exclusion.

## Rational bounds and decimal input margins

The following margins are much larger than binary64 interpretation errors.

Let \(e\) be the rounded-turn transition parameter, \(L=\pi/[2(1-e)]\), and \(\eta=Le/2\). The central tangent angle is \(L(t-e/2)\). The two endpoint intervals are quarter-turn reflections, and \(\sin\theta+\cos\theta\ge1\). Hence
\[
 B_{\rm end}\ge\cos\eta-\sin\eta+2\eta\ge1+\eta-\eta^2/2 .
\]
Using \(0.023999<e<0.024001\) and \(3.14<\pi<22/7\), exact fraction comparisons give \(0.0193<\eta<0.0194\). Therefore
\[
 B_{\rm end}>1.01911182,\qquad
 a>2.049998(1.01911182)+.044999>2.134.                           \tag{6}
\]
This covers both 1.025 coefficients and the .045 lip.

For (4), take \(R_0\le3340001/10^6\) and \(q\le10001/10^6\).
The function \(R(q)/\sqrt{(1-q)(11+q)}\) increases with both parameters; its logarithmic \(q\)-derivative is
\[
 \frac{5+2q}{(1-q)(11+q)}>0.
\]
Its twelfth power at those upper bounds is strictly below \((10117/10000)^{12}\). The integer comparison is reproduced below.

For the positions and static ball, retain only
\[
 P_x-p_x\ge3.279998,\quad p_z-P_z>7.773998,\quad R\ge1.009999 .
\]
These follow from (6) and one-millionth margins around the supplied decimal coordinates and radius. The function
\[
 f(r)=\sqrt{(3.279998-r)^2+7.773998^2}+1.009999-9r
\]
is strictly decreasing. At \(r=1.0117\), its positivity follows from
\[
 2268298^2+7773998^2-8095301^2
       =46322440207>0.                                        \tag{7}
\]
The common denominator is \(10^{12}\), and the quantity compared to the square root is positive. Thus \(f(r)>0\) throughout (4), contradicting \(D=10r\).

Here is an integer reproduction requiring no geometric resampling:

    qa, qd = 10001, 1000000
    ra, rd = 3340001, 1000000
    ubn, ubd = 10117, 10000
    left = ra**12 * qd * (11*qd)**11 * qd**12 * ubd**12
    right = (rd**12 * (qd-qa) * (11*qd+qa)**11
             * ((qd-qa)*(11*qd+qa))**6 * ubn**12)
    assert left < right
    assert 157*23999*10000 > 193*200*976001
    assert 22*24001*10000 < 194*28*975999
    bn, bd = 203822364, 200000000
    assert (2049998*bn + 44999*bd)*500 > 1067*1000000*bd
    assert 2268298**2 + 7773998**2 - 8095301**2 == 46322440207

The comparisons were executed with exact integers at 2026-12-06 04:32:19 UTC.

## The changed input

The distant support extension is removed from the next proposed closed body. The deeper coaxial rolls, cap, minimal rims, actual pose and both new spatial bridge boundary problems do not depend on \(P\). Thus run 47608037655 can continue on the changed static body without repeating its source or solve. The eventual full diameter, interior/exterior ball pairs, fixed metric and refinement remain to be established.

A small stationary asymmetric alteration may later supply positive unmarked motion if the completed body has suitable margins; this is conditional and does not reinstate the excluded support point. Putting future bridge points in the old three-piece convex hull, or that hull augmented by a centered radius-4.53 ball, cannot work here: (2) forces height above \(3.04+a+r\), whereas that proposed hull has no such high point. The closed body's interior must be included in the actual construction.

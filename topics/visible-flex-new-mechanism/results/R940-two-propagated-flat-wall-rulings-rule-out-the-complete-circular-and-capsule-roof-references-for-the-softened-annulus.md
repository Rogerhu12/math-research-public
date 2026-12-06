# Two propagated return-wall rulings obstruct both complete initial roof metrics

For the softened cylindrical annulus there are two fixed material points with terminal chord **greater than 11.80**. Their initial intrinsic distance is **less than 11.55** on the circular roof and **less than 11.45** on the capsule roof. The terminal positions follow from the isometry of an open flat portion of the initial wall. They were free vertices in the earlier receiver calculation.

This excludes both fixed initial metrics for an exact common-metric completion preserving the specified moving belt. It also excludes a sequence of distortions tending to zero with a uniform positive normal radius. The two obstructions concern the specified flat-wall metrics and the softened terminal arc. They leave open a genuinely changed initial wall. No explicit lower bound on the single-frame finite metric error is claimed. [Circular initial reference](R940-a-complete-transverse-cylindrical-cap-lengthens-the-shortest-route-between-opposite-material-marks-and-carries-eight-true-common-metric-patches.md) · [Capsule initial reference](R940-a-flat-neck-in-one-complete-capsule-roof-allows-the-two-whole-curved-lobes-to-turn-on-the-same-material-metric.md)

## Two material points which acquire prescribed positions

Use the right station $s_*=7.50$ in the annulus arclength and its reflection across $x=0$. The initial planar curve here is on the straight descending part of the soft return. Throughout a neighborhood of either station its tangent has $x$ component zero and $z$ component $T_z=\pm1$. In the sheared three-dimensional wall the developed coordinates are
$$U=s+T_zq(y),\qquad V=\int_0^y\sqrt{1-q'(w)^2}\,dw.$$
Indeed the initial image is in the plane $x=\pm X_{\max}$, its height is the original affine function of $s$ plus $q(y)$, and its second coordinate is exactly $V$. The construction has $q=0$ for $y\le.18$ and for $y\ge1.68$ on the upper side.

Let $z_*$ be the positive height of the straight return at $s_*$. At that height the initial wall meets its fan at $y=H(z_*)$. Set $y_*=H(z_*)-.02$. Use the appropriate $H$ for each initial roof. The true core height satisfies $1.98<z_*<2.00$, and $H(z_*)>2.5$ in both cases. The line $U=s_*$ from the central belt to $y_*$ lies strictly in the developed open flat wall. Its excursion in $s$ is at most .00018, whereas the station is more than .50 from either end of the initial straight segment. Where $q\ne0$ the wall height is above 2.5 even with that excursion: the change in $z$ is at most .00018, and the section formula at $z\le2.001$ gives the same lower bound. Where $q=0$ the material station is exactly $s_*$. In particular the terminal label $y_*$ can be retained in the interior of a true flat strip when a neighboring seam is smoothed.

At the terminal phase $\lambda=.02$ the same station is strictly inside the constant negative-curvature part of the terminal **planar curve**, away from both ramps. On the open prescribed cylindrical belt, its unique straight ruling of constant differential is the line $U=s_*$. Its spatial direction there is $e_y$. A $C^2$ isometric immersion of the developed flat strip continues that constant differential to the whole connected segment of the ruling in its domain. The same statement holds for $C^{1,\alpha}$ with $\alpha>2/3$. Apply this result on a bounded open rectangle around the line from the interior of the hard belt to the receiver. The nonzero bend on the belt determines the unique line there. Thus the terminal point with this label has the $xz$ coordinates of $\Gamma_{.02}(s_*)$ and $y$ coordinate $V(y_*)$. Both reflected receivers have the same $y$ coordinate. Their chord is exactly twice the positive terminal $x$ coordinate at $s_*$. [De Lellis and Pakzad, Definition 1.1, Remark 1.2 and Theorem 1.3](https://doi.org/10.1017/prm.2024.55)

## Explicit path through each actual initial roof

At these stations the planar core wall has horizontal outward normal $\pm e_x$. The transverse upper core face has normal in the $yz$ plane, perpendicular to it. From either receiver first go .02 in the wall, then across the true radius-$R$ fan, whose circular length is $\pi R/2$, $R=1.001$. On this route the ambient modification is exactly a constant translation because its second coordinate stays above 1.68.

Develop the physical upper roof into its $(x,v)$ plane, where $v$ is profile arclength measured from $z=0$. The right fan ends at $(x_*,v_*)$, with $1.98<x_*<2.027$. The following successive material points give an actual polygonal path in the developed flat roof:
$$
 (x_*,1.2),\quad (1.80,.80),\quad (1.50,.40),\quad
 (1.20,.20),\quad (.95,0),\quad (0,0).
$$
Including the first vertical segment, its length is less than $v_*+1.390635$. To verify containment, the upper core silhouette at each listed lower $x$ station contains the height $2.019-\sqrt{2.004^2-x^2}$. The silhouette is increasing on this branch. On its outer return it remains above 3.38 up to the outer vertical wall. On the circular roof the resulting lower bounds for usable arclength at $x=1.8,1.5,1.2,.95$ are respectively $1.4997,.8982,.5364,.3292$. On the capsule they are $1.4339,.8429,.4805,.2713$. These four bounds cover the entire four rectangular corridors containing the oblique segments. The initial shear is again a constant translation throughout these corridors and the vertical roof path: at all their heights the physical upper profile has second coordinate greater than 2.5.

For the circular roof $v_*=(3.42+R)\arcsin(z_*/3.42)$. For the capsule, with $a=.20$, $e=.0004$, $b=3.2198$,
$$v_*\le a+.000401+(b+R)\arcsin((z_*-a-e/2)/b).$$
Here the transition on $[a,a+e]$ has core arclength below .000401, after which the core profile is a translated circle. Outward offset adds $R$ times the total turning angle to its length. Reflecting the path to the other receiver gives the two stated strict upper bounds. The construction also applies after sufficiently small relative $C^2$ smoothing if the two particular wall strips are kept exact: the complementary explicit path can change by a small first derivative error, well within the displayed chord gap.

## Fixed-metric refinement with a uniform normal radius

Suppose a sequence of marked terminal embeddings has distortion tending to zero relative to the fixed initial metric, and reach at least $r>0$. Fix its coordinates by the prescribed belt. The uniform upper length bound gives an equicontinuous bounded sequence on the compact material sphere; take a uniformly convergent subsequence. On a compact subset of the developed flat strip, sufficiently close material points have intrinsic initial distance equal to their Euclidean chart distance. For these points the short-chord inequality, first on each closed embedded surface and then in the limit, gives
$$2r\sin(|p-q|/(2r))\le |F(p)-F(q)|\le |p-q|.$$
The lower bound uses the relative lower bound on intrinsic distance, including paths leaving the chart. Sufficiently close points minimize in the flat chart; paths leaving a fixed larger neighborhood cost a positive length.

For $p\pm h$ in a smaller chart, apply the upper inequality to the two halves and the lower inequality to their endpoints. The parallelogram identity gives
$$
 |F(p+h)+F(p-h)-2F(p)|^2
 \le4|h|^2-4r^2\sin^2(|h|/r)=O(|h|^4).
$$
The uniform second difference bound makes each Cartesian component locally both semiconvex and semiconcave, hence $C^{1,1}$. The same two-sided chord estimate makes its differential isometric. The flat-strip ruling theorem applies to this limit. The terminal chord is forced above 11.80, whereas the fixed initial path bounds give upper bounds below 11.55 even in the limit. This contradicts refinement without requiring convergence of the second forms of the sequence.

## Directed calculation

The verifier uses 160-bit Arb bounds and real decimal data of the annulus. Replacing the first angle ramp by its ideal clock changes each component integral by at most .004. For each of the two terminal turns with ramp width $d$, the two ramps and the two omitted ideal circular end intervals change each full component by at most $3d$. The resulting enclosures place $s_*$ between the two negative-turn ramps and bound the missing terminal horizontal advance by the remaining arc length. These deliberately coarse estimates already suffice. All arclength, silhouette and polygon inequalities are checked in the same executable. Run 47685379028, job 146195596533, artifact 16002740992, 809 bytes, SHA-256 `3a368a3b211d72ade94942909c53cc7788f1841dd38e7e34256ad374b92ca05d`. [Verifier](../scripts/r940_enclose_the_two_flat_wall_rulings_and_the_complete_capsule_roof_shortcut_on_the_softened_annulus.py) · [Run and certificate](https://github.com/Rogerhu12/math-research-public/actions/runs/47685379028)

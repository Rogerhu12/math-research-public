# A closed sphere with a global 457 ppm bound on 108 cubic time spans

**Proved.** One motion $F$ of a connected closed material sphere, continuous in the spatial $C^2$ topology, consists of embeddings with
$$
 D_0<2.98818,\quad \operatorname{reach}F_t\ge .298832,\qquad
 (1-.000457)g<F_t^*e<(1+.000457)g\quad (0\le t\le1).
$$
The same time can give both marked discrepancy $>.3D_0$ and strictly positive unmarked discrepancy. This lowers the [610 ppm whole-motion bound](./R940-one-polynomial-thick-sphere-motion-with-the-whole-material-and-time-error-below-610-ppm.md) with the **same fixed comparison tensor** and changed physical maps. The [area separation](./R940-the-area-and-total-mean-curvature-on-649-physical-times-of-the-joint-cubic-sphere.md) for this cubic motion exceeds the one ppm tolerance even with a free fixed tensor and arbitrary changes of material coordinates. Further refinement must change the physical images.

## Exact physical maps

Use $X_0,\ldots,X_{18}$, the polynomial $P(t)$ interpolating them in physical positions and $g=.69G_9+(.31/18)\sum w_jG_j$ exactly as in the 610 ppm proof. Let
$$
 T_i=(1-\cos(i\pi/108))/2\quad (0\le i\le54),\qquad h_i=T_{i+1}-T_i .
$$
On interval $i$ interpolate $P(T_i+s h_i)$ at $s=0,1/3,2/3,1$ by a cubic in $s$. To this cubic add the not-a-knot cubic spline in **physical time** interpolating the displacements $C_i$ below. Use the material and spatial quarter exchange and time reversal for the second half.

Take tangent-0.npz SHA-256 90a4a9579dbff823814138fed2141abf775858b41328a910ca4a2da1c47032ef of [the coupled solve](https://github.com/Rogerhu12/math-research-public/blob/353c95ca5396aaf113f796516dc1baaa2c1b7ca3/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/353c95ca5396aaf113f796516dc1baaa2c1b7ca3/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48975664975, archive 16619300918 SHA-256 73169a0869d3c8b98e3771e91173f4b835d9a3672795b30a060a23adea910fb1. Use each row of coeff as exact binary64 increments in physical units in the reflected tensor cubic basis with 60 angular intervals per quadrant and the union of the nominal radial knots and spatial.add (53 intervals). The checker divides these by the same physical scale as used for the parent before adding in parent coordinates. The last row is zero. The reflected coefficients enforce matching to order two at the mirrors. The three omitted tail rows make the increments $O((1-r)^3)$ on the last radial span, also after angular differentiation through order two, hence their Cartesian second jets vanish at the poles. The parent cubic keeps the compatible polar jets by linearity. Thus all spatial maps are $C^2$ and the adjacent time pieces agree in that topology including at $1/2$.

For reproducibility, let $S_i$ be the spline second derivatives and set $a=h_{i-1},b=h_i$ in the interior equations
$$
 aS_{i-1}+2(a+b)S_i+bS_{i+1}
       =6((C_{i+1}-C_i)/b-(C_i-C_{i-1})/a).
$$
At $i=1,53$ also impose $bS_{i-1}-(a+b)S_i+aS_{i+1}=0$. The interior Bernstein controls of the added cubic on interval $i$ are
$$
 (2C_i+C_{i+1})/3-h_i^2(2S_i+S_{i+1})/18,\quad
 (C_i+2C_{i+1})/3-h_i^2(S_i+2S_{i+1})/18.
$$
The Arb inverses enclose the complete linear operations, including the not-a-knot inverse and the parent cosine transform. The polynomial part uses the inverse Bernstein evaluation matrix at the four physical fractions.

## Full space-time enclosures

- [Intervals 0 through 24 and initial radius](https://github.com/Rogerhu12/math-research-public/blob/a9b28aad71be0e52e2cc4b5683ed147c899a9b34/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/a9b28aad71be0e52e2cc4b5683ed147c899a9b34/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48980295368, archive 16625131197 SHA-256 7c883787b79ac0697792b688ba4b93053baa472cd4e4c39e991177dffdf2fa66, disks.json SHA-256 beb80025657a11b883e5ca143a824da069a430ef0a167aeed9bcdfab66993ecf.
- [Intervals 25 through 53](https://github.com/Rogerhu12/math-research-public/blob/294b1bddc6fcdde2293dede315e50c052fe5bca3/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/294b1bddc6fcdde2293dede315e50c052fe5bca3/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48980372333, archive 16625275056 SHA-256 34b400102696f751f117b2198eba315e77c508909be406c7180f9f78fc2417aa, disks.json SHA-256 6a7d590ba8634eea15be4bba8b583b0a2182c96075116d7614ca29c324c5e45a.

Use the [cubic interval algorithm](./R940-one-thick-closed-sphere-motion-on-sixteen-cubic-time-intervals-at-764-ppm.md) with degree 17 angular Taylor enclosure, 240 panels per quadrant and the 53 radial spans. On each space cell form the three entries of $g$ directly from the original nineteen Grams, in the same normalized frame as the four position and derivative controls. The seven Bernstein coefficients of the induced Gram minus $g$ use the product factors $\binom3i\binom3j/\binom6{i+j}$. Interval subdivision checks both signs of $.000457g$ plus or minus the difference, positive area and vertical derivative, the radial cylinder inequality and both signed curvature inequalities just as in the 610 ppm calculation. The pole heights of every Bernstein control exceed the proposed radius. The two runs covered every panel, respectively **103,279,222** and **362,747,528** accepted leaves, with no failed cells. The largest time, additional radial and additional angular depths were respectively ten, twelve and seven. The initial norm bound $|F_0|<1.49409$ covered all 12,720 spatial cells. Since $5(.298832)>1.49409$, the [two-sided cylinder criterion](./R940-a-cylindrical-radial-test-for-the-full-normal-tube-without-horizontal-convexity-or-a-bound-on-K-over-c.md) proves embedding and the full normalized reach claim.

## One time for both discrepancies

At time zero the two positive horizontal intercepts $x,y$ are within $10^{-16}$ of $1.35870360325031705$ and $.46159106293042471$. Their gap is $>.89711254031989>.6(1.49409)$. They are unique and track the fixed mirror labels by injectivity as in the 610 ppm proof. At $1/2$ they agree. On the first half take the **first** polynomial piece where the pair is nonconstant. Up to its left endpoint the pair retains the initial values. Immediately inside this piece the reversed exchanged positions therefore still have marked discrepancy $>.3D_0$ by the opposite first-axis labels, for either sign of the rigid alignment. The reversed pair there is nonconstant polynomial, so each fixed image has only finitely many occurrences on this piece. The [finite-placement lemma](./R940-three-material-reflections-give-the-exact-marked-optimum-and-allow-a-sign-changing-waist.md#finitely-many-placements-within-an-unmarked-congruence-class) leaves only finitely many congruent images to exclude. Thus an open interval of times gives both inequalities.

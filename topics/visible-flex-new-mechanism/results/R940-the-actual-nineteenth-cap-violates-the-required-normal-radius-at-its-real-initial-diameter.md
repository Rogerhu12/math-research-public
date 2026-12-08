# The actual nineteenth cap violates the required tube radius at its actual initial diameter

**Status: proved for the retained exact nineteenth physical field.** The earlier successful finite checks do not imply the required continuous reach. This result keeps the physical field, exact closed waist, true Q64 and complete moving-panel construction fixed. It proves that an actual change of the physical cap is required.

## Two exact cap points pay the actual initial diameter

The north and south cap parameters are, respectively,
$$
(.27308245947646176,\ .08651212089873721;+),\qquad
(-.2730824594764618,\ -.08651212089873712;-).
$$
All coordinates mean their exact saved binary values. Their exact physical images were evaluated using the same directed world evaluator as the annulus, and their distance belongs to
$$
[9.528679377486641,\ 9.52867937749234].
$$
Both are points of the cap images, which remain in the surface at every phase: the material circle action reparametrizes these caps and the moving inward panel modifies only its separate waist footprint. Therefore the actual initial decorated diameter satisfies
$$
D_0\ge9.528679377486641,\qquad
D_0/10\ge .9528679377486641.
$$
This is a realized chord lower bound, not the free construction diameter upper bound. Finding this pair used eight farthest-point sweeps only to choose two coordinates; the displayed lower bound comes from directed evaluation of the exact two points, and requires no claim that they maximize the diameter.

## An actual annulus focal point is strictly smaller

At the exact dyadic point
$$
q=(.8994140625,\ .19140625)
$$
the Gram determinant lies in
$[111.79377678679667,111.7937767921239]$, so the actual parametrization is regular there. The two directed principal-curvature intervals are
$$
[-1.0670265822948795,-1.0670265179052334],\qquad
[-1.0336544344691736,-1.0336543700795275].
$$
The associated smallest focal radius is enclosed by
$$
[.9371837746059484,\ .937183831160243].
$$
For a $C^2$ embedded surface of reach at least $r$, the two open normal radius-$r$ balls at a point are disjoint from the surface. Expanding the resulting two squared-distance inequalities along an arbitrary tangent direction gives
$|II(v,v)|\le G(v,v)/r$. In particular every principal curvature has magnitude at most $1/r$. Hence this exact cap field, if embedded, must have
$$
\operatorname{reach}\le .937183831160243
<.9528679377486641\le D_0/10 .
$$
Thus the problem's actual tube requirement fails. An improved choice of the free diameter upper bound, a different material chart, a phase relabeling or a smaller numerical work margin cannot repair it. The same cap image and this offending point persist through every panel phase.

## All saved failures, source identity and what is retained

The residual interval run **48125828998** kept all **1055** strictly failed annulus points and **609304** passed boxes; **52175** boxes remained at its visit budget. Native **48128499814/J147697951736** evaluated every retained failed point in one batch, plus the two diameter endpoints. **540** of those points already have a directed focal upper radius below one tenth of the explicit chord lower bound. The boxed point above gives the strongest of these retained witnesses. No assertion about an unsampled global curvature maximum is needed.

The batch took **4.774556358 s**, including compilation and the diameter selection. Its trigger is **432bc24aefa0f848aa3f33e27aa1994e7f7639ae**; source blob **1dc3d6d60540ea8b1f641aebf25d968417caf851**; configuration SHA-256 **bb7782ae13965bf01513b5e7e12181bd4d59505af8d4c6d141f49f518c3adbc1**.
The exact directed world input is **d813b5734d5e9dbcf85320ce41a358403869f36c1c385e11714d70d17a9dfeaa** and the complete physical/material parent is **2b367c78c4bca455b7f01eadbb1cab2eec81a25de21ba491c3019400539e54f5**.
Artifact **16197503967**, **511023 B**, SHA-256 **a04a07e54e21a9fafdfc37df60b83efb1039b5f83998e259ecbab547e357df5d**, preserves every directed point evaluation and the explicit diameter coordinates.

Reproduce with [the actual batch script](../scripts/r940_quantify_every_saved_focal_witness_against_a_real_initial_diameter_pair.py) and [its complete inputs](../computations/20261208-quantify-all-retained-focal-witnesses-and-the-real-diameter.json). Previous completed core and waist certificates were not repeated, and their valid local conclusions are not withdrawn. A new physical correction may reuse any such region only after verifying that its defining field there is unchanged or by providing a sufficient perturbation bound. The current field remains a numerical construction seed, not a completed carrier.

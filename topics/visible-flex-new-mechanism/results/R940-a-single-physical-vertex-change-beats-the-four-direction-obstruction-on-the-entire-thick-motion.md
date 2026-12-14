# A single physical vertex change beats the four-direction obstruction on the entire thick motion

**Proved by interval arithmetic.** The following continuous family of spatial $C^2$ embeddings of the closed sphere has one smooth comparison metric with maximum relative spectral error strictly below $77.64$ ppm over all times, points and directions. The initial diameter is below $2.98646$ and the reach at all times is at least $.298749$. At one common time
$$
      \delta_{\rm mat}>.30018 D_0,\qquad \delta_{\rm E}>0 .
$$
This bound is below the proved $77.64180913$ ppm lower bound for **every** common tensor on the [original 40-span physical family](./R940-a-four-direction-test-and-the-true-endpoint-budget-on-the-40-span-closed-motion.md). The change acts on the real positions. Neither a one ppm estimate nor a refinement toward an exact solution follows.

## Reproduction and exact physical change

Restore that family's 123 compact terms and 72 by 5649 displacement table. Both new workflows restore the same inputs and check the SHA-256 of the binary64 row-major displacement array as 5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566. Keep all those terms. Work in the first half before the common spatial scale, with $x=480\phi/\pi$ and original radial coordinate $v$. Write $B$ for the centered cubic cardinal spline of integral one, with support $[-2,2]$. Thus
$$
       b(x)=\sum_{i=128}^{132}B(x-i).
$$
Set $\psi(v)=v-.27245$ between mesh knots 76 and 77. Continue by a quintic on the interval of knots 73 to 76 and another on 77 to 79, matching both endpoint jets through order two, using the zero jet at knots 73 and 79. These outer knots are $.246,.309$. Extend by zero. In particular with $y$ going from zero at the inner end to one at the outer end and $r,d$ the initial value and derivative with respect to $y$, each polynomial is
$$
            r(1-10y^3+15y^4-6y^5)+d(y-6y^3+8y^4-3y^5).
$$

Add this displacement to the table's physical field at first-half time knot 45 only.
$
       H(v,\phi)=-.00000125\,\psi(v)b(x)\, (.294,.874,2.079).
$$
On the original cubic links 44 and 45, for $i=0,\ldots,3$ add $(i/3)H$ and $(1-i/3)H$ respectively to the $i$th time Bernstein position controls. This is exactly the piecewise affine interpolation of the added displacement. Apply the same three spatial mirror extensions, second-half reversal and exchange as before. The field is interior to the quadrant and away from the waist and pole, vanishes with both spatial derivatives at the outer edges, is spatially $C^2$ including every interior knot and preserves the time joins. Thus the new family is continuous in spatial $C^2$. The initial and final links and the middle exchange are unchanged.

## Material and time coverage

Use the [joint Bernstein enclosure](./R940-a-free-common-tensor-on-the-entire-79-target-motion-and-two-enclosed-physical-prices.md#joint-verification-on-the-full-motion) of the original physical proof. Each pair has angular indices $j,239-j$ and a radial index $k$, with $0\le j<120$, $0\le k<102$. Reversing the angle and angular column on the second half brings all 142 links to one label. The orthogonal Cartesian exchange drops out of the Gram matrices. The 313 differential arrays produce the reference and 650 time coefficients, with time degrees two or six. All common-tensor trials are checked independently by the two strict interval matrix signs. Midpoint time subdivisions preserve the inequalities by convexity when passed with a common trial throughout. Spatial Bernstein combination then yields a pointwise tensor common to every time. A strict comparison extends to a neighborhood using constant local coefficients and compactness of time. A finite smooth partition of unity yields a single smooth positive metric everywhere, including the regular pole.

### Unaltered region

[Source](https://github.com/Rogerhu12/math-research-public/blob/40adebcb30b2ef442debfa3e2890bc89a08e3620/topics/visible-flex-new-mechanism/scripts/r940_isolate_possible_material_maxima_on_the_whole_79_ppm_motion_below_the_proved_endpoint_price.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/40adebcb30b2ef442debfa3e2890bc89a08e3620/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49276854546](https://github.com/Rogerhu12/math-research-public/actions/runs/49276854546). The scan checks the original positions with 42 center trials available and radial depth up to ten. The level is the exact decimal 77.64 ppm throughout. Parts use $j$ modulo three.

| Part | Job | Pairs accepted out of 4080 | Angular boxes | Radial blocks | Unresolved $(j,k)$ |
|---:|---:|---:|---:|---:|---|
| 0 | 151609138690 | 4079 | 4710 | 36889 | $(111,76)$ |
| 1 | 151609138834 | 4079 | 4736 | 36894 | $(109,76)$ |
| 2 | 151609138238 | 4079 | 4754 | 37136 | $(110,76)$ |

| Part | Archive | Archive SHA-256 | sublevels.json SHA-256 |
|---:|---:|---|---|
| 0 | 16746507730 | a06f68ecd1c123e1abf364b7d30e28c3b960e07aa3250ad6b85ce1a65b098429 | f5487b61f8ee8504e489dca8ed191694d45a4dcd7d0a8e7b3d8bac7e4e6dab97 |
| 1 | 16748487554 | 3d55c1382c7f1e766fdfd4021f5f93a608c279a8dd8e2d9697e5fa3ce8c6956d | f00c6d7c2ccac26e806f970a30ac532cb503c80c748565fcfdf38078fe374dfd |
| 2 | 16746643056 | e0cd1ed46d4cca34c96f65e37e248443e59cbf50689f9be1c5fddb29a705cd14 | f06dda95c7054d02905664e32e357b3c7708ff1919f8b10f4145ba25dce4e5d9 |

All unresolved pairs are in the region rechecked below. Only the successful comparisons outside that region are needed from this scan.

### Full changed region

[Source](https://github.com/Rogerhu12/math-research-public/blob/70c85c28da109547551c6bf5326916b9c4c88ba4/topics/visible-flex-new-mechanism/scripts/r940_choose_the_meridional_change_by_certifying_each_time_on_the_two_middle_patches.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/70c85c28da109547551c6bf5326916b9c4c88ba4/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49278844664](https://github.com/Rogerhu12/math-research-public/actions/runs/49278844664), job 151616038362. Archive 16747062661 SHA-256 23aafad620cde56237e3830c8651619b555c57e57e7105dff1620bae39e20fc5, support.json SHA-256 1a2aabd8c09b4e9bccea0115f11c058c0afcb64524548681598045512afbc40d.

The changed first-half cells have angle index $126\le u<134$ and radial index $73\le k<79$. Thus the material pairs to replace have $j=239-u$, namely $106\le j<114$, with these same six radial indices. Even at the outer endpoints the former and new position jets agree. The source checks the three orientation integers $(294,874,2079)$ against a rounded guide and uses precisely those integers divided by 1000. The strength search designated CHOICE returns 125 in units of $10^{-8}$. This choice alone is used by every worker in the subsequent full check.

The function modified adds the field to the displacement control at 45 for the movement test and separately to both true cubic groups for curvature and metric. The common-tensor test pairs the unchanged first-half angle $239-u$ with the changed first-half angle $u$ before applying the second-half transformation. Each added polynomial is of spatial degrees at most five radially and three angularly. It fits exactly into the old differential enclosure. The supplementary center solver uses cuts in two traceless coordinates of a frame computed from the reference, only to propose candidates. The old outward matrix tests still decide every acceptance. The variable KERNEL in the log is printed from the common preparatory source before the supplemental center search is inserted. The pinned script and workflow above specify the full assembly.

All 48 pairs pass with 63 angular boxes, 971 radial tests and maximum temporal depth eight. The entire material sphere and all times are therefore covered. The [finite time-control construction](./R940-a-coordinate-independent-common-metric-from-finitely-many-time-Bernstein-inequalities.md) can also prescribe a definite $C^1$ comparison using uniform depth twelve and tolerance 77.64 ppm, since every successful leaf above can be further subdivided without losing strictness.

## Tube and displacement

Only the first-half members indexed $u$ require new geometric checks, since second-half exchange is orthogonal. The test checks **both** curvature signs at radius $.298749$ on all these members, with 3408 accepted leaves. The full displacement from the old base including all compact terms is checked below $.00014$ at every vertex, by taking componentwise radial Bernstein maxima over the angular interval and multiplying the Euclidean bound by the physical scale. The displacements are affine between vertices. The previous geometric proof applies on the unchanged region. Immersion follows from strict positive metric comparison. These are exactly the hypotheses of the [one-sided position criterion](./R940-an-anisotropic-linear-flow-gives-a-larger-position-and-normal-window-on-all-142-links.md) at radius $.298749$. Hence the new closed surfaces are embedded and have the claimed tube at every time.

The initial surface and the entire last link are unchanged. Both the improved initial diameter estimate and the simultaneous marked-pair and critical-value argument from the [original physical proof](./R940-a-four-direction-test-and-the-true-endpoint-budget-on-the-40-span-closed-motion.md) transfer directly. In particular $.896484760639-.0000005>.30018(2.98646)$. This establishes the two displacement tests at a common time.

# Three disjoint physical patches lower the uniform price of the entire 142-link motion

**Proved by interval arithmetic.** There is a family of $C^2$ embeddings of the closed sphere, continuous into $C^2$, with one smooth comparison metric and maximum relative spectral error strictly below **77 ppm** throughout the material sphere and time interval. Its initial diameter is less than $2.98646$ and the reach at all times is at least $.298749$. At one common time $\delta_{\rm mat}>.30018D_0$ and $\delta_{\rm E}>0$. This is an intermediate upper bound. The fixed-metric refinement and one ppm requirements remain open.

## Exact position data

Return to the [original 79 ppm family](./R940-a-four-direction-test-and-the-true-endpoint-budget-on-the-40-span-closed-motion.md), retaining the entire 72 by 5649 displacement table, polar lift, 123 local terms and preceding position history. Its binary64 displacement digest is 5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566. Use the following three changes instead of the [single change at knot 45](./R940-a-single-physical-vertex-change-beats-the-four-direction-obstruction-on-the-entire-thick-motion.md). All coefficients apply before the common spatial scale.

For material angular label $x=480\phi/\pi$ in the first quadrant and mesh knots $v_k$, let $B$ be the centered cubic cardinal spline of integral one. Choose the parameters in the table.

| $c$ | $w$ | $l$ | $a$ | $b$ | $r$ | $v_*$ |
|---:|---:|---:|---:|---:|---:|---:|
| 55 | 4 | 73 | 76 | 77 | 79 | 0.275425 |
| 97 | 3 | 74 | 76 | 78 | 80 | 0.28435 |
| 110 | 3 | 73 | 76 | 77 | 79 | 0.27245 |

On $[v_a,v_b]$ set $P(v)=2.25(v-v_*)$ and $Q(v)=1$. Continue each on $[v_l,v_a]$ and $[v_b,v_r]$ by the unique quintics matching jets through second order at the inner end and having zero jet through order two at the outer end. Extend by zero. Define
$$
 U(x,v)=P(v)\sum_{i=c-w}^{c+w} B(x-i),\qquad
 V(x,v)=Q(v)\sum_{i=c-w}^{c+w}\frac{i-c}{150} B(x-i).
$$

The file chosen.json for each row consists of side and vertex indices $(s,t)$ paired with two integer vectors $A_{st},D_{st}\in\mathbb Z^3$. Missing entries are zero. At vertex $t$ of the first half, add
$$
       10^{-10}\,[A_{st} U(x_s,v)+D_{st} V(x_s,v)],
          \qquad x_0=x,\quad x_1=240-x ,
$$
summed over both sides. Thus the side-one weight is reversed in the **actual position** formula, without reflecting either integer vector. Its support in the physical first half is the opposite angular block. Every nonzero term is interior to the quadrant and $1\le t\le70$. Interpolate the new terms affinely on every link. For an affine vertex through 43 add the field there. For each incident cubic link add it to the four controls with weights $i/3$ for a right endpoint and $1-i/3$ for a left endpoint, including the left endpoint on link 43. Continue with the unchanged spatial mirrors and the old second-half orthogonal exchange and time reversal. The alterations have spatial $C^2$ regularity and zero outer boundary jets through order two. The time joins and the two terminal vertex surfaces are preserved.

The parameters are selected by a numerical linear fit to sampled directions. The actual checks use the rounded integers and complete positions. In particular they do not use the convergence of the fit, its intermediate trial prices, or any assumption that the contact directions in that fit are optimal.

| $c$ | Source | Workflow | Run |
|---:|---|---|---|
| 55 | [Script](https://github.com/Rogerhu12/math-research-public/blob/9ae562b2a4883b3d191f1c865283b8c0da4e36ce/topics/visible-flex-new-mechanism/scripts/r940_a_local_two_direction_physical_fit_on_the_other_forty_span_contact_at_angle_55.py) | [Workflow](https://github.com/Rogerhu12/math-research-public/blob/9ae562b2a4883b3d191f1c865283b8c0da4e36ce/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml) | [49282407681](https://github.com/Rogerhu12/math-research-public/actions/runs/49282407681) |
| 97 | [Script](https://github.com/Rogerhu12/math-research-public/blob/7ba9b33de52975a6e21a369e096e6cb49101a480/topics/visible-flex-new-mechanism/scripts/r940_a_local_two_direction_physical_fit_on_the_other_forty_span_contact_at_angle_97.py) | [Workflow](https://github.com/Rogerhu12/math-research-public/blob/7ba9b33de52975a6e21a369e096e6cb49101a480/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml) | [49282461258](https://github.com/Rogerhu12/math-research-public/actions/runs/49282461258) |
| 110 | [Script](https://github.com/Rogerhu12/math-research-public/blob/5b3a8b38d3f96933eaf9b326dc631d9a35f32052/topics/visible-flex-new-mechanism/scripts/r940_two_local_position_bases_and_an_independent_vertex_choice_at_the_dominant_forty_span_contact.py) | [Workflow](https://github.com/Rogerhu12/math-research-public/blob/5b3a8b38d3f96933eaf9b326dc631d9a35f32052/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml) | [49281329029](https://github.com/Rogerhu12/math-research-public/actions/runs/49281329029) |

| $c$ | Archive | Archive SHA-256 | chosen.json SHA-256 | support.json SHA-256 |
|---:|---:|---|---|---|
| 55 | 16748972983 | c5939517b91f98bd4f964e397ee0ecc815fe1ff3170d524fb833f64658307d4c | 2fbb990be629658de8da1c0776978cb4d1dd3abf7fb4c504f7d1acc82220176c | 8e1bef0bb988aa06cf369e3a3d07625caba6245ac37745a6c5ab2eba26973096 |
| 97 | 16750115271 | 528165983ede657c7e9db3c9ac4ba2059aed7ab6a6a5243c1a8ddd1dc92626af | ab4254e6b06abb7b94f46fd0afffa77c2397075279bce25898deb4803dfa72e7 | 467fc2a6f5c37884ceccb7f14dd25b6b41180ff39795cf2cc51019e516c178a1 |
| 110 | 16749076894 | 2a20fc8cb6acfc9cc00e8a3fedfa66413acf0b6badf26deb95fed11b623eef68 | 511b3b95d0ad258ac2f7f33ffceb8d0cbc0d32ec4544432871cad5d0cd29574f | 3fc9ac3e8d8876c9607dee54254549ddd78dc5c4cca5012260299997ab7c9d32 |

## Matching the changed and unchanged regions

Use the common comparison label $j$ in $0,\ldots,119$, paired with $239-j$, and the radial cell $k$ in $0,\ldots,101$. For a row of parameters the complete region to replace is
$$
   c-w-2\le j<c+w+2,\qquad l\le k<r .
$$
Indeed, reversing the other angular label implements $x_1$ and reverses the local coordinate. The derivative reversal is then included automatically by forming the true angular derivative before bringing the other member back to the common material frame. The three rectangles are pairwise disjoint. Thus each patch calculation already uses exactly the full new family there. Their union has 192 paired cells. Closed cell boundaries give compatible values and derivatives even if adjacent tests choose different comparison tensors.

### Exterior

[Source](https://github.com/Rogerhu12/math-research-public/blob/a5929d2fa0641ca54cbda1dcc4faa57cefb28b74/topics/visible-flex-new-mechanism/scripts/r940_enclose_the_lower_material_sublevels_for_every_real_time_on_the_forty_interval_sphere.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/a5929d2fa0641ca54cbda1dcc4faa57cefb28b74/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49279578613](https://github.com/Rogerhu12/math-research-public/actions/runs/49279578613).

For the original physical input, take $j$ modulo three. On every pair in the part, test the ascending tolerances 75.75, 76, 76.5, 77, 77.25, 77.64 ppm to first success. In each row the field missed in the archive lists all radial cells not accepted at the first level, with their first accepted level or zero for no success. The check asserts each row has 102 accounted cells and each part has precisely the required 40 angular indices.

| Part | Job | Accepted at 75.75 | Remaining | Not certified at 77 by this scan |
|---:|---:|---:|---:|---|
| 0 | 151618587499 | 4062 | 18 | $(54,76)$, $(111,76)$ |
| 1 | 151618586956 | 4068 | 12 | $(55,76)$, $(109,76)$ |
| 2 | 151618587500 | 4065 | 15 | $(53,76)$, $(110,76)$ |

| Part | Archive | Archive SHA-256 | sublevels.json SHA-256 |
|---:|---:|---|---|
| 0 | 16747809530 | 76da2d50d3efa9f3aaf7214e4ce314efaceab07a3372a6c6cabaa4b1b01ae6e4 | b4c296a29e5e36810854caf1645537c34cdf63ec3f0ff725bb08a9f438d814bc |
| 1 | 16749048739 | 90d7b21e270834f487890fe3781a31ac8122bd3fff97bba273862da14986564f | ab8c58023cd06f03b9fb85f175d7a1730110253bde2055e6589c02160f1ea1ac |
| 2 | 16749532322 | e769ea4a1f4f83713b81b5400db082ae6899b7ac80bb9139f116a25b587e849b | 8c4b94c7b7827f32fcce191ccceead38e5d22734e41f263e0adac852f7079a33 |

Of the listed exceptions to 75.75, 26 lie outside the three rectangles and all of these have a positive first passing threshold at most 77 ppm. Thus each exterior pair passes at 77 ppm.

### Changed regions

Each patch worker uses the actual side-specific corrections both in the displacement control array and in the physical affine or cubic position controls. All new weights have degree at most five on a radial cell and at most three on an angular cell. The old exact spatial enclosure therefore applies. Each job tests every altered pair once and checks both members separately for the geometric conditions.

| $c$ | Nonzero knot-side entries | Pairs | Largest passing threshold used in ppm | Angular boxes | Radial tests | Geometric leaves |
|---:|---:|---:|---:|---:|---:|---:|
| 55 | 9 | 72 | 76.5 | 135 | 1925 | 12617 |
| 97 | 1 | 60 | 76.5 | 103 | 1770 | 9428 |
| 110 | 3 | 60 | 77 | 113 | 2038 | 8635 |

These and the exterior verification use the same 313 differential arrays and 650 time coefficients as in the [full time proof](./R940-a-single-physical-vertex-change-beats-the-four-direction-obstruction-on-the-entire-thick-motion.md). In particular, the full trajectory enters every time test, including pieces to which none of the changed vertices of that pair contributes. The polygon searches only propose tensors. Passing requires both strict matrix signs by interval arithmetic on every resulting time block at that common trial. The spatial Bernstein combination gives one tensor at each material point satisfying all times. Since each strict comparison extends over a neighborhood uniformly in time, a smooth positive common comparison follows by convex interpolation in a finite partition of unity. If desired the [uniform time-control prescription](./R940-a-coordinate-independent-common-metric-from-finitely-many-time-Bernstein-inequalities.md) at depth twelve and tolerance 77 ppm provides a specified $C^1$ comparison.

## Geometry

All three jobs pass both curvature signs at $.298749$ and the total movement test at $.00014$ on every affected cell. The movement includes the old compact terms and the full new displacement relative to the same uncorrected base. Its bound extends affinely between vertices, and the second half is covered by orthogonal exchange. The unchanged exterior retains its previous geometric bounds. Immersion follows from strict positive comparison. Hence the [one-sided position test](./R940-an-anisotropic-linear-flow-gives-a-larger-position-and-normal-window-on-all-142-links.md) gives the stated whole-family tube and embedding. The initial surface and all mirror-axis intercepts at all times are unchanged, because the supports avoid both material boundaries and the waist. Thus the improved initial diameter and simultaneous terminal half-chord and critical-value argument from the original physical family apply unaltered.

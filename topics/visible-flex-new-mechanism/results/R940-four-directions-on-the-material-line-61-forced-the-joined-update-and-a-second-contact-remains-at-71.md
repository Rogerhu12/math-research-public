# Four directions on material line 61 forced the joined update and a second contact remains at 71

**Proved by rational and interval comparisons.** The [earlier sixteen regions](./R940-sixteen-disjoint-physical-fields-on-the-entire-thick-motion.md), even after correcting its two remaining single cells, require more than **75.5333296 ppm** against every common metric. The same holds after all the independent interior two-jet replacements on those separate rectangles. Four directional lengths at a single material label on their shared boundary suffice. The [joined 55 and 66 rectangle](./R940-simultaneous-physical-corrections-from-the-matched-material-directions-on-the-sixteen-region-sphere.md#opening-the-internal-angular-boundary-and-passing-755-ppm-on-all-689-pairs) removes this obstruction and passes below **75.5 ppm** throughout that rectangle.

On the exterior edge $x=71$ of the joined result, the common-metric price is still greater than **75.2754578 ppm**. Thus the lower bound for that material movie and the current upper bound of 75.75 ppm are separated by less than .475 ppm. On the closed changed set alone the gap to 75.5 ppm is less than .225 ppm. These bounds allow arbitrary changes at other labels or times that preserve the indicated lengths. They do not impose a lower bound on arbitrary new registrations or on a different physical path.

## Positions and rays

Use the [original forty-span material and normalized derivative conventions](./R940-two-real-contact-witnesses-above-78-13867-and-76-36529-ppm-before-and-after-the-physical-changes.md). The angular coordinate is $x=480\phi/\pi$ and the meridian coordinate is $v=v_{76}+w(v_{77}-v_{76})$. At the three lines take
$$
 (x,w)=(49,.47211420),\quad(61,.58908040),\quad(71,.30137560)
$$
respectively, using the left endpoint of angular panel $x$ with normalized argument $-1$. All decimals in the position data are exact. Side 0 with tick $k$ denotes time $k/320$ and side 1 denotes time $142-k/320$, including the axis exchange and the corresponding angular derivative reversal. Each direction means $X\partial_v/L+Y\partial_\phi/C$ divided by $\sqrt{X^2+Y^2}$.

| $x$ | Group | Side | $k$ | $X$ | $Y$ |
|---:|---|---:|---:|---:|---:|
| 49 | Upper | 0 | 0 | 3034380358 | 6113819936 |
| 49 | Lower | 0 | 11592 | 3034380358 | 6113819936 |
| 61 | Upper | 0 | 320 | 1930105693 | 7377289511 |
| 61 | Upper | 0 | 0 | 2300090332 | 7160658932 |
| 61 | Lower | 0 | 10880 | 2146303067 | 7254406598 |
| 61 | Lower | 1 | 13804 | 6470212069 | $-2227936450$ |
| 71 | Upper | 1 | 320 | 6755179830 | $-709247187$ |
| 71 | Upper | 0 | 640 | $-507847751$ | 8428613618 |
| 71 | Lower | 0 | 640 | 6753590451 | $-682296532$ |
| 71 | Lower | 1 | 12385 | 5738977372 | $-5547828685$ |

In radial cell 76, each of these lines lies outside the interiors of the original supports. Their additional fields vanish through second order at any incident boundary. In particular lines 49 and 61 bound the old 55 rectangle and lines 61 and 71 bound the old 66 rectangle. The extra single-cell fields at $(59,74),(59,77)$ do not reach the test points. Thus before joining, all the listed physical differentials are exactly those of the original 40-span input, at all clocks. After joining the outer two lines still have this property.

## Exact comparisons and a required amount of change

At 61 and 71 let $P_i$ be the trace-one outer products of the normalized coordinate directions in table order for the specified line. Solve
$$
 (1-h)P_1+hP_2=(1-l)P_3+lP_4
$$
using the entries $(P_{11},P_{12})$. The system is rational and nonsingular, and the program tests both $0<h,l<1$ and the exact intersection. Approximately the pairs $(h,l)$ are $(.57780608,.00073674)$ and $(.00361118,.00921571)$ respectively. Use these convex weights to average the true squared directional lengths within the upper and lower groups, obtaining $A$ and $B$. At 49 use the single direction on each side of the comparison. In each case the same weighting of any comparison tensor gives equal prices for the two groups. Thus its error is at least $\rho=(A-B)/(A+B)$. The direct enclosures are

| Line | Strict lower bound on $10^6\rho$ | Strict upper bound on $10^6\rho$ |
|---:|---:|---:|
| 49 | 74.4570804 | 74.4570807 |
| 61 | 75.5333296 | 75.5333299 |
| 71 | 75.2754578 | 75.2754581 |

The right column bounds the witness only. If the squared lengths in these rows are now changed by relative amounts of absolute value at most $d<1$, the new upper-group cost is at least $(1-d)A$ and the new lower-group cost is at most $(1+d)B$. Hence reaching any tolerance $\epsilon<\rho$ requires
$$
 d\ \ge\ \frac{\rho-\epsilon}{1-\epsilon\rho}.
$$
For instance crossing 75.5 ppm requires a relative squared-length change above .0333296 ppm in at least one of the four rows on 61. Crossing 75.25 ppm requires a change above .0254578 ppm in at least one row on 71.

## Reproduction

[Program](../scripts/r940_the_material_price_at_the_endpoint_lines_of_the_55_and_66_regions.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/be8b5a7342116b42a17b31972b333228a815b88e/.github/workflows/angular-projection-at-seventeen-spheres.yml) at be8b5a7342116b42a17b31972b333228a815b88e, [run 49310667840](https://github.com/Rogerhu12/math-research-public/actions/runs/49310667840), job 151727039640. The base physical array SHA-256 is 5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566. The selection routine searches on each fixed line, but only the rational data above are needed by the functions ray and check. The evaluations use the same 313 real derivative blocks, meridian Bernstein polynomials, angular enclosures and exact rational time fractions as the previous material tests. Output archive 16763462605 SHA-256 4b86a4481f3fbd90c7cc53918f2424b5edded6e6485c51f33d93eecc679fa760, true-contacts.json SHA-256 3bcb57cf684a27c6e022f7b0922aeff32db03bf960b6ce9d08f741ae07628539.

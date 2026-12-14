# A two-endpoint bound at 76.0248496 ppm and a physical update below it on the entire support

**Proved by interval arithmetic.** For the fixed endpoint positions of the [two-region sphere](./R940-two-disjoint-position-fits-give-a-76-1-ppm-comparison-throughout-the-thick-sphere-motion.md), even if every intermediate position and the common comparison metric are replaced, the spectral error must exceed **76.0248496 ppm**. In fact it is enough to retain two endpoint differentials in a single direction at a single specified material point. Since the cited sphere has full error below 76.1 ppm, this gives a gap smaller than .075151 ppm between proved upper and lower bounds for the problem with these endpoints.

An independent 17-record replacement changes the physical endpoints by less than $10^{-7}$, and brings the error below 75.9 ppm on its **complete local support**. This last number is local. The conclusion concerns specific endpoint differentials, leaving other registrations and different physical endpoints open.

## A witness at the endpoints alone

As in the [rational ray test](./R940-two-real-contact-witnesses-above-78-13867-and-76-36529-ppm-before-and-after-the-physical-changes.md), take
$$
 480\phi/\pi=97+(1-.51873300)/2,\qquad v=v_{76}+.75671169(v_{77}-v_{76}),
$$
and the tangent direction
$$
 \xi=-9433270454\,\partial_v/L+3318645589\,\partial_\phi/C .
$$
All decimals specifying the point are exact. At this label the original field centered at 97 acts only at interior vertices. The new independent radial two-jet records in the two-region sphere also vanish at the two ends. The other changes are disjoint from the label. In particular **the same lower bound holds for the original 40-span material endpoints**.

With $P=|dF_{142}\xi|^2$ and $Q=|dF_0\xi|^2$, direct enclosure gives
$$
 76.0248496 < 10^6\,\frac{P-Q}{P+Q}<76.0248499 .
$$
For a common comparison the upper and lower inequalities imply $P/(1+\epsilon)\le Q/(1-\epsilon)$, proving the assertion. The evaluation reads the two actual endpoint derivative blocks numbered 45 and 1 in the 313-block convention. Use side 1 and side 0 respectively, with local time zero on both. The second side of the clock already has the angular sign reversal built into the input derivative. The program evaluates the angular interval polynomials and the meridian Bernstein sums on the exact rational point, divides both prices by the same squared coordinate norm and checks the two rational inequalities in ball arithmetic.

## A physical change of these differentials

Start with the [seven-change sphere before the independent two-jet records](https://github.com/Rogerhu12/math-research-public/blob/16831d1202b5b1a07f230f6598497bee5c550c62/topics/visible-flex-new-mechanism/results/R940-seven-simultaneous-changes-of-real-position-on-the-thick-142-link-motion.md#angular-products-and-a-verified-endpoint-change). Retain chosen-97.json at its original scale. Use exactly the five position functions and support of the [earlier 95 through 97 fit](./R940-a-physical-displacement-fitted-to-all-three-strains-on-the-high-rectangle.md#correction-on-the-pairs-95-96-and-97). This time vertices zero on **both** angular sides are active, so both actual ends of the mirror-exchanged movie can change. The middle vertex stays fixed. All corrections are at scale $10^{-12}$ before common physical scaling and interpolate affinely through each time link.

With $12\times43$ labels per central pair and 32 subdivisions of each time link, the fit to all three strains uses 61 high labels, 460 and 292 label-time records on its two sides, penalty $.00010$ times the number of labels, selection target 75.885 ppm and one step of size $.006$. This gives seven position records on the first side and ten on the other. For acceptance apply the same [all-time continuous test](./R940-a-physical-displacement-fitted-to-all-three-strains-on-the-high-rectangle.md#acceptance-of-the-finite-update) to the resulting exact integer positions. All 54 pairs with $92\le j<101$, $73\le k<79$ pass at 75.75 ppm except $(95,76),(96,76)$, which pass at 75.9 ppm. The computation uses 98 angular boxes. Both physical members of every pair pass both curvature tests for radius $.298749$ with 8570 leaves in total, and the displacement bound from the base is below $.00009615$ under the $.00014$ test.

For the separate endpoint change the program uses the six meridian Bernstein controls of the correction on each cell. In each Cartesian component bound the absolute value of all controls over the closed angular interval, take the Euclidean norm of these three bounds and restore the physical scale. This passes $10^{-7}$ on every cell on both sides. The check includes the entire outer collars. In particular the change to the initial diameter is at most $2\cdot 10^{-7}$. The new field is disjoint from all other seven-change supports except the old 97 field explicitly retained in the test. It extends by zero through order two along the boundary of its rectangle. Outside it the original input and all the old bounds remain available, with smooth common comparisons obtained by the same strict local extension and partition of unity.

## Reproduction

[Source](../scripts/r940_price_the_true_endpoints_before_and_after_recovering_the_first_and_last_strains_at_97.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/874c55cdb3152fe2caea00facd88f377d3874f7e/.github/workflows/angular-projection-at-seventeen-spheres.yml) at 874c55cdb3152fe2caea00facd88f377d3874f7e, [run 49303562388](https://github.com/Rogerhu12/math-research-public/actions/runs/49303562388), job 151701945427. Restore the same physical array, chosen-97.json and scales as in the earlier 95 through 97 fit. For the lower bound alone use the values above in the functions ray and check with one subdivision, $k=0$ on both sides. The floating point selection of labels plays no role in the enclosure.

| Object | SHA-256 |
|---|---|
| Output archive 16760712196 | 9d080532b3a26d8c07fb2f5ed4d3180c45fdc093fc2ceb8e5415d0a9d70ef296 |
| endpoints.json | f3506ae72072ad52b496b7caa507b54a535e3a990bda970d68f2c072e1f6bba8 |
| strain-vertices.json | c6c7a716041e7fe6cdcd2d010341988bd4153e2ee09a732f3ff4a2e3609f6991 |
| strain-support.json | 9ae00ed0a7c0ec29d7c49e0530bfc44b46ef5fca37dbfdc4b8467c688a7bb662 |

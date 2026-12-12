# R2822. Four genuine consecutive decreases at each interior peak

On the **same** two closed time intervals of R2762, using the same initial embedding B, prepend the quadratic rule to its four motions. Only the interiors of 8 and 13 change. Keep $P(t)$ and the full endpoint secants. Take entries $0,4,8$ of each original nine-entry array and interpolate the added position by its quadratic in $u$. At every common knot the resulting position is unchanged. All five paths and their continuous convex mixtures obey R2742 since the new interior weight $4u(1-u)$ lies in $[0,1]$.

For the maxima on each whole interval, over the entire closed sphere and all material directions, the new step in ppb is
$$
 E_8(Y_2)>7619.779>1317>E_8(Y_4),\qquad
 E_{13}(Y_2)>3134.692>2147>E_{13}(Y_4).
$$
In particular on their union R2762 extends to
$$
 M(Y_2)>7619.779>2147>M(Y_4)>1376.57>931>M(Y_8)>
 566.448>350>M(Y_{16})>125.586>20>M(Y_R).
$$

The lower tests use R2726 with $x=2^{-40}$ and the two angle and time pairs printed below. Their errors are below $10^{-10}$ ppb. For the upper tests repeat R2746 using the quartics of R2762. The correction degrees are $23+4$ and $17+4$. Use respectively $82,64$ equal cosine-angle subdivisions, hence extension factor below $1.155$. The spatial grids remain $96,512$ on the shoulder and $72,384$ on the disk. The cellwise maxima in ppm at the test clocks are below $1.114,1.833$ respectively. Some cells exceed the earlier $.68$ ppm test. Here one uses the quantitative price $1.155(B+.01371)+.01371$ on each maximum $B$, giving the stated bounds. These comparisons leave the other time intervals to be checked separately.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/9695eec8cfcf89224d28d7059e54a7f45ee06f1a/.github/workflows/larger-6b811939-separating-the-real-interior-peaks-by-material-directions.yml) · [Public run 48968979344](https://github.com/Rogerhu12/math-research-public/actions/runs/48968979344) parts 0–1 and [Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/90d64950e3a120472511ada4d03b6730ec9b42bf/.github/workflows/larger-6b811939-separate-the-remaining-two-polynomial-errors-on-the-first-physical-mesh.yml) · [Public run 48974584829](https://github.com/Rogerhu12/math-research-public/actions/runs/48974584829) parts 0–3. Input checksums are pinned in both programs. Each second-degree witness lists interval, degree, time, chart, unshifted radius, angle and error in ppb. The following SHA-256 values are for coupled-report.json in run then part order.

```
[8, 2, 0.350296875, 0, 0.0, 0.6380489110769371, 7619.7798266740865]
[13, 2, 0.6310924583333333, 0, 0.0, 0.943651309286061, 3134.6929142249687]
d8bc62815eccde5c20f2a951d0247efb682d39f36ff19d2a11f61e25574331c3
92868f9fbc0a7743ca248a501edc5d4056d5d69d28bb5e44e4caea08378df87d
1858836bfaa8f1decff27c338c173185f4e965937519f21174c17231a03aa538
628e7ec9b7a1b77ee30aa744246e99a9bc693f6157bbbba2e62845e1d0ccfd54
b0282d9410dee61d6cd2a515a050514bd1944f04163b908365e98c0898acba4d
e35e2f58d223f08caec8b2c067a4c4432cc669fb8f88bef13a3626e3aea6e4b4
```

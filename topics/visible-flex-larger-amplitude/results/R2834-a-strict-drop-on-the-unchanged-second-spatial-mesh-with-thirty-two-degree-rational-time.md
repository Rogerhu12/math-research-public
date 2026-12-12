# R2834. A strict drop on the unchanged second spatial mesh with rational time of degree 32

On the whole early region $J_-=[1/3,3/8]$ with the R2738 convention, keep **the 38-clock mesh, initial metric and spatial frequencies fixed**. Change just the interpolation on interval 12. The actual maximum over all times, points and directions in ppb satisfies
$$
  E(Y_8)>37.9289>10>E(Y_{32,R}).
$$
Both are full embedded paths with the amplitude and focal reduction of R2794. This strengthens the R2782 comparison at the second resolution without borrowing positions from the third.

**Actual trajectory.** Keep the R2714 endpoints and their secant over the R2151 background. In R2682's rational cardinal formula take the degree-32 C and zero-based weight row 2 from part 4 below, generated with the $8\cdot10^{-11}$ starting parameter. Use the ideal Lobatto angles and all 33 weights in the denominator. The two endpoint controls of C vanish. At the independent probes the peak was $.533043$ ppb rounded up. For the continuum proof use R2686 with $h=32,d_9=16,n=81,N=162$. The Schur and phase checks give $ .001875<D<6.496$, autocorrelation discrepancy below $9\cdot10^{-16}$ and the same factor 1.415. The interior weight absolute sum is below 200 at the 163 nodes.

**Space and rounding.** Apply R2706 to the $1044,669$ common regular cells at these nodes. Use $72,416$ spatial subdivisions, radial degrees 54 and 33, angular degree 306, factors $3.15,1.62$ and the usual disk factor 1.266. The row mass, frame mass and sampled transformed correction stay below $.013,4.8,.00176$. For the correction the product error per entry costs at most
$$
 3(34+6+138)2^{-53}(201)(.0131)
$$
apart from underflow. With the exports and additions as in R2706 use $4\cdot10^{-13}$ per entry and $10^{-11}$ after the frame transformation in Frobenius norm. The two terms of the propagated product error now cost at most $2(2(.0021)4\cdot10^{-9}+2(1.61)10^{-11}+10^{-16})$. This still fits $.5$ ppb including the R2706 kernel and truncation charges. Use the raw correction maxima and enlarged frame defects on the two charts, discarding the diagnostic column. The full price including R2292, in ppb, is below
$$
 1.415\left(\max\left\{\frac{1.62(1.524+.5)}{.9577},
 \frac{1.266(1.62)(1.180+.5)}{.91}\right\}+.013\right)+.013+4.51<10 .
$$
Here the secant times $D$ has degree at most 33. Hence the numerator of the correction Gram with approximated background has degree at most 81, as used above.

**From the tangent estimate to embeddings.** Write the path as $P+V$. The same spatial and phase extension on $dV$ gives $\|dV\|_g<.0064$ as in R2706. By R2159 and R2506 the whole meridian from pole to waist has $g$-length at most
$$
 3.2(1.554+.003)+1.184(3.084+.0082)<8.65 .
$$
The horizontal displacement is zero at the pole and the vertical displacement zero at the waist. Bound the two parts separately from these endpoints along complementary pieces of the same meridian. Thus $|V|<.056$. Also $\|dV\|_{P^*e}<.0066$ by R2159, R2506 and R2292. The normal distance stays below $.007$ along spatial straight interpolation. R2155 applies since $.11476-.056-(1.987947+2(.3308))(.007)>0$. The initial and terminal positions are unchanged. This proof needs no bound on the rational weight mass between phase nodes.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/1690d1bc216a5f3700dbe8a452d4635949baa22d/.github/workflows/larger-6b811939-nested-positive-time-adjustments-deeparches.yml) · [Public run 48968270000](https://github.com/Rogerhu12/math-research-public/actions/runs/48968270000) part 4 and [Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/b13a997a86559392d0d9c8133912e821619e3ae9/.github/workflows/larger-6b811939-continuous-rational-degree-thirty-two-gram-at-every-material-label-on-both-peak-intervals.yml) · [Public run 48978493758](https://github.com/Rogerhu12/math-research-public/actions/runs/48978493758) parts 0–1. Archive ID and SHA-256, coupled-state.npz, common coupled-phase.json and coupled-report.json by chart follow.

```
16616942896 4e416e516c0499115ec79314640ae79c5f86f0ad3735008753fe7cb7225f2ec1
ca0835578bd00dc3ef9272df4365fb99df15405f2441a38e7fc9427ba3ff7b16
37f3953b0c969fdcfae54a5ce80e1577048665c8e344f03b2836b35d3a18b1dc
4d539116cdd710b9ff6453ed650ca4ddea39122dd6f0f68f32e3b2c4a7a64a67
ffd08fbe8c8cdb4c6f213b1fee2c02e2aea799f7ad6ab238c123383a53201f2d
```

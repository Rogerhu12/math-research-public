# A physical annulus joining a measured polar two-jet to the moving waist

**Status.** Four completed Cartesian strip fits use the same affine physical sphere, meridian, angle and time convention as the supplied polar states. The strip can match both prescribed periodic boundary jets. All four interior metric fits miss the required tolerance.

## Actual input

The physical model is the balanced branch of [R1763](../scripts/r1763/balanced_nonplanar_waist.py) with affine parameter $.001$ and numerical phase $\psi=.785921669176776$. Use the original completed polar run 48709739059, job 149729733046, case 2. Its 151333-byte `full-polar-harmonics.npz` has SHA-256 `2c3e378acca4b8f02a06ae4cbc8de69ddde7c678ba103d4c48477cca33696851`. Extract the stored middle, quarter and three-quarter states without any iteration. The developed outer rim is $y=2$ at 176 material angles. Its actual horizontal derivative in $y$ is $a e^{i\eta}$, so its second derivative is $(a_y+ia\eta_y)e^{i\eta}$. These and the height derivatives furnish $J=(P,P_y,P_{yy})$ in the parent frame. The recovered positions agree with the original saved rims to $2.58\,10^{-14}$ or better. The trace used by the strip is the periodic trigonometric interpolant of these samples. No off-grid equality to a separately chosen continuous polar parametrization is assumed.

At $y=0$ take the physical R1759 waist construction. The linear word uses $\cos(\pi t)$ times the nonaxisymmetric displacement, with the projected oval scaled and re-clocked to its true prescribed speed; the height along the constant material transverse direction is retained. Three further words add the phase-shifted displacement with coefficient $-\sin(\pi t)$. For each trial, $P_y=p$ is the given constant vector on the entire circle, hence $II_{yq}=0$. The required second radial derivative is
$$
P_{yy}=\Gamma^y_{yy}p+\Gamma^q_{yy}P_q+
             (K\det g/II_{qq})N
$$
wherever $II_{qq}$ is nonzero. Evaluating the rotating words here requires this division. The numerical results for those words do not give a uniform lower bound for its denominator.

## Position and join

Let $u=y/2$. Begin with the analytic Cartesian field consisting of the reference plus the same two angular displacement words as at the waist. For each boundary replace its value, first radial derivative and second radial derivative by the prescribed ones using quintic Hermite interpolation. At the left the weights of the corrections are
$$
1-10u^3+15u^4-6u^5,\quad 2(u-6u^3+8u^4-3u^5),\quad
2u^2(1-u)^3 .
$$
At the right use $1-u$ and negate the first-derivative weight. Differentiating twice gives the appropriate Kronecker data, including the factor $2$ from radial length. The outer jets can undergo a common proper rotation and translation. The translation acts only on the position row. The additional Cartesian unknown is a periodic cubic spline multiplied by $64u^3(1-u)^3$. Consequently its position and both radial derivatives vanish on the boundaries. Tangential derivatives and mixed derivatives follow by differentiation of the periodic boundary functions. This supplies a spatial $C^2$ joining strip for prescribed smooth traces. The implementation evaluates those traces by periodic angular interpolation. Its separate strip and polar evaluations have the angular sampling uncertainty described above.

The least-squares search varies all three spline coordinates and all six rigid-pose coordinates together. It evaluates all three Gram rows directly from the resulting Cartesian position. No curvature tensor integration enters the strip. The fitted grids $(31,48),(47,72),(63,96)$ have radial/angular spline sizes $(8,16),(14,26),(21,38)$ and 16, 22, 26 damped iterations. Each stage is checked at twice the angular count with doubled radial intervals.

| Word | $t$ | Largest whole-strip component at the three stages | Final $yy,yq,qq$ maxima | Final minimum area ratio |
|---|---:|---|---|---:|
| linear middle | .5 | .04606, .04041, .06347 | .06347, .02649, .03466 | .96924 |
| rotating middle | .5 | 41.723, 39.199, 23.165 | 1.71416, 1.41315, 23.16496 | .02915 |
| rotating quarter | .25 | 26.590, 15.449, 13.345 | .87620, .96730, 13.34460 | .02432 |
| rotating late | .75 | 25.915, 16.192, 13.569 | .90347, 1.08944, 13.56843 | .02106 |

The rows use $E,\sqrt{EG},G$ as denominators. At the final grid the linear middle waist has a maximum error below $4.63\,10^{-11}$. Its polar trace has a maximum error of $4.730\,10^{-6}$. The two off-middle polar traces reach $8.846\,10^{-6}$. Even the best interior trial exceeds these measured boundary errors by orders of magnitude. The endpoint theorem from R1759 concerns the two original endpoint bodies. The trial here gives neither an all-time tube nor an isometric closed movie. Changing freely moving fitted rigid poses at three discrete times also does not supply the missing time path.

## Reproduction

[The original producer](../scripts/r1775/join_real_polar_artifact.py) reads the original polar artifact and uses the existing `r1739/deformed_two_eight_geometry.py`, `r1747/broken_mirror_chords.py` and `r1763/balanced_nonplanar_waist.py`. Use Python 3.12, NumPy 2.2.6 and SciPy 1.15.3. Set `CAP_ARCHIVE` to the extracted parent artifact and set `POLAR_JOIN` to the listed word. Run 48711357924 completed all four original jobs. Every `polar_join.npz` has 39154 bytes and preserves the spline and proper pose from each stage. The JSON contains the iteration histories.

| Word | Job | JSON bytes | JSON SHA-256 | NPZ SHA-256 |
|---|---:|---:|---|---|
| rotating_middle | 149735179374 | 5035 | `33dddf5b82e1b8708e6db1bac6735b4eb4809f054733882d6d6a245610640bc7` | `97d827fae7c197ea37179faac7d7ca33f4beadb93119a3db937f52d167255633` |
| rotating_late | 149735179753 | 5018 | `acc13b2919ef053393a271626e628452555187169289c3ced5f716af1a43d338` | `07f2b9adcf01782e0b9c62a2c632adb63255fcd8f2f5ac838533a12326a7dc26` |
| rotating_quarter | 149735179776 | 4876 | `c52a257fcf21be96fb416d7a0cbf04ce23865ba60ca82c1c2a6680898b2e6213` | `bbc672503c5392f648274cf7f4cc6240fe2dd266c7f28e1ada340f3cb7a5c942` |
| linear_middle | 149735179846 | 5919 | `69cab96b4c4b23f4223547cb2a75b79aa1c840224cba65c709bf6225bef89fa9` | `d9155d32bdc74c1a905bfedda1787bcb29a2e12f7a3ca0febdd45b7d323393ba` |

# R2586. Fixed endpoint position corrections over all twenty-six time intervals

**A common initial metric and the entire physical interval.** Use every R2566 first-grid position. At all 26 intervals solve new Cartesian corrections at seven interior clocks, at fixed spatial resolution $(164,107,62)$. The four sampled maxima across all the intervals, in order of time degree 1, 2, 4 and 8, are **21.120, 7.620, 1.377 and .56645 ppm**, rounded upward. Degree eight gives a maximum under 1.886 ppb on 24 of the 26 intervals. The two outstanding peaks are on the open intervals
$$
 (1/3,5/12),\qquad (.622,2/3)
$$
near $t=.365921875$ and $.6394674583333333$. Both occur between solution nodes. They are of order hundreds of ppb despite the very small residuals measured at the solved clocks. The maximum sampled absolute principal curvature at degree eight is below 3.019808. These are direct floating point observations, with neither a continuum nor a reach inference.

**Actual motion.** Let $Q$ be R2151, $X_i$ the full positions from the first row of R2566, and $g=X_0^*e$ on the same marked sphere throughout. For $t=(1-u)t_i+ut_{i+1}$ form
$$
 L(t)=Q(t)+(1-u)(X_i-Q(t_i))+u(X_{i+1}-Q(t_{i+1})).
$$
The total endpoint correction includes all earlier layers. On the seven interior Lobatto parameters $u_j=(1-\cos(j\pi/8))/2$ solve for positions $L(t)+V_j$ targeting the interpolated signed tensor $(1-u_j)X_i^*e+u_j X_{i+1}^*e$. This is an auxiliary target. All reported errors use the single original $g$. The secant of the endpoint tensors is convenient because the auxiliary residual must vanish identically at both endpoints. Put $V_0=V_8=0$.

Use the three diagonally scaled ridge levels $8\cdot10^{-11},4\cdot10^{-13},4\cdot10^{-14}$, complete band and waist constraint of R2566, always starting at the zero field. For each step solve first for a linear correction $D$, then apply the same constrained inverse to the Gram of $D$ for a second correction $E$. Select $h$ among $1,.8,.6,.4,.2,.1,.05,0$ by evaluating the squared residual of $hD+h^2 E$ using all five signed quartic coefficients. Use five radial probes per span and the original angular training grid. For time degree $d$ use the interpolating polynomial in $u$ of the $V_j$ for $j$ multiples of $8/d$. This gives a continuous path in spatial $C^2$. At degree one the added polynomial is identically zero because both controls are zero. For reproduction one can skip the two-node weight computation in this column. In the run its two finite weights multiply exactly zero controls, so all reported first-column positions are simply $L$.

**Independent measurements.** Reconstruct both charts with six probes per span at shift $.392$, the axes and $257$ interior angles. Within each time interval use the nine Lobatto clocks and sixteen further clocks at $(j+.257)/16$, giving 650 interval-clock pairs with shared endpoints included on both sides. The table gives the largest relative spectral norm on each interval in **ppb**. Row numbers begin at zero.

Interval|Chord|Degree 2|Degree 4|Degree 8
---:|---:|---:|---:|---:
0|364.280|55.0480|0.481283|0.116504
1|2.53862|0.0681035|0.0507817|0.0507817
2|18.1191|1.29694|0.0414486|0.0414486
3|8049.84|2443.09|292.316|1.70229
4|21119.8|6903.03|693.504|1.75891
5|14156.1|6344.95|599.715|1.26302
6|10409.2|3238.87|188.251|0.335900
7|1200.50|121.957|8.08353|0.241025
8|18507.8|7619.78|824.301|467.699
9|8835.55|4157.06|342.406|1.15736
10|762.968|62.2378|0.376832|0.376832
11|7741.58|1840.40|87.7372|0.376832
12|3379.89|728.807|26.0269|0.260478
13|8604.54|3134.69|1376.58|566.448
14|5403.25|494.775|8.07719|1.88554
15|223.887|4.75960|1.88554|1.88554
16|5525.39|670.001|7.12161|1.56697
17|1200.22|71.4949|0.303333|0.284529
18|3320.76|356.950|3.09316|0.325891
19|10855.0|2748.90|136.113|0.325891
20|1275.12|127.051|1.12687|0.170466
21|4763.38|993.154|84.4972|0.870474
22|0.672138|0.226206|0.226206|0.226206
23|1775.66|205.767|5.41242|0.219627
24|973.666|66.9913|0.845869|0.130858
25|2480.59|250.322|3.73321|0.588126

R2570 supplies a sufficient phase test for the time degrees used here. These spatial samples do not establish its hypotheses. R2546 also concerns a different set of position fields. The workflow for hierarchical corrections now retains every earlier time node when solving the next degree.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/e3e521f93ab0c51e33e9912878951055a5e854c2/.github/workflows/larger-6b811939-time-bridges-with-projected-physical-gram-defects.yml) · [Public run 48954033355](https://github.com/Rogerhu12/math-research-public/actions/runs/48954033355). The stored controls are in interval order by residue modulo eight. Each row lists partition, interval count, report SHA-256, position NPZ SHA-256, artifact and ZIP SHA-256.

~~~
0 4 d7fea1da395ae06ac76a48beccc1758a7fd0ef96c4ee4437b2428ec11aaa2b97 cf2a5b38102c4916dd56726fde1f546fae61768fa14e96bea7b1465fdb1cf83b 16608983308 5f71f247ef52bcd59c6ac1ba1417c06e9f668e52162984667445585008efd77c
1 4 ae529977bf89d38edab6047dc0bcf6c5e57c816347b310447e8f7cbed2273a28 a5382132a0a3e4420f1effd96691308c3a8d8616a0b46e107c78668a7586efe5 16608377806 22a26af84493f6819b321bf48b11cc12cf147d477116d7b3bf8dbb101780d67a
2 3 c590c14c5324826c19a2bc5289572853d752c801465dca1d715ecce7e0959846 15e360d27cc404b13831a3799dc23d6b1ac4d76ecd0f507fb5095e738ee2831a 16608906629 40575988c4184f7af93e5af171d595b6edec9089e6e6b2939c656d3e070729c0
3 3 670f5c2e122388ef862107c9fa461c050c9d3d9096201db0bf155e9d4435896c 0733fcb087f6e3f3b45149fa5fdb8b8d9839375b3208ad29a6626a887be36fc6 16608599516 e8ae16dc711f76f06e29a1b0de1b99dffcdb50e72f841b7bbb06a53ce94be2b4
4 3 38ed293225471ddbaa7a33776c2513eeef79f0a3a09ab1b44d56b87b9ff24c18 45d324438b15e08e59a2185add191a544d5ea7e6269e3db96daee453ed339c90 16609262324 af0be72942c1c662d6d8a3660c8dbb552c8b42f17b623f599bbc251545ffc74a
5 3 2c894e784aa148a044beaa5ef3295f398fdc6483ecd5ff2f95c1982832526cb9 fdf1a5d61f4ca73d8d7b33468f98e83df48e5e8b58c8a0bcb0d1aadb98b5151d 16609582662 37c2316288db18c77fa4799e901e354efe0f107fde46c353a1fac8f28bdd3512
6 3 a0dbc977e8d89b99a3bee7f3a9ebebd4f2b6a5accca71b5f990d231ccb8f2d87 9f6a5ce5003ece0dc01293ad34c6abda33f0d77614f9271e101754240b8f3693 16609861722 fdb844ddab6fedefb101bac43bd69677bc2cf9f95be3ff5f5c8b8c77aca371de
7 3 ed099375523a3d0cb5edf6535418bac7ca4287e82e0acf074b0aba41eddb0b7c 28e1c0ac958ac05dc1757ced32e2e9a90b5e976be9258025db873743d9ff5364 16610210753 6732d5b7d212247153bfe3d774fa8be496ad14adc5d81f7eb61c4363fc29f068
~~~

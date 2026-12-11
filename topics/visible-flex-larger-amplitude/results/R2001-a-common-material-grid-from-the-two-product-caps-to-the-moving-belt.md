# R2001 A common material grid from the two product caps to the moving belt

Use the R1997 data. This test leaves the meridian shots and positive cap parameters fixed. The unknowns are the full three coordinates of every open sector, with the same material chart at all times.

## Rim and pole

In the upper positive quadrant take $u=q/Q\in[0,1]$. The polar axes in this convention are $+x,+y$. Let $t$ run from zero to $\pi/2$ and $S_0=.39252$. Use the ordinary polar coordinates of the product cap up to
$$
 R(t)=S_0(\cos^{128}t+\sin^{128}t)^{-1/128}.
$$
This includes $[-.39,.39]^2$ after reflection since $.39(2^{1/128})<S_0$. Neither coordinate reaches the end of the first turn at U. The remaining material rectangle has $S_0\le v\le L$. Its nominal meridian length coordinate is
$$
 s=v+(R(t)-S_0)(1-\sigma((v-S_0)/1.5)),
$$
where $\sigma(x)=x^3(10-15x+6x^2)$ after clipping x to the unit interval. This change has $s_v>.79$. At the belt use $X=d(1-2t/\pi),\, Y=w+L-v$. Reflect the upper sector, use the rotated lower copy, and exchange the axes with $t\mapsto\pi/2-t$ for negative u.

Round positive parts in the angles over $[-\epsilon,\epsilon]$ by $\epsilon b^3(2-b)$ with $b=(1+x/\epsilon)/2$ and $\epsilon=10^{-5}$. Keep a terminal straight of length $.00010$. Holding the ideal H fixed, solve for the first plateau and following straight angle by both endpoint conditions on each arm. Integrate the tangent by order 16 Gauss quadrature split at every smoothing endpoint.

The function surface in the source starts with the product continuation, uses the two true meridians as the axes of an interpolated section, then blends to the true belt with transverse extension $.25\tanh((L-s)/.25)$. The difference from $L-s$ vanishes through order two. The added axial position corrections vanish through order two at the rim by the straight shots. Near $t=0$ the meridian part after $s=.85$ is exactly the x arm plus $B(s)t\,e_y$, with $B=s+(2d/\pi-s)\sigma((s-1.5)/2.7)$. Near the pole the product continuation has the same transverse flat, with a fixed material reparametrization. These prescriptions agree on the overlap. The belt extension near that axis remains in its flat part. The other axis works by reversal. This gives the required matching in exact arithmetic, conditional on the shots.

## All three entries

Add Cartesian tensor quintic splines on $[S_0,L]\times[.00012,\pi/2-.00012]$, removing three functions at both ends of each clamped basis. Extend by zero. The controls retain both boundary jets and a positive-width strip on each arm. At zero impose the axis exchange by averaging the controls. Use linear interpolation in u between controls. In the frame $\partial_v,B(v)^{-1}\partial_t$ take the mean of all three Gram entries over the five fitted phases and their exchanged copies as common target. Its mixed entry changes sign under the exchange. The sampled penalty also tests positive metric, the two curvature inequalities, coordinate signs of positions and horizontal normal components, and initial radius. The final two levels include nearest points of the sampled surface to both radius-.999 tangent ball centres, including cross terms with cap, arms and belt.

The basis derivatives are analytic. The base uses centred differences with steps $2\,10^{-5},5\,10^{-6}$. The independent grid inserts four intermediate times and uses a different spatial mesh. These are finite tests, with no control of the extrema on unresolved angular or smoothing layers.

## Measurements

All nine shot sets had position errors below $1.8\,10^{-15}$. Run 48798353623, job 150029396793, used L-BFGS for 60, 120 and 180 steps, with 63, 124 and 184 objective evaluations plus three separate derivative checks per level. The objective uses the unweighted mean square of the Gram deviations with the mixed entry counted twice. The table uses the ordinary RMS over three entries and the relative eigenvalues. Each row uses its own phase mean with exchange copies, so the shifted rows are diagnostics against a refitted mean, not validation against the five-phase target. The last column is the nearest sampled distance from a radius-.999 ball centre to a surface point in a comparison involving the free patches.

| Controls per direction | Mesh | Phases | RMS | Spectrum | Max absolute curvature | Nearest |
|---:|---:|---:|---:|---:|---:|---:|
| 4 | 18 by 16 | 5 | .05859 | .0403 to 1.7227 | 17.395 | .0731 |
| 4 | 29 by 29 | 9 | .05723 | .0149 to 1.7299 | 110.024 | .0421 |
| 6 | 28 by 24 | 5 | .05136 | .2919 to 1.6317 | 6.139 | .5931 |
| 6 | 39 by 37 | 9 | .05025 | .2809 to 1.6762 | 13.106 | .5753 |
| 8 | 38 by 34 | 5 | .04594 | .1803 to 1.7374 | 5.053 | .5799 |
| 8 | 49 by 47 | 9 | .04485 | .1726 to 1.7639 | 12.408 | .5769 |

The original mesh started at RMS .16042. The three directional gradient checks agreed to $2\,10^{-11}$. The finer fits still miss the metric and rolling balls. The initial radius penalty is only sufficient for a diameter bound and the reported area diagnostic omits the polar disks and narrow strips. The R1997 geometric existence argument uses other fillings.

Restore [transmit.py](../notes/r2001-142.json) with the R1839 loader. Artifact 16527834161 contains trace.txt, output.json and states.npz with respective SHA256 values
`02dfff4d8a127a490485e11eba9e01a92d42cec346afe62eb144e4d35592340f`, `e886e830dfabf1af2b1656040e89d48e7ac4b60487bdf4aa97ffc5f5cdfe7f1e` and `741f8f62cd53348cd659f0f8c9d6bc1014ff97550953d0abb36796f9c4153561`.

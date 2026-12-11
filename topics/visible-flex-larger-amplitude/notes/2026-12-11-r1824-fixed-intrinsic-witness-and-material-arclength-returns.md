# The fixed physical intrinsic curvature witnesses and two signed material-arclength fits

The intrinsic table in the result is a directed proof on the same fixed R1808 metric. The continuum arclength map and its two numerical fits below act on the two other R1816 fitted pairs continued in the R1820 ledger. Their numerical output is kept separate from the shape theorem.

## Exact physical jets

The coefficient source uses exact dyadic R1736 physical parameters, $B=.5704$, $e=.332$, $b=.004$, and both original evaluation conventions for $L$. For $G_0=1/r$, the curvature potential $P$ in this note is the scalar entering $G_0''=(P^2-P'/2)G_0$. The source constructs its required derivatives from the same quintuple Bernstein polynomial and the three R1736 additions in $\tanh x$. It computes ordinary power-series coefficients of the meridian ODE exactly at zero before introducing finite-shear Arb intervals. The two-variable Taylor algebra is truncated to total degree five. Its use of $W$, respectively $W_x$, requires the true position through total order four, respectively five. No finite difference is used in this certificate. Input $d$ covers $[.00000176,.00000668]$. The three Gaussian curvatures and the three values of $J$ at the directed stations were:

| Material angular cosine/sine | $K$ | $J$ |
|---|---|---|
| 4/5, 3/5 | [-0.075904 +/- 1.84e-7] | [0.002770 +/- 5.48e-7] |
| 12/13, 5/13 | [-0.048929 +/- 7.66e-7] | [0.020769 +/- 6.12e-7] |
| 20/29, 21/29 | [-0.0799061 +/- 5.92e-8] | [7.93e-5 +/- 5.03e-8] |

Native commit `30166c289e40248e26d2ebeb749f6c3dfba5a3b2`, workflow object `5f70ce3de4b5cd34813895d84fceecb4b07eb899`, run 48737019331, job 149819820227. Complete 428-byte ZIP 16497381015 has SHA-256 `c30777cd0b72bf8cd994b5ad99b8f9b31a21a27305b3e0125f18ac0ca6e32b46`. The [intrinsic-coordinate producer](../scripts/r1824/intrinsic-coordinate-source.json) is the original Git object `faf85c037b4904cbb77747eb5dab7e7a596d9503`.

## Exact angular arclength and its physical inverse differential

Write the raw material curve as $(H(x,p),Z(x,p))$ with $H$ horizontal, and keep $Z$ at its actual material angle $q$. Put $h=|H_p|$, $\sigma=\sqrt{G-Z_q^2}$, $c=\int\sigma/\int h$. Solve the increasing scalar equation
$$
 c\int_0^{\eta(x,q)} h(x,p)\,dp=\int_0^q\sigma(x,p)\,dp
$$
with degree one. The new horizontal curve is $cH(x,\eta)$, hence its speed is $\sigma$ and its complete material angular metric is $G$. The single-valued construction is on the entire signed cylinder, with its same $q=0$ anchor on both sides of the equator. Such an anchor can break an extra antipodal symmetry while retaining spatial regularity when the same signed input is regular. A half-surface construction followed by an imposed reflected continuation would have an additional equatorial phase condition. The full physical diameter and all-time geometry must be evaluated on the complete output.

For the meridian differential let $I(x,\eta)=\int_0^\eta h$, $S(x,q)=\int_0^q\sigma$. Then
$$
 \eta_x=(S_x-c_x I-c I_x)/(c\,h(x,\eta)),\qquad \eta_q=\sigma/(c\,h(x,\eta)).
$$
The producer differentiates these equations through the physical second jets. For derivatives in control variables it first finds the numerical scalar root, then differentiates one implicit correction with the converged root held fixed inside its initial value. No finite difference of an inverse lookup table supplies the spatial jets. The parent Cartesian position still uses its recorded finite-difference meridian derivatives for part of the earlier implicit raw representation, so the outputs are finite numerical diagnostics. In particular they do not certify the uniform global normal tube or the two meridional Gram components.

The two words freeze 97 and 129 equispaced angular position samples, respectively, and include the previous refined Cartesian control from the R1820 note. Their fit grids have 14 times, 33 meridian sites, and respectively 53/67 material angles and 195/259 angular quadrature sites. The independent grids use 23 times and 55 meridian sites with 79/93 material angles and 293/389 quadrature sites. The full-circle cumulative inverse residual stayed below $9\cdot10^{-16}$ in both final checks. The independent minimum $(G-Z_q^2)/G$ exceeded .983. The finite-difference check of the full computed loss differential along a physically normalized position-jet direction gave relative errors $8.74\cdot10^{-7}$ and $1.15\cdot10^{-6}$.

| Input | Completed L-BFGS iterations | Maximal relative $E$ | Maximal normalized mixed entry | Maximal relative $G$ | Peak sampled absolute curvature | Minimum sampled weighted support |
|---|---:|---:|---:|---:|---:|---:|
| 0 | 38 | 0.00537767 | 0.00968100 | 1.01568e-11 | 2.757702 | 0.670114 |
| 2 | 48 | 0.00804568 | 0.0157545 | 2.48601e-12 | 2.875214 | 0.669380 |

The two-component RMS changed .00145248 to .00131729 and .00158790 to .00147695. The mixed peak in the second word increased from .0147858 to .0157545. The complete quantitative problem remains open. No earlier physical reach bound is transferred to these unverified intermediate shapes. Both endpoint-time normalized rows measured below $5.1\cdot10^{-14}$.

Native commit `2cd3d404f9ba0d8ffedb7b4b0886a1626fc8ee5a`, workflow object `a6b05c8a5022aab1c645390dd6106bcd2b928969`, run 48735693759. Full [arclength producer](../scripts/r1824/material-arclength-source.json) at `990c04a8f0e1c78d6623f3705c473b673b996e32`. The immutable workflow restores every prior literal and checks the original fitted-input ZIP digests. Both original outputs contain `material-arc-metric.json` and `material-arc-metric.npz`. The NPZ contains final `control` in physical units, scaled optimizer history, both knot sets, angular size, original boost matrix and frozen angular position sample count.

- Word 0, job 149815456183, full ZIP 16496404260 (1684912 bytes), `sha256:ff9d8e2dc44e3e7fe52afeea900699a3847a233624e38fb3aa037893754bae70`.
- Word 2, job 149815456228, full ZIP 16496762166 (4224360 bytes), `sha256:c55796ed3dff24201450b0fbbfb32d303432b14f612d325d284ab93b1ef7a0f5`.

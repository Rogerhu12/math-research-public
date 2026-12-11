# R1996. Two physical metric rows on the balanced shoulder and the interior Codazzi defect

Two full computations on the fixed balanced shoulder have returned. One fits physical position controls using the two R1984 Gram rows. The other integrates the exact R1988 normalized compatibility equation for the different, specified affine direction excluded by R1992.

### Physical position controls at 17 and 25 phases

Both sections of [run 48858240865](https://github.com/Rogerhu12/math-research-public/actions/runs/48858240865) restored their own completed R1984 physical states. Material positions and the reference metric have the original definitions. Each fit started with a shape-preserving cubic interpolation of the earlier controls and used 14 or 17 further iterations at every interior node. The residual contains $u=A\cdot B$ and $w=(|B|^2-1)/2$ for the true angular derivative, together with the inherited shoulder and cap equations. The physical norms below include the nonzero first-column length error incurred by the radial integrator.

| Section | Fitted phases | Independent radial steps × angles × phases | Previous sampled peak | New sampled peak | Phase of new peak | Half-time peak |
|---|---:|---:|---:|---:|---:|---:|
| 0 | 17 | 100 × 303 × 33 | .75639642 | .26787584 | .99759236 | .14141905 |
| 1 | 25 | 132 × 407 × 49 | .50277011 | .10216377 | .59754516 | .09273195 |

The new audit doubles the number of time intervals of the previous one and retains its independent spatial resolution within each section. Both reported peaks decrease. The two sections have their own numerical values of the balancing parameter. Their peaks cannot be combined into one sequence of refinements of an identical material input. Both miss the $10^{-6}$ target. Section 0 still has a negative sampled value of one of the inherited cap diagnostics at half time. The fits do not establish a closed immersion with a common metric or a sufficient normal tube.

The source is the workflow at commit b1f616f18da7f7ebb9a9b33d8863be6b93dc1136, path .github/workflows/larger-6b811939-osc-frozen-metric.yml. The two out-of-tree ZIP SHA256 values are 57a2546032744ee8e5d1efe973cd69af3309ffac0956ea21c8616639df9ce912 and c910c48e97ada3d8c2b2ec83afd33f93b81da8c5666c033de67ea50efa23239a.

### The affine-direction defect away from the waist

[Run 48859824850](https://github.com/Rogerhu12/math-research-public/actions/runs/48859824850) evaluates the two linear transport equations of R1988 on the original coefficient functions. It used the actual midpoint material angles and all radial levels. The real material derivative of the transported field was also checked with two separately integrated launch angles offset by $2\,10^{-6}$. In the finer section, the scaled differences between the angular variations and these independent values were below $5.76\,10^{-8}$ for the angular Jacobian and $1.22\,10^{-8}$ for the variation of $z$. These are numerical comparisons.

| Radial steps × angles × phases | Minimum sampled $y$ | Half-time peak of $\lvert\tau\mathcal C\rvert$ | Radial location |
|---|---:|---:|---:|
| 80 × 128 × 17 | .78877060 | .23597345 | 1.28000 |
| 160 × 256 × 33 | .78877059 | .23658171 | 1.24000 |
| 120 × 192 × 25 | .78877059 | .23660194 | 1.25333 |
| 240 × 384 × 49 | .78877059 | .23660194 | 1.25333 |

Thus the affine direction passes the sampled positivity test, while its midpoint second Codazzi residual extends well inside the shoulder. The rows concern the uncorrected input. Altering the waist changes subsequent transported coefficients and requires its own full assessment. At the endpoints $\tau\mathcal C=0$ identically even though the normalized quantity can be large. The endpoint normalized maxima are highly angular-resolution dependent, especially at $t=1$, so these grids give no uniform bound there.

Use the same workflow path at commit 2dbeb58d1bad768dfffad0a041a442645d13f48e. The two return ZIP SHA256 values are b0f642205539fd4c21d083b359b0025a9025059b1509a57f43bde8e966265f56 and ecaa25b23294af0c8a71249debaa30e4674f462f20fb060cd48cf00183ab0d0f.

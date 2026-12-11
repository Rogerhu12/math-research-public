# R1797. Six paid whole-cap fits and a saved-state audit of the arclength reconstruction

**A completed numerical diagnostic with a failed physical verification.** The six finite fits below have all returned. None supplies a common-metric cap. Independent differentiation of the reconstructed positions gives large first-form errors, including at the zero-control initial placement. The subsequent saved-state audit identifies substantial disagreement between the implemented radial derivative and the derivative of the reconstructed shape. Replacing the inverse angular interpolation by a Fourier/Newton evaluation reduces several discrepancies and leaves others substantial.

The experiment uses the whole periodic outer boundary of R1777 and a small planar inner circle. It precedes the deformable saddle ports of R1789 and R1799. It is recorded so that its paid budget, coefficients, limitations and source remain identifiable. These returns do not exclude a different complete cap, a different initial metric, or a correct use of the continuous arclength equations.

## Physical input and finite unknowns

The source [whole_cap_arclength.py](../scripts/r1797/whole_cap_arclength.py) evaluates the exact R1777 outer boundary at $Y=1.04$ for the original affine phase
$$
 \gamma(t)=-\arcsin(.7)+t\{\pi/2+\arcsin(.7)\}.
$$
Its function `rim(t,n)` returns the positions $F$, the radial unit derivative $E$, the longitudinal unit derivative $T$, and the radial and mixed second derivatives. The whole material circle is used.

For physical interpolation length $L=5.9$, a cubic Hermite curve in the radial variable joins this boundary to a horizontal circle of radius $.02$. The entrance first derivative is $E$ and the inner first derivative is $-e_r$. Compact second-jet corrections of width $.0001$ impose the two stated radial second jets. The source contains the exact interpolation formula and all constants.

There are two significant features of this particular seed.

* The inner circle uses $e_r=(\cos q,\sin q)$, while the outer material angle starts on the negative horizontal second axis. This introduces an unnecessary quarter-turn of the correspondence.
* The narrow second-jet correction has large higher derivatives. The sampled initial curvature below is already very large. No useful curvature or tube bound is obtained.

The seed does **not** extend the R1777 sector formula to large values of $Y$. In every call to `rim`, $Y$ is exactly $1.04$. The remainder of the seed is the separate Hermite expression in `raw`. Thus the sector-overlap problem that occurs when the original four-turn formula is used beyond its guaranteed width $1.043$ is absent from this experiment. This source inspection does not cure the other defects.

Each latitude is reparametrized by normalized arclength. The mean-zero unit tangent is obtained using the geometric-median closure equation, and the position is reconstructed by
$$
 P=H\,\partial_q^{-1}T .
$$
The intended radial derivative is
$$
 U=\frac{H_y}{H}P+H\,\partial_q^{-1}T_y .
$$
Three angular velocity controls, three translational velocity controls and a material clock are released along with the shape controls. The row equations and analytic local variations are adapted from R1779.

The shape basis contains the six nonzero angular harmonics in three spatial components. All stages use nine radial spline intervals and a $12$ by $43$ coefficient array. The three levels change quadrature, radial sampling and the permitted iteration count. They do not increase this functional basis.

## Budget, independent physical rows and complete returns

The two paid phases are $t=.5$ and $t=1$. At each phase the successive triples $(n_y,n_q,\text{iterations})$ are
$$
 (27,64,10),\qquad(41,96,15),\qquad(57,128,18).
$$
A stage starts from the preceding saved coefficient array at the same phase. The first array at each phase is zero. The raw material grid has $768$ points during fitting.

After each fit, verification uses $2n_y-1$ radial samples, $2n_q$ angular samples and $1024$ raw material points. The spatial pose is integrated, actual positions are reconstructed, and their first and second derivatives are evaluated independently by periodic angular differentiation and radial cubic splines.

Let $E_0,h_0,H$ be the stored reference radial coefficient, normalized mixed coefficient and angular radius. With actual derivatives $U_{\rm pos},V_{\rm pos}$, the three reported world rows are the sample maxima of the absolute values of
$$
 \frac{|U_{\rm pos}|^2-E_0}{E_0},\qquad
 \frac{U_{\rm pos}\cdot V_{\rm pos}-h_0H}{H\sqrt{E_0}},\qquad
 \frac{|V_{\rm pos}|^2}{H^2}-1 .
$$
The column called algebraic is the maximum residual in the internal two-row system. The curvature column is a sampled estimate from the reconstructed positions. It is not an interval bound.

| Phase | Level | Radial world row | Mixed world row | Angular world row | Algebraic maximum | Sampled maximum curvature |
|---|---|---|---|---|---|---|
| $.5$ | $0$ | $15.8292654045$ | $2.7627649632$ | $.0024464631$ | $13.4357042822$ | $34.7835028500$ |
| $.5$ | $1$ | $118.3596605043$ | $5.9581571518$ | $.0037087584$ | $81.5611221851$ | $37.9864691314$ |
| $.5$ | $2$ | $53.8515545132$ | $3.6626364431$ | $.0016797290$ | $41.3526038767$ | $59.1792000328$ |
| $1$ | $0$ | $32.4951597955$ | $5.1499923256$ | $.0331071954$ | $24.0455492421$ | $5825.9548488160$ |
| $1$ | $1$ | $169.3896133350$ | $12.1200726960$ | $.0229382373$ | $19.9823242372$ | $167798.6773921197$ |
| $1$ | $2$ | $78.2670625852$ | $8.1976794640$ | $.0244639186$ | $34.5400718247$ | $372636.7119784541$ |

The local algebraic Jacobian probes are all at most $2.013\cdot10^{-8}$. This checks differentiation of those discrete row formulas. It does not check that their radial velocity is the derivative of the spatial reconstruction.

The initial zero-control reference has algebraic residual $2.6444781224978763\cdot10^{-15}$, while its three world rows are
$$
 (2.2781788784351527,\ 1.6773949531771417,\ .023132437958771845).
$$
Its sampled maximum curvature is $163309.59955995798$ and its normalized sampled area minimum is $.007868081926513788$. The reconstructed entrance-position discrepancy is $.0012398746300062789$. Thus even the apparent algebraic identity at the initial state fails to verify the physical initial surface.

All six coefficient arrays and reconstructed sample arrays are retained in the original artifact. The keys are `C_0.5_0` through `C_0.5_2`, `C_1.0_0` through `C_1.0_2`, their corresponding `P_` keys, and `INITIAL_CAP`. The accompanying JSON contains all iteration histories, pose returns and verification quantities.

## Saved-state derivative audit

The independent source [audit_saved_state.py](../scripts/r1797/audit_saved_state.py) imports that same paid implementation and loads its existing coefficient arrays. It never calls the fit method or its linear solver.

For each of the two saved final arrays and the zero initial array, it compares $U$ with the central difference of $P$ in the radial variable, using step $10^{-5}$. The six probe radii are
$$
 .05,\quad1,\quad3,\quad5,\quad5.7,\quad5.85 .
$$
The normalized angular sizes are $96,192,384$, each with four times as many raw material points. Both the original cubic/PCHIP interpolation and an independent Fourier/Newton inverse-angle evaluation are tested. The $108$ returned records include radial shape error, center-velocity error, mean-length derivative error, angular-row error and two unposed regularity diagnostics.

Some representative radial shape discrepancies at the finest angular size are as follows. All values are absolute maxima of the norm of the difference between the two radial derivatives.

| Phase | Radius | Original interpolation | Fourier/Newton interpolation |
|---|---|---|---|
| $0$ | $1$ | $.0525488474637598$ | $.0126447469280247$ |
| $0$ | $3$ | $.3114758615835014$ | $.1231005010084321$ |
| $0$ | $5$ | $.0560863190859225$ | $.0137709257064956$ |
| $.5$ | $1$ | $.0412715105849979$ | $.0182430445486305$ |
| $.5$ | $3$ | $.1999771956249681$ | $.0511661071806213$ |
| $.5$ | $5$ | $.0294040416674978$ | $.0069110393110626$ |
| $1$ | $1$ | $.0288044888501887$ | $.0081131561543224$ |
| $1$ | $3$ | $.0192408039861575$ | $.0475606020812245$ |
| $1$ | $5$ | $.0065497295291088$ | $.0086283936043020$ |

At $t=0,y=3$ the Fourier/Newton values at sizes $96,192,384$ are $.1119138087687774$, $.1200349495708854$, and $.1231005010084321$. These checks provide no observed convergence to the required physical derivative accuracy. In the same finest probe the center derivative error is $3.849838298997482\cdot10^{-5}$ and the mean-length derivative error is $3.549938121238938\cdot10^{-12}$. The shape reconstruction therefore needs its own consistency verification.

The source also reports `unposed_perp_min` and `unposed_tangent_angle_min`. These deliberately omit the reconstructed rigid pose and material clock. They describe the tested shape data only. They are not full-surface immersion or tube certificates.

The audit changes evaluation of existing arrays. It does not replace the original six fit outputs by improved solutions, and no repeated optimization is charged to this budget.

## Native provenance and retained inputs

The original attempt used a runner Python version for which the pinned NumPy installation failed. No physical fit started in that attempt. The subsequent workflow pinned Python $3.11$ and completed the original six cases.

| Item | Native identifier |
|---|---|
| Setup-only failed trigger | `48019004f90b4eb0ea598df22ce479faac4dbd88` |
| Setup-only run and job | `48715867061`, `149750114815` |
| Completed fit trigger | `1861d22ca116fa6bc44553fe0603abbf0189b5ae` |
| Completed fit run and job | `48717076145`, `149754129350` |
| Completed fit artifact | `16487239522`, `spatial-four-turn-whole-cap-95`, $2318392$ bytes |
| Saved-state audit trigger | `4919a77d023b8d9a465e5358dc28b44c8da07e77` |
| Saved-state audit run and job | `48719089491`, `149760787831` |
| Saved-state audit artifact | `16489870687`, `spatial-four-turn-cap-audit-96`, $16852$ bytes |

The fit ZIP SHA256 is
`9fb38abd0d2be13fead1d46a2767178002bf3228105c632c119a08b57e607417`.
Its embedded C++ launcher has SHA256
`e7910b1100c7f8f0dcf1ec8d7df6eb8d1bb72a7a54034eb4d86af2ac9bb940ab`.
The audit explicitly verifies that launcher identity before importing the paid implementation.

The audit ZIP SHA256 is
`921c14efcffa6c30b633259b64f764c362749653754910e4742df142c245911d`.
It contains the audit source and the complete native $108$-record output.

The audit's actual native pull was at `2026-12-11T05:14:00Z`, with main HEAD
`69e7d6471a76742c20b908147f5e4fb4040d8bc7`.
The root, topic and definition README blobs were checked respectively against
`a789bb81b2df14a80818ecee4a5ff814b0a42d0e`,
`1c58d6efae2c135125a95a6dc02865627a2b0822`, and
`0fcd0958b4c11d310601a8add083087d6c038b90`.
There were no rule differences.

## Consequence for the complete construction

This budget establishes a reproducible failure of this particular finite seed and its physical reconstruction. The three sampling levels leave the functional basis fixed. Only two noninitial phases were optimized. There is no verified all-time family, common first form, reach estimate or free-refinement sequence in these returns.

The original R1777 belt, the exact R1785 outer collars and the true saddle polar ports remain available. The intervening annuli still require a genuinely common metric and whole-surface normal-ball checks. Future work must verify the derivative of the actual spatial positions before treating an algebraic row residual as a physical metric error.

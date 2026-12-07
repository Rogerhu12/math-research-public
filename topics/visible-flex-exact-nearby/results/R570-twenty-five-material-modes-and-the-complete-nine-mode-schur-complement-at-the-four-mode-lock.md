# R570. Twenty-five material modes and their meridional Schur complement

At the genuine R556 four-mode solution with physical rotation \(\alpha_{1693}\), the augmented Gauss derivative on **material modes \(0,\ldots,24\)** maps bijectively onto their full meridional dual and the two scalar outputs. Its inverse norm is **less than 299211**. Eliminating the controls, gauges and all material modes through 15 yields a genuine Schur operator on \(16,\ldots,24\), also with inverse norm below 299211. Every meridional coefficient belongs to \(H^1\) on the full physical cylinder.

Use the physical material angle \(\theta\), the real cosine basis \(\cos(3j\theta)\), the material \(H^1(d\tau\,d\theta/(2\pi))\) norm and Euclidean variables \((16\,\delta\eta,\delta\kappa)\). The scalar test rows are the center and fixed material amplitude. Both true raw cap differentials, including their means, act before projection. Include the northern homothety column, frozen exterior profile, actual raw annular derivative and both nonlinear slope primitives at R556. The result concerns this derivative at the prescribed rotation. Higher angular equations and derivatives of the rotation and signed phase are separate. [Physical normalization](R565-sixteen-material-modes-at-both-projected-rotation-locks.md) · [True solution](R556-the-prescribed-physical-rotation-at-a-nonlinear-four-mode-radial-zero.md)

| Physical operator | Complete inverse norm upper bound |
|---|---:|
| R497 anchor, original polar multiplier and type-fixed annular row | 28062.982 |
| R497 anchor, raw annular row and nonlinear slope primitives | 29022 |
| True R556 projected solution, raw annular row and slope primitives | 299211 |

## Finite-dimensional enclosure with the full radial complement

On the R565 clock take 19,601 linear elements with 19,602 nodes. The bordered nodal dimension is \(19602\cdot25+2=490052\). On the complement \(Z\) of functions vanishing at every node the derivative-norm coercivity is \(D>.0919088\): use the R562 common-grid estimate with \(q=1/(1449\cdot3.14)\), \(p=72q\), giving \(.1004-2(.437)\sqrt{.1004}\,p-16.4p^2-39q^2\). The anchor row for the material amplitude is at a node.

Compute the signed R565 Gram and averaged element formulas with all angular coefficients through index 48. Each of the 19,601 elements has 2,075 entries, including the two physical forcing columns. Each signed product uses at most 25 terms, the eleven positive quadrature weights are exact through degree eleven, and each grouped sum contains at most 512 subdivisions. The \(10^{-10}\) absolute-product relative rounding allowance in the signed Gram source covers these operations. Recentring the zero-boundary primitive separately on every element gives a normalized Schur upper correction below .01044178175713129. The two unscaled \(Z^*\) parameter expenses are below .00338925141340352 and .00009031623417039. The direct and indirect forcing moments, their error allowances and the complete two-cap Loewner enclosures were retained. The assembled mass has Euclidean lower eigenvalue \(>.00003203295\). [Signed enclosure source](../notes/2026-12-07-e68bc6c3-R563-twenty-five-signed-material-moments.py) · [Original signed radial construction](R565-sixteen-material-modes-at-both-projected-rotation-locks.md)

The shifted self-adjoint dilation uses the same full weak border and the lower and upper signed Schur bounds. The frozen unscaled positive-cap operators may be nonsymmetric. At a cut the polar discrepancy \(E\) satisfies \(2|\Re\langle u,Ev\rangle|\le\epsilon(\|u\|_{H^{1/2}}^2+\|v\|_{H^{1/2}}^2)\), invariant under the orthogonal sum/difference on the two copies. This permits the same complete cap error on each core.

The binary64 factorization at shift .000045 first gave a nodal gap above .00000361430. For a stronger price the extended checker reads the same stored directed elements, verified by their SHA256, without regenerating the physical coefficients. It reconstructs every band entry, every core-to-border entry and every entry of the four-by-four border. At \(220\cdot2^{-22}\) with Young parameter \(2^{-19}\), the two core factors have 240 and 489811 negative pivots. The small border supplies one more. Their sum equals exactly 490052. The full posterior, including the original directed band-assembly and gauge roundoff, is below .0000123298756120 in normalized mass. Thus the gap is greater than **.0000401222117903**.

The checker requires at least 64 significand bits, compiles without floating-point contraction or fast-math, and audits the congruence from the signed input. For each residual entry the displayed products are enclosed with their absolute sum times \((50+12)4\cdot10^{-19}\), plus an absolute floor. The factor covers the product and all 50 sequential additions by the rounded-arithmetic product bound \((1-u)^{-k}\), \(u\le2^{-64}\). The bottom Gram entries group at most 64 terms, followed by at most 13 balanced levels; the relative factor there is \(100(4\cdot10^{-19})\). The final \(1+10^{-9}\) inflation also covers summing positive core-to-border remainders over 490050 rows. The physical source allowances include the northern column and outward price before the common Young inequality. Gershgorin on the reconstructed normalized residual and the opposite-pair singular spectrum prove the indicated gap. [Extended congruence audit](../notes/r508_physical_material_integral/material25_extended_arrow.cpp) · [Two run identifiers, inputs and short receipt](../notes/2026-12-07-e68bc6c3-R570-continuous-material-inverse-receipt.json)

## Radial reconstruction and the actual physical field

After the R501 radial parameter allowance \(4.283\cdot10^{-8}\), put \(t=.0000401222117903-4.283\cdot10^{-8}\), \(D=.0919088\), \(s=\sqrt{5185}/4549.86\), \(H^2=1+s^2\). The R565 orthogonal-derivative reconstruction now gives
\[
 \alpha=\sqrt{.01044178175713129/D}<.337062,\qquad
 \beta={\sqrt{(.00338925141340352/16)^2+.00009031623417039^2}+H(4.283\cdot10^{-8})\over D}<.002506.
\]
With \(L(r)=\sqrt{1+H^2r^2+2sr}\), the two solution lifts and independent zero-node inverse cost
\[
 M={L(\alpha)L(\sqrt{\alpha^2+\beta^2})\over t}+{H^2\over D}<28062.982 .
\]
The complete twenty-five-mode transfer to R556 costs \(\delta<.000032292\). It evaluates the true weak residual against \(uv/W\), controls the two separate cap primitive terms and the full metric column, and keeps the physical sign correction in the shooting coordinates. Hence \(M/(1-M\delta)<299211\). [Actual weak-potential and border estimate](../notes/2026-12-07-e68bc6c3-R563-twenty-five-material-transfer.md) · [Directed reconstruction](../notes/2026-12-07-e68bc6c3-R570-continuous-material-inverse.mjs)

For the raw primitive derivative at the original R497 field, apply the final section of R565 at highest physical frequency 72. Its weighted Wiener factor becomes \(1.01^{24}<1.271\), giving a two-angular-derivative bound \(1.271\sqrt{48}(72^{3/2}+\sqrt{72})\) per unit \(H^{1/2}\). The resulting \(L^2\) differential price of the complete R484 cap is below 320.075. On each cut use the R565 expression with \(\sqrt{72},72^{3/2}\) and this new cap price. The boundary changes are below .000001155497 south and .000000367348 north. The anchor angular change costs \(10^{-8}\). The complete metric-column cost remains below \(1.6\cdot10^{-7}\), since its estimate is for arbitrary normalized tests. Combining these terms gives \(\delta_{\mathrm{raw}}<.000001176428\); applying the same perturbation formula gives the second table row.

## Elimination of all lower meridian functions

Use the \(H^1\) Riesz identification for each material angle. Split the physical product into \(P=E_{15}\) with both parameters and gauges, and its orthogonal complement \(Q\) on \(16,\ldots,24\). The lower principal block \(B_{PP}\) is precisely the true R565 operator at this same R556 field, with inverse norm below 2377.482. For data supported in \(Q\), solve the full system and substitute \(u_P=-B_{PP}^{-1}B_{PQ}u_Q\). The resulting operator and its two-sided inverse are
\[
 S=B_{QQ}-B_{QP}B_{PP}^{-1}B_{PQ},\qquad S^{-1}=Q B_{24}^{-1}|_Q .
\]
The projections have norm one. The inverse estimate therefore includes all lower radial responses, control and gauge feedback, and both cap differentials. The separate seventeen-incident-height matrix of R563 uses different source and test coordinates.


## Singular directions of the enlarged block

Only one direction can require the full inverse price above. On the R497 type-fixed anchor the second and third approximation numbers of the inverse are below **3534.473** and **1502.783**, respectively. At the true R556 solution they are below **3989.856** and **1579.429**. Here \(a_{k+1}(T)\) is the infimum of the norm error of approximating \(T\) by a rank-\(k\) operator in the material product space. The statement also bounds the corresponding approximation numbers of the nine-mode Schur inverse by restriction and orthogonal projection.

In run 47824753787, at shifts .00038 and .00078 with Young parameters .000031666666666666666 and .000035, the lower comparisons have 490053 and 490054 negative pivots. The respective posterior costs are .000060876105838269977 and .000026346815799154597. The symmetric dilation of the exact nodal border has 490052 opposite singular pairs. The directed lower comparison therefore bounds the number of singular values below the adjusted shifts by one and two. Take conservative gap inputs .00031912389415 and .00075365318419. Truncate the exact inverse of the nodal Schur operator on those exceptional singular vectors; its remainder has norm at most the reciprocal of the adjusted gap, after also subtracting the \(4.283\cdot10^{-8}\) allowance. Composition with the two continuous lifts preserves rank, and the zero-node Green term is bounded as above. This gives the stated approximation numbers at the anchor. The min–max characterization of singular gaps shifts each lower bound by at most the actual complete operator perturbation .000032292. Since the complete inverse already exists, inversion on the corresponding spectral subspace gives the last two prices. These bounds locate the possible large response without identifying its source direction.

## Three signed physical responses on the reference meridian

Use the original R497 field, both actual polar means, and the same twenty-five-mode material product norm as above. The selected field solves the negative physical source equation \(B_{24}q=-f\). For comparison, the two unit sources apply to the southern and northern angular mean test at their original cuts. Each response includes both control variables, the two gauge tests, all twenty-five angular components and their unrestricted radial coefficients.

The design reuses the signed 19,601-element artifact in the inverse receipt. Only the new right-hand sides and cap traces were evaluated. Subdivision leaves in the forcing stream are stored in traversal order. Sorting their two radial endpoints while retaining their disk row numbers produces the same continuous partition as the operator stream. Each polynomial of degree six against a linear hat has an exact four-point Gauss rule for the unrounded center. The three numerical solves only define trials. The final bounds use the original coefficient radii and continuous closed-panel tests.

On the 31,503 common pieces take the R565 endpoint-matched quintic of each trial. Integrate the signed value coefficient of its physical weak residual on the common refinement. Bound the remaining flux, coefficient radii, two cap differentials, northern metric column and gauge errors as in the R565 particular-response procedure. Separate the two genuine mean uncertainties from the distributed residual and apply the newly priced complete response to each. For the raw annular and slope-primitive derivative at the same R497 field, let \(M=28062.982\), \(d=.000001176428\), and \(e=2.43\cdot10^{-21}\). A full-source response bound \(U\) transfers to \((U+Me)/(1-Md)\); a unit-response bound transfers to \(U/(1-Md)\).

| Reference meridional quantity | Type-fixed row | Raw row and slope primitives |
|---|---:|---:|
| Norm of the full negative physical response | \(1.7221383\,10^{-8}\) | \(1.7809342\,10^{-8}\) |
| Distance from the chosen quintic trial | \(1.7204470\,10^{-8}\) | \(1.7792429\,10^{-8}\) |
| Response to the unit southern mean | 389.97938 | 403.29375 |
| Response to the unit northern mean | 537.77194 | 556.13213 |

Every entry is an upper bound. The trial product norm is below \(1.691276\,10^{-11}\). The distributed weak residual is below \(5.329512\,10^{-13}\), and the total after separating the two mean uncertainties is below \(6.030482\,10^{-13}\). The response prices and full error follow from the inverse estimate on the same physical reference. A nonlinear twenty-five-mode existence radius still requires its own estimate. [Signed trial generator](../notes/2026-12-07-e68bc6c3-R570-selected-three-responses.py) · [Continuous residuals and all three trial hashes](../notes/2026-12-07-e68bc6c3-R570-selected-three-responses-receipt.json)


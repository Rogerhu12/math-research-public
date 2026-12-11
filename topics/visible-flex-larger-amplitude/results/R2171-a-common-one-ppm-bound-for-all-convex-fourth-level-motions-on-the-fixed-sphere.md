# R2171. A common one-ppm bound for every convex fourth-level motion on the fixed sphere

**Computer-assisted theorem.** Let $F$ be the exact R2151 fine physical movie, $g_*=F_0^*e$, and $V_1,V_2,V_3$ the three actual R2167 position corrections. At each time choose any nonnegative coefficients $w_i(t)$ with $\sum_{i=1}^3 w_i(t)\le1$, constant across the material sphere. For $\widehat F_t=F_t+\sum_iw_i(t)V_i(t)$ and every material tangent $v$,
$$
 |(\widehat F_t^*e-g_*)(v,v)|<.869\cdot10^{-6}g_*(v,v)
$$
when $v\ne0$. The bound on each polar disk is $.02633\cdot10^{-6}$. Each correction vanishes at time zero. The estimate holds throughout $[0,1]$, independently of the rule used to select weights. Continuous weights give a movie continuous in the spatial $C^2$ norm. In particular this settles the continuous one-ppm test for the measured R2167 selector. [Fourth-level position data](R2167-continuous-selection-restores-the-fourth-fixed-metric-refinement-on-a-separate-grid.md) · [Frozen fine base](R2151-geometry-transfer-to-the-fixed-fine-sphere-from-position-and-normal-cones.md) · [Base tensor bound](R2150-uniform-gram-control-on-the-fine-physical-sphere.md)

## The two tensors that control every choice

At one time and material point use the same two-column material frame as R2150. Let $A=DF_t,\ A_0=DF_0,\ B_i=DV_i,\ J=A^TA-A_0^TA_0,\ L_i=A^TB_i+B_i^TA,\ Q_i=B_i^TB_i$. Include a fourth choice $B_0=0$ of weight $1-\sum_{i>0}w_i$. For $B_w=\sum_iw_iB_i$,
$$
 0\preceq B_w^TB_w\preceq\sum_i w_iQ_i.
$$
The second inequality follows on expanding the sum of the nonnegative matrices $w_i(B_i-B_w)^T(B_i-B_w)$. Thus the mixed Gram error lies above $\sum_iw_i(J+L_i)$ and below $\sum_iw_i(J+L_i+Q_i)$ in quadratic-form order. For either sign it suffices to bound the corresponding vertex matrix. This remains true when the continuous selector changes its active candidates.

## Native radial cells and numerical allowances

Use the dyadic R2151 matrices, coefficients and time nodes, the R2167 frozen fourth matrix file whose SHA-256 begins afc90f94, and the three saved R2146 state files. The six endpoint jet corrections are part of the definition. On the disk the angular tangent is the physical $r^{-1}\partial_q$, with its regular limiting frame at the pole. On later disk subcells use both tangents multiplied by $r/r_{\max}$ during radial continuation and undo the two factors at the end. The ratio of end radii on such a subcell is at most $9/8$.

A first calculation encloses $L_i$ and $L_i+Q_i$ on each original radial subcell. It bounds their absolute Frobenius norm and divides by a lower bound for the initial Gram on that native cell. Such bounds follow by the R2159 control test on the old surface and subtraction of the actual base tangent perturbation in singular value. The time and longitude norming indices are 1000 and 192 per slab and quadrant. The local radius uses 112 cosine intervals. For these increments the time polynomial degree is at most 466 after multiplication by the positive factor $L_{48}W_{25}^2D_{16}D_{96}D_{128}^2$; its maximum-to-minimum ratio is under 1.022. Here the degree-48 preconditioner and the old Bernstein and cardinal denominators are R2150's, and the last cardinal denominator is checked on the actual fourth dyadic node array. Longitude degree is at most 142. Radial approximation uses degree 68. The product of norming factors is below 2.841 before the optional radial ratio.

Use the better of the per-subcell original R2150 estimate and its published whole-chart estimate for $J$. Add the subcell bound for the two increment matrices. This suffices on the entire disk and on 915 of 1056 shoulder subcells counted with their time slabs. On the remaining 141 shoulder subcells the upper bound from this addition exceeds $0.87$ ppm. To retain the cancellations between original residual and increment, enclose $J+L_i$ and $J+L_i+Q_i$ directly. First change the coordinate test frame to $S=\mathrm{diag}(4,1)$. The same vertex identity applies to $S^TMS$. On each whole native shoulder cell the original initial controls give a least eigenvalue $b_j$ for the scaled original Gram. The four-part independent certificate has $b_j>.58977175$ globally. Since the original-to-fine shoulder differential error is below .002372074 at time zero, the fine initial scaled Gram is bounded below by
$$
  (\sqrt{b_j}-4\cdot .002372074)^2 I.
$$
The calculation uses the individual $b_j$ after taking the minimum over all material angle sectors. [Chartwise coercivity](R2159-chartwise-coercivity-and-an-embedding-budget-for-refinements-of-the-fixed-fine-sphere.md) · [Scaled initial controls](https://github.com/Rogerhu12/math-research-public/actions/runs/48881640014)

For the direct matrices the positive common time multiplier is $L_{48}(W_{25}D_{16}D_{96}D_{128})^2$. Its ratio is below 1.022 as above, and the product with the tensor has degree at most 578. Apply the real trigonometric Bernstein norming estimate from R2150 to scalar Frobenius tests in all three variables. The factors for time, angle and radial truncation are bounded by
$$
 1.022\sec(578\pi/2000),\qquad
 \sec(142\pi/768),\qquad
 \sec(68\pi/224).
$$
The longitude reflections preserve the frame norm. On a local radial ellipse of parameter 10 the normalized global radius lies in the ellipse of parameter $\exp(.335)$, using the checked half-width below .011. Each fourth tangent polynomial has degree at most 149; on the whole real radius its absolute value is less than .01 from the computed coefficient mass or R2175. Its continuation has bound $.01\exp(149\cdot .335)$, before a possible factor 10 for the disk radius weight. R2150 supplies the corresponding old-column bounds. After the frame change the absolute bound $10^{52}$ suffices for each Gram entry on the local ellipse. The tail of the degree-68 Chebyshev truncation per entry is at most $2\cdot10^{52}10^{-69}/(1-1/10)$. The program adds $10^{-14}$ before applying norming, covering the truncation at the nodes and between them. [Whole-chart derivative bounds](R2175-all-material-first-and-second-derivatives-of-the-fourth-level-convex-corrections.md)

The exact time tables and modal coefficients are computed with 320-bit Arb and rounded for the three matrix contractions. The first-pass program tests coefficient conversion against $2^{-52}|c|+2^{-142}$, table conversion against $2^{-52}$, and the absolute row masses of the cardinal tables. The fourth radial coefficient mass is below .001 per time column. The dot-product bound of R2150, applied to at most 150 radial, 129 time and 72 angular terms, and the six exact endpoint corrections give $5\cdot10^{-12}$ per Cartesian component of $B_i$; R2150 gives $7\cdot10^{-12}$ for $A,A_0$. With $\|A\|_{\rm op}<3.084$, errors in $L_i$ and $L_i+Q_i$ are covered by $3\cdot10^{-10}$ in Frobenius norm including the short dot products. For $J$ use $4\cdot10^{-10}$ from R2150. The direct matrix test rounds these joint allowances up to $7.5\cdot10^{-10}\|S\|_{\rm op}^2$ before applying the continuous norming factors.

| Physical time | Shoulder upper (ppm) | Disk upper (ppm) | Shoulder subcells tested directly |
|---|---:|---:|---:|
| $[0,1/4]$ | .867778 | .016873 | 37 |
| $[1/4,3/4]$ | .864212 | .025108 | 60 |
| $[3/4,1]$ | .868855 | .026323 | 44 |

Each time slab covers 352 native shoulder cells and 244 disk subcells. The final twelve reports cover all 1,788 cell–slab pairs with zero failures. The published conservative uniform bound and the separate finite-grid refinement peak $1.681571\cdot10^{-9}$ answer different questions. The three-contact lower bound at $t=5/256$ applies to every convex motion above, so higher accuracy on the whole material sphere requires leaving this convex family. [Certified contact tests](R2179-three-certified-material-contacts-bound-every-convex-fourth-level-correction-from-below.md)

## Reproduction

The immutable workflow files specify every source and input digest, all section assignments and the exact output fields. The final stage reads the original R2150 cell records, the first pass and the scaled initial controls. Each direct-gram.json records both competing bounds before selecting the smaller proved bound at each subcell. [First-pass workflow and data](https://github.com/Rogerhu12/math-research-public/actions/runs/48879277540) · [Lower bounds for the scaled initial Gram](https://github.com/Rogerhu12/math-research-public/actions/runs/48881640014) · [Direct whole-domain Gram workflow and data](https://github.com/Rogerhu12/math-research-public/actions/runs/48882401790)

The SHA-256 of the uncompressed direct-gram.json from each final section, in order 0 through 11, is

```
eed2b276e600eb9fcb85445e1fcf3a98c9311da99d029f11333d1bb0a96fcffa
76e128d355ffde495a07c610b4726095dd6447109715e5db0721215267c31740
766b86b520a1364199026405bf8270daede0590ed6cf27b8eea713585cc7875b
73a62aab75f7aac7799eb686f97b4a2900ee284a3d38f90427aae03cc0772c8d
8c74555573f1c85d469ad4908d619d1ddf79bc1123df67f38f082c942f10e6d8
a373b5516ad8e525f94d84a95957b3ae844b245090d23592de2ffa0f4e7cd5aa
e20158ec3842a7bd645c0e1637ba85cc30c88ded60c9f968380e79837ba54390
94904bfa4f3301ff1861f11deb6afcbc833c7ae7e8301aa0491a867d51df2e38
3d88ee640801240416bbf93878043041529726ca1802ba598c5e2f34a91bf7c9
a47677f42c084fa603fde245f43e3da5a9a11b9e5c41b4a4f33b15f99185b205
cd8fa9760d0371971d84dadd47828066dd3d528bd9a8f76e3e39e21f3afd2787
7596f55eebd4dc37b63cdd3b6189e9aaeffa18a8f7cb9bbbc8ba8f8656ef376a
```

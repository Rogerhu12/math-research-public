# Sixteen material modes have a bounded inverse at both projected rotation locks

At the original R497 field and at each of the actual R556 and R562 locked fields, let $B_{15}$ be the derivative of the augmented Gauss problem in the [R512 material normalization](R512-two-finite-angular-material-borders-have-genuine-inverses-on-every-radial-mode.md). Restrict fields and tests to $\sum_{j=0}^{15}u_j(\tau)\cos(3j\theta)$ with every $u_j\in H^1$. Use $d\tau\,d\theta/(2\pi)$, the full material $H^1$ norm, and two Euclidean coordinates $(16\,\delta\eta,\delta\kappa)$. Include the full true raw polar maps applied before projection, their mean channels, the north metric derivative, the center and fixed material amplitude rows, and the distributed exterior column. At the two locks the latter is frozen as in R517 and the [shooting sign correction](../notes/2026-12-07-e68bc6c3-R549-physical-quintic-sign-and-shooting-coordinates.md). At R497 use the R512/R501 type-fixed annular derivative with its original raw normal multiplier at both cuts. At the two actual locks use the raw annular equation and the slope primitives in the shooting equations. Each maps bijectively onto the full dual product. The fourth row below also gives the R497 slope-primitive derivative.

| Physical point | $\|B_{15}^{-1}\|$ upper bound | Minimum modulus lower bound |
|---|---:|---:|
| R497 type-fixed trial, original raw normal multiplier | 1987.763 | .00050307 |
| R556 true $P_3$ zero with prescribed rotation | 2377.482 | .00042061309 |
| R562 true $P_7$ zero with prescribed rotation | 5164.674 | .00019362309 |
| R497 raw density and both nonlinear slope primitives | 1990.204 | .000502460 |

The two locks are separate physical fields. The estimates give the response of all sixteen material angles and all their radial functions. Solving the nonlinear $P_{15}$ equations, imposing the rotation on the resulting field, and adjoining the higher angles require further estimates.

## Signed elimination of the radial complement

Use the 19,601 original elements, the piecewise linear nodal space and its radial zero-node complement $Z$, as in R512. The nodal border size is $19602\cdot16+2=313634$. The existing [actual common-grid coercivity](../notes/2026-12-07-e68bc6c3-R562-common-grid-coercivity.mjs) gives $a_Z>.09605485$ on $Z$ in derivative norm. Tests there have zero cap and gauge traces. Denote the physical radial, mixed, and summed angular-plus-potential form matrices in the positive radial sign by $D,S,H$ with the signs implemented by the original material arrow. On each mother element write a nodal function as $u=a+t d$, $a=(u_L+u_R)/2$, $d=(u_R-u_L)/h$, $t=\tau-(\tau_L+\tau_R)/2$. The signed nodal blocks before the global sign are the exact averages of $D+t(S+S^*)+t^2H$, $S+tH$, and $H$. The weak parameter columns are averaged in the same two coordinates.

For the complete $Z$ response assemble $\int ((\partial_\tau z)^*P+z^*Q)$ with both nodal argument groups and both parameter columns. Because $z$ has zero value at both ends, its value is the pairing of $\partial_\tau z$ with
$$
 R(\tau)=P(\tau)-\int_{\tau_L}^{\tau} Q(s)\,ds-C_L
$$
for *any* matrix constant $C_L$ on that single element. The checker chooses the computed signed mean and restarts the primitive at every mother. The 11,906 exact-field coefficient intervals and original elements have 31,503 common subintervals. The signed polynomials retain their true coefficient error. With $\nu_0=1$, $\nu_j=1/2$ for $j>0$, normalize the rows by $\sqrt{\nu_j}$ and the field columns by $\sqrt{\nu_j}$ and $\sqrt{\nu_j(1+9j^2)}$. The squared normalized nodal norm used in the estimate is bounded by the exact element $H^1$ norm, including the positive slope contribution to the nodal value mass.

The polynomial center of $R$ has degree at most five. The eleven symmetric positive rational nodes and weights in the checker integrate every product of its entries exactly through degree eleven. To enclose the signed Gram matrix, the code pays $1.03$ on the center and $1+1/.03$ on its coefficient-radius error, then bounds each matrix by its absolute row sums. The separate $10^{-10}$ relative rounding allowance on polynomial evaluations, absolute product sums and positive grouped sums covers the dot products of length 16, eleven quadrature terms and at most 512 children per element. In particular the roundoff allowance for a canceled primitive uses its sum of absolute coefficient magnitudes. This gives a positive diagonal bound on the entire Schur subtraction after division by $a_Z$. Its maximum normalized coefficient is $<.003718176269$. The two unscaled $Z^*$ parameter norms are $<.003388521566$ and $.000090315649$.

## The full nodal gap

Signed direct forms, the preceding Schur bounds, both true raw polar rows, and the actual two columns and gauges enter the R512 symmetric dilation test. At each cut the complete raw graph differs from $h|D_\theta|$ by an operator $E:H^{1/2}\to H^{-1/2}$ with norm $\epsilon<.000948544$ south, $.000083152$ north. For the original dilation variables its contribution obeys $|2\Re\langle u,Ev\rangle|\le\epsilon(\|u\|_{H^{1/2}}^2+\|v\|_{H^{1/2}}^2)$. The orthogonal addition/subtraction of the two field copies commutes with the trace Gram matrix. Charging $\epsilon$ times that same matrix on both rotated diagonal cores therefore covers the full nonsymmetric cap, including its skew part. The independent distributed border and the north homothety column retain their separate errors. The band assembly uses directed Q128 arithmetic, with the binary64 conversion error accumulated by row. For shift $.00056$ and Young allowance $.000006$, the lower inertia comparison has exactly 313634 negative eigenvalues, including the two bordered pairs. Its verified posterior is $.000032681878072964166$. In the doubled Riesz metric the spectrum of the exact self-adjoint dilation consists of opposite pairs of singular values. The inertia count thus excludes zero and gives a nodal gap $>.0005273181219270357$ before the R501 physical amplitude-column transfer. Paying $4.283\cdot10^{-8}$ gives $t>.0005272752919270356$. This count uses the full computed form; it does not require individually verified approximations to the small singular vectors.

## Reconstruction and the two actual fields

Set $s=\sqrt{2026}/(1449\cdot3.14)$, $H_Z^2=1+s^2$, $\alpha=\sqrt{.003718176269/.09605485}$. The complete physical parameter contribution is bounded by
$$
 \beta=\frac{\sqrt{(.003388521566/16)^2+.000090315649^2}
                 +H_Z\,4.283\,10^{-8}}{.09605485}<.002397372.
$$
For $L(r)=\sqrt{1+H_Z^2r^2+2sr}$, the lifted right and left solution factors in R556 cost $L(\sqrt{\alpha^2+\beta^2})$ and $L(\alpha)$. The cross term uses the zero integral of $\partial_\tau z$ against every constant nodal slope, and the trace Poincaré inequality for the two remaining terms in the $H^1$ inner product. The coercive $Z$ Green operator contributes $H_Z^2/.09605485$. The exact block inverse therefore costs less than
$$
 L(\sqrt{\alpha^2+\beta^2})\,L(\alpha)/t+H_Z^2/.09605485<1987.763.
$$
The [whole bordered transfer](../notes/2026-12-07-e68bc6c3-R562-whole-material-body-transfer.md) bounds the true differential changes on this same sixteen-angle product by $.000082465$ and $.000309455$, respectively. These bounds include the corrected annular operator, actual endpoint graphs and both parameter columns. Neumann's estimate $M/(1-M\delta)$ gives the last two rows of the table.

[Signed radial moments](../notes/2026-12-07-e68bc6c3-R562-signed-schur-moments.py) · [Directed inertia and true caps](../notes/2026-12-07-e68bc6c3-R562-signed-schur-moments.mjs) · [Short numerical receipt](../notes/2026-12-07-e68bc6c3-R565-sixteen-material-modes-at-both-projected-rotation-locks-receipt.json)


## The raw nonlinear shooting derivative at the original trial

Write $H=p_{\rm ann}-P(v_b)$, where $P$ is the genuine cap normal map at the physical cut. The R506 south and refined R512 north evaluations give $\|H\|_{\mathcal A}\le 8.46263\,10^{-13}/.225$ and $4.828840\,10^{-14}/.143$. Put $d=\|H\|_{\mathcal A}/w^2$ with $w>.0183156,.00973327$, respectively. Integrating $D=-CJ$ from the cap slope to the annular slope changes the original two forcing rows together by less than $2.43\,10^{-21}$, since $w^2|D_p|\le.112$. [Physical cut values and whole signed source](../notes/2026-12-07-e68bc6c3-R562-complete-projected-polar-gap.md)

For data through $j=15$ the R484 differential satisfies $\|DP h\|_2<170\|h\|_{H^{1/2}}$. Indeed $\||D_\theta|h^\circ\|_2\le\sqrt{45}\|h\|_{H^{1/2}}$, and the weighted Wiener cost for the two nonconstant input derivatives divided by $\|h\|_{H^{1/2}}$ is at most $1.162\sqrt{30}(45^{3/2}+\sqrt{45})$. The nonprincipal slope coefficient is bounded by $2(.0141/.9997+.0431/3)$ times this sum using the extremal cut radii and centers. The constant-input row costs less than one. Both cap graphs include all output harmonics. The R539 primitive differentiation then bounds the change of the field form at a cut by
$$
 1.0000161\,d[.112(170)+.57w_-^2+.00069\sqrt{45}+.11\,(45)^{3/2}].
$$
In this expression use the cut lower bound $w_-$ in $d=\|H\|_{\mathcal A}/w_-^2$; the product with $.57w_-^2$ equals $.57\|H\|_{\mathcal A}$. The joint trace operator costs the larger of the two expressions. The raw annular angular coefficient changes by at most $\|\chi FJ/C\|_\infty<10^{-8}$. In the physical metric column charge the two omitted correction terms bounded, in $L^2(d\tau)$ and after division by 16, by
$$
 {\sqrt{11.971}\over16}\,1.885\,10^{-9}\,2
 [13.261(2.62)/.3882+2(1.235)(1.724)^2(1+1/.3882)] .
$$
The original R501 column conversion costs less than $4.283\,10^{-8}$. At the north the change of $D$ times the homothety slope derivative costs less than $.112 d\,16w^2$ before dividing by 16, and the integrated fixed-slope metric integrand costs less than $50(1.235)\|H\|_{\mathcal A}$ there. The south metric column vanishes. The complete scaled metric-column change is less than $1.6\,10^{-7}$. The frozen external column and gauge derivatives agree. Combining the two blocks in quadrature gives $\delta<.000000616947$ and $1987.763/(1-1987.763\delta)<1990.204$. [Primitive and cut derivatives](../notes/2026-12-07-e68bc6c3-R539-primitive-node-jacobian.md) · [Full metric column](../notes/2026-12-07-e68bc6c3-R562-whole-material-body-transfer.md)

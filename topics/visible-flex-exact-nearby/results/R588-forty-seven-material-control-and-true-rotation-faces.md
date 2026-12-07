# R588. The actual forty-seven-mode compact control and quantitative rotation faces

**已证明 / Proved:** the complete linear control estimates below. The final rotation-face statement is a conditional degree implication; the required nonlinear shooting tube is specified and is not asserted here.

Astra-exact-e68bc6c3-20261206, 2026-12-07.

Use the original R497 physical field, state
27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203,
the original two nonlinear polar maps, both gauges and the fixed original exterior column. Put
\[
 v_\xi=v_b+\xi d_1A_3,\qquad w_\xi=w_b e^{\xi d_1},
 \qquad |\xi|\le10^{-6}.
\]
Here \(d_1\) and the four frozen unnormalized cosine coefficients of \(A_3\) are exactly those of the [original compact response](../notes/2026-12-07-e68bc6c3-R577-interior-shell-response.md).
The field and tests belong to \(E_{46}\), with all continuous meridional functions, normalized material angular measure, the complete \(H^1\) norm and parameter coordinates \((16\delta\eta,\delta\kappa)\).

Write \(\mathcal N\) for the raw physical equations, including both slope primitives, and let
\[
 L_\xi=D_{(z,\delta\eta,\delta\kappa)}\mathcal N(v_\xi,w_\xi),
 \qquad g_\xi=\partial_\xi\mathcal N(v_\xi,w_\xi).
\]
The profile vanishes on open neighborhoods of both cuts, turning circles and gauge locations. Its \(\xi\)-variation has zero polar and gauge source. The linear operator still contains both full polar maps, the northern original amplitude column and the auxiliary unknown.

## 1. Actual linear estimates

Every number in the first three price columns is a strict upper bound. The inverse column uses the complete original-reference bound \(M_0=209199\) already consumed in the [two signed 47-mode responses](../notes/2026-12-07-e68bc6c3-R581-two-specific-material-responses.md). It is supplied by the original R581 variational enclosure, with its raw reference comparison and both borders retained. The original reference belongs to that enclosure as well as the three listed nonlinear points: the additional solution displacement is zero there, while the original raw comparison, residual potential and border allowances remain in the enclosure.

| \(\xi_0\) | \(\sup_{|\xi|\le\xi_0}\|L_\xi-L_0\|\) | \(\sup_{|\xi|\le\xi_0}\|g_\xi-g_0\|_{H^1{}^*}\) | \(\sup\|L_\xi^{-1}\|\) |
|---:|---:|---:|---:|
| \(10^{-7}\) | \(1.722305944\,10^{-7}\) | \(8.473386241\,10^{-12}\) | 217019 |
| \(2\,10^{-7}\) | \(3.264826933\,10^{-7}\) | \(1.102448228\,10^{-11}\) | 224535 |
| \(3\,10^{-7}\) | \(4.807519481\,10^{-7}\) | \(1.361487164\,10^{-11}\) | 232592 |
| \(4\,10^{-7}\) | \(6.350258561\,10^{-7}\) | \(1.622574605\,10^{-11}\) | 241249 |
| \(5\,10^{-7}\) | \(7.893016890\,10^{-7}\) | \(1.884859479\,10^{-11}\) | 250575 |
| \(6\,10^{-7}\) | \(9.435785030\,10^{-7}\) | \(2.147903166\,10^{-11}\) | 260651 |
| \(7.5\,10^{-7}\) | \(1.174994719\,10^{-6}\) | \(2.543376323\,10^{-11}\) | 277382 |
| \(10^{-6}\) | \(1.560689754\,10^{-6}\) | \(3.203922218\,10^{-11}\) | 310613 |

These are prices for the actual explicit compact family, not transfers of the rotation derivative at the P24 zero. In particular, the source column prices \(g_\xi-g_0\); it does not bound \(\|L_0^{-1}g_0\|\).

### Full projected operator

Use the same real physical coefficient containers and exact component differences as in [R580's compact calculation](../notes/2026-12-07-e68bc6c3-R580-interior-physical-lock.mjs). They cover the explicit smooth field throughout \(|\xi|\le10^{-6}\), with \(W>1.1487\). Write their bounds as \(dD,dS,dG,dV\), where \(dV\) is the full weak value coefficient, including the actual determinant term.

For highest physical angular frequency \(n=138\), support length \(l=.01418\), and the material trace constant \(B=1.000008\), the field cost is
\[
 dD+2B\,dS\sqrt{nl}+B^2l(ndG+dV).
\]
The derivative tests stay in \(L^2\). The time trace estimate on the finite angular space bounds the angular derivative by \(B\sqrt n\) in the needed trace norm; \(n=3m\) contains the \(2m\) nonconstant evaluation contribution. Cauchy--Schwarz on the actual support gives the two factors displayed above. This is the same inequality as in R580 with the current 47-dimensional material trace, not a rescaling of a compressed numerical matrix.

The original amplitude variation has the same unprojected weak bound as in R580. Combine its norm with the field norm by the Euclidean square root. The fixed exterior column has no change. The source evaluates the containing coefficients directly at each new \(\xi_0\) with the old exact formulas and \(n=138\); all of these expressions are nondecreasing functions of the absolute increment. The Neumann formula \(M_0/(1-M_0\|L_\xi-L_0\|)\) gives the inverse column.

The same calculation gives the complete projected strong driving bounds on the one affected material group. At \(\xi_0=3,4,6\) times \(10^{-7}\), respectively, they are
\[
 3.014808511\,10^{-9},\quad
 3.507653014\,10^{-9},\quad
 4.493342021\,10^{-9}.
\]
These include the original normalized driving term. They are inputs to the nonlinear radial recovery, rather than an assertion that such a recovery has already closed.

## 2. Integral norms of the true smooth profile

Set \(\ell=7/2048\). Before smoothing, translate and possibly reflect the compact function
\[
 d_0(t)=
 \begin{cases}
 t^2/2,&0\le t\le\ell,\\
 \ell^2-(t-2\ell)^2/2,&\ell\le t\le3\ell,\\
 (4\ell-t)^2/2,&3\ell\le t\le4\ell,\\
 0,&\text{otherwise}.
 \end{cases}
\]
Its second derivative is the three-level \(+1,-1,+1\) profile, equivalently the four jumps \(1,-2,2,-1\) at \(0,\ell,3\ell,4\ell\). The [actual profile definition](../notes/r508_physical_material_integral/moderate_profiles.py) convolves this function with a nonnegative probability density. The scales are \(1/64\) and \(7/32\), whose product is exactly \(\ell\). No quadrature value of that density is needed here.

Direct integration and the \(L^2\) contraction of convolution with a probability measure give
\[
 \|d_1'\|_2^2\le\frac43\ell^3,\qquad
 \|d_1\|_2^2\le\frac{23}{15}\ell^5.                 \tag{1}
\]
Reflection and translation preserve these norms. Thus
\(\|d_1'\|_2<.000230739262334\) and
\(\|d_1\|_2<.000000845743187\).
These bounds apply to the full physical smoothing, including each transition.

## 3. Difference of the complete unit control column

Let \(A=2.32\), \(A_1=.789\) be the full physical angular bounds on \(A_3,A_3'\). The weak metric derivative with a radial log-radius variation \(d\) has radial-test coefficient \(d'W^{-1/2}\) and value coefficient
\[
 d'[-J(pC-aM)]
 +d\{w^2[-2J(X+C+2Kv)]+N(1-6v/W)\},
 \quad J=W^{-3/2},\quad N=w^2FJ.
\]
These are the exact raw identities of [R539](../notes/2026-12-07-e68bc6c3-R539-true-newton-remainder.md). The metric-independent field contribution is the full weak operator applied to \(dA_3\), before any angular projection.

Retain from the R580 component calculation
\[
 d_1^{\rm col}\ge|\Delta[-J(pC-aM)]|,\qquad
 v_1^{\rm col}\ge
 |\Delta\{w^2[-2J(X+C+2Kv)]+N(1-6v/W)\}|,
\]
and \(dW\ge|\Delta W|\). In its source these are the quantities named \(\texttt{d1,val,dw}\); they are coefficient bounds, not the profile \(d_1\).
Since \(2W^{3/2}>2.46\), the three test coefficients of \(g_\xi-g_0\), in radial derivative, angular derivative and value order, are bounded in \(L^2\) by
\[
\begin{aligned}
 P_\tau&=(A\,dD+dW/2.46)\|d_1'\|_2
                        +A_1dS\|d_1\|_2,\\
 P_\theta&=A\,dS\|d_1'\|_2+A_1dG\|d_1\|_2,\\
 P_0&=d_1^{\rm col}\|d_1'\|_2
                     +(v_1^{\rm col}+A\,dV)\|d_1\|_2.
\end{aligned}                                                    \tag{2}
\]
The held field's angular derivative is kept on the test in (2). No extra differentiation of the coefficient, no Fourier truncation of a multiplier and no estimate of an uncomputed nodal inverse is used. Applying Cauchy--Schwarz to the full normalized material \(H^1\) test gives
\[
 \|g_\xi-g_0\|_{H^1{}^*}\le
                   (P_\tau^2+P_\theta^2+P_0^2)^{1/2}.           \tag{3}
\]
The original R580 differences already include changes of conformal scale, connection, \(K\), \(W\), and the full residual in the raw value term. Substituting them and (1) proves the source column of the table. Both original cap sources are identically zero under this compact explicit change.

If \(A_0=\|L_0^{-1}\mathcal N(v_b,w_b)\|\) and
\(B_0=\|L_0^{-1}g_0\|\) are certified particular norms, (3) gives the useful affine first-response bound
\[
 \|L_\xi^{-1}\mathcal N(v_\xi,w_\xi)\|
 \le
 \frac{A_0+|\xi|(B_0+M_0\delta_g)}
                   {1-M_0\delta_L}.                            \tag{4}
\]
Here \(\delta_g,\delta_L\) are the uniform row values for the chosen interval. This follows by integrating the exact unit source and then using the resolvent identity. A nonlinear Taylor bound on an entire proposed homotopy may be added as \(M_0Q\) in the numerator. A remainder evaluated only on one explicit trial is not by itself such a \(Q\).

## 4. Quantitative true-rotation faces

This statement applies to the same physical family with an additional solved displacement \(z\). Require the actual negative-band field, amplitude-induced root changes and the odd endpoint charts to satisfy the explicit real gates in [R567's physical phase argument](R567-sixteen-nonlinear-material-modes-and-the-prescribed-physical-rotation.md). In particular its sufficient six-jet bounds for the solved displacement are
\[
 (1.3920\,10^{-8},\,3.6042\,10^{-7},\,4.7427\,10^{-8},
     \,3.2673\,10^{-5},\,8.832\,10^{-6},\,1.576\,10^{-6}).
\]
The normalization of these entries is the physical frame in that proof. The complete interpolating field, including \(\xi d_1A_3\), must also obey its stated denominator, cofactor, raw-residual, suffix and endpoint-change gates; prescribing the six numbers alone does not waive those gates. The profile's vanishing near the two roots is retained.

Under these gates the signed volume formula has the same real coefficient bounds. The three point-evaluation factors in \(E_{46}\) are \(93,93,92\) in squared norm. Relative to the original \(15,15,14\), all are bounded by \(92/14\). The original amplitude norm is \(16|\delta\eta|\). Therefore every actual foot differs from the smooth foot in the common terminal primitive \(\Theta'(\theta)=Q_{N,0}(\theta)\) by at most
\[
 C_{47}\|(z,16\delta\eta,\delta\kappa)\|,
 \qquad
 C_{47}=1.010\sqrt{\frac{92}{14}(12.080690)^2+
                         (60.322166/16)^2}
 <31.509222160.                                               \tag{5}
\]
The two changed endpoint coordinates commute with reflection. Thus (5) compares the actual returned maps, not an angular average substituted for a pointwise order.

The [smooth compact comparison](../notes/2026-12-07-e68bc6c3-R549-expanded-smooth-x-column.md), as applied to the smooth zero-quintic background in R580, has one-foot slope \(a>.00517906290\) and shell-free error \(c<2.535\,10^{-10}\). At the two parameter faces \(\xi=\pm\xi_0\), a sufficient strict excess is
\[
             a\xi_0-c-C_{47}E>0.                              \tag{6}
\]
The following three choices satisfy this inequality outwardly:

| \(\xi_0\) | permissible uniform energy bound \(E\) | strict one-foot excess |
|---:|---:|---:|
| \(3\,10^{-7}\) | \(3.8\,10^{-11}\) | \(>1.028684279\,10^{-10}\) |
| \(4\,10^{-7}\) | \(5.1\,10^{-11}\) | \(>2.111548298\,10^{-10}\) |
| \(6\,10^{-7}\) | \(9\,10^{-11}\) | \(>1.810774568\,10^{-11}\) |

Reflection and inversion give opposite strict orderings of the two true return lifts relative to the irrational R516 return. The existing R553 strict-order lemma therefore gives opposite signs of \(\rho-\alpha_{1693}\).

There are 94 initial field values/slopes and two scalar unknowns for the 47-mode meridional shooting equations. If the full 96-row nonlinear shooting problem has nonzero degree on a compact tube at \(\xi=0\), and its chosen continuation has the established energy, strong and endpoint boundary exclusions uniformly on the parameter interval, adjoin the continuous rotation row. On the parameter faces (6) excludes zeros. On the remaining boundary use the assumed complete radial exclusions. Homotope the rotation row to the oriented \(\xi\) coordinate as in R567. The product rule gives a nonzero 97-dimensional degree, hence a common projected physical and prescribed-rotation zero.

This is a conditional implication with explicit new constants. It does not assert that the 47-mode nonlinear homotopy has closed, that its higher angular equations vanish, that its auxiliary coefficient is already zero, or that the final fixed-metric isometric family exists. The current signed control response and the uniform nonlinear tube must still be supplied at this same reference.

## 5. Source and receipt

[Directed new source](../notes/2026-12-07-e68bc6c3-R588-forty-seven-control-prices.mjs) · [Short exact receipt](../notes/2026-12-07-e68bc6c3-R588-forty-seven-control-receipt.json).

The source verifies six immutable input Git blobs. It specializes only the small actual compact coefficient formulas to \(n=138\) and the new parameter widths; no physical field producer, old meridional solve, completed inertia count or established phase computation is replayed. Positive coefficient arithmetic is outward at decimal Q42. Its integers are transferred to Q160 by exact rational conversion; (1)--(6), inverse denominators and all displayed price rows are then directed.

The new output is 6112 bytes including one LF, SHA-256
a60adbf2b51979c931b30679f3ba450a53bb8316780eb80a88801e1346564ef8.
The receipt retains only these necessary exact bounds, their parameters and physical identity.


## 6. Three explicit nonzero-control candidate tubes fit the phase gates

The new [middle-tube source](../notes/2026-12-07-e68bc6c3-R588-nonzero-control-tubes.mjs) and [short directed receipt](../notes/2026-12-07-e68bc6c3-R588-nonzero-control-tubes-receipt.json) compute three new parameter-energy domains. They use the 96 original material groups, the R580 componentwise group-56 coefficient enlargement, and highest material index 46. The original normalized driving bound is \(J(1.885\,10^{-9})\). Add only the genuine shell density \(.00494\xi_0\) on group 56, as in the R580 recovered-tube input. In particular the original driving term is not omitted. The three added densities are exactly \(1.482,1.976,2.964\) times \(10^{-9}\).

Let \(T_{\xi_0,E}\) be twice the resulting six positive rows, one on each closed group, with parameter norm at most \(E\). This defines a candidate set for the meridional continuation. The claim here is its inclusion in the physical phase container, not invariance under the nonlinear shooting homotopy.

The respective maximum six-jets over the full negative band are strictly below

| \((\xi_0,E)\) | value | radial gradient | angular gradient | \(H_{ss}\) | \(H_{s\theta}\) | \(H_{\theta\theta}\) |
|---|---:|---:|---:|---:|---:|---:|
| \((3\,10^{-7},3.8\,10^{-11})\) | \(7.329234\,10^{-10}\) | \(2.423041\,10^{-8}\) | \(4.327253\,10^{-9}\) | \(7.648918\,10^{-6}\) | \(1.946497\,10^{-6}\) | \(4.282073\,10^{-7}\) |
| \((4\,10^{-7},5.1\,10^{-11})\) | \(9.836603\,10^{-10}\) | \(3.217039\,10^{-8}\) | \(5.807629\,10^{-9}\) | \(1.016129\,10^{-5}\) | \(2.586177\,10^{-6}\) | \(5.746796\,10^{-7}\) |
| \((6\,10^{-7},9\,10^{-11})\) | \(1.735872\,10^{-9}\) | \(5.598056\,10^{-8}\) | \(1.024876\,10^{-8}\) | \(1.769675\,10^{-5}\) | \(4.504534\,10^{-6}\) | \(1.014096\,10^{-6}\) |

All are componentwise below the sufficient six-jet row in §4. The extra geometric gates also hold, including the explicit held field and changed metric. Here is the complete telescope used to check them.

Let \(Z_0,Z_s,Z_a,Z_{ss},Z_{sa},Z_{aa}\) be the six candidate bounds. Write \(x=\xi_0\), \(e_\eta=E/16\), \(w_c=1.5816\), \(u_c=.391\), and retain \(A=2.32,A_1=.789,A_2=3.132\). Add to the first three bounds
\[
 x\ell^2A,\qquad x\ell A/w_c,\qquad x\ell^2 A_1/w_c.
\]
Add to the three Hessian bounds, respectively,
\[
 \frac{x}{w_c^2}(A+u_c\ell A),\quad
 \frac{x}{w_c^2}(\ell A_1+u_c\ell^2A_1),\quad
 \frac{x}{w_c^2}(\ell^2A_2+u_c\ell A).
\]
Call the resulting six bounds \(h_0,h_s,h_a,H_{ss},H_{sa},H_{aa}\).
The total log-metric increment and its derivative obey
\[
 |\gamma|\le x\ell^2+1.234e_\eta,\qquad
 |\gamma'|\le x\ell+13.261e_\eta .
\]
Put \(e_2=\exp(2|\gamma|)-1\), \(p_0=1.514,a_0=.514,w_{\min}=.998\), and
\[
 C_0=3.212(4.43)^{3/2},\quad
 X_0=2.064(4.43)^{3/2},\quad
 M_0^{\rm frame}=.423(4.43)^{3/2}.
\]
These are the original R539 absolute frame bounds obtained from its \(CJ,XJ,MJ\) and \(W<4.43\). The conformal Hessian identities give
\[
\begin{aligned}
 \delta X&\le e_2(X_0+1)+(1+e_2)
       [H_{ss}+|\gamma'|(p_0+h_s)/w_{\min}],\\
 \delta C&\le e_2(C_0+1)+(1+e_2)
       [H_{aa}+|\gamma'|(p_0+h_s)/w_{\min}],\\
 \delta M&\le e_2M_0^{\rm frame}+(1+e_2)
       [H_{sa}+|\gamma'|(a_0+h_a)/w_{\min}],\\
 \delta W&\le2h_0+2.56e_2+
       (1+e_2)(2p_0h_s+2a_0h_a+h_s^2+h_a^2),\\
 \delta K&\le2.479e_2+
       (1+e_2)[x/w_c^2+2499.092e_\eta].
\end{aligned}                                                    \tag{7}
\]
For \(F=XC-M^2-KW\), keep every product of changes:
\[
 |F|\le1.885\,10^{-9}
 +C_0\delta X+X_0\delta C+\delta X\delta C
 +2M_0^{\rm frame}\delta M+\delta M^2
 +2.479\delta W+4.43\delta K+\delta K\delta W .                  \tag{8}
\]
This is the actual unprojected determinant. No small projected residual is substituted for it.

Directed evaluation gives:

| \((\xi_0,E)\) | \(\delta X\) | \(\delta M\) | \(\delta C\) | \(\delta W\) | \(|F|\) |
|---|---:|---:|---:|---:|---:|
| \((3\,10^{-7},3.8\,10^{-11})\) | \(7.929392\,10^{-6}\) | \(1.947416\,10^{-6}\) | \(4.305852\,10^{-7}\) | \(8.388941\,10^{-8}\) | .000261893 |
| \((4\,10^{-7},5.1\,10^{-11})\) | \(1.053526\,10^{-5}\) | \(2.587403\,10^{-6}\) | \(5.778521\,10^{-7}\) | \(1.114903\,10^{-7}\) | .000348073 |
| \((6\,10^{-7},9\,10^{-11})\) | \(1.825776\,10^{-5}\) | \(4.506386\,10^{-6}\) | \(1.018937\,10^{-6}\) | \(1.927331\,10^{-7}\) | .000603562 |

These cofactor and metric changes lie strictly inside the real R567 phase containers. Its retained lower bounds \(-C>.386,W>.629\), together with \(|p|/w<1.52,w<1.724\), then give \(|Fp/(CW)|<.002826610,.003756750,.006514249\), all below .020. The uniform raw bound (8) is below .0014.

On each candidate row the original angular second derivative is bounded by \(Z_{aa}+|u|w^{-1}Z_s\). The original coefficient containers and a factor 1.000001 for the much smaller parameter changes give maxima below
\[
 4.296676\,10^{-7},\quad5.766198\,10^{-7},
                  \quad1.017476\,10^{-6}.
\]
All are below the R567 angular-chart threshold \(1.94\,10^{-6}\).
The \(\xi\) profile is exactly zero near both roots. The amplitude shifts obey the existing endpoint bound, since all three \(E\) are below the original \(2\,10^{-9}\) parameter container. Thus the same factor 1.010, denominator factor 1.005, cofactor allowance .001 and suffix factor 1.06 apply in §4. This verifies the additional phase gates for any actual trajectory in these candidate sets.

The new 96-row computations were each performed once. The complete ordered row data are reproducible with the source's \(\texttt{--rows}\) option; only their digests and the necessary maxima are retained in the receipt. Its exact output has 6422 bytes including one LF, SHA-256
4d6cdb6b979462184d192e9a9d9af46541d67f10c108533f1ca62998c05cb8af.
The nonlinear body, both actual polar outputs and the shooting boundary exclusions still have to keep the actual solution inside the selected set. When they do, the corresponding strict rotation face in §4 is available immediately.

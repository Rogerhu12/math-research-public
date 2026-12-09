# A smooth first test for the fixed raw material operator on two negative intervals

On the material patches \(I_1=\bigcup_{3031}^{3039} I_i\) and
\(I_2=\bigcup_{3076}^{3084} I_i\), retain the true R607 metric, the raw
principal matrix and the original two R608 tests. The estimates below allow
the first compensated test to use a smooth coefficient evaluated in that same
metric. They also cover the density along the actual R628 segment, including
its metric parameter. The [continuous weighted angular return](2026-12-09-e68bc6c3-R633-the-weighted-angular-returns-of-the-two-material-tests.md)
and the [first-test jump correction](../results/R633-the-jumps-in-the-first-compensated-test.md)
apply to different terms of the expansion.

## Raw matrix and its physical derivative

Use flat material coordinates \((\tau,\theta)\), \(t=w^{-2}\), \(u=(\log
w)_\tau\), and write \(p=v_\tau,z=v_\theta\). The complete fixed R607 field
\(v_A\) gives
\[
 W=2v-t(p^2+z^2),\quad J=W^{-3/2},\quad
 B=\begin{pmatrix}X&M\\M&C\end{pmatrix},\qquad
 X=t(v_{\tau\tau}-up)-1,\ M=t(v_{\tau\theta}-uz),\
 C=t(v_{\theta\theta}+up)-1 .
\]
With the native sign \(\varepsilon=-1\), the fixed raw matrix is
\(A=-J\,\operatorname{cof} B\), \(a=A_{11}>0\). Its determinant is
\(J^2 b\), where \(b=XC-M^2=F-u_\tau t W\).
On each subinterval intersect the direct determinant enclosure with
\([-\bar F,\bar F]-u_\tau tW\). Here \(\bar F\) adds
\(1.885\,10^{-9}\) to the old real-clock bound for the force difference.
All 210 intersections exclude zero. With the cutoff outside the coefficient
put \(j_A=Jt\). Then
\[
 d_A=j_A/\det A=W^{3/2}t/b,\qquad U=d_A A=-tB^{-1}.
\]
For \(k=\tau,\theta\), put \(t_\tau/t=-2u,\ t_\theta=0\),
\(S=\operatorname{cof}B\) and \(b_k=C X_k+X C_k-2M M_k\). The measured
derivatives are
\[
 A_k=-J(S_k-\tfrac32 W_k S/W),\quad
 U_k=-t b^{-1}\{S_k+(t_k/t-b_k/b)S\},\quad
 (d_A)_k=d_A(\tfrac32 W_k/W+t_k/t-b_k/b).
\]
The finite weighted projection only needs
\(a_k/a=C_k/C-3W_k/(2W)\), which uses no \(v_{\tau\tau\tau}\) when
\(k=\tau\).

The [original bivariate envelope](r508_physical_material_integral/r607_bivariate_jet_envelope.py)
bounds each derivative of the quintic and each P6/sleeve contribution to
\(v_A-v_b\) on the same physical interval. We add the regular and low
bounds and both active sleeve bounds, splitting at their actual enlarged
endpoints, the low spline grid, the original scalar and metric clock, and
every real force-clock boundary. The original held pulse has empty support
on these two patches. The calculation uses the true R497 scalar and all
256 angular *intervals* in the original Möbius coordinate, including its
Jacobian in the physical derivatives. Endpoint third derivatives may differ
on the two sides. Only the piecewise derivative of the continuous matrix
is used; its first weak derivative has no point mass. Row sums bound
the real symmetric matrix operator norm before taking the angular supremum.

Each patch contains 18 extremely narrow end sleeves of combined length
less than \(1.504402\,10^{-11}\). For example, on cell 3035 the regular
part gives \(\|U_\tau\|_\infty<475.095\), while on its two sleeves the
\(L^2_\tau L^\infty_\theta\) upper bounds for \(U_\tau\) are
\(1.371834\,10^6\) and \(48914.431\). On cell 3080 these three bounds
are \(57.10632,\ 44234.220,\ 214300.282\). The source retains the
individual \(A,d_A,U\) values, their first derivatives and their squared
integrals on both sleeves of each cell.

## Same-metric comparison in the test

Compute \(\widetilde B=B(v_b,g_A)\) from the original smooth scalar in
the true R607 metric, and put \(\widetilde U=-t\widetilde B^{-1}\).
For \(\Delta B=B-\widetilde B\), the exact identity
\[
 U-\widetilde U=w^2U\,\Delta B\,\widetilde U
\]
bounds the correction without differentiating it. For instance the radial
entry of \(\Delta B\) costs \(t(e_{20}+|u|e_{10})\) for the actual scalar
jet errors \(e_{ij}\). The mixed and angular entries cost
\(t(e_{11}+|u|e_{01})\) and \(t(e_{02}+|u|e_{10})\). The computation also
intersects the direct \(\det\widetilde B\) enclosure with the true
determinant enlarged by
\[
 |C|\Delta X+|X|\Delta C+2|M|\Delta M+\Delta X\Delta C+(\Delta M)^2,
\]
where the \(\Delta\)'s in this bound denote nonnegative errors.
This makes both tested inverses valid throughout each subinterval. No
matching of the two raw principal matrices or their derivatives is assumed.

| Quantity | Cells 3031–3039 | Cells 3076–3084 |
|---|---:|---:|
| Number of original-clock intersections | 140 | 70 |
| \(\|A\|_\infty\) | 0.551939 | 0.539088 |
| \(\|d_A\|_\infty\) | 67.855633 | 66.531034 |
| \(\|U\|_\infty\) | 34.663852 | 32.733772 |
| \(\|a_\tau/a\|_\infty\) | 1.222808 | 1.190754 |
| \(\|a_\theta/a\|_\infty\) | 0.404365 | 0.304286 |
| \(\|\widetilde U\|_\infty\) | 34.676616 | 33.172160 |
| \(\|\widetilde U_\tau\|_\infty\) | 579.677706 | 63.291317 |
| \(\|\widetilde U_\theta\|_\infty\) | 86.810524 | 77.079078 |

## The whole original density segment

Set \(v_\lambda=v_A+\lambda h\) and
\(w_\lambda=w_A\exp(\lambda b_0)\), \(0\le\lambda\le1\), using the real
R628 response \(h\) including its held field. The original parameter bounds
give \(|b_0|\le1.85154\,10^{-12}g_i\) and
\(|b_0'|\le24.2(1.85154\,10^{-12})\) on the active cells from the true
metric. The compact pulse is absent here. The exact density factor is
\[
 \alpha_\lambda=j_\lambda/j_A
   =e^{-2\lambda b_0}(W_A/W_\lambda)^{3/2}.
\]
To verify its first derivatives, take \(P=(p,z)\), \(H=\lambda\nabla h\),
\(E=e^{-2\lambda b_0}\) and \(D=E|P+H|^2-|P|^2\). Then
\(\Delta W=2\lambda h-tD\), and
\[
 D_k=E_k|P+H|^2+2(E-1)P\cdot P_k
      +2E(P\cdot H_k+P_k\cdot H+H\cdot H_k).
\]
The eight original real jets give \(H,H_k\), including the conformal
connection terms \(u h_\tau,u h_\theta\). With
\(x=\sup|\Delta W|/W_{\min}<10^{-4}\) and the same bound on \(|b_0|\),
\(|\alpha-1|\le4(|b_0|+x)\). The exact logarithmic derivative gives
\[
 |\alpha_k|\le(1+|\alpha-1|)
 \left(2|(b_0)_k|+
  \tfrac32\,\frac{|\partial_k\Delta W|+|W_k|x}{W_{\min}-\sup|\Delta W|}\right).
\]
Thus the computation only needs first and second derivatives of the response.

| Uniform on the original segment | Cells 3031–3039 | Cells 3076–3084 |
|---|---:|---:|
| \(\|\alpha-1\|_\infty\) | \(3.566903\,10^{-6}\) | \(3.550074\,10^{-6}\) |
| \(\|\alpha_\tau\|_\infty\) | 0.001303503 | 0.001467985 |
| \(\|\alpha_\theta\|_\infty\) | 0.000877715 | 0.000849853 |
| \(\|\partial_\tau(\alpha\widetilde U)\|_\infty\) | 579.712236 | 63.340299 |
| \(\|\partial_\theta(\alpha\widetilde U)\|_\infty\) | 86.841020 | 77.107405 |
| \(\|\alpha(U-\widetilde U)\|_{L^2_\tau L^\infty_\theta}\) | \(3.828436\,10^{-7}\) | \(6.087393\,10^{-7}\) |
| \(\|\alpha(U-\widetilde U)\|_{L^1_\tau L^\infty_\theta}\) | \(2.940561\,10^{-9}\) | \(2.695671\,10^{-9}\) |

For a radial cutoff \(\chi\), the smooth part of the first test is
\(\chi(\alpha\widetilde U\nabla h)\cdot\nabla q\). At each internal
derivative jump of \(q\), the first jump lemma applies with the radial
component of \(\chi\alpha\widetilde U\nabla h\). Differentiating the
cutoff also costs \(\chi'\alpha\widetilde U\). The complete form still
uses \(A\) and its true weighted projection \(C_a\).
The test replacement produces the volume term with
\(\chi\alpha(U-\widetilde U)\nabla h\cdot\nabla q\); the last two rows of
the table price its matrix factor. A projected source uses \(C_a\) on
the test plus the corresponding angular return of the unknown. In
particular the scalar \(N_A\) and the projected load \(\Pi L_Ah\) need
their respective source estimates. These local bounds do not estimate
either source by themselves or certify an entire nonlinear ball.

## Whole volume fee for replacing the test coefficient

For the exact first integral involving the complete raw \(L_Ah\), the
preceding replacement can be priced before the splitting into projected
and returned parts. In flat coordinates the Codazzi identity gives
\[
 |\operatorname{div} A|
 \le J(2|K|+3|F|/W)\,|\nabla v_A|+2\|A\|_{\rm op}|u|.
\]
The connection term is retained here. With
\(H_{11}=w^2 H_{ss}+u h_\tau,\ H_{12}=w^2 H_{st}+u h_\theta,\
H_{22}=w^2 H_{\theta\theta}-u h_\tau\), enclose
\[
 L_i= |a||H_{11}|+2|A_{12}||H_{12}|+|A_{22}||H_{22}|
              +|\operatorname{div}A|\,|\nabla h|
\]
on each original subinterval. The coefficient reader intersects the
entrywise bounds with its true matrix norm, uses the complete real force
clock, and uses the smaller of the two true conformal scalings of each
first derivative from the eight-jet array. Each \(L_i\) bounds
\(|L_A h|\); their patch maxima are \(0.000265254,\ 0.000290175\).
The field is \(C^2\) on these patches and the fixed raw matrix is
continuous, so this expression has no node mass.

Let \(D_i\) be the above supremum for \(|\alpha|\,\|U-\widetilde U\|\),
\(Q_i=\|\nabla q\|_{\infty,I_i}\) from the original two-wave derivative
array, and \(H_i=\|\nabla h\|_{\infty,I_i}\) from the true response.
For \(\|\chi\|_\infty\le1\), the absolute volume fee on **both patches
together** is at most
\[
  (7.158933\,10^{-10})
   \Big(\sum_{\rm regular}|I_i|(L_iD_i Q_i)^2\Big)^{1/2}
  +\sum_{\rm sleeve}|I_i|L_iD_iH_iQ_i.
\]
The angular measure has mass one. The first term uses the single
[original controlled meridian estimate](2026-12-09-e68bc6c3-R633-a-larger-gap-for-the-original-complete-meridian-operator.md) for the actual
field in flat \(H^1\). It is valid on the union of the regular pieces.
The short-sleeve second term uses their actual widths. The square-root
coefficient for \(q_1,q_3\) is at most \(1.958818\,10^{-9},
1.932964\,10^{-9}\); the two sleeve sums are at most \(4.356187\,10^{-20},
4.244493\,10^{-20}\). The final whole-test substitution thus costs
less than **\(1.445868\,10^{-18},1.426243\,10^{-18}\)** respectively,
for the integral \(\left|\int L_Ah\,\delta w\right|\) itself. The original Hessian identity \(H_\chi\) multiplies this integral by two, and the weak-flux identity \(W_\chi\) multiplies it by one. Any exterior Taylor factor is then applied according to its original definition. This accounts for the full volume
difference of the two tests. The main smooth test still has both the
projected weak equation and the angular return.

## Reproduction

The [coefficient reader](r508_physical_material_integral/r633_frozen_raw_coefficients.py)
accepts a directory with the following original members and rejects hash
or clock mismatches.

| Input | SHA-256 or archive |
|---|---|
| Real correction jets and their original short-sleeve endpoints | `actual-r607-bivariate-jets.npz`, `d15767269365d312b06b2f8c374a9e2910b4649476f700a91b12fa644a9b8a59` |
| True R607 metric clock | `r607-wave-clock.json`, `c6eb28248e8b582c2bbd546b21d5eede6c5f9ac228fc6a8135ea1b2e409ca599`; these first two inputs are preserved in run 48286110268, artifact 16274223312 |
| Original R497 scalar | `meta.json`, `ebe7a8d8814f1adc95234692ff399f2b63a17087a3a81579466c328a03388c5b` and `jets.bin`, `55b0b023c82f286b2f269be58ff1010c689c61a26b832fe22027914c588e2fe5`, artifact 16202371315 |
| Full material coefficient enclosures | `geo.zip`, member `fa010596c75d6e4fb28e862ee9626a988d7e102b8807f6bfd4534ed38d022bec`, artifact 16225684784 |
| Negative real force clock | `negative.zip`, member `2108bec3c8b78f75db7dc8752d241a73500ddc6a8ff1c4a7482c33875f6afe9a`, artifact 16170227061 |
| Original R628 response jets | `all-real-jets.zip`, member `1fc79fa774a8a02f9089dff4163fb3554d90ca4c07e95ae16b59415ba3a4325c`, artifact 16256655921 |

The default call with 256 angular intervals prints the original 18 cells
in order. The 210-subinterval JSON-lines report has SHA-256
`4abf34c088b02738c5cc81f940294878221b609c7844274a212bf8430faf33c1`.
For the final volume fee, supply the unscaled original member `two-wave-hessians-and-radial-jumps.npz`, SHA-256 `0787374bb9efac8e00570274697392b113b745217a05ccc02e6be518cd44c2b1`, run 48257708052, artifact 16261951320. Put the original 18-row report in `raw-path-all.jsonl` and invoke the same source with `--whole-fee`.
All quoted bounds are rounded up from the actual interval estimates.

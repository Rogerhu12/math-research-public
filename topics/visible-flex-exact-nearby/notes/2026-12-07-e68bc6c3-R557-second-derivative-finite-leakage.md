# Two derivatives improve the complete cap graph at smaller Fourier cuts

All statements use the same true R556 \(P_3+\alpha\) point, both complete raw or designed-grip caps, and the exact R557 Frobenius normalization. The entire finite Sturm complement and every intermediate cap mode remain in the graph.

Let \(H=-9\partial_x^2+V\ge0\), \(\|V\|_\infty\le v\), in the current Liouville coordinate. Set \(W=|R_0(H/q_0^2)|^{1/2}\), with the full radial impedance-to-Airy remainder \(R_0\) of R557 §6.2. Write \(P_{<K}\) for the true Sturm projection and \(T=T_{5/6}(\psi)\), so
\[
 (Tf)(x)=\psi'(x)^{5/6}f(\psi(x)).
\]
Use exactly the already proved current inverse-label bounds
\[
(m,M,B,C)_S=(.79296,1.56354,20.365,7224.063),\qquad
(m,M,B,C)_N=(.88214,1.16503,9.846,4010.974).
\]

## The new finite column

The chain rule followed by the exact change of variable \(y=\psi(x)\) gives
\[
 \|(Tf)''\|_2\le a_2\|f\|_2+b_2\|f'\|_2+c_2\|f''\|_2,
\]
where
\[
 a_2=\frac{5C}{6m^{2/3}}+\frac{5B^2}{36m^{5/3}},\quad
 b_2=\frac83 BM^{1/3},\quad c_2=M^{7/3}.
\]
Indeed the three coefficients before this change of variable are
\[
 \tfrac56\psi'^{-1/6}\psi'''-\tfrac5{36}\psi'^{-7/6}(\psi'')^2,\quad
 \tfrac83\psi'^{5/6}\psi'',\quad \psi'^{17/6}.
\]
No fourth derivative or analytic extension of the inverse label is needed.

In addition to the existing \(r\) and \(d_{1,K}\), enclose
\[
 d_{H,K}^2\ge\sup_{j<K}(j^2+v/9)^2|R_{0,j}|,\qquad
 d_{1,K}^2\ge\sup_{j<K}(j^2+2v/9)|R_{0,j}|.
\]
Min-max gives the eigenvalue bound \(h_j\le9j^2+v\). Since
\(9f''=Vf-Hf\), one has the full operator estimate
\[
 \|(WP_{<K}g)''\|_2
 \le \big(d_{H,K}+(v/9)\sqrt r\big)\|g\|_2 .
\]
The two norms on the right of \(Vf-Hf\) are paid separately; no commutation of \(V\) with the spectral projection is assumed.

For the actual label Fourier projection \(\Pi_J\),
\(\|\Pi_JD^{1/6}u\|_2\le J^{-11/6}\|u''\|_2\). Consequently the whole finite column is bounded by
\[
 \ell_{2,K}(J)=J^{-11/6}
 \left[a_2\sqrt r+b_2d_{1,K}
    +c_2\big(d_{H,K}+(v/9)\sqrt r\big)\right].
\]
Take the smaller of this bound and the previously proved one-derivative column
\[
 \ell_{1,K}(J)=J^{-5/6}\big(a\sqrt r+l_1d_{1,K}\big).
\]
The full high Sturm column is unchanged:
\[
 f_J^2h_K^2=J^{-1/3}L_{1/3}^2\beta_2c_K
       [1+(1+v/9)/K^2]^{1/3}.
\]
The two input projections are orthogonal. Factoring the complete radial remainder through \(W\) and its sign therefore gives the valid whole-graph price
\[
 Q_e\left(\min(\ell_{1,K},\ell_{2,K})^2+f_J^2h_K^2\right).
\]

## Complete frequency coverage and assembly

The new squared \(H\)-moment is accumulated on the same 640 closed integer-frequency blocks used in R557 §6.2. On a block \([l,h]\), take the already valid upper bound \(R\) for every impedance remainder in that block and multiply it by \((h^2+v/9)^2\). All ten finite radial bands and the infinite variational tail are still tested when a block meets them. At every selected cutoff the resulting prefix bounds all lower orders, including zero. The spectral cutoffs considered are
\[
65536,\ 131072,\ 262144,\ 524288,\ 1048576,\ 2097152,\ 4194304,\ 16777216.
\]
The new intermediate cutoffs lie on the already covered dyadic grid. Their entire high continuation uses the same proved monotonicity of \(\lambda B(\lambda)\); it is evaluated at the new cutoff, without interpolation of impedance samples.

The complete positive-form, exact-moment and angular-kernel terms are evaluated at the smaller exterior \(J\) using their original inequalities and original admissible cutoffs. The complete angular principal term retains the true potential, both gamma differences, all 64 conformal annuli and the infinite smaller-radius remainder. Thus the sum is the complete graph in precisely the normalization of R557 §6.

| Actual label \(J\) | South complete graph | North complete graph |
|---:|---:|---:|
| \(2^{18}\) | 2.461770625 | 68.077385771 |
| \(2^{19}\) | .491228905 | 5.942015282 |
| \(2^{20}\) | .246108198 | .878800402 |
| \(2^{21}\) | .172043135 | .378646653 |
| \(2^{22}\) | .129267264 | .269133020 |
| \(2^{23}\) | .098917198 | .208719787 |

Each table entry is an outward ceiling of the sum of its Q160 component intervals, not a sum of independently rounded displayed numbers. The [new source](2026-12-07-e68bc6c3-R557-second-derivative-finite-leakage.mjs) reads only the established current short inputs and evaluates these twelve new complete prices. It retains the original full form and principal formulas locally so that their already completed workflow is not triggered by a signature change. No new physical sampling or replay of the old complete-cap certificate is required.

These cap estimates can be inserted in the same physical mixed matching system. They do not themselves eliminate the remaining finite angular border or its return through the complementary inverse.

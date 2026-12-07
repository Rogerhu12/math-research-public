# The same complete cap graphs at smaller physical Fourier cuts

Use exactly the nonlinear \(P_3+\alpha\) point, actual labels and full graph normalization of [R557 §6](../results/R557-complete-cap-forms-at-the-prescribed-nonlinear-rotation.md). Every intermediate cap mode, the designed grip, the complete positive form, exact finite-frequency moment, angular remainder, radial impedance difference and angular principal term is retained.

Let \(E_e(J)\) denote the upper estimate for the full normalized graph at end \(e\), with each of the separate minimizing choices \(K\) and conformal cutoff \(\delta\) frozen at its \(J_0=2^{24}\) winner. For \(2^{18}\le J\le J_0\),
\[
 E_e(J)\ \le\ (J_0/J)^{5/3} E_e(J_0).
\]
This compares proved upper estimates; it does not infer a larger compressed operator norm from a smaller one.

In the [full form](2026-12-07-e68bc6c3-R557-nonlinear-full-form-in-label-fourier.mjs), a fixed winner is a positive sum of \(J^{-5/3},J^{-1},J^{-1/3}\). Its low factor is \(J^{-5/6}\), its high factor \(J^{-1/6}\); square them or take their product. All other constants are independent of \(J\). The [full radial difference](2026-12-07-e68bc6c3-R557-nonlinear-radial-in-label-fourier.mjs) is a positive sum of \(J^{-5/3}\) and \(J^{-1/3}\). The exact Sturm-to-Fourier low moment and the whole high spectral remainder remain present.

The [angular principal](2026-12-07-e68bc6c3-R557-nonlinear-principal-in-label-fourier.mjs) includes the potential and gamma costs proportional to \(J^{-1}\). Its entire conformal annulus sum has terms \(\min(A_i,B_iJ^{-5/3})\), followed by the full positive geometric remainder. For \(r\ge1\), \(\min(A,rB)\le r\min(A,B)\); the remainder also costs at most \(r\) times itself. Thus every term satisfies the displayed estimate with \(r=(J_0/J)^{5/3}\). The underlying principal/gamma inequalities apply on the stated range; neither the physical roots nor any actual label parameter is changed.

The stored directed Q160 full bounds at \(J_0\) give the following outward ceilings. These are coarse bounds intended for elimination of nonresonant mixed frequency blocks.

| \(J\) | South complete graph | North complete graph |
|---:|---:|---:|
| \(2^{24}\) | .102332317 | .331902383 |
| \(2^{23}\) | .324884855 | 1.053724384 |
| \(2^{22}\) | 1.031445119 | 3.345366389 |
| \(2^{21}\) | 3.274634132 | 10.620876249 |
| \(2^{20}\) | 10.396315331 | 33.719180261 |
| \(2^{19}\) | 33.006243786 | 107.051724435 |
| \(2^{18}\) | 104.788292214 | 339.868039965 |

The short calculation uses the existing complete receipt, without resampling the field or replaying its completed certificate:

~~~js
import {readFileSync} from 'node:fs';
import {I,div,mul,exp,log,scale,toFloat}
  from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const old=JSON.parse(readFileSync(
  './2026-12-07-e68bc6c3-R557-nonlinear-complete-frobenius-receipt.json','utf8'));
for(let k=18;k<=24;k++){
  const J=2**k, factor=exp(scale(log(div(I(2**24),I(J))),5,3));
  for(const row of old.rows.filter(x=>x.J===2**24))
    console.log(J,row.side,toFloat(mul(row.completeQ160.map(BigInt),factor))[1]);
}
~~~

No small-cut invertibility follows from this table alone. The wave row, finite complementary coordinates, and their two-way feedback still have to be combined in the same physical normalization.

# The polarized Gauss remainder on the two complete physical tests

Take the full R628 meridian and metric direction \((h,\gamma)\) at R607. The field includes its prescribed held pulse. Use the original unnormalized material tests \(q_1,q_3\), with their actual seven-shape coefficients on every interval. The calculation below allows \(q_\tau\) to jump at every internal node.

The complete unnormalized Gauss Taylor actions are smaller than \(1.647115\,10^{-11}\) and \(1.504338\,10^{-11}\). On dividing by the original test norm lower bounds 8.03818554 and 7.82275949, the bounds are **\(2.049113\,10^{-12}\)** and **\(1.923028\,10^{-12}\)**. The corresponding [previous calculations](2026-12-09-e68bc6c3-R628-directional-polar-response.md) gave \(2.313290\,10^{-12}\) and \(2.304520\,10^{-12}\). The twice-integrated volume term still determines the price. Both resulting upper bounds exceed the original unit-test source bounds \(2.596036\,10^{-18}\), \(2.607755\,10^{-18}\).

| Unnormalized contribution | \(q_1\) | \(q_3\) |
|---|---:|---:|
| Fixed-metric scalar volume | \(1.647033\,10^{-11}\) | \(1.504235\,10^{-11}\) |
| All interior radial-derivative jumps | \(5.580167\,10^{-17}\) | \(2.718023\,10^{-16}\) |
| Mixed scalar and metric | \(7.522672\,10^{-16}\) | \(7.513519\,10^{-16}\) |
| Metric self term | \(1.941911\,10^{-19}\) | \(2.046258\,10^{-19}\) |
| Original free normal sum | \(1.311593\,10^{-23}\) | \(2.995749\,10^{-24}\) |
| Further terms on both outer boundaries from integration by parts | \(3.409799\,10^{-31}\) | \(7.682020\,10^{-32}\) |
| Both complete polar rows | \(1.578909\,10^{-23}\) | \(3.318995\,10^{-24}\) |

## Fixed-metric terms at each point of the joint segment

Let \(v=v_A+t h\), \(g_t=e^{2t\gamma}g_A\) and use the covariant operations of \(g_t\) at this fixed \(t\). Put \(B=\nabla^2v-I,\ C_B=\operatorname{cof}B,\ G=\nabla v,\ b=\nabla h,\ T=h-G\cdot b,\ S=W^{-5/2},D=W^{-7/2}\). The density is \(FJ\,dA\) with \(F=\det B-KW,\ W=2v-|G|^2,\ J=W^{-3/2}\). For a scalar variation, \(\dot W=2T,\ \dot F=C_B:\nabla^2h-2KT,\ \dot J=-3ST\). Its weak derivative has body
\[
 -J C_B(b,\nabla q)-(2KJ+3F S)h q
\]
and boundary \(Jq(C_B b)\cdot n\). This follows from \(\nabla W=-2BG\) and \(\operatorname{div} C_B=-KG\) in dimension two. The boundary uses the physical surface measure. All angular integrals in this note also use the original factor \(1/(2\pi)\).

The terms of the second scalar derivative having a second derivative of \(h\) in the volume are
\[
 -J\operatorname{cof}(\nabla^2h)(b,\nabla q)-3S hq\, C_B:\nabla^2h .
\]
Use \(\operatorname{cof}(\nabla^2h)b=-\operatorname{div}(b^\perp\otimes b^\perp)\), obtained by differentiating \(b\otimes b-|b|^2I\). The first integral has interior density
\(-J\nabla^2q[b^\perp,b^\perp]-(b^\perp\cdot\nabla J)(b^\perp\cdot\nabla q)\).
Integrate the second term once. Its interior is
\[
 3S q C_B[b,b]+3S h C_B[b,\nabla q]
       +3h q (C_B\nabla S+S\operatorname{div} C_B)\cdot b .
\]
The remaining interior terms of the second derivative are \(3S T C_B[b,\nabla q]+(12KS+15FD)T hq\). Thus only first derivatives of \(h\) need be measured against the Hessian of the actual test. The uniform coefficients use \(|\nabla J|\le 3S\|B\||G|\), \(|\nabla S|\le5D\|B\||G|\), and \(|T|\le |h|+|G|\,|b|\). The orthonormal metric frame, \(dA=w_t^2d\tau\,d\theta\), and the full factor \(w_t\) in the cross term \(h\,|\nabla h|\) are retained in the calculation.

On an internal circle the full field and its first derivatives, the metric, \(q\), and \(q_\theta\) have common traces. The matching of the material gradient, including the amplitude anchor, is proved in [R628](../results/R628-the-complete-material-domain-of-the-actual-phase-bordered-response.md). The only remaining internal edge term has absolute integral bounded by \(Jw_t^{-2}|[q_\tau]|\,h_\theta^2\). At each outer cut add
\[
 \frac{J}{w_t^2}|h_\theta|\bigl(|h_\theta q_\tau|+|h_\tau q_\theta|\bigr)
       +3S|h q|\,\|C_B\|\sqrt{h_\tau^2+h_\theta^2}.
\]
The original free normal from the once-differentiated scalar form contributes in addition at most \((J\|\nabla^2h\|+3S|T|\,\|B\|)\sqrt{h_\tau^2+h_\theta^2}\,|q|\). Add the physical polar-primitive remainders, with their measured \(H^{1/2}\) traces for these same tests. The zero-height Cauchy lift is a separately priced change of the Gauss residual.

## Changing the metric

At each \(t\) use \(D_{vv}^2[h,h]+2D_{gv}^2[\gamma,h]+D_{gg}^2[\gamma,\gamma]\). For the mixed term differentiate the scalar weak derivative and its free normal with **only** the metric moving, holding \(v_t\) and \(h\) fixed. This uses \(\partial_g W=2\gamma|G|^2,\ \partial_g K=-2\gamma K-\gamma''/w_t^2\). The changes of the two diagonal entries of \(B\) are bounded by \(2|\gamma|(|B_{ii}|+1)+|\gamma'||G|/w_t\); the off-diagonal bound omits the 1. This gives the multipliers on \(\nabla h,\ h\) and the cut gradient in the reader. For \(D_{gg}^2\) differentiate the [raw metric column](2026-12-08-e68bc6c3-R608-analytic-physical-parameter-columns.md) at fixed \(v_t\), omitting the separate type difference. Both original boundary values of \(\gamma'\) vanish. The amplitudes \(\delta\eta,\delta\xi\), their true supports, the entire northern homothety and the dependence of \(W,K,w^2\) are priced. The frozen auxiliary column is affine. Integration in \(t\) costs \(1/2\) on the scalar and metric self terms, and 1 on the mixed bound.

## The signed test data and continuous response energy

The original angular heights at both endpoints and five interior coordinates determine the degree-six radial polynomial in each mode. In local coordinate \(x\in[-1,1]\) its first two shapes are \((1-x)/2,(1+x)/2\); its others are \((P_k-P_{k-2})/(2k-1)\), \(2\le k\le6\). For interval length \(l\) the endpoint derivatives are the signed values \((v_1-v_0+2\sum_{k=2}^6(\pm1)^{k-1}c_k)/l\). Subtract adjacent signed vectors before taking their angular Wiener sum. The computational radius on each coefficient includes \(2\,10^{-13}(|v_0|+|v_1|+2\sum |c_k|)/l\). The six volume estimates follow from the Legendre coefficient sums, \(|P_k|\le1\), \(|P'_k|\le k(k+1)/2\), and the exact angular factors \(3j\). In particular no second radial derivative is inferred from the three older integrated \(H^1\) readings.

For the continuous \(h\), on each cell the unknown vector \((h,h_\tau,h_\theta)\) obeys the actual R628 point bounds, and its total squared integral costs \(E^2\le(1.080154\,10^{-8})^2\). Use the positive row-sum bound of the symmetric three-by-three volume majorant against that energy. For \(f_i\ge0\) and upper bounds \(c_i\) on local energies, \(\sum f_i e_i\le t E^2+\sum(f_i-t)_+c_i\) for every \(t\ge0\). Intersect with the direct pointwise integral. For an endpoint of a cell, the trace of \(h_\theta\) in squared angular \(L^2\) costs at most \(1063+1/l\) times that cell's energy. Indeed for each \(n=3j\le1062\) the exact factor is \(n^2\coth(l\sqrt{1+n^2})/\sqrt{1+n^2}\), and \(\coth x\le1+1/x\). For each internal node take half the left and half the right trace bound, then allocate the energy just once. The direct endpoint angular bound supplies an independent price. The extra terms on the two physical cuts use the two measured full physical gradients there. Each estimate uses all 4,119 cells and all 4,118 interior interfaces.

Run 48257708052, job 148143439193, produced artifact 16261951320, ZIP SHA256 `137c214cbeab52eff75df40fbbe26fa29a568fd94d1a1bae669a32d45ac9f74c`. The actual pull at 2026-12-09 08:06:09.104681227 UTC reached `8f87a861480ec57fc7424648170a99e5e1c93d85` and checked the two unchanged instruction blobs. It verified the original wave mesh `83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff`, physical trial traces `7a79be04eac725c993d56b7f459c6248565dcc6e5306f30a65c758922519eaad`, and each of the eight interior manifests inside the previously retained signed archive. The JSON retains those eight member SHA256 values. The NPZ retains the six test bounds on every original cell, the signed-difference jump estimates, both cut traces and all 4,120 nodes. It uses the [same R628 field and coefficient file](2026-12-09-e68bc6c3-R628-complete-directional-gauss-remainder.md). [Two-wave calculation](r508_physical_material_integral/r628_darboux_null_test_pairings.py) · [Run](https://github.com/Rogerhu12/math-research-public/actions/runs/48257708052).

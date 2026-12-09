# R624: fourth jets and the two actual seams on the original physical root cores

Session Astra-exact-e68bc6c3-20261206; new computation on 2026-12-09.
This certificate supplies the previously missing derivatives for the **time-dependent** northern turning remainder. It uses the original R607 material field. It does not replace that field by the later R628 approximation, a new spline, a root-frozen field, or an angular truncation.

Both inward material cores of depth .0003 are covered by 114 common closed pieces and 256 closed angular cells per piece. There are no Hermite sleeves or held-pulse pieces in either core. Exactly one original added-quintic seam occurs at each end. Their full-potential jumps are less than \(1.215\,10^{-6}\) south and \(1.932\,10^{-6}\) north. In particular the derivative bounds below are piecewise bounds with the actual atoms recorded separately.

## 1. Original inputs, domain and reproducibility

The new [reader](r508_physical_material_integral/r624_original_root_fourth_jets.py), commit deeca77bd5b2562322ddc1cbc6bce3ef442284ed, blob fcb410a8789e1572302d8791a4bcf73718ad2638, does not solve a wave or recompute any original PDE. Its input identities are:

| Original input | Artifact / run | ZIP SHA256 |
|---|---|---|
| R607 complete bivariate perturbation jets and physical clock | 16189166166 / 48106058654 | c30eacd31a8603945b69d73cc048a2788c9237d9fad068b75ad942a0e09e3cf3 |
| Original R497 scalar jets | 16202371315 / 48135495290 | 9204297035022fa2034f8eec1ecfe1e096fe673d930fa06c4b13c27894d4134b |

The first ZIP is 3340992 bytes and contains actual-r607-bivariate-jets.npz with SHA256 d15767269365d312b06b2f8c374a9e2910b4649476f700a91b12fa644a9b8a59 and r607-wave-clock.json with SHA256 c6eb28248e8b582c2bbd546b21d5eede6c5f9ac228fc6a8135ea1b2e409ca599. The second is 10785717 bytes: jets.bin has SHA256 55b0b023c82f286b2f269be58ff1010c689c61a26b832fe22027914c588e2fe5 and meta.json has SHA256 ebe7a8d8814f1adc95234692ff399f2b63a17087a3a81579466c328a03388c5b. These are the original inputs, not just matching filenames.

The material root centers are \(4.671418214845624\) and \(6.230920331077978\), with allowances \(3\,10^{-13}\) and \(1.9\,10^{-12}\). The reader covers
\[
 [\tau_S-\delta_S,\tau_S+.0003+\delta_S],\qquad
 [\tau_N-.0003-\delta_N,\tau_N+\delta_N].
\]
It intersects the original scalar, physical-clock, P6, sleeve and added-quintic partitions, and also splits at the inflated .00002 subcores. Every common piece is checked against its original scalar cell and both original polynomial cells. Every piece is asserted to lie outside a Hermite sleeve and the held pulse. Thus the counts 69 south and 45 north include all physical pieces, not merely their centers. The .00002 summaries use seven pieces at each end and are nested closed enclosures.

The [successful run](https://github.com/Rogerhu12/math-research-public/actions/runs/48286110268), job 148241107201, produced artifact 16272888955, ZIP SHA256 98d5e28ee4c0871ed24adae0677897a67873d93b84783f5fe5ad19958f2c1182. Its r624-original-root-fourth-jets.json has SHA256 a91eec4183a97a34e90c58ab7620bf2f8ef4ad21e32657c443da575164b04e03 and contains every piece, bound and seam. The original two ZIPs were preserved byte for byte in artifact 16274223312, ZIP SHA256 fcbc5e8f216686ef5726bab573c31e71e134ef3aed68591a1a2de18e9b5b0650, 14111188 bytes, through 2026-12-16 10:56 UTC.

## 2. Fourth derivative on an unchanged original polynomial

Write the field as the original scalar height plus the original P6 perturbation, original added quintic and held pulse. The pulse is absent on these cores. On a regular P6 cell of length \(a\), the third radial derivative is a polynomial of degree at most three. Its original whole-cell enclosure \(E_3\), followed by Markov's inequality after scaling the cell to \([-1,1]\), gives
\[
 |h^{(4)}_{\rm P6}|\le 18 E_3/a.
\]
On an original added-quintic cell of length \(b\), the corresponding bound is \(8E_3/b\). The reader adds these two bounds using outward Ball arithmetic and the inherited inflation \(1.0000001\). It does not infer a fourth derivative from sampled slopes. The other mixed jets of total order at most four already belong to the original bivariate jet envelope.

The original R497 acceleration is the original quintic Hermite \(C^2\) function, so its integrated height is \(C^4\). Its scalar fourth derivative is evaluated directly by the existing scalar/Taylor machinery. The polynomial estimate above is used only for the perturbation whose original fourth radial jet was not previously charged.

Let \(p=v_\tau\), \(a=v_\theta\), \(q=u_\tau\), \(w_\tau=uw\), and
\[
 S=(v_{\tau\tau}-up)/w^2-1,\quad
 C=(v_{\theta\theta}+up)/w^2-1,\quad
 M=(v_{\tau\theta}-ua)/w^2,
\]
\[
 W=2v-(p^2+a^2)/w^2,\quad F=CS-M^2+qW/w^2,\quad
 c=-M/C,\quad D_0=\partial_\tau+c\partial_\theta.
\]
The already proved physical intersections \(W\in(.6299,7.28)\), \(C\in(-20,-.3859)\) are retained. Put
\[
 H=uS/C+pF/(CW),\qquad a_0=-p/(Ww^2).
\]
The reader forms second Taylor jets in the three straight directions \(\tau,\theta,\tau+\theta\). Since Taylor coefficient two is half of the second derivative, the mixed derivative is recovered as
\[
 H_{\tau\theta}=[H]_{2,\tau+\theta}-[H]_{2,\tau}-[H]_{2,\theta}.
\]
It then uses the **varying** physical drift:
\[
 \partial_\theta D_0H=H_{\tau\theta}+cH_{\theta\theta}+c_\theta H_\theta,
\]
\[
 D_0^2H=H_{\tau\tau}+2cH_{\tau\theta}+c^2H_{\theta\theta}
              +(c_\tau+cc_\theta)H_\theta.
\]
The last acceleration term is present. The pure-third numerator is \(B_3=a_0h_3\), where \(h_3\) is the original perturbation's third radial derivative, and
\[
 D_0B_3=(D_0a_0)h_3+a_0(h_4+ch_{3\theta}).
\]
This is a numerator bound; it is not a bound on \(B_3/(q r_+r_-)\) without its denominators.

## 3. Closed physical bounds

All entries are absolute upper bounds, rounded outward from the directed output. The two larger cores contain the smaller ones. The entries for derivatives apply on each original smooth piece; Section 4 supplies every intervening atom.

| Quantity | South .00002 | South .0003 | North .00002 | North .0003 |
|---|---:|---:|---:|---:|
| \(H\) | .042855857 | .042855857 | .036717406 | .036717406 |
| \(D_0H\) | 5.811746250 | 5.815546668 | 1.828291861 | 1.828291861 |
| \(\partial_\theta D_0H\) | 207.913824681 | 207.913824681 | 10.584591932 | 10.615454518 |
| \(D_0^2H\) | 231.549571859 | 231.549571859 | 72.799321054 | 72.914599992 |
| \(c\) | .468914297 | .468979528 | .248886353 | .248920892 |
| \(D_0c\) | .785518387 | .794294029 | .138749002 | .138749002 |
| \(a_0\) | 1.898481807 | 1.898481807 | .728047272 | .728047272 |
| \(D_0a_0\) | 1.799152833 | 1.856029844 | .669061172 | .671072355 |
| \(B_3\) | 6.087281275e-7 | 6.191065923e-7 | 7.760175626e-7 | 1.533659181e-6 |
| \(D_0B_3\) | .012798639 | .013014567 | .016101808 | .031862285 |
| coefficient from \([h_3]\) to \([D_0H]\) | 1.980720637 | 1.980720637 | .424474077 | .424474077 |
| \(h_3\) | 3.206394317e-7 | 3.261401929e-7 | 1.065888978e-6 | 2.106780183e-6 |
| \(h_{3\theta}\) | 4.499218571e-5 | 4.575129075e-5 | .000112461905 | .000256104892 |
| \(h_4\) | .006739682 | .006854098 | .022114565 | .043765102 |

These real enclosures supply new material derivatives. They do not assert a complex fourth-jet enclosure or an analytic extension across a material seam.

## 4. The complete seam list and exact jump coefficients

There are no P6 sleeve joins in the covered core, and the base scalar height is \(C^4\). The only possible third radial jumps are therefore at the following two original added-quintic knots:

| End | Original knot | Material coordinate | Distance from stated root center |
|---|---:|---:|---:|
| South | 6799 | 4.671538461538462 | .000120246692838, with root allowance \(3\,10^{-13}\) |
| North | 10854 | 6.230769230769231 | .000151100308747, with root allowance \(1.9\,10^{-12}\) |

For either seam, continuity of the radial derivatives through order two as angular functions makes every third derivative containing at least one angular differentiation continuous. The only third-jet atom is \([v_{\tau\tau\tau}]=[h_3]\). Differentiating the displayed formula for \(H\) with respect to \(v_{\tau\tau}\) gives exactly
\[
 [D_0H]=\frac1{w^2}\left(\frac uC+\frac pW\right)[h_3].
\]
The full material numerator has the previously isolated pure-third contribution \(B_3=-ph_3/(Ww^2)\). Hence
\[
 [B_{\rm all}]=a_0[h_3],\qquad [B_{\rm reg}]=0.
\]
The orientation of inward time can reverse the signed jump, but does not change these absolute bounds.

| Jump magnitude | South | North |
|---|---:|---:|
| \([h_3]\) | 6.398810618e-7 | 2.653100128e-6 |
| \([h_{3\theta}]\) | 8.830358516e-5 | .000366127817 |
| \([D_0H]\) | 1.267304476e-6 | 1.125839320e-6 |
| \([B_{\rm all}]\) | 1.214673061e-6 | 1.931361102e-6 |

The reader obtains each \([h_3]\) by adding the original one-sided quintic enclosures at that exact knot. It then applies the physical coefficient on the adjacent closed pieces. No distributional fourth derivative is discarded: the piecewise fourth derivatives and these third-jet atoms are distinct parts of the same field.

For example, a constant jump \(j\) at inward distance \(t_k\) contributes at most \(2|j|(\sqrt T-\sqrt{t_k})\) to a \(t^{-1/2}\)-weighted primitive ending at \(T\), rather than being charged over the whole core. A subsequent optical change of variables must still use the same actual seam graph.

## 5. The true metric fourth derivative

The same run evaluates the original directed metric model through generateAlignedCaps in [R549](2026-12-07-e68bc6c3-R549-projected-finite-part.mjs), with eta \(8.449\,10^{-13}\) and the two root allowances above. This is the original R487 Q160 algebra at Taylor order eight. For every retained cumulative row, kap[3]+deltaKap[3] encloses \(q^{(4)}/4!\), including the parameter and moving-root corrections. Multiplication by 24 is performed in directed Q160 arithmetic.

There are 61 cumulative rows per end through depth .0003. Their hulls give
\[
 \sup_S|q^{(4)}|<12012.786003,\qquad
 \sup_N|q^{(4)}|<3.284294\,10^{-47}.
\]
The raw rows, root boxes and options are in r624-original-metric-fourth.json in the same output artifact. The producing R487 model blob is 295ef390557a4d7339524db82c93c69926b8fbc9; the R549 model blob is 73f1cbb219d36b6f552184e65b1f90dec0d5b9a9. The northern bound is obtained from the exact directed model, not from an assumption that a small third derivative forces the fourth derivative to be zero.

For \(q(t)=t\mu(t)\), the exact divided-difference identity
\[
 \mu^{(3)}(t)=\int_0^1 v^3 q^{(4)}(tv)\,dv
\]
therefore gives \(|\mu^{(3)}|\le\sup|q^{(4)}|/4\), including the root limit.

## 6. Execution and the next use of the certificate

The first reader run 48284956935 completed its actual pull but failed before the scientific reader while downloading an original artifact. The cause was forwarding the GitHub Authorization header to a redirected signed download URL. Workflow commit 630137751917e79c429c0b5bdc0a2131e32c9098 separates the authenticated API request from the HTTPS signed download and retries transient failures. It changes no scientific source or original input.

On the successful run, the real partial checkout and git pull --rebase completed at **2026-12-09 10:55:43.758898 UTC**, HEAD **7025b96e613bc58dc1bcf78334318237a430a138**. Root personally read both rule receipts immediately: root README blob b9484a599d60e395cafa7258690df32bca330fc2 and topic README blob 7e2b93d66ee7dc61b0962cd6f2545dceb01daf12 were unchanged. The reader blob was checked before execution. All download, scientific, directed-metric and preservation steps succeeded.

The bounds now allow the signed second-moment formula in [R617](2026-12-09-e68bc6c3-R617-signed-turning-density.md) to be compared to its full root value while retaining \(D_0^2H\), the actual \(\mu^{(3)}\), \(D_0B_3\) and the two seams. They are additional inputs to the remaining time, density and foot estimates after the [complete two-temporal root reference](2026-12-09-e68bc6c3-R624-complete-two-temporal-root-reference.md) and [true label and sine charge](2026-12-09-e68bc6c3-R624-true-northern-label-and-sine-charge.md). This certificate alone does not close the full first insertion, later histories, the nonlinear zero, or the topic's geometric completion criteria.

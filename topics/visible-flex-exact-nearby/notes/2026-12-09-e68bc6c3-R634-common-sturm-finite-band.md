# A common Sturm partition for a finite label band and the full exterior radial column

At the same R607 field, metric, turning circles and R609 labels, the northern **complete scalar radial summand** of the R616 cap satisfies the following two-sided bounds. The label input may be any subspace supported in \(1\le |j|\le L\), and the output contains every \(|j|\ge J\). All intermediate Sturm orders, including its zero channel, are included.

| Exterior label cut \(J\) | Finite input label bound \(L\) | Norm of the radial block, either orientation |
|---:|---:|---:|
| 60000 | 36000 | <.161765 |
| 64000 | 36000 | <.026907 |
| 64000 | 40000 | <.221695 |
| 65536 | 45000 | <1.218333 |

These are actual operator bounds, not a comparison of independently optimized whole-cap norms. They apply in particular to the input bands \(35000\le |j|<36000\) used in the new physical propagation estimates. This note changes only the scalar radial term. The complete positive-form, exact moment, angular remainder and conformal-principal terms remain in the full cap. The label mean is outside the finite input projection above and keeps its separate original bound. No inverse for the remaining 79939-coordinate system or nonlinear existence statement follows from this table alone.

[Directed source](2026-12-09-e68bc6c3-R634-common-sturm-finite-band.mjs) evaluates a new high-order adjoint column against the same finite spectral partition as the exterior column. It uses the already proved [R578 full radial continuation](../results/R578-cell-averaged-complete-radial-impedance-and-parameter-boxes.md), [actual R607 angular operator and labels](2026-12-08-e68bc6c3-R607-angular-and-radial-columns.md), and [R616 real jets](2026-12-08-e68bc6c3-R616-real-curvature-and-subcollar-prices.md). The older [common-spectrum head consumer](2026-12-08-e68bc6c3-R616-sturm-to-material-and-label-heads.mjs) supplied the full-spectrum decomposition; its second-order adjoint head is replaced here by a new calculation through the sixteenth operator power. There is no new meridian, wave or Poisson solve.

## The exact two adjoint changes of variable

Write \(X\) for the normalized actual label and \(x=\psi(X)\) for normalized curvature angle. Both circle measures are normalized Lebesgue measures. Set
\[
 T f=(\psi')^{5/6}f\circ\psi,\qquad
 \chi=\psi^{-1}.
\]
The Jacobian in the adjoint is essential:
\[
 T^*g=(\chi')^{1/6}g\circ\chi .
 \tag{1}
\]
The two maps and their derivatives are those of the same actual R609 conjugacy. On the northern real circle use
\[
 (m,M,B,C)=(.9015611125,1.139416560,3.363889,5581.584),
\]
with \(m\le\psi'\le M,\ |\psi''|\le B,\ |\psi'''|\le C\). The source also defines the corresponding southern parameters from the same proof. Every higher derivative comes from the R607 relative Taylor majorant, with the improved old real jet triple in the R616 consumer; its common current strip remains .0004869. The source retains the positive-series composition and its independent Cauchy upper bound at every order. It does not use the old wider label strip for the new field.

Let \(\Psi_n\) bound \(|\psi^{(n)}|\). Define positive inverse-jet bounds by
\[
 C_1=m^{-1},\qquad
 C_n=m^{-1}\sum_{k=2}^n\Psi_k
 B_{n,k}(C_1,\ldots,C_{n-k+1}),\quad n\ge2.
 \tag{2}
\]
Here \(B_{n,k}\) is the partial exponential Bell polynomial. Differentiating \(\psi\circ\chi=\mathrm{id}\), moving its \(k=1\) term to the other side, and taking absolute values proves (2) by induction. The calculation retains derivatives through \(C_{33}\); thirty-two derivatives of the amplitude in (1) require that last derivative of \(\chi\).

For the differentiated amplitude in (1), include the \(L^2\) change of measure before bounding it. With \(b=1/6\), the amplitude constants are
\[
 A_0=M^{1/3},\qquad
 A_n=\sum_{k=1}^n |(b)_k|\,M^{k+1/3}
 B_{n,k}(C_2,\ldots,C_{n-k+2}).
 \tag{3}
\]
Indeed the amplitude and Jacobian powers are
\((\chi')^{1/6-k}(\chi')^{-1/2}
=(\chi')^{-k-1/3}\le M^{k+1/3}\).
There is no replacement of the adjoint by the original pullback.

The product and composition rules give
\[
 \|\partial_x^nT^*g\|_2\le
 \sum_{\ell=0}^n A_{n,\ell}\|\partial_X^\ell g\|_2,
\]
where \(A_{n,0}=A_n\) and
\[
 A_{n,\ell}=\sum_{k=\ell}^n{n\choose k}
 A_{n-k}B_{k,\ell}(C_1,\ldots),\qquad \ell\ge1.
 \tag{4}
\]
In this normalization \(D=|\partial_X|\), with the constant label mode treated separately. If \(g=D^{1/6}f\) and \(f\) has label support \(1\le|j|\le L\), then
\[
 \|\partial_X^\ell g\|_2\le L^{\ell+1/6}\|f\|_2 .
 \tag{5}
\]
This also bounds any finite band contained in that range. It does not identify label order with a Sturm order.

## A complete high-Sturm bound for the finite input

Use the actual normalized curvature operator
\[
 H=-9\partial_x^2+V,\qquad
 \mathcal A=1+(H+v)/9=-\partial_x^2+W,\quad
 W=1+(V+v)/9 ,
\]
where \(|V|\le v=1.295724\) north. Its derivative bounds are the full real/complex bounds in the R607 proof: the Cauchy and three-lines estimates for \(V\) and \(V_x\) are minimized over the original 64 subradii. All terms through \(W^{(30)}\) are retained.

The min-max indices are the original periodic Sturm frequency groups, including both members of each nonzero group. For a group indexed by \(j\),
\[
 1+j^2\le\mathcal A_j\le1+j^2+2v/9 .
 \tag{6}
\]
The zero Sturm group remains present. No single eigenvalue rank is silently substituted for this double frequency indexing.

For \(\|f\|_2\le1\), initialize \(F_{0,n}\) with (4)–(5) and use
\[
 F_{r+1,n}=F_{r,n+2}
       +\sum_{\ell=0}^n{n\choose\ell}W_\ell F_{r,n-\ell},
 \qquad 2r+n\le32.
 \tag{7}
\]
The identity \(\mathcal A u=-u''+Wu\) and the ordinary product rule show
\(\|\partial_x^n\mathcal A^rT^*D^{1/6}f\|_2\le F_{r,n}\).
For every entire spectral interval with lower frequency \(k\), and also for its infinite continuation,
\[
 \|E_{\ge k}T^*D^{1/6}\Pi_{[1,L]}\|
 \le B_L(k):=\min_{0\le r\le16}
 {F_{r,0}\over(1+k^2)^r}.
 \tag{8}
\]
All powers in (7) refer to the same operator \(\mathcal A\). The inverse-jet bounds are for the same \(\chi\). In particular the estimates do not multiply spectra from two unrelated Sturm bases.

## Common finite intervals and the full infinite tail

The finite partition has the endpoints
\[
 0,1,2,8,32,128,512,1024,2048,4096,8192,12288,16384,
\]
followed by every multiple of 1024 from 17408 through \(K=65536\). Its sixty intervals cover all lower frequency groups, not just selected test orders. On each \([k,b)\) the radial spectral parameter lies between the nonnegative lower endpoint from
\[
 \lambda^3\ge(9k^2-v)/q_{\max}^2
\]
and the upper endpoint from
\[
 \lambda^3\le(9b^2+v)/q_{\min}^2 .
\]
For the first two groups the source uses lower endpoint zero. The maximum of the complete R578/R557 band enclosures, intersected with the applicable whole continuation bounds, gives \(r_{k,b}\ge\sup|R_0|\) on that interval. Both signs of the scalar remainder are retained by its absolute spectral weight.

For the exterior column
\[
 \Pi_{\ge J}D^{1/6}T E_{[k,b)}|R_0|^{1/2},
\]
the original differentiated pullback and actual potential recurrence are evaluated through order 32. In the notation of the previous column proof each candidate is
\[
 J^{1/6-n}\sum_{\ell=0}^n C_{n,\ell}D_{\ell,0},
 \qquad 1\le n\le32 .
\]
The source also retains the complete fractional column candidate. Let \(H_J(k,b)\) be the minimum of the resulting **squared** upper bounds. Equations (8) and the scalar spectral bound give the squared opposite column \(r_{k,b}B_L(k)^2\). Their product uses this same interval:
\[
 \|\Pi_{\ge J} E_{\rm rad}\Pi_{[1,L]}\|
 \le Q_e\sum_{[k,b)}
 \sqrt{H_J(k,b)\,r_{k,b}B_L(k)^2}
       +\text{the infinite-tail price}.
 \tag{9}
\]
Here the physical Frobenius factor is paid once, with
\(Q_e\le(q_{\max}/3)^{2/3}/d_e\);
north uses \(q_{\max}=.921,\ d_e=.939\).
All other components of the complete cap are outside (9).

At \(K=65536\) use the original complete scaled continuation. The checked gate \(\lambda_K A\ge2\), with \(\lambda_K=2K^{2/3}\), gives
\[
 |R_{0,j}|\le t_K(K/j)^{2/3}\quad (j\ge K).
 \tag{10}
\]
It is a statement about the complete continuation envelope, not an assumption that a lookup table or the actual signed remainder is monotone.

Put
\[
 T_0=M^{1/3},\quad T_1=M^{4/3},\quad
 a_1={5B\over6m^{2/3}},\quad
 s_1=T_1+{a_1\over\sqrt{1+K^2}},\quad
 s_*=\sqrt{s_1^2+T_0^2/(1+K^2)},\quad
 A_K=1+K^2+2v/9 .
\]
The two existing fractional bounds for the squared exterior tail column are
\[
 t_K T_0^{5/3}s_*^{1/3}A_K^{1/6},\qquad
 J^{-1/3}t_KT_0^{4/3}s_1^{2/3}A_K^{1/3}.
 \tag{11}
\]
They follow from the full \(L^2,H^1\) pullback, interpolation at \(1/6,1/3\), and (10); \(j^{-2/3}(1+j^2+2v/9)^s\) is nonincreasing for these two exponents. The opposite tail column has squared bound \(t_KB_L(K)^2\). Multiply the smaller candidate in (11) by this opposite bound, take its square root, and pay \(Q_e\) once. This is the final term of (9), without an upper Sturm cutoff.

The resulting tail costs for the four rows in order are below
\(7.747643\,10^{-6},7.747643\,10^{-6},
7.288396\,10^{-5},.001206375\).
The scalar radial operator is selfadjoint in its actual conjugated normalization. Taking adjoints therefore gives the same four estimates for the opposite orientation.

## Directed arithmetic and reviewable receipt

The source keeps the original Q160 algebra unchanged. For the new very large numerator/denominator pairs it evaluates the quotient directly. If \(a,b\) are nonnegative interval endpoints in units \(2^{-160}\), \(b_->0\), the enclosed quotient is
\[
 \left[
 \left\lfloor {2^{160}a_-\over b_+}\right\rfloor,\ 
 \left\lceil {2^{160}a_+\over b_-}\right\rceil
 \right].
\]
This prevents a tiny reciprocal from first rounding to one absolute unit and then being multiplied by a huge high-order moment. The earlier reciprocal implementation remained conservative but gave useless high-order candidates. The direct quotient is used in (8) and in the normalized exterior derivative sums. Every other arithmetic operation remains directed.

The independently evaluated upper values are
.16176488736245198, .02690622094333853,
.2216944326304016 and 1.2183321559463731.
Their Q160 upper integers are, respectively:

| Row | Integer upper endpoint, in units \(2^{-160}\) |
|---:|---|
| 1 | 236419647742872612894314380363327520356706514808 |
| 2 | 39323485963076290157994728327783117498257623734 |
| 3 | 324006776276477416830180181485315950706977611355 |
| 4 | 1780594440728513006958585095618948777307613293389 |

The consumer emits every one of the sixty intervals, both selected derivative orders, its directed radial envelope, and the infinite-tail interval. It pins seven source/proof blobs, including the unchanged scalar bands and the real-jet statement. The independent adjoint review checked the Jacobian, derivative 33, periodic Sturm grouping, common operator powers, and the complete scaled tail. The original all-cap matrix and its low/control/phase rows still require the other four cap terms and their same-field reassembly.

## Actual execution

The new calculation ran successfully in [run 48350336405](https://github.com/Rogerhu12/math-research-public/actions/runs/48350336405), job 148468799167, from workflow commit `d559ed598ccf60eab1712a4ac500e70d4a168ef8`. All four upper integers above matched the independent evaluation exactly. Every row had sixty contiguous finite intervals from zero through 65536 and one complete tail starting there.

The actual pull at 2026-12-09 16:32:41.666929 UTC returned `d559ed598ccf60eab1712a4ac500e70d4a168ef8`. The root and topic README blobs were `b9484a599d60e395cafa7258690df32bca330fc2` and `7e2b93d66ee7dc61b0962cd6f2545dceb01daf12`; both matched the previously read rules.

Artifact **16307431886**, `r634-common-sturm-48350336405`, expires 2026-12-16 16:32 UTC. Its ZIP SHA256 is `61b2d654b712dffd124cbb69190f9b8b6fcead2dfcbf1f18a22546187dac3c87`. The 4-row full spectral record `common-sturm-columns.json` has SHA256 `e9e9e494868e01d31755da9ba9b981785c3bc38e907e279a6649f4ef7d65716c`; the executed source has SHA256 `9b0840e5d4a840673e6c690ed74654fbcbd8004f4995998dda2a3bc565a9bd90` and Git blob `60a33876144be30a3856d60cca05513b8d8937b4`. All pinned sources and the execution receipt are included.

The same job read the completed physical mother artifact **16305342573** from run 48346825216. It verified the original full 46 cap rows with all five terms, the 64 ordered three-reaction rectangles, and the 64 scalar boxes against their original payload hashes. It did not rerun their producers. The copied cap row summary has SHA256 `0fb32616ccb1ff373febdc083df3556f185f25c5ff5ca98329a756392a894718`; the exact ordered material summary has SHA256 `aeecf2327c981082e8590297fdb498445d491c6b8796d3c1514ecc0f3fc6d6a2`. They retain the other four cap terms for the subsequent complete matching comparison.

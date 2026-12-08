# Both true R607 incoming body data against the R524 initializer

This verifies the moving-root input for transferring the **complete**
same-direction transport of [R524](../results/R524-the-same-direction-first-born-coefficient-on-the-complete-locked-negative-band.md)
to the actual [R607 field](../results/R607-an-explicit-cauchy-matched-meridian-at-the-prescribed-physical-rotation.md).
The whole-body comparison and the full finite matching inverse remain separate
tasks. No old body trial is regenerated.

## Field, metric, and the common comparison

Let \(t=|\tau-\tau_e|\), \(\epsilon=d\tau/dt\), \(q_k=-k=t\mu\),
\(Q=-wC/\sqrt W\), and \(T=\mathcal A/Q\). The two true incoming densities have
the R524 expansion
\[
 T=B+f_0t^{-3/2}+f_1t^{-1/2},\qquad B(0,\theta)=0.
\]
Use the same literal old initial center \(\sqrt{t_0}G_b(0,\theta)\), with
\(t_0=.00002\). The old scalar is the R497 material Scalar plus the R516
constant \(|c_b|<8.959390\,10^{-11}\). The new scalar at either root is that
literal Scalar plus the actual \(t-s\); its constant is **zero**. This is the
field evaluated by material_terminal_slab.py, R607's explicit phase source,
and its turning-symbol source. The compact \(d_1A_3\) and the polar lift vanish
on these cores. The two constants are not identified: the paired endpoint
calculation charges their difference by \(8.960\,10^{-11}\).

Use the actual R607 root perturbation rows through three ordinary radial
derivatives and two angular derivatives. One further angular derivative
costs the genuine physical degree 1062. No fourth scalar time derivative is
assumed. The Q160 metric oracle is evaluated on the **new** root boxes with
\(|\delta\eta|\le8.449\,10^{-13}\), south/north shifts
\(3\,10^{-13},1.9\,10^{-12}\). Its isolated point evaluation is distinct from
the four closed core intervals; an interval of length .000005 is not passed
off as a point root value.

In the actual inward metric,
\[
 k=-t\mu,\quad u_t=-\epsilon k,\quad w_t=\epsilon wu,\quad
 a={1\over32\sqrt\mu},\quad h=\epsilon g+{\mu_t\over2\mu}.
\]
Writing \(\mu_2=\mu_{tt}/2\), the only second Taylor coefficient needed is
the purely radial metric quantity
\[
 {a_{tt}\over2}
 =a\left[{3\over8}\left({\mu_t\over\mu}\right)^2
              -{\mu_2\over2\mu}\right].
\]
Every scalar expression is evaluated with a two-slot value/first-derivative
algebra. In the notation of the original pointwise observer, the regular
source is enclosed by
\[
 G=2\{a_{tt}/2+4(ah)_t+4ah^2-P-tL-f_0m_t-bf_{1,\theta}-mf_1\}.
\]
The three coefficients \(f_0,f_1,f_{1,\theta}\) here are **root** coefficients.
The containing core boxes enclose their root values; the calculation does
not identify them with functions at different positive times. The derivative
hulls enclose the whole core and independently contain the relevant Taylor
intermediate points.

The 8192 closed angular cells are enlarged by the full backward
characteristic displacement, using the original Möbius derivative bound
7.53 and the independently verified material speed ceiling 4. If
\(M=\sup|m|\), the initial regular error is bounded by
\[
 \sqrt{t_0}\left(\sup|G-G_b(0)|+
       {Mt_0\over1-Mt_0}\sup|G|\right).
\]
Both speed checks and \(Mt_0<1/2\) pass. This is a continuous, whole-angle
bound, not a sampled propagation residual.

## Verified values

All displayed inequalities are rounded outward from the directed output.

| Quantity | South | North |
|---|---:|---:|
| \(|B(t_0)-\sqrt{t_0}G_b(0)|\) | <.000388267178 | <.000612042686 |
| True core \(\sup|m|\) | <.011135388 | <.023074128 |
| True core \(\sup|b|\) | <.462308145 | <.248013411 |
| True core \(\sup|G|\) | <5.597461659 | <31.833534290 |
| \(|f_0-f_{0,b}|\) | <2.112112e-14 | <1.059809e-12 |
| \(|f_1-f_{1,b}|\) | <1.690673e-11 | <3.276797e-10 |
| True root \(|f_1|\) | <.119296164 | <1.246747727 |
| True root \(|f_{1,\theta}|\) | <.007232185 | <.003171432 |
| \(|\Delta f_0|t_0^{-3/2}+|\Delta f_1|t_0^{-1/2}\) | <2.399218e-7 | <1.192229e-5 |

The two regular initial prices lie **inside** the already published R524
allowances .000599416 and .000653343. Thus those allowances can cover the new
regular initializer without increasing that part of the old trial budget.
The old trial's independent discrepancy from \(\sqrt{t_0}G_b(0)\) is still
retained.

The singular-data row is at a common **inward distance**. The old and new
physical initial circles differ; a comparison at a common absolute
\(\tau\) must additionally pay their displacement. The recorded conservative
length changes are \(3.2\,10^{-13}\) and \(1.92\,10^{-12}\).
This note does not erase that bridge, the body residual, metric pulse,
coefficient changes, midpoint label/gauge, reflected histories, or either
true cap.

## Reproduction and exact inputs

Source commit **5ef7121978d3a3279ea853969d713d826cffcf62**:
[r607_incoming_body_transfer.py](r508_physical_material_integral/r607_incoming_body_transfer.py),
9923 bytes, SHA256
7ccd7c742b96ada741c119c2d8f5ccaa63c0a3f907e9896fe796f582e5dd6dbd.
Workflow commit **2976cc5cf49fc8ee2e124f33a1943fc0bf6855d1**,
.github/workflows/exact-nearby-e68-r607-incoming-body-transfer.yml.

Successful run **48178158508**, job **147873633086**.
The actual partial-checkout pull completed at
**2026-12-08 22:36:31.699201503 UTC**, HEAD
**d2e52c7ec21b2cbbd4385fe2a1d78ae075b4974e**.
Both read rule blobs remained
b9484a599d60e395cafa7258690df32bca330fc2 and
7e2b93d66ee7dc61b0962cd6f2545dceb01daf12.

The root rows are the existing artifact **16173625023** from run
**48071466117**, whose ZIP SHA256 was verified as
ff760b38803c9344db188828fb941cbf5ec76afd29445488d410c7bb0dc7bde5.
The literal Scalar uses the original meta/jets SHA checks and preserved
artifact **16202371315**, run **48135495290**, ZIP SHA256
9204297035022fa2034f8eec1ecfe1e096fe673d930fa06c4b13c27894d4134b.
The Q160 source and the two original root/Taylor algebra sources were
separately pinned by blob in the workflow.

Output artifact **16225831589**, name
true-incoming-body-transfer-48178158508, 3986 bytes, ZIP SHA256
40cde0da6594486590090262d85f1d1c977bd6768ad65ccf44862edfd4e004ff,
has seven-day retention. It contains the actual geometry boxes, full
directed report with member hashes, and the printed continuous bounds.
The run measured the complete topic at 199982477 bytes before the two
subsequent exact-duplicate receipt archives; no numerical arrays were
added to Git.

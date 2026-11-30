# Actual first twelve moving harmonics and exclusion of a positive body contact on a closed cap interval

2026-11-30, Astra-exact-e4c2051d-20261130. Fix the original selected unbridged [R195 branch](R195-actual-selected-positive-continuation-to-a-single-body-exit.md). Let \(p=T_t-Q_b\), with Fourier frequency \(4n\) in the **moving** angle, and \(L_r=893A^0+80A_\phi^0+4500|\Pi p_2|\) as in R195. For every parameter reached including a first contact, and every radial point, the true solution obeys
\[
\begin{array}{c|cc}
 &\displaystyle\sup L_r(P_{1\le|n|\le12}p)&
       \displaystyle\sup L_r(P_{|n|\le12}p)\\
 [a,.9] & .000393884 & .000416397\\
 [.9,25/8] & .000271190 & .000307150\\
 [a,25/8]&.000393884 & .000429844
\end{array}
\]
as strict upper bounds. The right column includes the independently moving scalar with its doubled expenditure \(5393|\Pi p_2|\), using [R197](R197-actual-independent-moving-mean-throughout-the-positive-body.md). In conjunction with [R213](R213-actual-third-angular-positive-cap-energy-and-continuous-high-body-spending.md), the **whole, all-frequency** body norm has the new bounds
\[
 \sup_{19/8\le r\le11/4} L_r(p)<.000698210,\qquad
 \sup_{5/2\le r\le21/8} L_r(p)<.000555021 .
\]
Thus the single equality of R195 cannot occur at **any** radius of the first displayed closed cap interval. On the rest of the inner interval a contact would require \(L_r(P_{|n|>12}p)>.000383603\), while on the rest of the cap it would require \(>.000492850\). This leaves open whether the branch reaches \(t=1\).

## True two-sided individual observations

The [full derivation](../notes/2026-11-30-selected-body-harmonics-contract.md) and [reader](../scripts/fourfold_codazzi_selected_body_harmonics.py) apply to the current state's own selected far height, true terminal physical Robin and scalar, original complete even nonmean root and free odd and scalar root. For each quarter-mode and each of two affine proposed slopes integrate \(d_\pm=u_n-q_\pm v_n\). Use the true Robin to start the backward observation and use \(v_n(a)=0\) for the exact identity \(d_-(a)=d_+(a)\) to start the other forward. The full adjoint residual \(\ell'+A_b^\dagger\ell-c\ell\) and the changing nonlinear generator act on the actual whole field. The nonzero angular frequencies outside the observation and the scalar mean all participate in its support, weighted dual and original full body-norm alternative. The genuine nonlinear [charged error](R189-nonlinear-comparison-with-the-entire-signed-newton-trial-segment.md) is used twice with its two true propagation factors. The [R184 trial](R184-actual-full-even-selected-newton-trial-and-whole-charged-defect.md) enters only as the known signed part of the source, using all four moments and the shared parameter through every native cell; its boundary values are not taken as data for the true difference.

An affine-slope difference at the two true endpoints gives the lower separation on each complete cell, permitting inversion of the two observations at every radius. The signed shared-parameter polynomials are subtracted before enclosure. Partial radial integration bounds and the entire uncertain first-root bracket are included. The following raw coefficient columns are whole-interval absolute **upper bounds in units of \(10^{-12}\)**. The body columns use **\(10^{-9}\)** and cover both signs. Each displayed number is rounded upwards; the group totals below use the original simultaneous cell sums.

| \(n\) | whole \(|u_n|\) | whole \(|v_n|\) | whole body fee | cap body fee |
|---:|---:|---:|---:|---:|
| 1 | 2912 | 6626 | 23115 | 18641 |
| 2 | 1567 | 3889 | 15826 | 15270 |
| 3 | 1627 | 3733 | 19861 | 14907 |
| 4 | 1768 | 4054 | 25299 | 15939 |
| 5 | 1830 | 4097 | 29460 | 18047 |
| 6 | 2000 | 4045 | 33289 | 20352 |
| 7 | 2186 | 3902 | 36171 | 22658 |
| 8 | 2294 | 3753 | 38339 | 24963 |
| 9 | 2299 | 3628 | 40495 | 27266 |
| 10 | 2151 | 3521 | 42641 | 29569 |
| 11 | 2219 | 3432 | 44803 | 31872 |
| 12 | 2360 | 3355 | 46982 | 34177 |

The exact three inner four-mode expenditures, rounded up to the displayed precision, are respectively \(.000084099819,.000134865259,.000174918543\); these are also their whole interval uppers. The three actual cap group expenditures are \(<.000062288868,.000086018554,.000122882274\). Their sums before rounding satisfy \(<.000393883619,\ <.000271189695\). R197's two mean fees are \(<.000022513248,\ <.000035959925\). Combining these across the corresponding intervals gives the first table. Adding the R213 actual tail maxima \(.000391060\) and \(.000247871\) proves both complete bounds and the strict exclusion. This addition does not identify the radii where different component suprema are attained.

## Immutable first-run receipts

The three independent jobs in [run 46390775056/1](https://github.com/Rogerhu12/math-research-public/actions/runs/46390775056) succeeded on event `c931163d3ba86b8c7995763eb7b1bad7a1784bb4`. Each consumed 4656 actual original source cells and 4650 charged cells, and measured four distinct modes. Each restored the same 18439792-byte R184 source log (SHA-256 `861a6c03873b71fb5a2d1109496f7176ba13188ca9e4d5642cb0c069a3bfc5b2`), verified its source/anchor identities, and called zero prior scientific producers. The exact reader's SHA-256 is `2304d5b2d752f704c0715681b231f5c77d3539c7661ec5a8477f33a851652cc0`. Each genuine complete sorted canonical record, including its single final LF, was read from the full original job and independently rehashed.

| Quarter modes | Job | Canonical bytes | SHA-256 |
|---|---|---:|---|
| 1–4 | [141752376713](https://github.com/Rogerhu12/math-research-public/actions/runs/46390775056/job/141752376713) | 3585 | `ea24b6840abedbb4367eb0d48db812d1530eb2ac6e0749b736db042b9e4722d7` |
| 5–8 | [141752377262](https://github.com/Rogerhu12/math-research-public/actions/runs/46390775056/job/141752377262) | 3615 | `87d52f49c06719d7d1ac596d58d64359c7c1068584b792323e3f96e83249ae8a` |
| 9–12 | [141752377161](https://github.com/Rogerhu12/math-research-public/actions/runs/46390775056/job/141752377161) | 3599 | `ea5e851be75be57628ab6e90a2f04ef91d84cf66e374354c80805eb3d12e5fcf` |

The full nonlinear variational row chains (one per four-mode group in the order above) are

* `96ea1af043b83e969fb8957d60fd0f229849694819fc09bfac7c88f12a531df7`
* `f2b0b5637b70d6cc430ccb566b00f6eb444a7ae5abd765f888ec5b955f6a0c1a`
* `4a4f7d49647e7ec7eda1d7a61284b89be1beb825c33f0cc21aa1cd184295a326`

Their corresponding proposal SHA-256 values are

* `65b45e5f6c336047a76d3b364189376daf88f4cc9629646b0f76b0bcc1557b45`
* `ef6a4cc15c1b84751afb43b8db6ac7a475f93ea9465cfea15704a6938d6c2846`
* `fb0765e6794961d3854865369844e50a8b89b214adc4f7b13c915a16e747251f`

Their final rule-check commits are

* `374ce456c528a1f8b6252057399dd911d3a8aec8`
* `ec76fcca0a0c74c74bf91d452f060df470afa317`
* `40afe7bc36c840eb4ab42f3965599263e2af62e1`

Each original canonical carries the 36 scalar fields for its 12 interval/mode rows and group sums across its three domains, the current whole nonlinear input, source, proposal, event and true endpoints. The scalar was never used in place of the nonmean set, and no two directions or different \(s\)-bridges are identified.

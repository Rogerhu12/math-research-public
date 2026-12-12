# R2722. The full cost of including 31 over 48 in a common reference fit

**Fixed spatial resolution across time rows.** Keep all thirteen R2646 clocks and add the stored binary64 versions of
$$
 5/48,\ 3/8,\ 31/48,\ 11/12,\ 1/16,\ 1/3,\ 29/48,\ 7/8.
$$
All moving responses now use the $(434,284,83)$ configuration of R2606. The comparison with R2674 changes both the set of clocks and the resolution on the additional clocks. Here the greatest root $H$ cost at zero is $6.671037$ rounded up at $31/48$, in units of $10^{-11}$. The R2698 initial change costs only $.337548$ on its thirteen training clocks, but above $6.72536$ on the extra eight.

Use the complete residual and penalty matrices of R2622 and the initial space and dual solver of R2646. Each row below uses **one** physical initial coefficient vector for all 21 clocks. For objective $C$ the moving response is still chosen by the constrained penalized solve. Its penalty is dropped from the objective only. In particular lowering the residual cost through this choice *raises* the full root cost. The effects of changing that response and actually solving for nonlinear positions must be tested separately.

Objective|Initial penalty|Dual value|Gap|Largest root $H$|Largest root $C$
---|---:|---:|---:|---:|---:
$H$|$10^{-6}$|1.534747|$2.74\cdot10^{-6}$|1.216994|1.216906
$H$|$10^{-8}$|1.452008|$6.40\cdot10^{-7}$|1.204314|1.203873
$H$|$10^{-10}$|1.450366|$2.03\cdot10^{-7}$|1.204305|1.203826
$C$|$10^{-6}$|.799338|$3.02\cdot10^{-7}$|2.344857|.860017
$C$|$10^{-8}$|.727841|$8.37\cdot10^{-7}$|2.339522|.852464
$C$|$10^{-10}$|.726695|$2.94\cdot10^{-9}$|2.336833|.852458

Dual values include the initial penalty, root costs omit it. Gaps and root costs round up. These are measurements of finite linear models. The root residual is an RMS including the full spatial grid. A value below one does not suffice for the requested spectral maximum. To test the first 21-clock compromise on physical fits, take the array W at zero-based row 13 with no further factor.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/301be2d005562977b1ac721f61b85f32d1434a8e/.github/workflows/larger-6b811939-full-sphere-joint-costs-of-the-forty-nine-other-position-solves.yml) · [Public run 48964746280](https://github.com/Rogerhu12/math-research-public/actions/runs/48964746280) parts 0 and 1 supplement the R2622 matrices. [Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/dc5f7d22c0c4f88153c0a079478ccc549d367557/.github/workflows/larger-6b811939-one-common-initial-on-the-third-grid-with-2-extra-batches.yml) · [Public run 48967147233](https://github.com/Rogerhu12/math-research-public/actions/runs/48967147233) performs the minimax fit. Rows give part, SHA-256 of coupled-state.npz, artifact ID and archive SHA-256 for those two batches and the fit. The last line is the SHA-256 of the minimax coupled-report.json.

```
0 0a298361842afe41b3b60477255a38a44ea630ec965b22a518ddc23e483a0bd3 16612823740 58c5d44003fbf088e4b02aac790d8794022015b7fc3cfda8310d3740e49a9488
1 68fe42ce255d4c24ad4945102aff945fb0813a462bdda259dd487320f7ae8aad 16613243408 843226d3009ccc31a7598c33d61ea025ca6e9234586106e421c9c958549bc045
0 efe717a7fdd9c29edf4a5922d85234dd8471c0b1aa7c8b7808ebfe9da0887b1e 16614550440 24cc8950f0615bb187dc8fed9d03a1fb496c2ced0b47b292c500e6bb1a66ffb9
fa168efbc4e887a6fc218028f788179d28dadf19a43fb007103d97f883b76f19
```

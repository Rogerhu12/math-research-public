# The complete rational mixed 128-column trial and its 96-dimensional Schur complement

**Proved for the archived signed proposal.** On the original 96 root-even and 32 $t_j=v_j-(4j)^{1/3}u_j$ columns, form the exact rational matrix $W_{jk}=-u_{jk}(0)/(4j)$, $j,k=1,\ldots,128$. Split $W=\left(\begin{smallmatrix}A&B\\C&D\end{smallmatrix}\right)$ at 96, and set $S=A-BD^{-1}C$. Then
$$
 \sigma_{\min}(A)>.0000969232,\quad \sigma_{\min}(D)>.0000181355,\quad
 \sigma_{\min}(W)>.0000168085,\quad \sigma_{\min}(S)>.00013648315 .
$$
The last 32 auxiliary raw waist rows are set to zero in this finite elimination. Its transfers satisfy $\|BD^{-1}\|<1.589$ and $\|D^{-1}C\|<12.268$. With $J$ the original archived preconditioner for $A$, one has $\|I-JA\|_F<10^{-13}$ whereas $\|I-JS\|>22.9986$.

## Identity and reproducible rational calculation

[Run 46280968498/1, job 141402811425](https://github.com/Rogerhu12/math-research-public/actions/runs/46280968498/job/141402811425), event 9c86004a4c7cc4e2f5d6cb4edf84f1fdc38624fb, completed the [mixed proposal contract](../notes/2026-11-29-R150-finite-whole-cayley-waist-contract.md). Its entire 134785385-byte log has SHA-256 00c4068ff226a8995d83f4bc13f34541e488887ab8ecb53966ae6366450ab114. Producer source SHA-256 is cb8e3e5e30658f45a147db0ff825f3fc81b04bf45507d191607d548d48b4e569. The canonical terminal SHA-256 is 113133afe041acd3abdde5a333614ab2697646ce085b87e9160089294f30300d. All 541 original array headers and complete compressed/raw payloads were checked, representing 103630848 uncompressed bytes. The ordered descriptor SHA-256 is 30e140cfde9a5ba7ee889cde4408e89f80435938bd43647d3b5166a9e193ef6d. The 146 reverse-panel descriptors and their arrays give SHA-256 a0a3c0920d1ed03599e6fb6c9ef4cf240b056493d6e20242b227acfa6746f680. The two nominal root states agree with the original interval midpoint and all 4096 high root entries satisfy the exact cube-root endpoint inequalities. The pre-subsampling full endpoint hashes remain those reported by the producer.

The [receiver](../scripts/fourfold_codazzi_r150_cayley_waist_receipt.py) takes the original full job log as its single argument. It uses the preserved common signed arrays; each binary64 entry becomes an exact dyadic and the division by $4j$ uses exact rationals. For a declared bound the [integer checker](../scripts/fourfold_codazzi_waist_receipt_arithmetic.py) verifies positivity of the signed Gram difference by strict positive diagonal dominance after a dyadic congruence. Only the choice of the congruence uses numerical Cholesky. This proves the first three singular bounds in the display.

A dyadic proposed solve $X$ has $\|DX-C\|_F<3\,10^{-17}$. Write $S_0=A-BX$. Exact tests give $\sigma_{\min}(S_0)>.00013648316$ and $\|B\|_F<.000519$. Thus
$$
 \|S-S_0\|\le(.000519)(3\,10^{-17})/.0000181355<9\,10^{-16},
$$
proving the fourth lower bound. Also $\|X\|<12.267$ by the exact test. Using the same residual and inverse bound gives $\|D^{-1}C\|<12.268$. A separate dyadic $Z$ has $\|ZD-B\|_F<3\,10^{-17}$ and $\|Z\|<1.588$, so $\|BD^{-1}\|<1.589$. The receiver certifies a dyadic vector $v$ with $\|(I-JS_0)v\|^2>(22.9987)^2\|v\|^2$. Since $\|J\|_F<15940$, the lower bound on the old preconditioner's defect follows.

The original incoming stable coordinates satisfy $t=C_s s$ on these 32 modes, with genuine positive diagonal entries in $[1,\sqrt{67}]$. Multiplying the complete $W$ on the right by $\operatorname{diag}(I,C_s)$ leaves its low Schur unchanged because the same $C_s$ appears in both $B$ and $D$. Multiplying all original signed raw primitive output rows by $b_{\rm waist}$ instead gives $b_{\rm waist}S$. The common true factors are in the original FIVENEG terminal: exact squaring gives $.73524916<b_{\rm waist}<.73524954$. Its normalized **trial** low Schur therefore satisfies $\sigma_{\min}>.00010034912$.

## Effective error budgets

For any perturbation in precisely the trial coordinates and units let the block differences be $\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)$, and write $K=D^{-1}C$, $L=BD^{-1}$ and $d_0=.0000181355$. When $\|d\|<d_0$, direct multiplication gives the ordered identity
$$
 S'-S=a-bK-Lc+LdK-(b-Ld)(D+d)^{-1}(c-dK).
$$
Hence $S'$ is invertible whenever
$$
 \|a\|+12.268\|b\|+1.589\|c\|+1.589(12.268)\|d\|
 +\frac{(\|b\|+1.589\|d\|)(\|c\|+12.268\|d\|)}
 {d_0-\|d\|}<.00013648315 .
$$
If each of the four effective block errors is at most $.000003$, this leaves $\sigma_{\min}(S')>.00001300$.

There is also a wider uniform gate. If every block error is at most $\varepsilon$, the whole perturbation has norm at most $2\varepsilon$ by the block norm comparison with the two-by-two all-$\varepsilon$ matrix. For $\varepsilon\le.000008$, $D'=D+d$ stays invertible and $\sigma_{\min}(W')>.0000008085$. For each $x$, apply $W'$ to $(x,-(D')^{-1}C'x)$, whose norm is at least $\|x\|$ and whose output is $(S'x,0)$. This gives $\sigma_{\min}(S')>.0000008085$.

The postulated effective errors must include the actual bilateral differential, the true outer Robin, independent mean and selected height, the original nonbanded high-waist observation, and all feedback beyond 128, in the stated coordinates. The scalar waist normalization is paid above. The remaining differences are independent obligations. These finite trial bounds do not establish the original physical high block, its 96-dimensional Schur complement or the exact closed family.

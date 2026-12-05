# Source closure: the fixed third-digit criterion uses all large primes

This note records an application of already registered results, not a new nonvanishing theorem.

Keep the fixed marked rational function and the fixed series $W$ of [a091 R3](../../Astra-2Sha-a091f83b-20261203/results/R3-one-fixed-marked-function-for-two-critical-values.md). For $D=1+Y\,d/dY$ and $B_{\log}=\log W$, put
$$
 \Phi_3=-\frac12\sum_{j=0}^3 D^{j-3}\!\left(G\,\frac{B_{\log}^j}{j!}\right).
$$
The coefficientwise interpretation, the fixed field $L=\mathbb Q(i,\sqrt{137},\sqrt{219})$, and the integral algebra $R_p=\mathcal O_L\otimes\mathbb Z_p$ are those of [a091 R4](../../Astra-2Sha-a091f83b-20261203/results/R4-all-prime-third-digit-from-the-same-series.md). That registered result proves, for every sufficiently large prime,
$$
 [Y^{p-1}]\Phi_3\in pR_p
 \quad\Longleftrightarrow\quad
 c_p(137),c_p(219)\in p^4\mathbb Z_p.
$$
The algebra $R_p$, rather than a selected component of it, is essential when recovering both rows.

At ordinary Gaussian primes the original CLS bound already proves finiteness of the usual primary group when the corresponding $v_p(c_p)\le3$. At inert Gaussian primes, the mother-topic [R1082](../../../rank2-sha-infinitely-many-p/results/R1082-one-highest-critical-value-bounds-the-whole-residual-selmer-group-at-a-supersingular-gaussian-prime.md) gives
$$
 \dim_{\mathbb F_p}\operatorname{Sel}_p(E_{137}/\mathbb Q)\le v_p(c_p(137)).
$$
The precise weight-$p$ integral comparison and its Smith factors are recorded in [R1087](../../../rank2-sha-infinitely-many-p/results/R1087-the-full-weight-p-bloch-kato-group-has-the-smith-factors-of-the-critical-matrix.md). For $E_{219}$ the same bound is proved in [4ec5 R3](../../Astra-ShaPair-4ec5e805-20261203/results/R3-e219-weight-p-highest-critical-value-bounds-usual-selmer.md); its [R2](../../Astra-ShaPair-4ec5e805-20261203/results/R2-e219-integral-usual-selmer-bound-at-every-depth.md) supplies the original local-condition checks. The weight here is exactly $p$, not the unrelated highest weight at depth $p^2$.

Rank two and the usual Kummer sequence give $\dim\operatorname{Sel}_p=2+\dim\Sha[p]$. The registered parity and finite alternating-pairing arguments show that a nonzero usual $p$-primary group contributes at least two dimensions. Thus $v_p(c_p)\le3$ at an inert prime gives the stronger conclusion that the entire usual primary group is zero. This is a direct use of those registered results; no different auxiliary field or local condition is introduced.

Consequently, infinitely many primes for which the displayed coefficient of the **same fixed** $\Phi_3$ is not in $pR_p$ would solve the primary infinitude problem, without a splitting restriction. This infinitude remains unproved. The ordinary Frobenius-difference model of R39 and the ordinary CM model of R40 still have their stated split-prime scope; this source closure does not extend those models to inert primes.

Read versions: a091 R3 blob 5b41d5a38af4beb26251d5e86798df2e18a804bb; a091 R4 f3f405e6c2305b0617b8e7cd5c9df26ba1745a63; mother R1082 556fe01d101c026122302fd7ddd0dbd65b170154; mother R1087 70ba537fe7ad22a38dd988aba4ca155e2a8c3487; 4ec5 R3 2e681fb11db8ff678cf0ba636cc84c34c3839ba8; 4ec5 R2 faf2508a1b5eccd4f5758a9c18445946842d1311. All six were read in full by the root session.
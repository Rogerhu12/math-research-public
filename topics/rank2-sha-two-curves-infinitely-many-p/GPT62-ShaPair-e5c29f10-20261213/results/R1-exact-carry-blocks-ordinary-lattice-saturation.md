# R1 — Exact maximal carry blocks and ordinary saturation of the original bounded-shift Hankel lattice

**Proved intermediate result, 2026-12-13.** This is a collective local determinant theorem on the actual two rational Robert rows, not an entrywise denominator estimate or an auxiliary Selmer group. It gives a limitation on any attempt to force extra ordinary divisibility on *every* maximal minor of the bounded-shift lattice under simultaneous failure of G1. The choice of unit minor is allowed to depend on the prime; it gives no claim of a single globally unit minor.

## 1. Original coefficients and statement

Use the rational coefficients and notation of [a4c981e6 R1](../../GPT62-ShaPair-a4c981e6-20261213/results/R1-critical-height-mixed-normalized-Hankel.md):
$$ b_{d,h}=\frac{d^{-2h-1}D^{2h}f_d(O)}{A_d i^h(2h)!},\quad A_d=\bar\lambda\sqrt d,\quad d=137,219. $$
In particular the signs, fixed conductor normalization, and original marked points are unchanged. Let $N\ge1$, use start $m=N$ and row shifts $j=0,\ldots,N-1$. The columns are $(d,k)$, $0\le k\le C N$, for a sufficiently large fixed integer $C$. Set $n=2(m+j+k)$.

For a good split prime $p$ outside the fixed excluded set of a4c981e6 R1, with $p^2>2(C+2)N$, write
$$2j=p a'_j+a_j,\qquad 2(m+k)=p b'_k+b_k,\qquad 0\le a_j,b_k<p.$$
Define $c_j={\bf1}_{a_j>0}$ and the integral rectangular matrix
$$ Y_{j,(d,k)}=p^{a'_j+b'_k+c_j}\,b_{d,m+j+k}. \tag{1} $$
There are absolute constants $C,A,N_0$ depending only on the original functions such that, for $N\ge N_0$ and every good split prime in
$$ A N/\sqrt{\log N}\le p\le N, \tag{2} $$
the reduction of $Y$ has full row rank $N$ over $\mathbf F_p$. More strongly, for **each** prescribed count $0\le N_1\le N$, there is a maximal minor containing exactly $N_1$ columns of E137 and $N-N_1$ columns of E219 with unit determinant. For that very original minor $\Delta$, the uncorrected optimum factorial certificate $B_p(0)$ of [a4c981e6 R2](../../GPT62-ShaPair-a4c981e6-20261213/results/R2-optimal-carry-entrywise-depth-budget.md) is exact:
$$ v_p(\Delta)=-B_p(0). \tag{3} $$
Neither a depth-two nor a depth-four central assumption is needed. In particular the maximal-minor ideal of (1) is the unit ideal at each prime (2), not a positive ideal forced by hypothetical simultaneous usual infinitude. The theorem is not about individual fixed minors across all primes.

## 2. All highest carry terms on complementary residue blocks

Let $I_a=\{j:a_j=a\}$ and $s_a=|I_a|$. For each nonempty $I_a$ select exactly $s_a$ columns whose residue is $b=[-a]_p$ (the representative in $[0,p-1]$). This balances residues, with no restriction yet on the colors or higher shifts. Since $p^2>n$, Legendre gives
$$ v_p(n!)=a'_j+b'_k+{\bf1}_{a_j+b_k\ge p}. $$
Integrality of $D^n f_d(O)$ at good primes, proved in a4c981e6 R1 §2, proves integrality of (1). In its reduction, each row with $a_j>0$ has zero entries on noncarry edges.

In any determinant term surviving this zero pattern, all rows with $a>0$ use carry edges, so none of them can use a column with $b=0$. There are exactly $s_0$ such columns and $s_0$ rows with $a=0$, hence those rows use precisely those columns. On the other rows and columns the sum of all used $a+b$ is
$$ \sum_{a=1}^{p-1}s_a(a+p-a)=p(N-s_0). $$
Each of the $N-s_0$ summands is at least $p$. Consequently every one equals $p$. In particular all surviving terms preserve complementary blocks, and the mod-$p$ determinant is exactly the signed product of the square blocks $I_a$ against the selected columns of residue $[-a]_p$. This is a statement about the actual top carry coefficient (not a replacement by an unweighted raw Hankel determinant).

The same combinatorial argument, without using actual matrix values, proves that the maximum possible carry count for these selected column residues is $N-s_0$: a block-preserving permutation attains it and no carry is possible for $a=0$. Thus for this selected minor
$$ B_p(0)=\sum_j(a'_j+c_j)+\sum_{\text{selected }(d,k)}b'_k. \tag{4} $$
Here the clipping at zero in the definition of $B_p(0)$ has no effect since all factorial valuations are nonnegative.

## 3. Actual low-weight blocks, including factorial units and CM normalization

Fix a nonempty block $I_a$. Write $j_a$ for the unique integer $0\le j_a<p$ with $2j_a\equiv a\bmod p$; its rows are $j=j_a+pt$ for $0\le t<s_a$. Let $k_a$ be the unique integer $0\le k_a<p$ with $m+j_a+k_a\equiv0\bmod p$. Columns of the complementary residue have $k=k_a+pu$ with $u\ge0$. Put
$$ M_a=(m+j_a+k_a)/p=\lceil(m+j_a)/p\rceil\ge1. $$
In the block, $n=p h$ with $h=2(M_a+t+u)$ even, and $h<p$ because $n<p^2$. The scaling in (1) is exactly $p^{h}$. By Wilson's theorem,
$$ p^{-h}(p h)!\equiv(-1)^h h!=h!\pmod p; $$
this follows by separating the multiples of $p$ from $h$ complete blocks of the nonzero residues.

On the good ordinary reduction of $E_1$, $D^p=\gamma D$ as invariant vector fields for a nonzero scalar $\gamma\in\mathbf F_p^\times$ (the Hasse invariant in the fixed invariant differential). Indeed $D^p$ is again an invariant derivation, and the ordinary height-one condition says its scalar on the invariant line is nonzero. Thus $D^{ph}=\gamma^h D^h$ on the reduced marked germ, since the scalar is constant. This identity is valid also after unramified extension for the old marks. The extra factors of the rational normalization obey $d^{-(p-1)h}\equiv1$ and $i^{(p-1)h/2}=1$, the latter because $p\equiv1\bmod4$ and $h$ is even. Therefore the exact block entry of (1) is
$$ Y_{j,(d,k)}\equiv \gamma^{2(M_a+t+u)} b_{d,M_a+t+u}\pmod p. \tag{5} $$
All fixed scalar denominators are units here by the good-prime convention. The right side is the actual original low-weight rational coefficient, not a new CM reference sequence. Removing the displayed unit factors by row and column scaling leaves the rational mixed minor with start $M_a$, consecutive rows $t=0,\ldots,s_a-1$, and column shifts $u$. The scalar $\gamma$ is the same for both original colors since both are expressed via $E_1$.

## 4. Uniform choice of actual unit blocks

By a4c981e6 R1 §4, for each $s\ge1$, $M\ge1$ and any desired count $s_1$ of the first color, there is a nonzero rational mixed minor $\delta_{s,M,s_1}$ of the low-weight form in §3 with $s$ consecutive rows, $u\le C_0(M+s)$, and those color counts. We use that theorem's full-rank statement separately for both colors, not only the existence of some nonzero pure minor. Its zero estimate follows from the genus-one differential relation of the actual elliptic functions; its hypotheses allow any positive start and the indicated linear shifts. By a4c981e6 R1 §§1–3 there is a positive integer $Q_{s,M,s_1}$ clearing that minor with
$$ 0\le \log|Q_{s,M,s_1}\delta_{s,M,s_1}|\le C_1(M+s)^2. \tag{6} $$
For clarity, inserting $L'=O(M+s)$ and $T'\ll s(M+s)$ into its two bounds gives a residual term $O(s(M+s)+s(M+s)\log((M+s)/s))$, which is $O((M+s)^2)$ because $x\log(1/x)$ is bounded on $(0,1]$. The clearing denominator has only the fixed excluded primes and primes at most $L'$. All constants are uniform in the finite color counts, starts and sizes; no prime-dependent estimate of analytic nonvanishing is needed.

Set $R=\lceil N/p\rceil$. For every nonempty block, $s_a\le R$ and $M_a\le R+1$. Choose one of these templates with $s=s_a$, $M=M_a$, and its assigned count of the first color. If $p>L'$ and
$$ \log p>C_1(2R+1)^2, \tag{7} $$
then $p$ divides neither its clearing denominator nor its nonzero cleared numerator: the latter is an integer of absolute value strictly less than $p$ by (6). Hence the selected template is a unit determinant at $p$. Its higher shifts are $u\le C_0(2R+1)$, so its lifted columns have $k_a+pu\le p+C_0p(2R+1)\ll N$ for $p\le N$. Choose a single fixed $C$ large enough for all these lifts. The columns of different blocks have different residues, so cannot conflict. Within a block the template chooses distinct columns as required.

For any prescribed total $N_1$, distribute it among the blocks with integers $0\le s_{1,a}\le s_a$ and sum $N_1$, possible since $\sum s_a=N$. Apply the respective templates. For sufficiently large $N$, (2) with sufficiently large fixed $A$ ensures (7), $p>L'=O(R+1)$, and $p^2>2(C+2)N$: indeed $R\le\sqrt{\log N}/A+1$, while $\log p/\log N\to1$ uniformly in (2). The finite excluded primes are absent for all large $N$. By (5) every block determinant is a unit, and by §2 their product is the actual full determinant modulo $p$ up to sign. Equations (1) and (4) then give (3). This proves the theorem, including arbitrary prescribed color counts.

## 5. Implications for the remaining net-budget problem

The result shows that the local row-scaled bounded-shift lattice itself is saturated for all split primes (2), even though every original trivial-tame positive weight obeys the depth-two bound, and would obey the depth-four bound under simultaneous usual infinitude. In fact, the exact top carry blocks sample indices $n=p h$ with $0<h<p$ and $h=O(N/p)$; in (2) one has $h<p-1$ for large $N$. Thus $p-1\nmid n$ on these blocks. It is precisely the full nontrivial-tame information, present in the original rows, that defeats a proposed universal extra divisor of the lattice. The conclusion concerns actual minors and a local Smith saturation, not just a maximum-term estimate. It does not contradict a4c981e6 R2: that result controls entrywise improvement of the certificate, while here particular actual minors attain the uncorrected bound.

A global proof still may select a **single** nonzero minor with sufficiently large extra valuations at enough primes, or use a different original lattice with imposed central constraints. This theorem does not preclude those possibilities: the choice in §4 varies with $p$. It provides no upper bound on the actual valuation of an arbitrary chosen minor and no success for G1/G2. The original central order at infinitely many distinct primes remains open.
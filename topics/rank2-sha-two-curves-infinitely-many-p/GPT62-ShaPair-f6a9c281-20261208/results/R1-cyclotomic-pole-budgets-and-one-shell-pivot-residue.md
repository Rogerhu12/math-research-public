# R1 — Cyclotomic pole budget and exact one-shell residue of the actual linear native pivot

**Proved intermediate result.** For the two actual original towers of 93e06dda R32/R33, the linear Padé determinant has a smaller symbolic cyclotomic denominator than the entrywise product. For large cyclotomic orders we compute its highest pole coefficient exactly. Neither Sha finiteness target follows.

## 1. Statement

Use the original $E:y^2=x^3-x$, $t=-x/y$, $u=1/x$, $\xi=z^2$, and the original two centered even rational functions $f_d=D_E\log R_d$ of R32, $d=137,219$. Write $f_d=\sum_{k\ge1}c_{d,k}\xi^k$ over a fixed number field $K$. For an indeterminate $B$, put
$$Y_{j,d}(B)=\sum_{k\ge1}c_{d,k}(B^k-1)^{-j}\xi^k,\quad 1\le j\le r.$$
These are the actual centered inverses at $B=b^2$. Take the ordered linear columns $u^a$ and $u^aY_{j,d}$ for $0\le a\le L$, with $M=(2r+1)(L+1)$ columns. Let $I$ be any fixed set of $M$ coefficient rows in $\xi$ through degree $J$, where $J\ge M-1$. In particular $I$ may be the actual greedy pivot of 4b71048c at an allowed integer $b$, frozen before making $B$ variable. Write its determinant $A_I(B)$.

For $1\le e\le2r$ set $w_e=r-\lfloor(e-1)/2\rfloor$. Define
$$ E_h=\sum_{a=0}^L\sum_{e=1}^{2r}w_e{\bf1}_{eh\le J-a},\quad
 Q(B)=\prod_{h=1}^J\Phi_h(B)^{E_h}. \tag{1}$$
Then $Q A_I\in K[B]$. Moreover some fixed positive integer $C$, depending only on the two original functions and field, satisfies
$$\left(\prod_{n\in I}C^{2n+1}(2n)!\right)Q(B)A_I(B)\in\mathcal O_K[B]. \tag{2}$$
The exact degree is
$$\deg Q=\sum_{a=0}^L\sum_{e=1}^{2r}w_e\sum_{h\le(J-a)/e}\varphi(h)
=\frac3{\pi^2}\sum_{e=1}^{2r}\frac{w_e}{e^2}
\sum_{a=0}^L(J-a)^2+O_r((L+1)(J+1)\log(2+J)). \tag{3}$$
These are upper bounds for denominators, not claims that every factor survives.

## 2. Actual shared singular-column spaces

Fix a primitive $h$-th root $\zeta$ and use $\delta=B^h-1$ as local parameter. Each column $u^aY_{j,d}$ is the sum of a regular part and
$$\sum_{\substack{1\le k\le J-a\\h\mid k}}
 c_{d,k}(B^k-1)^{-j}[u^a\xi^k]_I.$$
Each summand has pole order at most $j$, since $B^k-1$ has a simple zero at $\zeta$. All singular columns in the same shift group $a$, for both original functions and all depths, lie in the span of the same $\lfloor(J-a)/h\rfloor$ fixed coefficient vectors. Expand the determinant multilinearly into choices of regular or singular columns. Every term with more than that many singular columns in group $a$ is identically zero. The remaining terms have pole order from group $a$ at most the sum of the largest $\min(2r,\lfloor(J-a)/h\rfloor)$ numbers of the list $(r,r,r-1,r-1,\ldots,1,1)$. Summing gives precisely $E_h$. There are no other finite poles. This proves the polynomial assertion (1). No generic independence of projected vectors or nonvanishing of $c_{d,k}$ is assumed.

The degree formula follows by interchanging the finite sums; $\sum_{n\le x}\varphi(n)=3x^2/\pi^2+O(x\log(2+x))$ follows from $\varphi(n)=n\sum_{d\mid n}\mu(d)/d$, summing the integers up to $x/d$, and bounding the tail of $\sum_d\mu(d)/d^2$. The degree in $b$ is twice (3). At large $h$, the bound is much smaller than the uniform entrywise exponent $r(r+1)(L+1)$.

## 3. Pay the coordinate cost

In the integral model's formal parameter $t$, $u\in t^2\mathbf Z[[t]]$ (indeed $t^2=u/(1-u^2)$), and the invariant derivation is $D=g(t)d/dt$ with $g(t)\in\mathbf Z[[t]]$ from the integral invariant differential. Hence $(2n)![\xi^n]u^a=D^{2n}u^a(0)$ is integral. For the fixed rational functions regular at the origin, choose $C$ with $Cf_d(Ct)\in\mathcal O_K[[t]]$: substitute the integral Laurent series of $x,y$ into the fixed rational expressions, cancel initial $t$ powers, clear coefficient denominators and scale $t$ to clear denominators of the inverse of the nonzero constant denominator. In $v=t/C$ the derivation $CD=g(Cv)d/dv$ has integral coefficients, so $C^{2k+1}(2k)!c_{d,k}\in\mathcal O_K$.

For row $n$, every numerator of the term indexed by $k$ is $c_{d,k}[\xi^{n-k}]u^a$. Multiplication by $C^{2n+1}(2n)!$ clears it, by the integer binomial coefficient $\binom{2n}{2k}$ and remaining factor $C^{2(n-k)}$. The polynomial columns are integral after the same scaling. A sufficiently large monic product $P$ of the $\Phi_h$ clears all determinant denominators after this row scaling. Choose it divisible by $Q$. By (1) its polynomial numerator is divisible by $P/Q$ over $K[B]$. Monic division in $\mathcal O_K[B]$ gives (2) without adding coefficient-field denominators.

For the greedy pivot at any fixed $b$, strict changes $\xi\leftrightarrow u\leftrightarrow t^2$ change each row only by a combination of earlier rows, preserving the retained indices and the determinant: preceding rows are in the span of preceding retained rows. Thus (2) applies to the same actual native greedy determinant. It does not assert this equality for arbitrary nongreedy row sets.

## 4. Exact highest pole coefficient for a single large shell

Suppose $J/2<h\le J$. If both original coefficients $c_{d,h}$ vanish, there is no pole. Otherwise choose $d_*$ with $c_*=c_{d_*,h}\ne0$. Set $A=\{a:0\le a\le L,\ a+h\le J\}$, $m_h=|A|=\min(L,J-h)+1$. Then $E_h=rm_h$. For $a\in A$, the regular part $R_{a,j,d}(B)$ is the original column with the term $k=h$ omitted, and the singular part is exactly $c_{d,h}\delta^{-j}V_a$, where $V_a=[u^a\xi^h]_I$.

For each such $a$, subtract from each column except $(r,d_*)$ the unmodified $(r,d_*)$ column times $(c_{d,h}/c_*)\delta^{r-j}$, and *then* scale the pivot column by $\delta^r$. These operations cancel the singular terms exactly and multiply the determinant by $\delta^{rm_h}$. After specialization at $\zeta$, the transformed columns for $a\in A$ are
$$
\begin{cases}
 c_*V_a & (j,d)=(r,d_*),\\
 R_{a,r,d}(\zeta)-(c_{d,h}/c_*)R_{a,r,d_*}(\zeta) & j=r,\ d\ne d_*,\\
 R_{a,j,d}(\zeta)&j<r.
\end{cases} \tag{4}$$
All other columns have their original regular specialization. With the same row set and column order, denote this matrix by $\mathcal M_{I,h,\zeta}$. We obtain the exact identity
$$\left.(B^h-1)^{rm_h}A_I(B)\right|_{B=\zeta}=\det\mathcal M_{I,h,\zeta}. \tag{5}$$
Consequently the maximal pole order $rm_h$ occurs iff this actual deleted-shell determinant is nonzero; if it vanishes the order drops at least one. The two top-depth rows share the singular direction and the surviving regular combination is forced by the original two coefficients, not freely selectable. Projection losses for the chosen row set are retained. This differs from studying a terminal Toeplitz minor selected for a denominator lower bound.

## 5. Scope and missing arithmetic

At integer $B=b^2$, (2) bounds negative valuations of the actual greedy native pivot by the row costs plus $\sum_h E_h v_{\mathfrak p}(\Phi_h(b^2))$. Equation (5) is a characteristic-zero identity at a root of unity, **not** an integer specialization valuation formula: coincident prime divisors and further numerator divisibility remain. No nonvanishing of its right hand side is claimed. The denominator degree is still cubic in general for $J=O(L+1)$, and the fixed factorial costs are not removed. No positive global budget against the archimedean bound of 4b71048c follows. The first goal still requires infinitely many original successful study primes, equivalently the original R5 nonzero class in every finite-exclusion progression; the second goal is also open.

Sources: 93e06dda R32 (46fab499cfa58a69cb87482e519ea0d18d93b64f) and R33 (bc8bc9360d568cf3723bc2744c6190ab383694a4), and 1d6e4b90 R1 (4b71048c4221be8ed1e94a73f3762f7e2458e905), Sections 1/4. Distinct from 9336b16f f8a03658153d2cc067252d18a953045d9fb8937f (common denominators of single-source shifted minors) and 7d3c91ab 8c0a5a072843288cb26924784ee12c9babacc185 (preselected terminal minors). No denominator lower bound is imported from those results. No new external theorem or Lean assumption is used.

# R35. A fixed division source for the original trace at infinitely many split primes

**Proved intermediate result.** The sieve and finite-list idea is already registered for the inert Gaussian norm-one group in [Astra-TwoSha-421b40c0 R43](../../Astra-TwoSha-421b40c0-20261203/results/R43-thirteen-fixed-gaussian-isogenies-with-tame-primitive-primes.md), commit `01da64810a294fe6b27cf24ca07d9da44b222f74`. We use that established method here for the different, actual ordinary node group $G_p=\mathbf F_p^\times/\mu_4$ in [R34](R34-unit-denominator-reconstruction-of-the-original-gaussian-trace.md). The new application fixes its rational division-function input, retaining the original two-digit trace and losing no $p$-adic precision. Nonvanishing of that trace is not proved.

## 1. Statement

Put
$$
\mathcal B=\{2,3,5,7,11,13,17,19,23,29,31,37,41\}.
$$
For every sufficiently large $X$, at least $cX/(\log X)^2$ primes $X<p\le2X$ satisfy all of the following:
$$
p\equiv5\pmod8,\qquad
\text{every prime factor of }(p-1)/4\text{ is at least }X^{2/9},
                                                               \tag{1}
$$
and at least one $b\in\mathcal B$ generates $G_p$. Any prescribed fixed finite exceptional set of study primes can be removed.

In fact one fixed $b_*\in\mathcal B$ has
$$
\sum_{\substack{p\equiv5\ (8)\\
 \operatorname{ord}_{G_p}(b_*)=(p-1)/4}}\frac{\log p}{p}=\infty.
                                                               \tag{2}
$$
For each such sufficiently large prime, the exact original function from R34, modulo its allowed global constant, is
$$
\boxed{\quad
\mathcal L-e_{G_p}\mathcal L
 =\mathcal I_{a_{b_*},\sigma_{b_*}}
       (1-e_{G_p})\,Z_{b_*}.
\quad}                                                         \tag{3}
$$
The rational division function in $Z_{b_*}$ is fixed, of degree at most $420$. Its values modulo $\pi^2$, in the actual frame, suffice for the original two-digit criterion. There is no condition that $b_*$ be non-Wieferich.

As another useful form, the four fixed sources for $b=2,3,5,7$ jointly generate the same $G_p$ for all but $O(X^{35/36}/\log X)$ primes in the sifted family (1). Their common rational source denominator has degree $21$.

## 2. The sifted split primes

This is the ordinary progression version of the fully paid lower-sieve step in the cited R43. Here are the parameters and the change of residue class, to specify its application.

Let $\mathcal A$ be the primes $X<p\le2X$, $p\equiv5\bmod8$, viewed through the integers $m_p=(p-1)/4$. These integers are odd. If $d$ is odd and squarefree, the condition $d\mid m_p$ is the single reduced residue class
$$
p\equiv5\pmod8,\qquad p\equiv1\pmod d
$$
modulo $8d$. Put
$$
\mathcal X=\frac{\operatorname{Li}(2X)-\operatorname{Li}(X)}4,
\qquad
|\mathcal A_d|=\frac{\mathcal X}{\varphi(d)}+r_d.
$$
The Bombieri–Vinogradov theorem, applied at the two endpoints and to these reduced classes, supplies
$$
\sum_{\substack{d\le D\\d\ {\rm odd}}}|r_d|
 \ll_A X(\log X)^{-A},\qquad
D=X^{1/2}(\log X)^{-B}/8,                         \tag{4}
$$
with $B$ sufficiently large for each fixed $A$. This uses the classical published distribution theorem, not an assumed distribution for individual moduli.

For completeness the weighted remainder used in the cited linear sieve has the same bound. The progression count and main term give $|r_d|\ll X/d$ for $d\le D$. Thus
$$
\begin{aligned}
\sum_{d\le D}\mu^2(d)3^{\omega(d)}|r_d|
&\ll
 \left(X\sum_{d\le D}\frac{\mu^2(d)9^{\omega(d)}}d\right)^{1/2}
 \left(\sum_{d\le D}|r_d|\right)^{1/2}\\
&\ll_A X(\log X)^{-A},
\end{aligned}                                                    \tag{5}
$$
after choosing a larger exponent in (4). The Euler product bounds the first sum by $O((\log D)^9)$.

The sieve has dimension one, with $g(\ell)=1/(\ell-1)$ for odd primes $\ell$. Mertens' product estimate gives
$$
\prod_{2<\ell<z}(1-g(\ell))\asymp\frac1{\log z}.
$$
Use $z=X^{2/9}$. The lower linear sieve at level $D$ gives a positive main factor because
$$
\frac{\log D}{\log z}\longrightarrow\frac94>2,\qquad
f(s)=\frac{2e^{\gamma_{\rm E}}}{s}\log(s-1)>0
\quad(2<s\le4).
$$
Equations (4)–(5), with $A>3$, therefore give
$$
\#\{X<p\le2X:p\text{ satisfies (1)}\}
 \gg X/(\log X)^2.                              \tag{6}
$$
The published inputs are E. Bombieri, *On the large sieve*, Mathematika **12** (1965), 201–225, DOI [10.1112/S0025579300005313](https://doi.org/10.1112/S0025579300005313), and H. Halberstam–H.-E. Richert, *Sieve Methods*, Academic Press (1974), Theorem 8.4, p. 236; R43 records their complete weighted-remainder matching. See also the primary-source application [J. Cohen, *Primitive roots in quadratic fields*, §§3–4.1](https://arxiv.org/pdf/math/0310205). Only the explicitly displayed reduced class has changed.

Every $m_p$ in (1) has at most four prime factors, counted with multiplicity: five factors at least $X^{2/9}$ would have product at least $X^{10/9}>(2X-1)/4$ for sufficiently large $X$.

## 3. The elementary small-subgroup bound

Fix four different rational primes $b_1,b_2,b_3,b_4$. For $p$ outside their supports, let $\Gamma_p$ be their subgroup in $\mathbf F_p^\times$. The number of primes $X<p\le2X$ with $|\Gamma_p|\le Y$ is
$$
O_{b_1,\ldots,b_4}\bigl(Y^{5/4}/\log X\bigr)
\quad(Y\ge1).                                    \tag{7}
$$

Take $L=\lfloor Y^{1/4}\rfloor+1$. The $(L+1)^4>Y$ products $\prod b_i^{a_i}$, $0\le a_i\le L$, cannot all be different in $\Gamma_p$. For some nonzero vector $v\in[-L,L]^4\cap\mathbf Z^4$,
$$
p\mid M_v,\qquad
M_v=\prod_{v_i>0}b_i^{v_i}-\prod_{v_i<0}b_i^{-v_i}.
$$
Unique factorization and distinctness of the four rational primes imply $M_v\ne0$. Moreover $\log|M_v|=O_b(L+1)$ whenever $|M_v|>1$. Ignore the factors of absolute value one. The product of the remaining $|M_v|$ over the $O(L^4)$ possible nonzero vectors has logarithm $O_b(L^5)$. Every detected rational prime divides this one nonzero integer. Each prime in our interval contributes at least $\log X$ to its logarithm, proving (7). If the product is one there are no detected primes. This is the same multiplicative-independence collision argument as in R43, here over $\mathbf Q$.

Now suppose no member of $\mathcal B$ generates $G_p$ at a prime in (1). For each $b\in\mathcal B$, choose a prime $\ell_b$ dividing the index $[G_p:\langle b\rangle]$. These are among the at most four prime divisors of $m_p$. Four of the thirteen choices have the same value $\ell$, so those four elements belong to the unique subgroup of $G_p$ of index $\ell$.

The subgroup they generate in $\mathbf F_p^\times$ has cardinality at most four times the cardinality of their image in $G_p$. Consequently
$$
|\Gamma_p|\le4m_p/\ell=(p-1)/\ell\le2X^{7/9}.
$$
Apply (7) with this $Y$ and sum over the $\binom{13}{4}=715$ fixed choices. At most
$$
O(X^{35/36}/\log X)=o\bigl(X/(\log X)^2\bigr)       \tag{8}
$$
sifted primes fail for all thirteen. Combining (6) and (8) proves the first assertion.

For the fixed four primes $2,3,5,7$, if their images jointly generate a proper subgroup of $G_p$, the index of that subgroup has a prime divisor $\ell\ge X^{2/9}$. The very same estimate applies without the thirteen-element pigeonhole step. This proves the four-source version.

The good union in each large dyadic interval contributes $\gg1/\log X$ to $\sum\log p/p$. Summing over $X=2^k$ diverges. A finite union of thirteen sets with convergent weighted sums would have a convergent weighted sum, so at least one fixed $b_*$ satisfies (2). This assertion is existential; it does not identify which fixed prime works.

## 4. Substitution into the actual original trace

For the split ordinary primes just obtained, the node set is precisely the one used in R34 and in Astra-ShaPair-053b0974 R14: $\mathscr S=(E_1[\bar\pi]\setminus\{O\})/\mu_4$. The action of $b_*$ has one cycle, of length $n=(p-1)/4$, so its averaging idempotent is $e_{G_p}$. In R34 (5), therefore, $e_{b_*}=e_{G_p}$, giving (3).

The denominator of the inverse operator is
$$
1+a_{b_*}+\cdots+a_{b_*}^{n-1}\equiv n\not\equiv0\pmod\pi.
$$
Thus even if $b_*^{p-1}\equiv1\bmod p^2$, or with higher depth, the inverse on the zero-mean summand has integral coefficients. The discarded part is one global mean, exactly the common period-substitution freedom of the original two-digit test.

The fixed rational row is
$$
R_{b_*}(t)=\frac{4tG_{b_*}'(t)}{b_*G_{b_*}(t)}
 \quad(b_*\text{ odd}),\qquad
R_2(t)=\frac{3t-1}{2(t-1)}.
$$
Its degree is $\lfloor b_*^2/4\rfloor\le420$. The actual source remains
$$
Z_{b_*}(s)=\frac{\theta(s)}{b_*}R_{b_*}(t(s)),
$$
with the original node permutation and original frame $\theta=w/\tau$; the frame is not replaced by a fixed rational number. The whole list has a fixed common rational denominator
$$
(t-1)\prod_{\substack{b\in\mathcal B\\b\ne2}}G_b(t)
$$
of degree $1+\sum_{b\in\mathcal B,\ b\ne2}(b^2-1)/4=1599$ and fixed coefficient height. The four-source version only uses $b=2,3,5,7$, giving degree $1+2+6+12=21$.

For each of the two curves, retain its respective marked kernels $J_{r,d}$, $d=137,219$, in R34 (2). Formula (3) gives its allowed centered $\mathcal L$ from this fixed source modulo $\pi^2$. The mixed terms and the original precision requirements remain exactly as there. No conclusion over an auxiliary field or with modified local conditions is used in this substitution.

What is now fixed is the rational division source, or alternatively a fixed finite list of four sources. The original torsion nodes, character frame, cyclic inverse of length $n$, and old marked kernels still vary with the study prime. In particular R34 (14) shows why a complete natural orbit output can already have degree at least the number of nodes. Neither bounded rational source degree nor the divergent weighted set (2) supplies the arithmetic-size hypotheses of Bost-type algebraicity criteria. The cited R43 already establishes that distinction.

The remaining mathematical requirement is still nonvanishing of the **complete original** trace, or its equivalent minimal valuation, for an unbounded set of these or other study primes. This result proves no such nonvanishing.

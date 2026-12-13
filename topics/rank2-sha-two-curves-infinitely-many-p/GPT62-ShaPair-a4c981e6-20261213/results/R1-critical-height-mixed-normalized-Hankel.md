# R1 — Critical height cancellation and bounded nonzero mixed factorial-normalized Hankel minors

**Proved intermediate result (2026-12-13).** On the actual original two signed Robert functions, factorial-normalized mixed Hankel minors with linear-sized shifts admit a positive integer clearing denominator and a cleared absolute numerator of logarithmic size only $O(N^2)$, rather than $O(N^2\log N)$. For every $N$, every prescribed mix of the two original colors, and every start $1\le m\ll N$, there exists such a nonzero minor with consecutive rows and shifts $O(N)$. No new successful study prime is claimed.

## 1. Actual coefficients and statement

Use exactly $f_d,D,\beta,\lambda$ from [053b R6](../../Astra-ShaPair-053b0974-20261205/results/R6-first-division-moment-formula.md), and the absolutely convergent primary pole expansion in [0a6e7b2c R1, (1)](../../GPT62-ShaPair-0a6e7b2c-20261213/results/R1-period-balanced-moment-amplification.md). Put $c=\bar\lambda/\beta$, $A_d=\bar\lambda\sqrt d$, and
$$
 b_{d,n}=\frac{d^{-2n-1}D^{2n}f_d(O)}{A_d i^n(2n)!}\quad(n\ge0),\qquad d=137,219.
$$
These are rational numbers: [7e34c1af R1, §2](../../GPT62-ShaPair-7e34c1af-20261213/results/R1-rational-descent-and-full-ordinary-denominator-saving.md) proves the Galois descent of the original series, including in invariant coordinates. More explicitly its invariant coefficient at $z^{2n}$ is $-4(\bar\lambda\sqrt d)^{2n+1}c_{2n+1}(d)$ with $c_{2n+1}(d)$ rational (for $n\ge1$), and $\bar\lambda^2=8i$; the original constant is zero. The fixed conductor dilation above does not change this descent.

For a positive integer $m$, nonnegative integer row shifts $r_1,\ldots,r_N$ and columns $(d_j,k_j)$ with $k_j\ge0$ integer, set
$$
 B_{ij}=b_{d_j,m+r_i+k_j},\quad \Delta=\det B,\qquad
 T=mN+\sum_i r_i+\sum_j k_j,\quad L=2(m+\max_i r_i+\max_j k_j).
$$
Let $n_{ij}=2(m+r_i+k_j)$; the sum of the $n_{i,\sigma(i)}$ is $2T$ for every permutation $\sigma$.

There is a fixed finite set $S$ of rational primes and fixed constants (depending only on the original functions) with the following denominator certificate. For $p\notin S$ define
$$
 e_p=\begin{cases}
 \max_\sigma\sum_i v_p(n_{i,\sigma(i)}!),&p\equiv1\pmod4,\\[2pt]
 \max_\sigma\sum_i (v_p(n_{i,\sigma(i)}!)-\lfloor n_{i,\sigma(i)}/p\rfloor),&p\equiv3\pmod4 .
 \end{cases}
$$
Both exponents are nonnegative and vanish for $p>L$. At each $p\in S$ choose $e_p=C_p(2T+N)$ with a fixed sufficiently large positive integer $C_p$. Then $Q=\prod_p p^{e_p}$ is a positive integer and
$$
 Q\Delta\in\mathbb Z,\qquad
 \log Q\le T\log L+O(LN),\qquad
 \log|\Delta|\le -T\log N+O(LN+N\log(N+1)).                       \tag{1}
$$
Use $\log0=-\infty$. Thus if $m,r_i,k_j\le C N$, with $C$ fixed, every nonzero such minor obeys
$$
 0\le \log|Q\Delta|=\sum_p v_p(Q\Delta)\log p=O_C(N^2).          \tag{2}
$$
The bounds concern the same actual rational determinant, not a product of unrelated determinants at different places. No reference moment division is used.

## 2. Integral derivative and inert-place factorial saving

Outside a fixed set $S$ including 2, the old marking primes, ramification and all fixed normalization denominators, the actual $f_d$ is integral in the formal parameter of the good elliptic curve $E_1:y^2=x^3-x$ over an unramified local ring. Indeed the marked torsion is of fixed order prime to $p$ and no retained translate reduces to a pole at the identity (the same observation as in 053b R6). The invariant derivation $D$ preserves the integral formal ring, so $D^n f_d(O)$ is integral for all $n$. At an inert good prime $p\equiv3\bmod4$ we have the stronger assertion
$$
                 v_p(D^n f_d(O))\ge\lfloor n/p\rfloor.         \tag{3}
$$
Here is a proof that does not apply an ordinary-period argument at a supersingular place. In characteristic $p$ the $p$-fold iterate of a derivation is again a derivation by the binomial Leibniz formula. Since $D$ is translation invariant, $D^p$ is an invariant vector field on the smooth elliptic curve, hence $D^p=\gamma D$ for some scalar $\gamma$ in the residue field (extend the residue field if necessary). The CM automorphism satisfies $D[i]^*=i[i]^*D$, by pullback of the invariant differential. Iteration gives $D^p[i]^*=i^p[i]^*D^p$. At an inert prime $i^p=-i$ and $p$ is odd, so $\gamma=0$. Therefore $D^p$ on the integral formal ring maps it into $p$ times that ring, since its reduction is zero; the rational-function statement extends to the formal completion by continuity. Iterating and applying the remaining fewer than $p$ derivatives proves (3). The same argument works with either of the original functions and any good unramified coefficient place.

Outside $S$ all the fixed scalars $d,A_d,i$ are units, and the normalized coefficients are rational. The valuation estimates at these places are therefore estimates on the rational entries themselves. At split primes use integrality of the derivative; at inert primes use (3). At a fixed excluded prime $p$ there is a bound $v_p(b_{d,n})\ge-C_p(2n+1)$: the formal logarithm and inverse of the good or characteristic-zero Weierstrass model are locally analytic on some sufficiently small disk, the rational $f_d$ is regular at the identity, and fixed scalings and composition preserve a positive $p$-adic radius. Cauchy's coefficient estimate on a smaller disk gives the asserted linear bound. This treats only finitely many primes and a fixed pair of functions. Enlarge $C_p$ to handle both. Applying these bounds to each term in the determinant expansion proves $Q\Delta\in\mathbb Z$ with the displayed exponents. In particular the inert correction (3) does not purport to prove an inert Selmer statement.

For the size of $Q$, Legendre's factorial estimate gives at split primes $e_p\le 2T/(p-1)$. The classical Mertens estimate in the fixed progression $1\bmod4$ gives
$$
 \sum_{\substack{p\le L\\p\equiv1(4)}}\frac{\log p}{p-1}
 =\tfrac12\log L+O(1).
$$
At inert primes
$$
 v_p(n!)-\lfloor n/p\rfloor
 \le n/(p(p-1))+1,
 \qquad e_p\le 2T/(p(p-1))+N.
$$
The resulting weighted inert sum is $O(T+NL)$, by convergence of $\sum_p\log p/(p(p-1))$ and Chebyshev's bound. The fixed excluded primes cost $O(T+N)$. As $2T\le NL$, this proves the denominator bound in (1). The removal of the inert leading factorial cost is essential; using the ordinary bound at all primes would double the leading coefficient.

## 3. Complex pole-lattice determinant bound with arbitrary bounded shifts and both colors

For $n\ge1$, the exact formula is
$$
 b_{d,n}=(-4c/A_d)(c^2/i)^n
 \sum_{\alpha\ {\rm primary}}\chi_d(\alpha)\alpha^{-2n-1},
 \qquad \chi_d(\alpha)=\left(\frac{N\alpha}{d}\right).
$$
Here primary generators are precisely those congruent to 1 modulo $\bar\lambda$; this is the pole sum for the original marked function, not the Euler product of a substitute curve. In particular $|\chi_d|\le1$. After removing the fixed column scalars and common exponential row and column factors, the matrix is
$$
 S_{ij}=\sum_{\alpha\ {\rm primary}}
       \alpha^{-2m-1}x_\alpha^{r_i}\chi_{d_j}(\alpha)x_\alpha^{k_j},
       \qquad x_\alpha=\alpha^{-2}.
$$
The change multiplies determinants by a factor of absolute value at most $C_0^{T+N}$ for a fixed $C_0\ge1$. Order the primary generators $\alpha_\ell$ by increasing absolute value, with any tie-breaking rule. The Gaussian lattice point count gives $|\alpha_\ell|^2\ge c_0\ell$ for an absolute $c_0>0$. All sums converge absolutely because $m\ge1$.

Truncate this common pole sum and apply Cauchy–Binet to the product of the row-power matrix, diagonal pole weights, and column-power-and-character matrix. For any subset $\ell_1<\cdots<\ell_N$, rearrangement of the decreasing positive magnitudes $|x_{\alpha_{\ell_i}}|$ against the powers gives
$$
 |\det(x_{\alpha_{\ell_j}}^{r_i})|\le N!\prod_{i=1}^N|x_{\alpha_{\ell_i}}|^{r_i^\downarrow},\quad
 |\det(\chi_{d_j}(\alpha_{\ell_i})x_{\alpha_{\ell_i}}^{k_j})|
 \le N!\prod_{i=1}^N|x_{\alpha_{\ell_i}}|^{k_i^\downarrow},
$$
where the arrows sort the corresponding exponents in decreasing order. Each inequality follows by bounding each determinant term, with character absolute values at most one. Hence the absolute sum of the Cauchy–Binet terms, including the fixed factor, is at most
$$
 C_1^{T+N}(N!)^2
 \sum_{\ell_1<\cdots<\ell_N}
 \prod_{i=1}^N\ell_i^{-m-1/2-r_i^\downarrow-k_i^\downarrow}.
$$
Put $u_i=m-1+r_i^\downarrow+k_i^\downarrow\ge0$. Split each exponent as $u_i+3/2$ and use $\ell_i\ge i$. The sum is at most $\zeta(3/2)^N\prod_i i^{-u_i}$. This bounds the absolutely convergent infinite Cauchy–Binet expansion, by taking the finite truncations to infinity. Now
$$
 \sum_i u_i=T-N,\qquad
 \sum_i u_i\log(N/i)
 \le (\max_i u_i)(N\log N-\log(N!))=O(LN).
$$
Taking logarithms proves the archimedean bound (1). In particular it gives $\log|\Delta|\le -T\log N+O_C(N^2)$ with linear-size shifts. The contribution of the two alternating determinants is essential: a bound using only the magnitude of each individual coefficient misses this entire leading cancellation. Combining the two sides proves (2).

## 4. Existence of nonzero minors with linear-size shifts, even for prescribed color counts

For the application of (2) one must not choose a minor with arbitrarily large shifts. We prove a uniform linear zero estimate and use it to obtain bounded nonzero choices for every row window. Let $h_d(z)=\sum_{n\ge0}b_{d,n}z^{2n}$; by definition this is the scaled original elliptic function $A_d^{-1}d^{-1} f_d(z/(d\sqrt i))$, with a fixed choice of square root. It is analytic at zero, nonconstant, and meromorphic elliptic. Nonconstancy also follows from the nonzero pole at the primary element 1 in the exact pole formula. Let $A(X,Y)$ be an irreducible algebraic relation for $(h_d,h_d')$ of total degree $\delta$, defining their one-dimensional image. Such a relation exists because both functions lie in the function field of a complex elliptic curve (with its scaled period lattice). Let $C$ be the smooth projective curve with field $\mathbb C(h_d,h_d')$.

We first show $g(C)=1$. The rational differential $dX/Y$ on $C$ pulls back under the finite map from the elliptic curve to the nonzero holomorphic differential $dz$. A pole of a differential on $C$ remains a pole after pullback: at ramification index $e$ its order transforms as $e\,\operatorname{ord}+e-1$. Thus $dX/Y$ is holomorphic and nonzero on $C$, giving genus at least one; Riemann–Hurwitz gives at most one. In particular no nonconstant rational function $R(z)$ can satisfy $A(R,R')=0$, for that would induce a nonconstant rational map from $\mathbb P^1$ to $C$, impossible by Riemann–Hurwitz.

For polynomials $P,Q$ of degree at most $D_0$, with $Q\ne0$, write $M=\operatorname{ord}_0(Qh_d-P)$ and $q=\operatorname{ord}_0 Q$. The expression cannot be identically zero, because $h_d$ is not rational. If $M\le q$ there is nothing to prove. If $M>q$, the rational function $R=P/Q$ is analytic at zero and $h_d-R$ has order $M-q$. If $R$ is nonconstant, the nonzero polynomial $Q^{2\delta}A(R,R')$ has degree at most $2\delta D_0$: use $R'=(P'Q-PQ')/Q^2$ and bound every monomial of $A$. Since $A(h_d,h_d')=0$, its order is at least $2\delta q+(M-q-1)$. Thus $M\le2\delta D_0+1$. If $R$ is constant, $M\le D_0+\operatorname{ord}_0(h_d-h_d(0))$ (if $R\ne h_d(0)$ the difference has order zero). We obtain a fixed constant $C_d$ such that
$$
 \operatorname{ord}_0(Qh_d-P)\le C_d(D_0+1).                    \tag{4}
$$
This elementary genus-one argument supplies the quantitative part rather than relying on mere infinite Hankel rank.

Now use consecutive rows $r_i=i$ for $0\le i<N$. Let $B_d(T)=\sum_{n\ge0}b_{d,n}T^n$, so $B_d(z^2)=h_d(z)$. Suppose the $N$ by $K$ matrix $(b_{d,m+i+k})_{0\le i<N,\,0\le k<K}$ fails to have full row rank. There exist rational $q_i$, not all zero, annihilating each column. Define $Q_0(T)=\sum_{i=0}^{N-1}q_i T^{N-1-i}$. Its product with $B_d(T)$ has coefficients zero at all $K$ indices $m+N-1,\ldots,m+N+K-2$. Let $P_0$ be the truncation below those indices. Then
$$
 \operatorname{ord}_{z=0}(Q_0(z^2)h_d(z)-P_0(z^2))
 \ge 2(m+N+K-1).
$$
Both polynomial degrees are at most $2(m+N)$; (4) excludes this when $K$ is a sufficiently large fixed constant times $m+N$. Take the same constant for both colors. Therefore the columns of *each* original curve with $0\le k<K=O(m+N)$ span $\mathbb Q^N$.

Given $0\le N_1\le N$, choose $N_1$ independent columns from the first spanning set and extend them to a basis with columns from the second spanning set (take $N_1=N$ or 0 for the pure cases). The resulting determinant is nonzero, has exactly the prescribed color counts, and all shifts are $O(m+N)$. For $m=N$ and e.g. $N_1=\lfloor N/2\rfloor$ this gives a genuine mixed nonzero minor with original even row weights $2N,2N+2,\ldots,4N-2$, with $L=O(N)$, for every $N$. It is this very minor to which (2) applies.

## 5. Actual limitation of unconditional all-tame transfer and new net-budget target

For the dense row window just constructed, the all-tame bonus of [4f18c7e2 R1](../../GPT62-ShaPair-4f18c7e2-20261213/results/R1-all-tame-shifted-divided-differences.md) on the raw shifted moments is $V=(1/2+o(1))N^2\log N$ (put $H=2N$ in its formula). Denote its local within-class term by $V_p$. For any one of the actual bounded nonzero *factorial-normalized* mixed minors of §4, (2) proves
$$
 \sum_{p\ {\rm good\ split}}(V_p-v_p(Q\Delta))_+\log p
 \ \ge\ V-O(N^2).
$$
In particular it is false that one can retain the full unconditional raw Vandermonde bonus on these normalized matrices in addition to the factorial denominator certificate of §1. This is a product-formula obstruction on the actual nonzero minors, not a model counterexample. It does not contradict the earlier raw-moment theorem, which has no factorial normalization.

The critical leading $N^2\log N$ archimedean/denominator terms have now been canceled with controlled nonzero choices. The remaining precise target for this route is a *failure-specific* gain on the same actual $Q\Delta$ that exceeds its $O(N^2)$ height bound, or explicit second-order constants that give a strict negative budget. The original depth-four hypothesis under failure of G1 has not been used to infer such a gain. In particular the unconditional all-tame term cannot be imported as that gain. No auxiliary Selmer group, finite-prime table, or unproved external theorem is used. G1 and G2 are still open.

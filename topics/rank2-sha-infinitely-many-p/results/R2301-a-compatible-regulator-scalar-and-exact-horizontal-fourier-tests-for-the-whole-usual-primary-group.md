# R2301 — A compatible regulator scalar and exact horizontal Fourier tests for the whole usual primary group

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-compatible-regulator-scalar-and-exact-horizontal-fourier-tests-for-the-whole-usual-primary-group.md)。以下保留全部证明正文。

# A compatible regulator scalar and exact horizontal Fourier tests for the whole usual primary group

For $389\mathrm a1$ the scalar relating **all** two-place integral modular-symbol moments to the localizations of its two rational points is compatible through the coefficient tower at every admissible study prime. Thus it gives an actual element of $\mathbf Z_p$, including zero. We express its finite-level regulator intrinsically by finite-singular comparison and the Weil pairing. We then compute the full valuation distribution of the genuine two-place integers and every root-averaged additive Fourier coefficient. The averages use the same upper bound for both auxiliary primes. For a finite set of study primes these are product laws at exactly the same pairs of auxiliary primes. An iterated tail criterion detects even an infinite sparse set of study primes with finite, nonzero primary groups of arbitrarily large lengths.

## The local bilinear form and the compatible scalar

Use the curve, primes, primitive roots and real-period integral normalization of the [common-scalar theorem](../notes/2026-12-12-changing-the-auxiliary-pivot-gives-all-quadratic-modular-symbol-moments-one-common-point-regulator-scalar.md). In detail, $E=389\mathrm a1$, the study primes are good ordinary non-anomalous primes outside the fixed full-image, denominator and Tamagawa exceptions, $R_e=\mathbf Z/p^e$, and good auxiliaries have Frobenius $F_\ell$ on $E[p^e]$ conjugate to the unipotent matrix with single free Jordan block. For the simultaneous assertions take any finite set of sufficiently large such primes; as in the [two-place integral comparison](../notes/2026-12-12-one-mixed-modular-symbol-integer-reads-the-usual-primary-lengths-at-several-primes-on-the-same-conductor.md) one can also include the established prime $5$ at depth one. Denote the integral moment by
$$
 M(qr;h_q,h_r)=D_E\sum_{u\in(\mathbf Z/qr)^\times}
       [u/(qr)]_E^+
          \operatorname{ind}_{h_q}(u)\operatorname{ind}_{h_r}(u),
$$
where the primitive roots belong to the multiplicative groups of the two residue fields. The same two global points $P_1,P_2$ form a basis of the Mordell–Weil lattice locally at the study primes. Write $h_p\in\mathbf Z_{\geq0}\cup\{\infty\}$ for the length of the full usual $\Sha(E/\mathbf Q)[p^\infty]$, including $+\infty$ for positive corank.

We fix direct rather than inverse discrete-index conventions. At $\ell$, use the image $g_\ell$ of the chosen primitive root in the local cyclotomic $p$-power quotient $G_\ell$ to read the tensor factor $R_e\otimes G_\ell$. With this convention the local comparison of Kolyvagin scalars and raw moments leaves only a constant factor common to all conductors, as verified in the [integral normalization](../notes/2026-12-12-prescribed-alternating-matrices-multiply-the-genuine-modular-symbol-moments-on-every-face-of-an-old-auxiliary-conductor.md). Consistently inverting every Artin generator changes one sign at each site and leaves all two-place products unchanged. For local finite classes $x,y$, define
$$
 Q_{\ell,e}(x,y)=
   \left\langle x,\ \varphi_\ell^{fs}(y)/g_\ell\right\rangle_{\ell,e}\in R_e.    \tag{1}
$$
The slash means trivializing the cyclic tensor factor by $g_\ell$. The remaining argument in the singular quotient can be represented by any cohomology lift since the finite line is self-annihilating. The local invariant on $p^{-e}\mathbf Z/\mathbf Z$ is written in $R_e$ using $a/p^e\mapsto a$. In dual hyperbolic coordinates $(f_\ell,v_\ell)$ as in the common-scalar result, (1) is $\lambda_\ell f_\ell(x)f_\ell(y)$. It is an intrinsic symmetric bilinear form on the finite line with invertible coefficient.

Write $Q_{\ell,e}^{ab}$ for its value on the local Kummer classes of $P_a,P_b$. For two auxiliaries put
$$
 \mathcal R_{qr,e}=
 Q_{q,e}^{11}Q_{r,e}^{22}+Q_{q,e}^{22}Q_{r,e}^{11}
                              -2Q_{q,e}^{12}Q_{r,e}^{12}.
$$
This is $\lambda_q\lambda_r$ times the square of the determinant of the two point-localization rows. The common-scalar theorem gives
$$
                  M(qr)=c_{p,e}\mathcal R_{qr,e}\quad\text{in }R_e,
       \qquad v_e(c_{p,e})=\min(e,h_p),                              \tag{2}
$$
where $v_e$ denotes the valuation truncated at $e$. In particular the same $c_{p,e}$ works for primes whose two rows both vanish modulo $p$.

For a prime auxiliary at depth $e+1$, (1) reduces to the same form at $e$ under multiplication $E[p^{e+1}]\to E[p^e]$ by $p$. Here are the comparisons. On unramified classes the evaluation is into $T/(F_\ell-1)T$ on either level. The finite-singular map uses the polynomial $Q(F_\ell^{-1})$ with
$$
    (x-1)Q(x)=\det(1-F_\ell x\mid T).
$$
On these Jordan levels the right side is $(1-x)^2$ over the coefficient ring, hence the map is $F_\ell^{-1}-1$, interpreted from coinvariants to invariants. The last identification of invariants with the singular quotient tensored by $G_\ell$ is evaluation on tame inertia, and respects coefficient reduction using the same $G_\ell$ and $g_\ell$. The Weil pairings satisfy $e_{p^e}(pA,pB)=e_{p^{e+1}}(A,B)^p$. Thus the cup products and local invariants compare by multiplication by $p$ in $\mathbf Q/\mathbf Z$, which becomes direct coefficient reduction under the two displayed $R_e$ normalizations. Kummer classes of the fixed points reduce to those at the lower level by the Kummer sequences. This proves compatibility in (1), hence for $\mathcal R$. For the polynomial and inertia conventions see [R. Sakamoto, *On the theory of Kolyvagin systems of rank 0*, J. Théorie Nombres Bordeaux 33 (2021), Appendix A, Proposition A.2 and Definition A.3](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.1189.pdf).

Choose a test pair at level $e+1$ with invertible point-localization determinant by simultaneous affine Kummer and Chebotarev. Its regulator is a unit at both levels. Compare (2) at the two levels using the same integer, generators and local forms. Cancelling only this regulator unit proves $c_{p,e+1}\bmod p^e=c_{p,e}$. Consequently there is a unique
$$
                   c_p\in\mathbf Z_p,\qquad v_p(c_p)=h_p.           \tag{3}
$$
This proof allows $c_p=0$. Changing a primitive root to its $s$-th power, with $s$ coprime to $\ell-1$, rescales both (1) and the raw moment at that place by $s^{-1}$ in $R_e$. It does not change (3).

At any fixed finite set of sufficiently large study primes let $m=\prod p^{e_p}$. For $q,r$ meeting all the Jordan conditions the separate $\mathcal R_{qr,e_p}$ define an element modulo $m$, and (2) is one congruence for a single genuine integer, with coefficient the corresponding projection of $(c_p)_p$. A simultaneous unit-regulator pair exists by adelic affine Kummer. At such a pair the natural map $(\mathbf Z/(q-1))^\times\to(\mathbf Z/m)^\times$ is surjective. Replacing $h_q$ by a suitable primitive power therefore normalizes the regulator to $1$ modulo $m$. The actual resulting integer moment realizes $c_p\bmod p^{e_p}$ at every marked $p$ at once. Existence of these finite congruences by itself imposes no diagonality or rationality on the tuple $(c_p)_p$.

## The determinant and every Fourier coefficient at equal prime cutoffs

For fixed $m=\prod p^{e_p}$ condition both $q$ and $r$ to have the required Jordan Frobenius at all the marked levels. Sample ordered distinct auxiliary primes up to a common $X$ with equal weights. Average uniformly over the primitive root at $q$, using any primitive root at $r$. At any one marked $p$, the truncated valuation of $M(qr)$ has the distribution, as $X\to\infty$, of
$$
                         \min(e,h_p+2K_p),                          \tag{4}
$$
where
$$
 \begin{aligned}
 \Pr(K_p\geq j)&=(1+p^{-1})p^{-j}-p^{-2j-1}=:T_j,\qquad j\geq0,\\
 \Pr(K_p=j)&=(1-p^{-2})p^{-j}(1-p^{-j-1}).
 \end{aligned}                                                       \tag{5}
$$
The $K_p$ for different marked primes are independent for this joint law.

To see why a common cutoff suffices, only the two *fixed* rational points are being localized. Use the single compositum of their Kummer-division fields with the marked torsion fields. Conditional on the common linear Jordan classes, evaluation at an auxiliary prime gives the two entries of a uniform row over $R_e$ at each marked prime, up to multiplication of each row by a local unit. This is the simultaneous affine Kummer assertion of the two-place theorem. More explicitly its translation subgroup supplies every pair of vectors in each $E[p^e]$ with the uniform law, and taking the coinvariant line supplies both row coordinates. The orbit of the row under units of the local line is conjugacy-invariant. Distinct marked primes give independent rows by the full product of their affine translations. The single-prime row-orbit frequencies converge by finite Chebotarev. Two independent draws from a single list of primes up to $X$ have the product empirical law, and excluding their diagonal changes a bounded average by a quantity tending to zero. This proves the joint law for every statistic invariant under individual row-unit changes. It requires no growing-field estimate.

Represent the two uniform rows modulo $p^e$ by reductions of two independent Haar rows in $\mathbf Z_p^2$. The minimum valuation of the first row's coordinates has tail $p^{-2j}$. After removing this content its primitive row can be completed to an invertible matrix over $\mathbf Z_p$. In these coordinates the remaining factor of the determinant is one coordinate of the independent second row, of valuation with tail $p^{-j}$; its law is independent of the first row. Convolution gives (5) for the valuation of the determinant over $\mathbf Z_p$. Reduction truncates the valuation, giving (4) by (2). This includes the rare cases where the first and second rows both vanish modulo $p$.

For a character of exact conductor $p^a$, $1\leq a\leq e$, write $F_{p,a}$ for the limiting mean of its value on the actual integer after primitive-root averaging. It is independent of the choice of primitive character and equals
$$
 F_{p,a}=
 \begin{cases}
 1,&a\leq h_p,\\
 (1+p^{-1})p^{-j}-p^{-2j-1},&a-h_p=2j>0,\\
 p^{-2j-2},&a-h_p=2j+1>0 .
 \end{cases}                                                        \tag{6}
$$
Use $F_{p,0}=1$. In fact the root replacement at $q$ multiplies $M(qr)$ by a uniform unit modulo $m$, since $(\mathbf Z/(q-1))^\times$ surjects onto $(\mathbf Z/m)^\times$. The local unit average of an additive character of conductor $p^a$ is $1$ on integers divisible by $p^a$, $-1/(p-1)$ at valuation $a-1$, and zero at smaller valuations. If $a-h_p=2j>0$, the middle case is impossible and the answer is $T_j$. If $a-h_p=2j+1>0$ the answer is $T_{j+1}-(T_j-T_{j+1})/(p-1)=p^{-2j-2}$. This proves (6). Chinese remaindering gives independent unit multipliers from one primitive root; (4) gives independence of the valuations. Therefore for every additive character on $\mathbf Z/m$ with local conductors $p^{a_p}$, the exact limiting mean is
$$
                                 \prod_{p\mid m} F_{p,a_p}.          \tag{7}
$$
In particular this determines the complete root-averaged residue distribution by Fourier inversion. At $a=1$ the local coefficient is $p^{-2}$ if the full primary group vanishes, and $1$ otherwise. At increasing depth it tends to zero for every finite group, regardless of length; for an infinite group it equals one at every depth. Formula (6) also separates the two parities of the depth beyond the actual finite length.

## A common, terminating cutoff rule as the study primes and their depths grow

Fix a lower threshold beyond the exceptions to adelic independence, and let $\mathcal P$ denote the admissible ordinary non-anomalous primes beyond it. For integers $B\geq2$ put
$$
 m_B=\prod_{\substack{p\in\mathcal P\\p\leq B}}p^B,\qquad
 m_{A,B}=\prod_{\substack{p\in\mathcal P\\A<p\leq B}}p^B\quad(0\leq A<B).
$$
We define one sample cutoff $X(B)$, independent of $A$, of the modular-symbol moments, and of all unknown primary groups. Use the auxiliary primes $q$ common Jordan for $m_B$. Mark each one by the two fixed rational points' row in $\prod_{p\mid m_B}(R_B^2/R_B^\times)$, with the notation meaning row orbits under scalar units over each $\mathbf Z/p^B$. This row orbit can be read from the reductions of the points in $E(\mathbf F_q)/p^B E(\mathbf F_q)$, a free cyclic $\mathbf Z/p^B$-module at a Jordan prime. The Jordan condition itself can be checked by $q\equiv1\bmod p^B$ and $E(\mathbf F_q)[p^B]\simeq\mathbf Z/p^B$: on $E[p^B]$ the first condition gives determinant one, and the second ensures a primitive fixed vector and single nontrivial Jordan block. In a basis starting with this vector the two diagonal entries are one and the upper entry is a unit by cyclicity of the fixed space.

Let $\nu_B$ be the pushforward of independent uniform rows in the finite modules to their unit orbits, explicitly known by finite counting. Choose $X(B)>X(B-1)$ to be the least integer for which the common Jordan list contains at least $B$ primes and its empirical joint row-orbit measure differs from $\nu_B$ by at most $1/B$ in total variation. Start with $X(1)=1$. Testing a candidate involves only finite group and rational-point reduction information and rational inequalities. For every fixed $B$, the finite Chebotarev argument above proves termination. One could take an arbitrarily larger cutoff satisfying the same test. No numerical searches or convergence-rate conjectures enter this existence assertion.

At this single cutoff and for every tail $A$ form the average $H(A,B)$ of $\exp(2\pi i M(qr)/m_{A,B})$ over ordered distinct common primes and over the primitive roots at $q$. For modulus one use the value $1$. Then
$$
 \sup_{0\leq A<B}\left|H(A,B)
             -\prod_{\substack{p\in\mathcal P\\ A<p\leq B}} F_{p,B}\right|
                                          \leq 6/B.                  \tag{8}
$$
Indeed, after the actual root averaging, the function of a pair is bounded by one and depends only on the two marks, by (2) and the Ramanujan sums above. The two independent empirical draws differ from the two ideal draws by total variation at most $2/B$ and hence change an arbitrary bounded expectation by at most $4/B$. Passing to distinct draws costs at most $2/B$ more. This estimate is uniform in all the tail moduli and would hold for every other character of the same full modulus as well.

It follows for each fixed integer $A$ that the single diagonal limit exists and is
$$
 \lim_{B\to\infty} H(A,B)=
 \begin{cases}
 0,&\text{some }p>A,\ p\in\mathcal P,\text{ has finite whole primary group},\\
 1,&\text{every }p>A,\ p\in\mathcal P,\text{ has infinite primary group}.
 \end{cases}                                                        \tag{9}
$$
If one such finite $p$ exists, its individual factor tends to zero while the other factors of (7) lie in $[0,1]$. If none exists every tail factor equals one. Thus the limits are zero for all $A$ precisely when there are infinitely many finite usual primary groups in this fixed curve's admissible prime set. No density for that set of successes, no bound on their finite lengths and no uniform prime-distribution hypothesis are required. In particular a subsequence of these averages bounded away from one on each of arbitrarily remote fixed tails would suffice. The reduction uses admissible ordinary non-anomalous primes, a subset of the study primes allowed in the original existence problem.

The theorem gives the arithmetic frequencies and specifies a size-independent error test for combining them. An analytic bound forcing (9) to take its zero value on arbitrarily remote tails remains open. Published horizontal nonvanishing statements permit the auxiliary conductor and number of derivative factors to vary at a **fixed** $p$. Their conclusion alone supplies no positive deficit in (8) for the quadratic moment on the displayed moving sets of study primes.

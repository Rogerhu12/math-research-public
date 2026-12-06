# R1 — Exact geometric Kummer failure density and a positive-density comparison suffices

**Proved density theorem and conditional implication.** This concerns the actual fixed generalized Jacobian point of #85, not a model and not another curve. It does not prove the proposed comparison. We use the already registered R112 of Astra-ShaPair-053b0974-20261205 (commit 3f68a715d800f24504413c6e64d16d30ee588eab, full proof read), including its joint translation and central commutator assertions. Its numerical candidate note is at 5b7123cd11514d9eafcd36ea92e255cae05d495c. The improvement is to the global quantifier, independently of the proof of the comparison being undertaken by #85.

## 1. Exact local-in-study-prime densities for the actual point

Keep $E=E_{137}$, $K=\mathbf Q(i)$, $P=(-3136/25,77112/125)$, $P'=(-38025/289,2151240/4913)$, $T=[i]P'$, $J=J_{[T]+[-T]}$, and the actual lift $v=[P]-[O]+\iota(\bar\Gamma/\Gamma)$, $\Gamma=1073+840i$, of R112. Write $k=K(\zeta_8,\sqrt{137})$, and let $\mathcal Q$ be the rational primes splitting completely in $k$, omitting the fixed bad reductions and collisions of the original chart. Equivalently these primes satisfy $Q\equiv1\bmod8$ and $(Q/137)=1$ (quadratic reciprocity since $137\equiv1\bmod4$). Let $N_Q=\#E(\mathbf F_Q)$ and $Z_Q=[N_Q]\bar v$ in the split torus. The nonpower property is independent of choosing the conjugate orientation of that torus.

For each sufficiently large odd study prime $p$ let
$$
m_p=\begin{cases}p-1 & p\text{ split in }K,\\p+1&p\text{ inert in }K.\end{cases}
$$
Call $Q$ good for $p$ when $Q\in\mathcal Q$, $Q\equiv1\bmod p$, $p\nmid N_Q$, and $Z_Q\notin(\mathbf F_Q^\times)^p$. A bad congruence is $Q\in\mathcal Q$, $Q\equiv1\bmod p$ but not good for $p$. The finite exceptional primes for each fixed $p$, including $Q=p$, can be ignored in density. The exact relative natural (and Dirichlet) density of bad congruences **inside the congruence ray** $\mathcal Q\cap\{Q\equiv1\bmod p\}$ is
$$
\boxed{\,e_p=\frac1{m_p}+\frac{m_p-1}{m_p p}
=\begin{cases}2/p &p\text{ split},\\2/(p+1)&p\text{ inert}.\end{cases}\,} \tag{1}
$$
In particular relative to all of $\mathcal Q$ the bad congruence density is $e_p/(p-1)\le 2/(p(p-1))$.

**Proof.** By the local Cartan and joint translation proof of R112, for every sufficiently large $p$, $\operatorname{Gal}(k(E[p])/k)=C_p=(\mathcal O_K/p)^\times$, and the finite Galois group $G_p$ of the field obtained by adjoining $J[p]$ and the division fibre $[p]^{-1}v$ contains a central subgroup $U\simeq\mu_p$ fixing $J[p]$ and acting by all torus translations on that fibre. This holds for the specified lift with its actual correction scalar. The determinant of $C_p$ on the two-dimensional $\mathbf F_p$-space $E[p]$ is product in the split case and norm in the inert case. In both it is onto $\mathbf F_p^\times$, and its kernel has order $m_p$.

The determinant-one subset in $G_p$ corresponds to $Q\equiv1\bmod p$. Within it the projection to the determinant-one Cartan is uniform, since all fibres of a surjective finite group homomorphism have the same cardinality. In this Cartan the only element with an eigenvalue 1 is the identity: for a split Cartan the eigenvalues are $a,a^{-1}$, and for an inert Cartan multiplication by $a\in\mathbf F_{p^2}^\times$ has a nonzero fixed vector only when $a=1$. This exactly accounts for the fraction $1/m_p$ with $p\mid N_Q$.

Fix any nonidentity determinant-one element $c$, and any lift $\gamma\in G_p$ of $c$. In the elliptic division fibre $p^{-1}P$ it has a unique fixed point, since the affine linear part $c-1$ is invertible. Above that point the $p$ lifts in $[p]^{-1}v$ form a $\mu_p$-torsor. The determinant-one assumption means $\gamma$ acts trivially on $\mu_p$, so on this torsor it acts by a translation. In the coset $U\gamma$ exactly one member has translation zero; all other $p-1$ members have no fixed point anywhere in the division fibre. The entire fibre above $c$ is partitioned into such cosets. Hence the proportion with no fixed point is exactly $1-1/p$, independent of the other arithmetic coordinates or the correction scalar. Specialization identifies existence of a fixed point with $p$-divisibility of the actual reduced $v$. Since $p\nmid N_Q$, the exact split-torus sequence of rational points (Hilbert 90) identifies the quotient by $p$ with $\mathbf F_Q^\times/(\mathbf F_Q^\times)^p$ and multiplication by $N_Q$ is an automorphism of this quotient. Thus no fixed point is exactly the asserted nonpower condition.

Chebotarev over $k$ gives these proportions as densities of degree-one primes: higher degree primes have density zero. For rational primes splitting completely in $k$, all $[k:\mathbf Q]$ primes over a given $Q$ give the same good/bad predicate: $E,J,v$ are rational, and interchanging the two torus orientations inverts $Z_Q$. The determinant condition and $N_Q$ are also rational. Dividing counts by the fixed degree therefore gives the same relative densities among the rational primes in $\mathcal Q$. This proves (1). In particular the density computation uses a nonidentity Cartan element, not exclusively the element $-1$ used to get existence in R112.

## 2. A global density sieve needing no independence of the Kummer fields

For $F$ a finite set of sufficiently large study primes, the relative density in $\mathcal Q$ of primes $Q$ such that $Q\not\equiv1\bmod p$ for every $p\in F$ is
$$
\prod_{p\in F}\left(1-\frac1{p-1}\right). \tag{2}
$$
Indeed the conductor of the fixed abelian field $k$ divides a fixed integer supported on $2,137$. The cyclotomic fields of the distinct $p$ have coprime conductors, coprime to that fixed conductor, so their residues and the fixed splitting condition are independent by the Chinese remainder theorem and Dirichlet's theorem on primes in arithmetic progressions. This is only congruence independence, **not** an assertion that the varying division fields are linearly disjoint.

Combining (1) and (2) by the union bound gives
$$
\overline d_{\mathcal Q}(\{Q:\text{no }p\in F\text{ good for }Q\})
\le\prod_{p\in F}\left(1-\frac1{p-1}\right)+
\sum_{p\in F}\frac{e_p}{p-1}. \tag{3}
$$
Here the phrase good for $Q$ means the same predicate defined above, and $\overline d_{\mathcal Q}$ denotes upper relative natural density, or upper relative Dirichlet density throughout. All operations in (3) are finite. In particular for every $\eta>0$ and all sufficiently large thresholds $Y$, there is a finite set $F$ of primes $p>Y$ for which the right hand side is $<\eta$: the sum is bounded by $\sum_{n>Y}2/(n(n-1))=O(1/Y)$, while the product can be made arbitrarily small by divergence of the prime reciprocal sum. No Chebotarev uniformity with growing $p$ is needed. This is an unconditional geometric supply theorem for the fixed $v$.

## 3. Positive upper density of the original comparison would already imply a divergent set of successful primes

Let $\mathcal A$ be the subset of $\mathcal Q$ on which the **actual** plus comparison in the #85 note holds,
$$
B_{\mathrm{Im},Q}^{\,4}=Z_Q^{\,\xi_Q},\qquad \xi_Q=\pm1 ,
$$
with the same fixed Brandt angular product and correction scalar. Let
$$
\mathcal S=\{p:\Sha(E_{137}/\mathbf Q)[p^\infty]=0\}.
$$
Then
$$
\boxed{\quad \overline d_{\mathcal Q}(\mathcal A)>0
\quad\Longrightarrow\quad\sum_{p\in\mathcal S}\frac1p=\infty.\quad} \tag{4}
$$
In particular a proof of the proposed comparison on any positive-upper-density set of split auxiliary primes would suffice for the first target, with the stronger conclusion of zero entire primary groups on this divergent set for the single fixed curve $E_{137}$. It need not establish the comparison for all auxiliary primes, or even uniformly on every individual study-prime ray.

**Proof.** At $Q\in\mathcal A$ good for $p$, the comparison implies that the actual $B_{\mathrm{Im},Q}$ is not a $p$th power in $\mathbf F_Q^\times/\mu_4$: raising to 4 and inversion both preserve nonpower for odd $p$. By the original usual-Fitting implication of #85 R112 (which cites its R108 and R107) this gives $p\in\mathcal S$ for every sufficiently large $p$. This uses exactly the original product, not merely its geometric proxy when the comparison is absent.

Assume instead that $\sum_{p\in\mathcal S}1/p<\infty$. Fix a threshold $Y$ larger than all fixed exclusions and any finite set of primes $F$ beyond it. Every $Q\in\mathcal A$ must satisfy at least one of:
(i) $Q\not\equiv1\bmod p$ for every $p\in F$;
(ii) a bad congruence for some $p\in F$;
(iii) $Q\equiv1\bmod p$ for some $p\in F\cap\mathcal S$.
Indeed if (i),(ii) fail then some congruence is good, and by the original implication its study prime belongs to $\mathcal S$. Thus
$$
\overline d_{\mathcal Q}(\mathcal A)
\le \prod_{p\in F}\left(1-\frac1{p-1}\right)
+\sum_{p>Y}\frac{2}{p(p-1)}
+\sum_{\substack{p>Y\\p\in\mathcal S}}\frac1{p-1}. \tag{5}
$$
For fixed $Y$ make the finite product arbitrarily small using (2), and then let $Y\to\infty$. Both tails tend to zero by the assumed convergence and the elementary telescoping bound. This forces upper density zero, a contradiction. The same proof works with upper Dirichlet density because every finite comparison set in (5) has Dirichlet density as well. This proves (4).

For completeness, if the comparison were proved on a relative density-one subset of $\mathcal Q$, the complement has upper density zero, and by (1) it could not remove the positive-density good set for even a single sufficiently large $p$. The existing R112 original Fitting implication would then give $\mathcal S$ cofinite. The finite exceptional primary groups would still require treatment.

## 4. Scope and remaining gap

The new density and finite-window conclusions are unconditional consequences of the registered R112 geometric Kummer theorem. Equation (4) is conditional on a precisely weaker comparison statement than all-prime equality. Neither the 286 finite checks in the note nor the geometry proves that the actual comparison holds on any positive-density set. Nor does (4) by itself give a cofinite successful set. Both original completion criteria remain unmet. No new study prime is asserted successful in this result. No unproved external result, RH/GRH, or altered Kummer local condition is used.

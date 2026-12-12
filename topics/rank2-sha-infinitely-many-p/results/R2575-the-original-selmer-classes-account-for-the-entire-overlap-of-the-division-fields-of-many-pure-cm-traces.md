# R2575 — The original Selmer classes account for the entire overlap of the division fields of many pure CM traces

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-original-selmer-classes-account-for-the-entire-overlap-of-the-division-fields-of-many-pure-cm-traces.md)。以下保留全部证明正文。

# The original Selmer classes account for the entire overlap of the division fields of many pure CM traces

Use $K=\mathbf Q(\sqrt{-3})$, $A:y^2=x^3+225$, and the individual integral traces of [the pure prime-degree trace theorem](../notes/2026-12-12-polynomial-excess-over-half-the-residual-orbit-for-pure-prime-degree-traces-of-the-original-cm-points.md). Fix a sufficiently large study prime $p$. Take distinct source primes $q_1,\ldots,q_m\equiv-1\bmod120$ with $p\parallel q_i+1$, avoiding the bad primes. Assume for each $i$ some rational point on $A$ has nonzero image in $A(\mathbf F_{q_i})/p$. The [fixed-progression sieve](../notes/2026-12-10-many-rank-one-cartan-quotients-with-distinct-large-study-primes-and-no-short-rational-local-relation.md) and its [many-conductors version](../notes/2026-12-10-published-average-bounds-suffice-for-the-fixed-progression-and-many-conductors-per-study-prime.md) provide all these assumptions with the counts in the pure trace theorem.

Let $F_i/K$ be the cyclic degree-$p$ ring class field cut out by the exact order-$p$ characters of conductor $q_i$, $C_i=\operatorname{Gal}(F_i/K)=\langle\sigma_i\rangle$, $F_0=K(A[p])$, and $\delta_i=\sigma_i-1$. Let $T_i$ be the actual integral trace of the original old sum $W_{q_i}$ to the $p$-quotient. In fact $T_i\in A(F_i)$. The local old torus of order $324$ fixes the full old sum, and its image together with the auxiliary group generates the ring class group of conductor $90q_i$. After the integral trace, the complementary subgroup at $q_i$ also fixes the point. These fixed subgroups generate the prime-to-$p$ subgroup, since the fixed old degree is prime to $p$.

Put $\mathcal O_K/p=\prod_w k_w$, with idempotents $e_w$ and residue degrees $f_w=[k_w:\mathbf F_p]$. Take the ordinary point class $\bar T_i$ in $A(F_i)/p$. Define
$$
 L_{iw}=\dim_{k_w} k_w[C_i] e_w\bar T_i,\qquad
 L_i=\max_w L_{iw}.
                                                               \tag{1}
$$
For each slot with $L_{iw}>0$ define the point class
$$
 x_{iw}=\delta_i^{L_{iw}-1}e_w\bar T_i.
$$
Its Kummer class descends uniquely to a class $z_{iw}$ on $K$. We prove
$$
 0\ne z_{iw}\in e_w\operatorname{Sel}_p(A/K),
 \qquad \operatorname{loc}_{q_i}z_{iw}=0\quad\text{if }L_{iw}\ge2 .
                                                               \tag{2}
$$
Write $N_i$ for $F_0F_i$ with all $p$-divisions of the conjugates of $T_i$ adjoined, $N=\prod_i N_i$ for the compositum, and $F=F_0\prod_i F_i$. Then
$$
 \boxed{\ \log_p[N:F_0]=m+\sum_w f_w
 \left(\sum_{i:L_{iw}>0}(L_{iw}-1)
       +\dim_{k_w}\langle z_{iw}:L_{iw}>0\rangle\right).\ }       \tag{3}
$$
In particular the dependence of the indicated original Selmer classes gives the entire degree loss from a product of the separate division fields. The higher commutator groups have no such degree loss. For $a\ge1$ one has
$$
 \log_p|\gamma_{a+1}\operatorname{Gal}(N/F_0)|
       =\sum_{i,w}f_w\max(L_{iw}-a,0),                            \tag{4}
$$
where $\gamma_1G=G$ and $\gamma_{a+1}G=[G,\gamma_aG]$. When at least one slot is active the group has exponent $p$ and nilpotency class $\max_i L_i$.

## The true finite fields and the Kummer modules

For large $p$ the CM action over $K$ on $A[p]$ is contained in $(\mathcal O_K/p)^\times$ and contains a subgroup of bounded index there, by complex multiplication. In particular its $\mathbf F_p$-algebra of scalars is all of $\prod_w k_w$. In the split case a bounded-index subgroup distinguishes the two factors; in the inert case it contains an element outside $\mathbf F_p$. It also contains an element $u$ such that $u-1$ is invertible in every slot: in the split case the union of the two forbidden coordinate subgroups has size at most $2(p-1)$ in a group of order $(p-1)^2$, and the inert case is immediate. The finite degree $[F_0:K]$ is prime to $p$, so $F_0$ is disjoint from $\prod_i F_i$ over $K$. The individual $F_i$ are mutually independent by their disjoint totally ramified source primes.

For clarity, reduction in (1) has the full abelian saturation of the pure trace theorem. Indeed $F_i$ is disjoint from $F_0$ over $K$. The abelian group $\operatorname{Gal}(K^{\rm ab}/F_i)$ therefore contains a central lift of $u$. Multiplication by $u-1$ kills $H^1(\operatorname{Gal}(K^{\rm ab}/F_i),A[p])$ by the central-element identity, and is invertible. Restriction of $H^1(F_i,A[p])$ to $K^{\rm ab}$ is consequently injective. All torsion points of this CM curve are in $K^{\rm ab}$ and its torsion group there is divisible. This proves that $A(F_i)/p$ injects into the reduction of $A(K^{\rm ab})/A(K^{\rm ab})_{\rm tors}$. In particular the largest length in (1) equals the length over $\mathbf F_p$ of the actual point orbit in that larger group. All lengths are $\le p-1$ by the vanishing full trace.

Let $H_i=\operatorname{Gal}(N_i/F_0F_i)$. Evaluating an automorphism on $p$-division points gives the Kummer pairing with the $(\mathcal O_K/p)[C_i]$-span of $\bar T_i$, valued in $A[p]$. It separates the automorphisms by definition and the point classes by the preceding injection. The division field of this span is $N_i$, since all CM endomorphisms are defined over $K$. As $\operatorname{Gal}(F_0/K)$ acts trivially on $F_i$ and its scalar algebra is the entire product, $H_i$ is stable under all those scalars on the target of the pairing. In each slot it is consequently a $k_w$-subspace of the $k_w$-linear dual of $k_w[C_i]e_w\bar T_i$, with values in the one-dimensional $A[p]_w$. Right separation makes that subspace the entire dual. The action of $C_i$ on it is contragredient, since $A[p]$ is rational over $F_0$. In particular each active $w$ contributes exactly one block of length $L_{iw}$.

The only new ramification over $F_0$ relevant to separating these fields is at the source primes. At $q_i$, $F_i/K$ is totally ramified of degree $p$, $F_0/K$ is unramified and $N_i/F_0F_i$ is unramified. For the latter assertion, at any good prime different from $p$ multiplication by $p$ on the abelian scheme is finite étale and points extend to integral sections. The same argument makes $N_j/F_0$ unramified at $q_i$ whenever $j\ne i$. Possible ramification at $p$ or at the fixed bad primes is permitted throughout.

## Descent to the original Selmer group

The nonzero point class $x_{iw}$ is $C_i$-invariant. Since $A(F_i)[p]=0$ by the CM image and prime-to-$p$ disjointness, inflation–restriction gives the asserted unique descent. Away from $q_i$ its local condition is finite. At good primes this follows by descending through an unramified extension. Restriction on local Weil–Châtelet groups for such an extension is injective by Tate duality and surjectivity of the point norm. The norm is onto on the special fiber by Lang's theorem, and on the positive formal filtration by surjectivity of the residue field traces and completeness. This includes the places above $p$. At the fixed bad places the full residual $H^1$ vanishes for sufficiently large $p$, by local duality, the local Euler characteristic and the absence of local $p$-torsion. These are the usual [local descent facts for the original old sums](../notes/2026-12-11-two-cubic-twists-alternate-on-the-self-cm-orbit-and-the-exact-parity-of-the-nontorsion-old-sums.md).

At the unique place of $K$ over $q_i$, choose a rational point with nonzero finite value as in the hypotheses. Its value and the value of its multiple by $[\sqrt{-3}]$ span the two-dimensional finite local space. Indeed Frobenius over $\mathbf F_{q_i}$ has distinct eigenvalues $1,-1$ modulo $p$, the rational point gives the positive line, and the CM multiplication interchanges the lines. Quadratic restriction from $\mathbf Q_{q_i}$ preserves nonzero values. The finite local condition is self-annihilating under local Tate duality. Global reciprocity paired with these two point classes shows that the local class of $z_{iw}$ is finite also at $q_i$. If $L_{iw}\ge2$, the class $x_{iw}$ is a first difference, hence reduces to zero since the extension $F_i/K$ is totally ramified. A formal-group point at $q_i\ne p$ is locally $p$-divisible. The finite local class downstairs restricts to zero, and restriction on finite classes here is injective because the residue field is unchanged. This proves (2).

## The only shared subfields

Fix inertia over $q_i$ in $N/F_0$. Its image has order $p$: inertia injects into the product of its images on all $N_j$, and only the $i$-th image is nontrivial, of order $p$. Choose its generator $\tau_i$ inducing $\sigma_i$. Different $\tau_i$ commute as they act on disjoint factors of this product. Consequently $\operatorname{Gal}(N/F_0)=H\rtimes\prod_i\langle\tau_i\rangle$ with $H=\operatorname{Gal}(N/F)\subset\prod_i H_i$. Each projection $H\to H_i$ is onto: the intersection $N_i\cap F$ is $F_0F_i$, since inertia at every other $q_j$ fixes $N_i$ and these inertia groups in $F/F_0$ generate the complement. Thus
$$
  (\tau_i-1)^a H=(\sigma_i-1)^a H_i\quad(a\ge1)
$$
as subgroups supported on the $i$-th factor. Since $H$ is elementary abelian, the lower central series gives (4) by induction. The norm of $C_i$ kills $H_i$ since $L_{iw}\le p-1$. The norm of every nonidentity element of the section acts as zero on each component of $H$ (on fixed components it is multiplication by $p$). The semidirect product therefore has exponent $p$.

Let $J_i$ be the largest subextension of $N_i/F_0$ unramified at $q_i$. Here and below this means the largest **Galois** such subextension, the fixed field of the normal closure of the inertia group. Then $\operatorname{Gal}(J_i/F_0)=H_i/(\tau_i-1)H_i$, of order $\prod_{w:L_{iw}>0}|k_w|$. Over $F_0$ the restrictions of the $z_{iw}$ are homomorphisms to $A[p]_w$. They cut out fields in $N_i$, since restriction to $F_0F_i$ gives precisely the Kummer class of $x_{iw}$ and $G_{N_i}\subset G_{F_0F_i}$. They are unramified at $q_i$ by (2). Their joint image over $F_0$ is all the active slots: the restrictions are nonzero by prime-to-$p$ injectivity, the image is stable under the full scalar algebra, and the slots are distinct simple modules. Their compositum is therefore $J_i$.

For all sources together, the image of $H$ modulo $\bigoplus_i(\sigma_i-1)H_i$ is exactly the joint Galois group of the $J_i$ over $F_0$. Indeed restriction to the product of the individual coinvariants has the indicated kernel, and all $\tau_i$ act trivially there. In a fixed slot the joint image has $k_w$-dimension equal to the dimension of the span of the original $z_{iw}$. A relation on the image is exactly a linear relation on their restrictions, and restriction to $F_0$ is injective. Different slots separate under the scalar action. Taking the degree of $F/F_0$, the missing dimensions of the individual blocks, and this last joint image proves (3).

For the large study primes in the pure trace theorem one obtains genuine exponent-$p$ division groups of class $>p/2$ by a power-sized excess. A single active slot of length $p-1$ is equivalent to nonzero complete first derivative of $W_{q_i}$ in the saturated abelian point group and implies vanishing of the usual $\Sha(A/\mathbf Q)[p^\infty]$ at these nonexceptional primes. Formula (4) shows precisely why forming composita of these independent sources cannot raise that nilpotency class beyond the largest single-source value. Whether it reaches $p-1$ for infinitely many $p$ remains open.

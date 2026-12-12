# R2408 — A pure mixed ray extension of the permanent point field with exact unit residues and relative root discriminant

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-pure-mixed-ray-extension-of-the-permanent-point-field-with-exact-unit-residues-and-relative-root-discriminant.md)。以下保留全部证明正文。

# A pure mixed ray extension of the permanent point field with exact unit residues and relative root discriminant

Keep $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and the permanent point fields of [R2404](../notes/2026-12-12-the-minimum-common-point-field-of-all-permanent-cm-paths-and-an-exact-horizontal-root-discriminant-ratio.md). At each sufficiently large split $p$, choose a prime $\pi_p$ of $K$ and let $r_p=1+\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty]$. For a finite set $P$ with at least two such primes, let $M$ be the joint minimum common point field of their permanent nodes of depth one. Thus $[M:K]=\prod_{p\in P}p^{r_p}$. Write $\mathfrak n=\prod_{p\in P}\pi_p$ and $K_{\mathfrak n}$ for the ordinary ray class field of $K$ of this squarefree modulus. The compositum $MK_{\mathfrak n}/M$ is an actual abelian extension with group
$$
                     \left(\prod_{p\in P}\mathbf F_p^\times\right)/
                                     \mathcal O_K^\times,                \tag{1}
$$
where the order-six unit group embeds by its simultaneous reductions. Its ramification and ray modulus in $M$ have an explicit description.

Above each $\pi_p$, let $\mathcal V_p$ be the primes of $M$ with ramification index one, and set $\mathfrak m=\prod_p\prod_{w\in\mathcal V_p}w$. The relative extension has conductor exactly $\mathfrak m$. At each of its prime divisors over $p$ the inertia order is $p-1$. Every global unit $u\in\mathcal O_M^\times$ satisfies
$$
        \prod_{w\in\mathcal V_p}
             N_{\kappa(w)/\mathbf F_p}(\bar u_w)
                     =\overline{N_{M/K}u}\ \text{in }\mathbf F_p^\times
                                  \quad\text{for all }p\in P.           \tag{2}
$$
The tuple on the left runs through precisely the reductions of the *same* six roots of unity. The kernel of the ray-to-ordinary class-group map for $M$ therefore already surjects onto the entire group (1). For a single study prime the distinguished prime $w$ of the point field has residue field $\mathbf F_p$ and the image of all global units in $\mathbf F_p^\times$ is exactly $\mu_6$, regardless of $r_p$.

With absolute root discriminants and no auxiliary base change the exact relative contribution for $|P|\ge2$ is
$$
              \log\frac{\operatorname{rd}(MK_{\mathfrak n})}
                              {\operatorname{rd}(M)}
               =\frac12\sum_{p\in P}\left(1-\frac1{p-1}\right)
                                              \frac{\log p}{p^{r_p}}.    \tag{3}
$$
For $P$ all the study primes up to $X$, this quantity is unbounded if and only if the primes where the usual primary group is finite have divergent sum $\sum(\log p)/p$. In particular an unconditional proof of unboundedness of these relative root discriminants, at *any* rate, would suffice for the original infinitude. The statement uses a lower bound on a specified abelian extension rather than an upper bound on the point-field discriminants.

## The distinguished local factors and the mixed unit condition

The local point algebra of the $p$-factor above $\pi_p$ is the linear action of $\mathbf F_p^\times$ on $\mathbf F_p^{r_p}$ by R2404. The place for the zero vector has completion $K_{\pi_p}$ and is unique with ramification index one. Each nonzero orbit has completion the totally tamely ramified one-slot linear field of degree $p-1$ over $K_{\pi_p}$. The point fields for the other study primes are unramified at $\pi_p$. Consequently the exceptional places $\mathcal V_p$ have total residue degree
$$
                 \sum_{w\in\mathcal V_p}[\kappa(w):\mathbf F_p]
                                     =[M:K]/p^{r_p},                   \tag{4}
$$
and all remaining places there have ramification index $p-1$.

For any unit, the residue of its global norm equals the product of its residue-field norms over $\pi_p$, each raised to the local ramification index. This follows either from the local norms or from the determinant on the successive residue-field quotients of the local integer rings. Every index $p-1$ term is one in $\mathbf F_p^\times$, proving (2). The global norm lies in $\mathcal O_K^\times$. Conversely constants from $\mu_6$ realize the whole group since the degree $\prod p^{r_p}$ is $1$ modulo $6$. At a single study prime this gives the asserted equality in its unique distinguished residue field.

The map $(\mathcal O_M/\mathfrak m)^\times\to\prod_p\mathbf F_p^\times$ taking these products is onto. Finite-field norms are surjective and the prime divisors of the modulus are distinct. By (2) the image of the unit group is precisely diagonal $\mu_6$. Quotienting by units gives the asserted surjection from the ray-to-class kernel. Its order contribution is at least $\prod(p-1)/6$, with only one factor of six for the entire modulus. In the single-prime case the kernel itself has order $(p-1)/6$.

## The actual ray field and its different

The class number of $K$ is one, so the class field of $\mathfrak n$ has group (1) via local reciprocity. It is linearly disjoint from $M$ over $K$. Indeed the normal closure of $M$ has Galois group a product of the affine groups $U_p\rtimes\Delta_p$, with $U_p=\mathbf F_p^{r_p}$ and $\Delta_p=\mathbf F_p^\times$. Its derived group is $\prod U_p$ and $M$ is fixed by a complement $\prod\Delta_p$. Therefore $M$ has no nontrivial subextension abelian over $K$. This proves disjointness from the Galois abelian ray field.

For $|P|\ge2$ the local residue-unit factor $\mathbf F_p^\times$ injects into (1), since a diagonal root of unity trivial at any other study prime is already one. The ramification of $K_{\mathfrak n}/K$ there is tame of index $p-1$. After the unramified base change at each exceptional completion it keeps this inertia order. At every other completion over $\pi_p$, the point field already has tame index $p-1$ and the base change of the ray extension is unramified. One may see the latter fact after going over the maximal unramified extension, where the tame extension of a given prime-to-$p$ degree is unique. There is no ramification away from $\mathfrak n$. This proves the conductor assertion. The quotient on the ray class group just described agrees, up to the Artin reciprocity convention, with this compositum: functoriality under the idele norm identifies its restriction on the residue-unit factors with the maps of (2).

For an abelian tame local extension of inertia order $e$, the discriminant exponent divided by its degree, summed over all primes above a place, is $1-1/e$. Apply this with $e=p-1$ at all exceptional places in (4) and use the relative discriminant formula for absolute root discriminants. Since $[M:\mathbf Q]=2[M:K]$, the result is (3). For one prime the ray-field inertia order over the distinguished place is instead $(p-1)/6$.

If $s_p=r_p-1$ is positive, it is even and its term in (3) is $O((\log p)/p^3)$. These terms sum absolutely. At $s_p=0$ the summand equals $\tfrac12(\log p)/p$ up to a summable error. This gives the stated if-and-only-if and the sufficient infinitude criterion. It requires only the original permanent point fields and the pure base ray fields.

## Absolute conductors stabilize with the depth of the point field

At one $p$ let $M_m$ be the minimum common point field for the permanent nodes of depth $m$, and $F_m=K(E[\pi^m])$. Write $r=r_p$. The Galois group of $M_mF_m/M_m$ is identified with $\Delta_m=(\mathbf Z/p^m)^\times$. Fix a character of $\Delta_m$ of exact local conductor exponent $k$ at $\pi$, with $1\le k\le m$. Its pullback to $M_m$ by the idele norm has a conductor ideal whose *absolute norm* has $p$-adic valuation
$$
                      \sum_{i=0}^{k-1}p^{ir}
                           +\frac{p^{(k-1)r}-1}{p-1}.                    \tag{5}
$$
In particular this integer is independent of $m$ for $m\ge k$. At tame level $k=1$ it equals one even as the degree of the point field tends to infinity. Only the connected prime can contribute to this valuation.

To verify (5), the complete local algebra over $\pi$ has one copy of $K_\pi$ for zero, and $a_j=(p^{jr}-p^{(j-1)r})/\varphi(p^j)$ copies of the totally ramified degree-$e_j=\varphi(p^j)$ linear field $F_{j,\pi}$ for $1\le j\le m$. For $j\ge k$ the restriction of the character is unramified. If $1\le j<k$, its conductor exponent on $F_{j,\pi}$ equals
$$
                         e_j k-v_\pi\mathfrak d(F_{j,\pi}/K_\pi)
                                    = e_j(k-j)+p^{j-1}.
$$
Indeed induce the restricted character back to $K_\pi$. By the projection formula it is the sum of the given character times all characters of $\operatorname{Gal}(F_{j,\pi}/K_\pi)$. Each twist has conductor $k$ since the lower conductors are at most $j$. The Artin conductor induction formula subtracts exactly the different exponent shown, with residue degree one. On the zero orbit the conductor exponent is $k$. Summing gives
$$
    k+\sum_{j=1}^{k-1}(p^{jr}-p^{(j-1)r})(k-j)
          +\frac1{p-1}\sum_{j=1}^{k-1}(p^{jr}-p^{(j-1)r}),
$$
which telescopes to (5). This calculation concerns the norm of the conductor itself, before division by the growing point-field degree. It supplies no lower bound forcing the horizontal series (3) to diverge.

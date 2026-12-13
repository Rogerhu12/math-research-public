# R2805 — A height gap for the ordinary points of every small alternating splitting field and rigidity of its torsor

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-height-gap-for-the-ordinary-points-of-every-small-alternating-splitting-field-and-rigidity-of-its-torsor.md)。以下保留全部证明正文。

# A height gap for the ordinary points of every small alternating splitting field and rigidity of its torsor

Fix a CM elliptic curve $E/\mathbf Q$. Take a field $D/\mathbf Q$ of degree $n\ge8$ with normal closure $M$ acting by $A_n$ or $S_n$ on its embeddings. Let $X/\mathbf Q$ represent a **usual class of exact order $n$**, and let $R\in X(D)$. Write
$$
             H_R=\widehat h\left(\frac1n\sum_j(R_i-R_j)\right)
$$
using the conjugates in any order. Use the same convention for points $Q$ on $E$. For each $\epsilon>0$,
$$
  \boxed{\qquad H_R H_Q\gg_{E,\epsilon} n^{-1-\epsilon}
                    \quad\text{for every }Q\in E(D)\setminus E(\mathbf Q).\qquad}        \tag{1}
$$
In particular, along any sequence with $H_R\le n^{-1+o(1)}$, **every** new point of this degree-$n$ field has absolute height at least $n^{-o(1)}$. Here and below the latter bound means $\gg_\epsilon n^{-\epsilon}$ for every fixed $\epsilon>0$ eventually. The assertion applies to each field in [R2790](../notes/2026-12-12-exponentially-many-independent-minimal-point-fields-at-every-height-budget-on-one-elliptic-covering.md) at budget $O(n\log n)$ for an exact-period class. By [R2801](../notes/2026-12-13-independent-alternating-groups-on-almost-full-blocks-of-every-small-prime-power-cm-splitting-orbit.md) it also applies to arbitrary small minimal rational representatives at large primes with bounded power exponent: over the fixed good CM field their degree is preserved by the period and the alternating subgroup there is contained in the rational group.

For every fixed $\delta>0$ and all sufficiently large $n$, **at most one** point of $X(D)$ modulo $E(\mathbf Q)$ satisfies $H_R\le n^{-1/2-\delta}$. In the same prescribed degree-$n$ linear system even the rational translation vanishes when $E(\mathbf Q)[n]=0$. In particular distinct small divisors in that system necessarily have distinct normal closures. This is an exact rigidity statement within this height range, in contrast to an upper bound on the number of collisions. The period condition matters: the trivial torsor also has degree-$n$ symmetric representatives of height $O_E(\log(2n)/n)$ with trace zero for the original point on $E$, by applying [R2778](../notes/2026-12-12-small-symmetric-splitting-points-on-every-odd-elliptic-selmer-covering-including-multiplicative-reduction.md) to $[n]$ for odd $n$.

## A rational lattice of differences

Work with $G=\operatorname{Gal}(M/\mathbf Q)$, $J=\operatorname{Gal}(M/D)$. Consider the additive group of crossed homomorphisms
$$
       z:G\to E(M),\qquad z(gh)=z(g)+g z(h),\qquad z|_J=0.
$$
They give well-defined $z_i$ on the $n$ left cosets $gJ$, with $z_1=0$ for the distinguished coset. Put $H_z=\widehat h(z_i-\bar z)$ with $\bar z=n^{-1}\sum_i z_i$ in the rational point space. This is independent of $i$ by the translation law. In particular $z_R(g)=gR-R$ and $z_Q(g)=gQ-Q$ give exactly the heights above. The image of $z_R$ in the Weil–Châtelet group has order $n$, while that of $z_Q$ is zero.

A torsion-valued such cocycle vanishes. Indeed $A_n$ acts trivially on $E(M)_{\rm tors}$. Otherwise by simplicity it acts faithfully on a primary factor and then on its quotient modulo the corresponding prime $\ell$, since the congruence kernel on a finite abelian $\ell$-group is an $\ell$-group. This would embed $A_n$ into $\mathrm{GL}_2(\mathbf F_\ell)$, impossible by order for $\ell=2$ and by the elementary abelian group of rank three of even products of four disjoint transpositions for odd $\ell$, as in R2786. Hence the restriction to $A_n$ is a homomorphism into an abelian group, thus zero. Since $G=A_n J$, this proves vanishing. It follows that the cocycle group is a lattice, using Mordell–Weil and its inclusion in a finite power of $E(M)$. For every nonzero element the $n$ entries are distinct modulo torsion: equality modulo torsion is an invariant equivalence relation for a doubly transitive action and the constant alternative was just excluded.

Let $K=\operatorname{End}^0 E$. On extending the ground field to $K$ the permutation image still contains $A_n$. For any nonzero $z$ the $K$-linear map from the augmentation module on $n$ letters sending $e_i-e_j$ to $z_i-z_j$ modulo torsion is equivariant for this image. The augmentation module is absolutely irreducible by double transitivity, and the map is injective. For each fixed $t<n$ use $t$ such differences to one common coset. The tuple costs at most $n^{t+1}$ in field degree over $K$ since any element fixing the involved cosets fixes the differences. All heights are at most $4H_z$. The CM Lehmer argument of [R2777](../notes/2026-12-12-a-sharp-height-exponent-without-a-normality-condition-and-large-relative-degrees-for-every-pair-of-conjugates.md), using [Carrizosa's Theorem 0.2](https://www.numdam.org/item/CRMATH_2008__346_23-24_1219_0.pdf) on $E^t$, gives uniformly
$$
                          H_z\gg_{E,\epsilon} n^{-1-\epsilon}.           \tag{2}
$$
Indeed take $1/t<\epsilon/2$ and absorb the logarithmic loss in the remaining exponent. For bounded $n$ the estimate follows from Northcott applied to a nontorsion difference of bounded degree.

## Two different lattice directions

If $z,w$ are independent in the rational lattice, their augmentation maps have images in direct sum over $K$. Otherwise the images coincide by irreducibility and the maps differ by a scalar in $K$ by Schur's lemma. Applying complex conjugation to all pairs of entries replaces the scalar by its conjugate and just permutes the ordered pairs, so the scalar is rational. Clearing denominators would give a torsion-valued crossed homomorphism vanishing on $J$, hence zero, a contradiction.

Consequently for the same $t+1$ cosets we have $2t$ independent differences at joint degree at most $n^{t+1}$. The resulting product estimate is
$$
                        H_z H_w\gg_{E,\epsilon} n^{-1-\epsilon}.          \tag{3}
$$
To check the height balancing, put $h=\min(H_z,H_w)$ and divide each of the $t$ differences in the larger row by $\lceil\sqrt{\max(H_z,H_w)/h}\rceil$. Independence persists, the new heights are at most $4h$, and the degree is at most $4^t n^{t+1}(H_zH_w)^t h^{-2t}$. The same theorem in dimension $2t$ for any $\eta>0$ gives
$$
          (H_zH_w)^t\gg n^{-(t+1)} h^{\,2t-1/(1/(2t)+\eta)} .
$$
Apply (2) with exponent loss one. Take $t$ sufficiently large and then $\eta$ sufficiently small to obtain (3). This argument does not require independent classes in the Weil–Châtelet group.

## The dependent case detects the period

Since $Q$ is not rational, $z_Q\ne0$. In the only case left take a primitive generator $w$ of the rank-one saturation of $z_R,z_Q$ in the lattice. Write $z_R=a w$, $z_Q=b w$ for nonzero integers $a,b$. Mapping to the Weil–Châtelet group shows $n\mid b$: the order of the class of $w$ divides $|b|$ and is a multiple of $n$. Thus $H_Q\ge n^2 H_w$, $H_R\ge H_w$, and (2) with a sufficiently small exponent loss proves (1) in this case as well.

If $R,R'$ are two small representatives in $X(D)$, take $Q=R'-R$. Then $H_Q\le 2H_R+2H_{R'}$. The upper bounds contradict (1) with $\epsilon<2\delta$ unless $Q$ is rational. Their orbit divisors in one linear system then give $nQ=0$. Finally, if two degree-$n$ orbits with these natural groups have the same normal closure, their embeddings can be matched in one degree-$n$ subfield, since automorphisms of $A_n$ and $S_n$ for $n\ge8$ are induced by permutations. This gives the asserted normal-closure conclusion.

The separation is between the small torsor representatives and the ordinary elliptic points of their own fields. It remains to force a new elliptic point violating it if the usual class belongs to an infinite divisible primary.

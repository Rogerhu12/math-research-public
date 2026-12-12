# R2559 — Canonical inert division realizes every genuine adelic digit limit at vanishing height with an exact degree and residue cost

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-canonical-inert-division-realizes-every-genuine-adelic-digit-limit-at-vanishing-height-with-an-exact-degree-and-residue-cost.md)。以下保留全部证明正文。

# Canonical inert division realizes every genuine adelic digit limit at vanishing height with an exact degree and residue cost

Put $E=E_1:y^2=x^3+1$, with all its CM defined over the fixed old field $F\supset K=\mathbf Q(\sqrt{-3})$. Use the strong ordinary study primes $r$, the two weight-zero division-difference coordinates $\mathfrak d_r$, and the fixed inert good external prime $q$ of [the two-generated fixed field](../notes/2026-12-12-one-two-generated-fixed-field-with-zero-whole-weil-chatelet-primary-and-prime-supported-division-differences-of-the-original-points.md). Write $k_0$ for its old residue field, $m=(-q)^f$ for the scalar Frobenius on $E$ over $k_0=\mathbf F_{q^{2f}}$, and $g_1,g_2=h^{-1}g_1h$ for the two chosen Frobenius lifts. Both fix the compositum $L$ of the original ordinary orbit fields. The field fixed by their closed generated subgroup is $L_*$. At the chosen external place and all its conjugates each finite subextension of $L/F$ splits completely. For the claims about degree below one can simply take $P$ in the compositum of finitely many of the pure tame orbit fields. More generally the proof applies to $P\in E(L)$ when $F(P)$ is unramified at the auxiliary prime below.

Choose one inert rational prime $\ell>3$ away from $q(m-1)$, the old bad places and the discriminant of $F$. It stays fixed for all study primes and all precisions. For $P\in E(L)$ and $k\ge0$ there is a unique $g_1$-fixed point $R_k(P)$ satisfying $[\ell^k]R_k(P)=P$. It belongs to $E(L_*)$. The compatible additive maps satisfy
$$
 \mathfrak d_r(R_k(P))=\ell^{-k}\mathfrak d_r(P),\qquad
 \widehat h(R_k(P))=\ell^{-2k}\widehat h(P).                       \tag{1}
$$
All points in (1), for all inputs and depths, lie in a single subfield of $L_*$ whose normal closure over $F$ is contained in a metabelian extension.

For a nontorsion $P$ as above let $M=F(P)$ and let $e$ be the largest integer $j$ for which $P\in[\ell^j]E(M)$. If $M$ is unramified at $\ell$, put $b=(k-e)_+$. Then
$$
 [F(R_k(P)):M]=[F^{\rm ab}(R_k(P)):F^{\rm ab}]=\ell^{2b}.
                                                                    \tag{2}
$$
The full relative conjugacy orbit is $R_k(P)+E[\ell^b]$. At any one of the marked external prolongations exactly one of its $\ell^{2b}$ points has reduction in $E(k_0)$. For each $1\le j\le b$ precisely $\ell^{2j}-\ell^{2j-2}$ of its points differ from $R_k(P)$ by a point of exact order $\ell^j$, and each of these reductions has exact relative field degree $\operatorname{ord}_{\ell^j}(m)$. In particular, writing $c_F>0$ for the abelian nontorsion height gap, for $k\ge e$ one has
$$
    [F(R_k(P)):M]\,\widehat h(R_k(P))
                   =\widehat h(R_e(P))\ge c_F .                    \tag{3}
$$

## Two fixed Frobenius lifts and one auxiliary prime

The Tate module of $E$ over $F$ is a rank-one CM module and the torsion field is abelian. Hence on $H=G_{F^{\rm ab}}$ the $\ell$-adic Kummer cocycle of any $P\in E(L)$ is a continuous homomorphism to the additive pro-$\ell$ group $T_\ell E$. The element $h$ used for the pair consists of the simultaneous study-prime projections of the weight-zero local commutators. Explicitly it is obtained from products of their powers by the elements of $\widehat{\mathbf Z}$ supported at the single respective ordinary study primes. Each power, every product and every profinite limit used in this construction therefore has zero image under this homomorphism. Thus $h$ fixes **every** $\ell^k$-division of $P$.

On the torsor of these divisions $g_1$ has linear part $[m]$ on $E[\ell^k]$. Since $m-1$ is a unit at $\ell$, this affine action has exactly one fixed point. Uniqueness implies compatibility with $[\ell]$ and additivity in $P$. The fixed point is also fixed by $g_2$. The two ordinary $r$-division sections are similarly additive on $E(L_*)$ since $m-1$ is a unit at every study prime under consideration. Their difference gives the first equality of (1) by applying $[\ell^k]$; the second follows from quadraticity. All these points belong to the extension of $F^{\rm ab}$ formed by adjoining all the $\ell$-power divisions of $E(L)$. This extension is Galois over $F$ since $L/F$ is abelian, and abelian over $F^{\rm ab}$ by the Kummer homomorphisms, so it has the asserted metabelian bound.

## Exact relative Kummer degree

Keep $M$ unramified at $\ell$, fix an $\ell$-adic place, and set $\mathcal O=\mathcal O_{K,\ell}$. The mod-$\ell$ inertia image over $M$ equals $(\mathcal O/\ell)^\times$. Here is a direct check. The reduction is supersingular since $\ell\equiv2\bmod3$ and the cube map on $\mathbf F_\ell$ is bijective, giving trace zero. In the integral formal parameter over the unramified completion, $[\ell](t)$ has linear coefficient $\ell$ and first nonzero reduced term of degree $\ell^2$. All $\ell$-torsion reduces to the origin. The Newton polygon gives valuation exactly $1/(\ell^2-1)$ for each nonzero torsion parameter. The ramification index of the full torsion field is thus at least $\ell^2-1$, and the CM image is already contained in the group of that order. In particular some element $u$ of the $\ell$-adic image over $M$ has residue generating $(\mathcal O/\ell)^\times$. Its residue generates $\mathcal O/\ell$ as an algebra, so $\mathbf Z_\ell[u]=\mathcal O$ by reduction and Nakayama.

Let $J$ be the Kummer image of $H$ for $P$ in $T_\ell E\simeq\mathcal O$. Conjugation by $G_M$ preserves it and acts on it through the CM character, since $P$ is $M$-rational. As a closed additive subgroup it is a $\mathbf Z_\ell$-submodule. Stability under $u$ makes it an $\mathcal O$-ideal. Its image modulo $\ell^j$ is zero exactly when some, equivalently every, $\ell^j$-division of $P$ belongs to $E(F^{\rm ab})$.

Such divisibility descends to $M$ at the same exponent. Indeed, the Kummer cocycle from a division in $F^{\rm ab}$ now factors through the abelian group $\operatorname{Gal}(F^{\rm ab}/M)$. An element $s$ of this group with CM scalar $u$ has $s-1$ invertible on $E[\ell^j]$. For any cocycle $c$ on this group, commutativity gives $(s-1)c(g)=(g-1)c(s)$; subtract the coboundary of $(s-1)^{-1}c(s)$ to obtain zero. Thus $P$ has an $M$-rational division at the same depth, unique since $E(M)[\ell]=0$. It coincides with $R_j(P)$, as $g_1$ fixes $M$. Mordell–Weil finite generation makes $e$ finite for a nontorsion point. It follows that $J=\ell^e\mathcal O$.

Modulo $\ell^k$ this ideal gives exactly $\ell^{2b}$ translates over $F^{\rm ab}$. Over $M$, $R_k(P)$ for $k\ge e$ is an $\ell^{k-e}$-division of the $M$-rational point $R_e(P)$, giving the matching upper bound. Also $M\subset F(R_k(P))$ by multiplication, which proves (2). Formula (3) follows from (1) and the [Baker–Silverman height bound](https://arxiv.org/abs/math/0312393) on $F^{\rm ab}$.

At either chosen external place the original $P$ is rational over the old completion. Prime-to-$q$ division for good reduction is unramified there, by finite étaleness on the good integral model and properness of $E$. The selected $R_k(P)$ is therefore rational in the old completion as well, because it is fixed by the corresponding Frobenius lift. Its relative conjugates have reductions translated by distinct $\ell^b$-torsion points. This torsion specializes injectively and Frobenius acts on it by $m$. The residue-degree assertions follow at once, including uniqueness over $k_0$.

## Simultaneous small-height limits

Take any tuple $(y_r)_r\in\prod_r T_r E$ of ordinary two-slot readings. There is a sequence of actual points in the fixed subfield above such that their readings tend to $y_r$ at each study prime, their canonical heights tend to zero, and the points tend to the elliptic origin in both marked external $q$-adic embeddings. This applies in particular to a tuple made from the original ordinary angular central digits. Each point has only finitely many nonzero study-prime readings.

To prove this, exhaust the study primes and precisions by finite windows. In window $i$ multiply the raw input point by $b_i=|m-1|q^i$ to put it in a shrinking formal neighborhood at both embeddings: $|m-1|$ kills $E(k_0)$ by scalar Frobenius and $[q^i]$ tends uniformly to zero on the formal group of the fixed local field. As $b_i$ is a unit at the study primes, first choose the raw finite sum of genuine pure tame points to realize the desired window divided by $b_i$, using [the unweighted tame orbit theorem](../notes/2026-12-12-one-unweighted-tame-cm-orbit-realizes-all-genuine-division-digits-with-height-independent-of-the-study-prime-apart-from-its-logarithm.md). Denote the resulting multiple by $P_i$. Choose $k_i$ arbitrarily large with $\ell^{k_i}\equiv1$ modulo every precision in window $i$. Then $R_{k_i}(P_i)$ gives the identical readings there, has height less than $1/i$ if $k_i$ is large enough, and is still in the same shrinking formal subgroup at each marked embedding. Indeed $[\ell]$ is invertible on the old local group and on every formal parameter subgroup. Equation (1) preserves the zero readings outside its finite support.

Thus two marked external embeddings and the full collection of local target limits permit canonical heights tending to zero. Equation (2) and the residue count identify the precise cost on each fixed nontorsion input. Requiring all conjugates to remain in the original fixed residue field at just one of these places rules out every step beyond $e$. The construction gives no nonvanishing conclusion for the original central derivative at a new study prime.

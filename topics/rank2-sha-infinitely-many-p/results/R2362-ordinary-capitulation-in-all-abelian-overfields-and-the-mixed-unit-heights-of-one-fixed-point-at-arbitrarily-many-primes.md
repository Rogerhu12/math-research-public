# R2362 — Ordinary capitulation in all abelian overfields and the mixed unit heights of one fixed point at arbitrarily many primes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-ordinary-capitulation-in-all-abelian-overfields-and-the-mixed-unit-heights-of-one-fixed-point-at-arbitrarily-many-primes.md)。以下保留全部证明正文。

# Ordinary capitulation in all abelian overfields and the mixed unit heights of one fixed point at arbitrarily many primes

Let $K=\mathbf Q(\sqrt{-3})$ and $E:y^2=x^3+225$. Take sufficiently large primes splitting in $K(E[20])$ and choose one CM prime at each. First work at one such $p$, put $q=p^m$, $F_m=K(E[\pi^m])$, and use the division character $\psi$, its tame part $\omega$, and $Z=\gamma-u$ with $u=\psi(\gamma)$ for a wild scalar generator. Put $A_m=e_\omega\mathrm{Cl}(F_m)[p^\infty]$. For a finite abelian $p$-group $P$ write $c(P)$ for its number of cyclic subgroups, including the trivial subgroup.

**Theorem 1.** For every finite abelian extension $H/K$ containing $F_m$, with $P$ the $p$-Sylow subgroup of $\operatorname{Gal}(H/K)$, the entire original ordinary root group satisfies
$$
 \ell\ker\big(A_m[Z]\longrightarrow\mathrm{Cl}(H)\big)\le c(P)-m.       \tag{1}
$$
In particular for cyclic $P$ of order $p^h$ the loss is at most $h+1-m$, the extra $p$-degree beyond $F_m$. If the ordinary roots of every usual $p^m$-Selmer class are principal in $H$, then
$$
                    c(P)\ge 2m+\ell\Sha(E/\mathbf Q)[p^m].             \tag{2}
$$
The same finite $K$-abelian field can principalize every indicated ordinary ideal for any finite collection of primes and precisions. Inequality (2) then applies to each of its Sylow groups. All genuinely distinct Selmer radicals remain distinct after any further abelian base change, even to $K^{\rm ab}$ containing all roots of unity.

The base-field length $m$ and full ordinary root image are [R2152](../notes/2026-12-11-the-entire-artin-matrix-of-a-single-division-slot-and-its-higher-jordan-layers.md). [R2157](../notes/2026-12-11-any-prescribed-residual-class-line-is-the-exact-kernel-in-a-cyclic-prime-degree-constant-extension.md) constructs specific constant extensions principalizing a prescribed first-layer line. Formula (1) applies to every $K$-abelian principalizer and all its wild character components, without fixing any auxiliary ramification. We also give a height bound on the *single mixed integral unit* after simultaneous principalization at different $p$.

## The rational characters in an actual global unit lattice

Let $T'$ be the opposite CM line. The finite group $W_m=H^1(G_{K,S},T'/q)$ in R2152 is unrestricted at the places over $p$; $S$ contains $2,3,5,p$ and the archimedean places. Contraction with the chosen $q$-division generator makes its restrictions actual everywhere virtual $q$-units $a\in F_m^\times/F_m^{\times q}$, with group-ring character $\psi\bmod q$. Taking $q$-th root ideals maps $W_m$ onto $A_m[Z]$, with kernel of length $m$ by R2152.

Restriction on $W_m$ stays injective in $H^\times/H^{\times q}$ for every abelian $H/K$ containing $F_m$. Indeed the kernel by inflation–restriction comes from $H^1(\operatorname{Gal}(H/K),(T'/q)^{G_H})$. A central element of $\operatorname{Gal}(H/K)$ acts on its invariant coefficient group through a scalar with difference from one a unit, if this coefficient group is nonzero: lift an element with nontrivial residual $\psi'$ and restrict to the invariant group. A central group element acts trivially on group cohomology by inner functoriality. The cohomology group is therefore zero. The same argument applies over $K^{\rm ab}$. If the extended root ideal is principal, the restricted radical is represented by a unit, on dividing by the $q$th power of its generator. The map $U_H/U_H^q\to H^\times/H^{\times q}$ for $U_H=\mathcal O_H^\times$ is injective by valuations.

Write $\operatorname{Gal}(H/K)=D\times P$ with $|D|$ prime to $p$. Let $e$ be the tame projector for $\psi|_D$, inflated from the scalar tower; here the indicated scalar on $D$ is Teichmüller. The lattice $V=e(U_H\otimes\mathbf Z_p)$ has no $p$-power torsion. If $H$ contains $\mu_p$, inertia at the other CM prime contains an element with trivial residual $\psi$ and nontrivial cyclotomic character. Its projection to $D$ still has these properties, so this projector kills the $p$-power roots of unity. If $\mu_p$ is absent there was no such torsion. The Dirichlet character of the units over the imaginary quadratic field is the regular character minus one. Since $e$ is nontrivial and defined over $\mathbf Z_p$, $V\otimes\mathbf Q_p$ is one regular $\mathbf Q_p[P]$.

There are $c(P)$ rational irreducible factors of this regular representation, each once. They are the Galois orbits of the characters of $P$, in bijection with cyclic subgroups of the abstract dual of $P$, which is noncanonically isomorphic to $P$. Choose an ordering and intersect $V$ with the successive rational partial sums. The resulting saturated filtration has torsion-free successive quotients. The factor for a nontrivial character $\chi$ of order $p^j$ is a fractional ideal of $\mathbf Z_p[\zeta_{p^j}]$: the image of the group ring on it contains a primitive $p^j$th root. After reduction modulo $q$, its subgroup transforming by $\psi\bmod q$ has length at most one. Choose $g\in P$ on which $\chi(g)$ is primitive. Since $\psi(g)=1\bmod p$, the difference $\chi(g)-\psi(g)$ has valuation exactly one in the cyclotomic uniformizer, for any lift of the latter scalar and odd $p$. Its kernel on this fractional ideal modulo $q$ has residue-field length one. The trivial rational factor also contributes length at most one. For $m=1$ it is already one-dimensional; for $m\ge2$ choose $g$ with $\psi(g)-1$ of valuation exactly one, using full scalar image modulo $p^m$. Reduction modulo $q$ keeps the filtration exact, and taking a simultaneous eigen-subgroup is left exact. Thus
$$
             \ell\{v\in V/q:gv=\psi(g)v\ \ (g\in P)\}\le c(P).         \tag{3}
$$
We have bounded the full subgroup with principal ordinary roots in $W_m$ by (3). Subtracting the known length $m$ of the base unit kernel proves (1). The usual Selmer subgroup has length $2m+\ell\Sha(E/\mathbf Q)[q]$ by the quadratic CM-slot identification, so the same argument proves (2).

The principalization theorem of [Bosca, with the appendix by Gras and Jaulent](https://arxiv.org/abs/0803.4147), makes every specified ideal of a finite extension of $K$ principal in its compositum with a finite abelian extension of $K$. Its archimedean splitting hypothesis holds because $K$ is imaginary quadratic. For finitely many ideals and levels take the finite compositum. For an ideal class of $p$-power order one may retain just the maximal $p$-subextension of the auxiliary abelian extension: norm from the remaining prime-to-$p$ step shows the extended $p$-class was already zero. This last operation is performed separately for each prime and starting field.

## Simultaneous unit representatives and auxiliary conjugates

Now use a finite nonempty set $\mathcal P$ of study primes, exponents $q_p=p^{m_p}$, and $N=\prod_{p\in\mathcal P}q_p$. For each $p$ choose a virtual representative $a_p\in F_{p,m_p}^\times$ of an actual class in $W_{p,m_p}$, and write $(a_p)=J_p^{q_p}$. Let $F$ be the compositum of the chosen scalar fields, and let $e_p$ be the order of $[J_p\mathcal O_F]$. This order allows any loss on making the compositum. Choose $K$-abelian $p$-extensions $L_p/K$ principalizing the indicated class in $FL_p$. Set
$$
 H=F\prod_{p\in\mathcal P} L_p,\qquad G=\operatorname{Gal}(H/F)
                =\prod_{p\in\mathcal P}G_p,\qquad G_p=\operatorname{Gal}(FL_p/F).
$$
The direct product follows from the relatively prime degrees over $F$. Define $a=\prod_pa_p^{N/q_p}$. Its ideal is $J^N$ for $J=\prod_pJ_p\mathcal O_F$, and in $H$ the ideal $J$ is principal. Consequently there is an integral unit representative $v=a/b^N$ for $b$ generating $J\mathcal O_H$. Conversely every representative by an integral unit has this form. All these choices are allowed below. This assembly of radicals is the Chinese remainder isomorphism up to the fixed units $N/q_p\bmod q_p$ on the individual factors.

Let $h$ denote the absolute logarithmic Weil height and choose $c_K>0$ such that $h(w)\ge c_K$ for every nontorsion $w\in(K^{\rm ab})^\times$, as in [Amoroso and Zannier, A relative Dobrowolski lower bound over abelian extensions](https://www.numdam.org/item/ASNSP_2000_4_29_3_711_0/). Write $T_p(v)=\{g\in G_p:gv/v\in\mu(H)\}$. Then
$$
        e_p\mid[G_p:T_p(v)],\qquad
        h(gv/v)\ge c_K N\quad(g\in G_p\setminus T_p(v)).             \tag{4}
$$
For the height assertion $gv/v=(b/gb)^N$, so a nontorsion difference incurs the claimed cost in the fixed abelian closure.

For the orbit index put $T_0=T_p(v)$ and $J_0=H^{T_0}$. For $g\in T_0$, $gb/b$ is a root of unity since its $N$th power is a root of unity. The ordinary capitulation injection
$$
 \ker\{\mathrm{Cl}(J_0)\to\mathrm{Cl}(H)\}\longrightarrow H^1(T_0,U_H)
$$
takes the class of $J\mathcal O_{J_0}$ to the cocycle $gb/b$ up to inversion. This injection follows by choosing a principal generator upstairs; a unit coboundary makes it a generator downstairs. Its present image thus comes from $H^1(T_0,\mu(H))$. On the $p$-part apply the tame character projector for the $p$-slot of $F_{p,m_p}$, inflated to the prime-to-$p$ part of $\operatorname{Gal}(H/K)$. If $\mu_p\subset H$, the element of opposite-prime inertia used above acts nontrivially on $\mu_p$ and trivially on this tame character. The whole group is abelian, so the tame action on the cochains $T_0^j\to\mu(H)[p^\infty]$ is its action on the values, and the relevant cohomology component vanishes. If $\mu_p\not\subset H$ the $p$-part is zero directly. The $p$-component of $J\mathcal O_{J_0}$ is exactly $J_p\mathcal O_{J_0}$ in this tame character by the original radical equivariance. It is therefore principal in class. Taking its norm to $F$ gives $e_p\mid[J_0:F]$, whose $p$-part is $[G_p:T_0]$. This proves (4), including when the field contains cyclotomic torsion.

## Total height and the number of distinct primes in a logarithmic character

Let $\Omega$ be the set of complex embeddings of $H$, with probability counting measure. On $\Omega$ put $f(\iota)=\log|\iota(v)|$. For an integral unit $\|f\|_1=2h(v)$. Write $B_p$ for averaging the translations by $G_p$ on functions and $D_p=1-B_p$. The commuting projections give the decomposition
$$
 f=\sum_{A\subseteq\mathcal P}f_A,\qquad
 f_A=\prod_{p\in A}D_p\prod_{p\notin A}B_p f .
$$
Thus $f_A$ consists of precisely the characters nontrivial on the factors indexed by $A$ and trivial on the others. Define $d=\max\{|A|: f_A\ne0\}$, using $d=0$ if all the moving parts vanish.

**Theorem 2.** If some $e_p>1$, every integral unit representative above has $d\ge1$ and
$$
             h(v)\ \ge\ {c_K N\over 8\sqrt2\,d^2}
                    \left(\sum_{p\in\mathcal P}(1-e_p^{-1})^2\right)^{1/2}.
                                                                         \tag{5}
$$
In particular a representative whose logarithms use only individual auxiliary factors has height at least a constant times $N\sqrt{|\mathcal P|}$ whenever all $e_p>1$. Such representatives exist: take a product of individually principalized units raised to $N/q_p$. If $h(v)\le C N$ then $d\gg_{K,C} |\mathcal P|^{1/4}$ under the same order assumption. This last conclusion concerns every possible representative with that height bound, including those obtained by changing the principal generator in the full compositum.

Indeed (4) implies that the average over $g\in G_p$ of $\|gf-f\|_1$ is at least $2c_K N(1-e_p^{-1})$. On the other hand each such difference is at most $2\|D_p f\|_1$, giving $\|D_pf\|_1\ge c_KN(1-e_p^{-1})$.

For any subset $J\subseteq\mathcal P$, the function-valued polynomial
$$
           P_J(t)=\prod_{p\in J}\big((1-t)\operatorname{Id}+tB_p\big) f
$$
has degree at most $d$, as seen on each $f_A$, and $\|P_J(t)\|_1\le\|f\|_1$ for $0\le t\le1$. The real Markov polynomial inequality on $[0,1]$ gives $\|P'_J(0)\|_1\le 2d^2\|f\|_1$. To see the vector-valued implication apply the scalar inequality to the integral of $P_J$ against an arbitrary test function of supremum norm one. Its derivative at zero is $-\sum_{p\in J}D_p f$. By subtracting the estimates for the two sign subsets, every signed sum $\sum_p\varepsilon_pD_p f$ has $L^1$ norm at most $4d^2\|f\|_1$. Finally
$$
 \left(\sum_p\|D_p f\|_1^2\right)^{1/2}
 \le \int_\Omega\!\left(\sum_p |D_p f|^2\right)^{1/2}
 \le \sqrt2\,\mathbf E_{\varepsilon}\left\|\sum_p\varepsilon_pD_p f\right\|_1
 \le 4\sqrt2\,d^2\|f\|_1.
$$
The middle inequality is the real scalar Khintchine inequality applied pointwise to independent random signs. This proves (5).

The additive height bounds in [R2251](../notes/2026-12-12-one-actual-orbit-at-several-study-primes-and-the-height-carried-by-genuinely-mixed-characters.md) and [R2254](../notes/2026-12-12-a-conductor-weighted-height-bound-for-actual-original-marks-at-every-tame-inertia-group.md) concern the Néron–Tate height of Heegner point representatives on specified abelian fields. The ordinary unit problem here has the absolute Weil height, an $L^1$ norm, and its orbit size comes from the actual ordinary root ideal. [R2163](../notes/2026-12-11-heights-of-principalizing-units-and-the-strict-mordell-weil-shift.md) gives separation depending on auxiliary ramification while holding the study prime and exponent fixed. Bound (5) is independent of all these auxiliary conductors and couples different study primes inside one unit.

## Actual classes of a single rational point at arbitrarily many primes

There is an infinite set of study primes in which $p\nmid l-1$ for any two distinct members $p,l$. Construct it recursively by requiring a new prime, larger than those already chosen, to be $-1$ modulo each of them and to split in the fixed study field. The fixed field is unramified at these sufficiently large primes, and the inertia groups at their separate conductors generate the product of their cyclotomic Galois groups. Hence its intersection with that product field is trivial. Chebotarev gives the simultaneous prescriptions. For any finite subset and any levels, the other scalar extensions have degree prime to $p$ at each study prime. Norm after extension therefore shows that $e_p$ is exactly the order of the original root ideal in $F_{p,m_p}$.

By [R2155](../notes/2026-12-11-primitive-denominator-ideals-of-two-fixed-points-in-the-entire-division-tower.md), at every such prime at least one of the two fixed rational points $(-6,3),(6,21)$ has genuine ordinary primitive denominator ideal of order $p^{m-c_p}$ for all sufficiently large $m$. Pass to an infinite subset for which the same point works. Prescribe an arbitrary finite list in this subset and choose $m_p$ large enough that $e_p\ge p$ for every member. The construction and bound (5) therefore hold for the actual contracted Kummer classes of **one fixed rational point** on lists of arbitrarily many distinct primes. No conjectural additional Selmer class is used in this application.

The character count (1) does not bound the ordinary class group on an unbounded set of primes. Likewise (5) supplies no small-height, bounded-support principalizing units for the possible additional classes. An upper estimate giving that conflict beyond the two old points is still missing.

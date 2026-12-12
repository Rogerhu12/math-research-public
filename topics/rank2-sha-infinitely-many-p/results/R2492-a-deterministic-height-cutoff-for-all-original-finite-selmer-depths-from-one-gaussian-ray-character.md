# R2492 — A deterministic height cutoff for all original finite Selmer depths from one Gaussian ray character

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-deterministic-height-cutoff-for-all-original-finite-selmer-depths-from-one-gaussian-ray-character.md)。以下保留全部证明正文。

# A deterministic height cutoff for all original finite Selmer depths from one Gaussian ray character

Let $K=\mathbf Q(i)$ and $E$ be either fixed original rank-two curve $G_{137}$ or $G_{219}$, where $G_a:y^2=x^3-a^2x$. For an odd good study prime define
$$
        d(p)=p-1\quad(p\equiv1\bmod4),\qquad
        d(p)=p^2-1\quad(p\equiv3\bmod4).
$$
There is a constant $C$ for this pair such that, for all sufficiently large $p$, reduction at all good rational primes $\ell\ne p$ split in $K$ up to
$$
                            B(p)=\exp(Cd(p)\log p)
$$
is injective on the full usual first Selmer group of each original curve. The target is $\prod_{\ell}E(\mathbf F_\ell)/p$, with the ordinary unramified Kummer reduction at each place. This cutoff is unconditional and independent of the dimension of the tested Selmer group, every exponent in its finite Tate–Shafarevich quotient, and every depth in the following application. In fact a common subset of at most $C d(p)$ such rational primes suffices for both curves.

Here is its consequence for true points. At every selected $\ell$ include *both* places of $K$ above $\ell$. For any residual Selmer class $z$, the reductions are simultaneously represented at all these places by some one point of $E(K)$ if and only if $z$ comes from $E(\mathbf Q)/pE(\mathbf Q)$. Consequently, for every $m\ge0$, the entire finite image
$$
               \operatorname{im}(\operatorname{Sel}_{p^{m+1}}(E/\mathbf Q)
                                      \longrightarrow\operatorname{Sel}_p(E/\mathbf Q))
$$
is so represented if and only if $\Sha(E/\mathbf Q)[p^{m+1}]=\Sha(E/\mathbf Q)[p^m]$. Each class may choose its own point. The bounded set of auxiliaries is the same for every depth, and leaves no exceptional probability. Existence of a depth with this equality certifies finiteness of the usual primary. This does not bound the depth at which a finite primary first exhibits the equality.

Under the extended Riemann hypothesis for Hecke ray class characters of the coefficient fields below, the cutoff improves to $C d(p)^2(\log p)^2$. This hypothesis is used only for the improved height. For perspective, any upper cutoff detecting the entire first Selmer group even on one of these curves must be at least $(\sqrt p-1)^2$: the first Selmer group contains nonzero rational point classes, and Hasse's bound gives $\#E(\mathbf F_\ell)<p$ for every smaller $\ell$.

## A single ray character, regardless of Selmer dimension

Fix one nonzero $x\in\operatorname{Sel}_p(E/\mathbf Q)$. Restriction to $K$ is injective since its degree is two. At a split study prime, take a nonzero projection of the restricted class to one of the two Gaussian characters of $E[p]$ over $K$. Write $F=K(\chi)$ for that single character field; $[F:K]\mid p-1$. At an inert study prime take the full $F=K(E[p])$, so $[F:K]\mid p^2-1$ since the representation over $K$ is a character with values in $\mathbf F_{p^2}^\times$. In both cases restriction from $K$ to $F$ remains injective on the projected class, by the prime-to-$p$ degree. On $F$ the coefficient is trivial. The nonzero restriction is therefore an additive homomorphism from the absolute Galois group; if necessary project its values by some $\mathbf F_p$-linear functional to get a nonzero additive character with values in $\mathbf F_p$. After composition with a faithful complex character we obtain a single Hecke character $\theta$ of order $p$ over $F$.

There is a fixed integer $M$ for the two curves, divisible by all their bad primes and by the discriminant primes of $K$, such that all these $\theta$ factor through the ray class group with modulus
$$
                            \mathfrak m=Mp^3\mathcal O_F .
$$
Away from $Mp$ the original usual Selmer class is unramified at good reduction, a property preserved by restriction. At a place of residue characteristic $q\ne p$, any order-$p$ local character is trivial on the pro-$q$ group of principal units. At $v\mid p$ let $e=v(p)$ and take $t=\lfloor e/(p-1)\rfloor+1$. The local logarithm identifies $1+\mathfrak p_v^t$ with $\mathfrak p_v^t$ and shows $1+\mathfrak p_v^{t+e}\subseteq (F_v^\times)^p$. Therefore the character conductor exponent is at most $t+e\le 3e$. There are no real places.

Put $n=[F:\mathbf Q]\le2d(p)$. Standard CM reciprocity also bounds
$$
               \log |D_F|+\log N\mathfrak m \ll n\log p .
$$
Indeed the residual character fields above are subfields of a ray class field over the fixed $K$ of modulus dividing a fixed ideal times $p\mathcal O_K$. The CM Hecke character on principal ideals prime to its fixed conductor agrees with its fixed algebraic type for generators congruent to one at the conductor. For generators also congruent to one modulo $p$, both the character and its conjugate reduce to one. The conductor–discriminant formula for the abelian extension $F/K$ now bounds each constituent conductor by that same modulus, whose norm is $O(p^2)$. The absolute tower discriminant formula gives the required estimate. The bound for $N\mathfrak m$ follows from its definition.

## A bounded degree-one prime detecting the original class

Apply Thorner and Zaman, Theorem 3.1, to a ray class modulo $\mathfrak m$ on which $\theta$ is nontrivial, with congruence subgroup the principal ray subgroup in the ideals prime to $\mathfrak m$. The maximal norm of a constituent conductor is at most $N\mathfrak m$, and the extra modulus in their least-prime range is bounded by $N\mathfrak m$. Their degree-one prime ideal bound is consequently
$$
                     N\mathfrak l\le \exp\bigl(O(n\log p+n\log n)\bigr)
                                       \le \exp(O(d(p)\log p)).
$$
The implied constants are uniform. This use of the ray-class theorem with the given modulus ensures $\mathfrak l\nmid Mp$ even if $\theta$ is unramified there. For sufficiently large study primes the coefficient field degrees tend to infinity by the open CM image, so the absolute initial range of that theorem is satisfied. Relevant primary source: [Thorner and Zaman, Theorem 3.1, Algebra & Number Theory 11 (2017)](https://msp.org/ant/2017/11-5/ant-v11-n5-p04-s.pdf).

The rational prime $\ell$ below $\mathfrak l$ equals its norm. It splits in $K$ because it has a degree-one place in $F\supset K$ and is unramified in $K$. Nontriviality of $\theta(\mathfrak l)$ says that the restricted local cohomology class over $F_{\mathfrak l}$ is nonzero. Thus the original class is nonzero locally already at $\ell$, by functoriality of restriction and projection. Since this reasoning applies to each nonzero $x$ with exactly the same upper bound, the kernel of the joint reduction on the whole residual Selmer group is zero. No common field of all first Selmer classes or of all point adjustments is required.

For the conditional bound apply Wesolowski, Theorem 1.1, under its ERH hypothesis to the same nontrivial $\theta$ with subgroup equal to the whole ray class group. Its index is one, and the logarithm of $|D_F|N\mathfrak m$ and the number of prime ideals in the modulus are $O(n\log p)$. The theorem gives a degree-one prime prime to the modulus at which $\theta$ is nontrivial of norm $O(n^2(\log p)^2)$. The preceding local argument applies unchanged. Primary source: [Wesolowski, Theorem 1.1, ANTS XIII (2019)](https://msp.org/obs/2019/2-1/obs-v2-n1-p28-p.pdf).

## Compression, the full quadratic point group and all depths

The same conductor calculation gives $\dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)\ll d(p)$. In the ordinary case embed the restricted group by both coordinate projections into the two ray-character spaces over their respective fields. In the inert case use two $\mathbf F_p$ coordinates over the same field. The $p$-rank of each ray class group is at most $\log_p|\operatorname{Cl}_{\mathfrak m}(F)|$. To bound its order, the ray factor is at most $N\mathfrak m$, and $\log h_F\ll n+\log |D_F|$. For the latter inequality Minkowski supplies an integral ideal in every ordinary ideal class with norm at most $C_0^n\sqrt{|D_F|}$. The number of ideals of norm at most $Y$ is at most $Y^2\zeta_F(2)\le Y^2\zeta(2)^n$. This proves the asserted dimension estimate. Starting with the full Selmer space, whenever the common kernel is nonzero choose a bounded prime detecting one of its members. Each chosen prime strictly lowers the dimension of the kernel. Taking the union of the sets for the two curves gives the assertion on the number of necessary auxiliaries.

If $U\in E(K)$ matches $z$ at both places above each selected split prime, conjugating interchanges the places and preserves the original rational local value. Thus the single point $U+\bar U$ lies in $E(\mathbf Q)$ and matches $2z$ at every selected rational prime. Multiply it by an integer inverse to two modulo $p$ to obtain $Q\in E(\mathbf Q)$ matching $z$. The class $z-\kappa(Q)$ has zero reduction at the determining set, hence vanishes by injectivity. The converse follows using the rational point itself. Finally the quotient of the finite image at depth $m$ by $E(\mathbf Q)/p$ is $p^m\Sha[p^{m+1}]$ by naturality of the Kummer sequences, as detailed in [R2484](../notes/2026-12-12-two-auxiliary-primes-test-every-finite-selmer-depth-of-both-original-curves-without-killing-any-rational-points.md). This proves all the equivalences. The bound controls the auxiliary places needed to recognize a residual class at any specified depth. It provides no horizontal upper bound for the number of non-geometric classes surviving every depth.

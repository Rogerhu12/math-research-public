# R3690 — The crossed pure Fermat ray cannot occur to a second digit in bounded crystalline weights, and the exact Artin cost of a tame replacement

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-crossed-pure-fermat-ray-cannot-occur-to-a-second-digit-in-bounded-crystalline-weights-and-the-exact-artin-cost-of-a-tame-replacement.md)。以下保留全部证明正文。

# The crossed pure Fermat ray cannot occur to a second digit in bounded crystalline weights, and the exact Artin cost of a tame replacement

Let $\Phi/\mathbf Q_p$ be unramified quadratic, with integers $\mathcal O$ and nonidentity automorphism denoted by a bar. For the two original Fermat curves at an inert $p>3$, the [pure weight-$p$ local map](../notes/2026-12-14-a-crossed-coates-wiles-derivative-bounds-the-entire-original-residual-selmer-group-by-the-pure-weight-p-value-at-every-large-inert-prime.md) transforms under the actual character
$$
             \vartheta_p(s)=s^p/\bar s,\qquad s\in\mathcal O^\times.
$$
Use the reciprocity convention identifying the Lubin–Tate character on inertia with $s$. The residual character is trivial. The following estimates concern a realization of this character itself, not a numerical comparison of one scalar Frobenius entry.

* If a crystalline Hodge weight interval contains zero and has length at most $p-2$, no torsion lattice subquotient in that interval is a free line on which inertia acts by $\vartheta_p\bmod p^2$. More generally every image of an equivariant map into or out of the free $\mathcal O/p^m$ line of this character and a torsion crystalline lattice in this interval is killed by $p$. Unramified scalar extensions and fixed number-field base changes at sufficiently large unramified primes preserve the obstruction.
* At every $m\ge2$ a locally algebraic inertia character $s^a\bar s^b$ agrees with $\vartheta_p\bmod p^m$ exactly for
$$
       (a,b)=(p,-1)+p^{m-1}(u,v),\qquad
                              u+pv\equiv0\bmod p^2-1.                  \tag{1}
$$
In particular the least possible $\max(|a|,|b|)$ is $p$, already forced at the second digit.
* Globally, a free scalar deformation of the trivial residual character that is unramified outside a fixed old set and the study prime, and is crystalline-torsion in a bounded interval at that prime, is trivial at every depth for all sufficiently large $p$. Allowing new tame ramification can produce a different scalar deformation of order $p^{m-1}$. The least possible rank of a genuine finite-image lattice over unramified coefficients carrying a free cyclic subquotient with primitive scalar $1+p$ modulo $p^m$ is exactly $p^{m-1}$, and one new tame rational prime suffices.

## Local weights and arbitrary lattice subquotients

On the tame factor $\mu_{p^2-1}$, the character equality in (1) says $a+pb\equiv0\bmod p^2-1$. On the principal units logarithm is an integral isomorphism to $p\mathcal O$. Equality means
$$
                (a-p)x+(b+1)\bar x=0\bmod p^{m-1}
                              \quad\text{for every }x\in\mathcal O .
$$
Take $x=1$ and a trace-zero unit. Since two is a unit, this is exactly $a\equiv p$ and $b\equiv-1\bmod p^{m-1}$. Combining the tame and wild conditions proves (1). If both absolute values were less than $p$, the wild congruence modulo $p$ would force $a=0$, and the tame congruence would then force $b=0$, contrary to $b\equiv-1\bmod p$.

Here is the integral argument for subquotients of arbitrary rank. Over an unramified local field use Fontaine–Laffaille for crystalline torsion of weights in $[0,p-2]$, in the convention where the cyclotomic character has weight one. The functor is fully faithful and exact, its image is closed under subobjects and quotients, and the corresponding filtered modules have strict maps. See [Fontaine–Laffaille, Construction de représentations p-adiques, 1982, §§6–7](https://www.numdam.org/item/ASENS_1982_4_15_4_547_0/) and [Breuil–Messing, Torsion étale and crystalline cohomologies, 2002, §§3.1.1 and 3.1.3](https://www.numdam.org/article/AST_2002__279__81_0.pdf). Include an unramified coefficient action by functoriality. Twist the given interval $[-c,d]$ by the $c$th cyclotomic power, where $c,d\ge0$ and $c+d\le p-2$.

Any residual one-dimensional character trivial on inertia becomes an unramified character times the $c$th cyclotomic power under this twist. Its Fontaine–Laffaille object has its only filtration jump at $c$ at every embedding: that object exists explicitly, and full faithfulness in the stated interval gives uniqueness. Over the prime field of coefficients one may instead take all the residual simple summands after extending unramified coefficients. All have the same jump. Suppose a free scalar line modulo $p^n$ occurs as a subquotient and its residual inertia is trivial. Its filtration by powers of $p$ has all successive factors of this pure residual type. Exactness and strictness of the Fontaine–Laffaille functor imply inductively that its *whole* filtered module has filtration equal to the module through step $c$ and zero above $c$. This argument never assumes a splitting of the filtration of a general torsion object. Removing the common twist gives a weight-zero object, with invertible unscaled Frobenius; its representation is unramified. This proof also applies after restriction to a finite unramified extension of the base. By local class field theory restriction on the original character there corresponds to norm, which is onto on the principal units.

But $\vartheta_p(1+px)\equiv1-p\bar x\bmod p^2$. Thus the actual inertia is nontrivial at the second digit. An image of length at least two in a free scalar line over an unramified coefficient DVR, or a quotient of that line of length at least two, would itself have a free length-two subquotient. This proves the claimed bound on equivariant images. The argument applies also to the unnormalized pure character $s^p$ relative to the fixed crystalline character $\bar s$, by tensoring out the latter and enlarging a fixed weight bound by one. More generally a fixed crystalline line can be removed in the same way.

## Which low-weight replacements can exist globally

Let $F$ be fixed, $S$ a fixed finite set of finite places, and $p$ sufficiently large unramified in $F$. Suppose $\chi:G_F\to(\mathcal O'/p^m)^\times$ reduces to one, for unramified coefficient integers $\mathcal O'$. Assume that it is unramified outside $S$ and the places over $p$, and that at each place over $p$ it occurs as the above bounded-weight torsion crystalline subquotient. It is unramified at those places by the local argument. Its image is a $p$-group. At $v\in S$, its abelian inertial image is a quotient of the $p$-part of $\mathbf F_v^\times$ once $p$ is different from the residue characteristic. This is trivial when $p\nmid N v-1$. The finite exceptional set is independent of $m$. Hence $\chi$ factors through the fixed ideal class group (an infinite-place factor of exponent two has no effect); taking $p$ prime to its order proves $\chi=1$.

More generally if new tame places are allowed and the image has exponent $p^{m-1}$, choose $p$ prime to the fixed class number. The abelian image is generated by its inertia images, so some new $v$ has $p^{m-1}\mid N v-1$. This lower bound concerns the maximal order in the full global image.

Finally let a finite-image characteristic-zero lattice over an unramified coefficient DVR have a free cyclic subquotient modulo $p^m$ on which some element acts by $1+p$, or any scalar congruent to one of depth exactly one. Taking the $p$-part of that element in the finite image retains depth one; call the resulting scalar $\lambda$. The minimal polynomial of the $p$-element on the generic fiber is a product of *distinct* factors $\Phi_{p^j}$, including possibly $\Phi_1(X)=X-1$. These factors are irreducible over the unramified coefficient field because the $p$-power cyclotomic extensions are totally ramified. The polynomial also annihilates the lattice and must vanish at $\lambda\bmod p^m$. For any lift of that scalar each factor has valuation exactly one, by the binomial theorem or successive lifting of the exponent. Thus at least $m$ distinct factors occur, and their degrees sum to at least
$$
                     \sum_{j=0}^{m-1}\varphi(p^j)=p^{m-1}.
$$
This is attained: choose a prime $r\equiv1\bmod p^{m-1}$ away from $p$ and the old set and the degree-$p^{m-1}$ cyclic subextension of $\mathbf Q(\mu_r)$. The regular permutation lattice evaluated at a generator $\tau\mapsto1+p\bmod p^m$ surjects onto the required line since $(1+p)^{p^{m-1}}\equiv1\bmod p^m$. It is an integral Artin realization and is unramified at $p$. In particular it does not reproduce the wild study-prime character of the original pure value.

The [level-three common polynomial](../notes/2026-12-14-both-original-pure-fermat-values-from-one-level-three-hesse-polynomial-and-the-four-ordinary-gaussian-residue-orders.md) compares scalar values and is consistent with this distinction. The results above rule out bounded-weight Galois-equivariant line comparisons beyond the first residual digit; they do not give a bound on the original pure value or prohibit a scalar identity from a different motive.

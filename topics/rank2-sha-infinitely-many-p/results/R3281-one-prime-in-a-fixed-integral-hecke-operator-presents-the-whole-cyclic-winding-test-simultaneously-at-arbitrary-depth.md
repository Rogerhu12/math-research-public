# R3281 — One prime in a fixed integral Hecke operator presents the whole cyclic winding test simultaneously at arbitrary depth

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-one-prime-in-a-fixed-integral-hecke-operator-presents-the-whole-cyclic-winding-test-simultaneously-at-arbitrary-depth.md)。以下保留全部证明正文。

# One prime in a fixed integral Hecke operator presents the whole cyclic winding test simultaneously at arbitrary depth

Use the [integral path and lattice](../notes/2026-12-13-a-single-fixed-path-in-an-exact-cyclic-quotient-by-pairs-of-old-hecke-differences-at-all-the-prescribed-study-primes.md) for $E:y^2=x^3+225$. Keep $N=\operatorname{cond}(E)$ and enlarge its fixed polynomial $P$ to vanish on every primitive weight-two trivial-character system of level dividing $N$ other than $E$, by the same finite product argument. Put $c=P(E)\in\mathbf Z\setminus\{0\}$. All moving primes avoid these polynomial indices, and study primes are sufficiently large. At a simultaneous successful level $M=Nqr$ with $D=\prod_{p\in S}p^{a_p}$ use the single integral correspondence
$$
                   R_t=P(T)(T_t-2)+3c,\qquad t\nmid MD                \tag{1}
$$
where $t$ is prime. The polynomial, including every scalar, is fixed independently of all study and level data.

There are infinitely many $t$ such that for **every** $b\ge1$ the lattice $L$ and path $w$ of that calculation satisfy
$$
  L/(D^b L+R_t^b L)\simeq\mathbf Z/D^b,\qquad
  \operatorname{ord}(w)=\prod_{p\in S}p^{(ba_p-s_p)_+},
                    \qquad s_p=\ell\Sha(E/\mathbf Q)[p^{a_p}].         \tag{2}
$$
The denominator lattice equals the one using all $b$-fold products of old Hecke differences. In particular membership in $D^2 L+R_t^2 L$ uses just the square of one operator. At every prime $p\in S$ the endomorphism on $L\otimes\mathbf Z_p$ has cokernel cyclic of order exactly $p^{a_p}$. On the other local components at $p$ its eigenvalues are congruent to $3c$ modulo the respective maximal ideals.

The prime may be chosen **jointly for any finite number of such levels** with pairwise different inert primes $r$, all level primes away from the union of the study sets, arbitrary overlaps among the study sets and arbitrary respective depths. One may further prescribe the eigenvalue of $R_t$ on each distinguished line modulo any finite power of $p$, with arbitrary target in $p^{a_p}\mathbf Z_p$. For (2) and the cokernel assertion choose targets of exact valuation $a_p$ and precision strictly larger than $a_p$. We prove this selection with $t\equiv1$ modulo arbitrarily prescribed powers of all study primes, and $a_t(E)\equiv-1$ modulo the same powers.

## Separating all competing residual components

Use the commuting good operators on the lattice $L$ at each level. Each characteristic-zero system on it has exact level $Nqr$ and thus Steinberg inertia at $q,r$. Consider its residual semisimplification over $\overline{\mathbf F}_p$. It is covered by these cases:

* Reducible representations have trace two on the commutator subgroup.
* An irreducible representation unramified at $q,r$ comes from a system of level dividing $N$ by two applications of Mazur's principle, as in K. Ribet, [On modular representations of the Galois group of $\mathbf Q$ arising from modular forms](https://math.berkeley.edu/~ribet/Articles/invent_100.pdf#page=3), Invent. Math. 100 (1990), pp. 432–433 and Theorem 8.2. Each prime occurs once, differs from $p$ and is not $1$ modulo $p$. Thus either this is the distinguished original residual system or $P$ is zero at the residual system. The two alternatives are disjoint for $p\nmid c$.
* An irreducible representation ramified at at least one of $q,r$ has a nonidentity unipotent in its image since local inertia at a Steinberg prime acts by unipotents. Its projective image contains an element of order $p$. By Dickson's classification (see X. Faber, [Finite p-Irregular Subgroups of PGL(2,k)](https://arxiv.org/abs/1112.1999), 2011, Theorem B and the classification over an algebraically closed field), for $p>5$ it is conjugate to $\mathrm{PSL}_2(k)$ or $\mathrm{PGL}_2(k)$ for a finite field $k$ of characteristic $p$. Indeed an invariant point would contradict irreducibility; a dihedral group in odd characteristic with a rotation of order divisible by $p$ preserves the unique fixed point of the cyclic order-$p$ subgroup. The exceptional groups have order prime to $p$.

In the last case the commutator image in $\mathrm{GL}_2$ is $\mathrm{SL}_2(k)$ in the corresponding basis. It has determinant one and projects onto $\mathrm{PSL}_2(k)$, hence lies in its inverse image $\mathrm{SL}_2(k)$. A proper subgroup surjecting would have index two and is excluded by perfectness. This proof also holds with any chosen finite coefficient extension.

For use with all the levels let $J$ be the simultaneous image of the commutator subgroup on all these last-case residual representations. Its projective image is perfect. Here are details accounting for possible coincidences of projective fields. Modulo the ambient product of scalar centers, its image is a subdirect product of nonabelian simple groups $\mathrm{PSL}_2(k)$. Such a product is a product of diagonals up to automorphisms: adjoining one factor, the kernel on projecting off it is either that whole simple factor or trivial, and in the latter case the map onto the new simple group factors through one existing simple factor since distinct factors commute. Thus this projective image is perfect. Scalar signs in the linear image will be removed by squaring.

## Removing possible scalar signs

Take the full image on all distinguished representations modulo the powers being prescribed, the original division modules to those powers, and the last-case residual representations. The first two collections give a **solvable** quotient $B$: each of their residual images is a Cartan normalizer and the higher kernels are $p$-groups. On the residual projective side the commutator image is the product of simple diagonal blocks just described. All sufficiently late derived subgroups of the full finite image therefore map trivially to $B$ and still onto that product. A commutator element with prescribed projection to $B$ can consequently be adjusted to be scalar in every last-case representation. Its determinant is one, so these scalar entries are signs. If the required element of $B$ is the **square** of the projection of a commutator element, first adjust that element and then square. The resulting element is the identity in every last-case representation. This is the only group-theoretic adjustment needed below.

## Prescribing the distinguished readings

For each $p$ choose a primitive cube root of unity $\zeta_p\in\mathbf Z_p^\times$. In this paragraph the subscript labels the study prime, not the order of the root. Choose a commutator element $\sigma$ whose images on all old division modules are
$$
                   \operatorname{diag}(\zeta_p,\zeta_p^{-1}).
$$
Indeed over $K=\mathbf Q(\sqrt{-3})$ inertia above each split study prime supplies the two diagonal unit factors separately and fixes the other good-prime division modules. Commuting a diagonal unit with complex conjugation gives a diagonal ratio and its reciprocal. These choices work at any finite joint precision. Its square has old trace $-1$.

At each inert level prime $r$ take a tame element $\tau_r$ and a conjugating element $h_r$ with residual action swapping the CM lines at all study primes there, for instance complex conjugation in compatible CM bases. In the positive distinguished representation at $(r,p)$,
$$
        \rho(\tau_r)=1+p^{a_p}M_{r,p},\qquad
                    M_{r,p}^2=0.
$$
Normalize inertia to be primitive simultaneously in the finitely many tame directions. In the CM basis the reduction of $M_{r,p}$ has nonzero opposite diagonal entries: the root sends one of the two eigenlines of an invertible antidiagonal Frobenius into the other and kills the latter, and both eigenlines have both coordinates nonzero. The commutator $[\tau_r^x,h_r]$ therefore has first variation $p^{a_p}x(M_{r,p}-\operatorname{Ad}(\rho(h_r))M_{r,p})$ modulo $p^{a_p+1}$, whose normalized diagonal entries are nonzero and opposite for $x=1$. It acts trivially on the old modules and on the distinguished representations at all other levels, where $r$ is good and distinct from the study primes. Here and throughout the simultaneous assertion we take moving primes outside the union of the study sets. One can also arrange this by excluding finitely many choices in each density construction.

Multiply $\sigma$ on the left by the product of these commutators and call the result $s$. We shall use $s^2$. At a distinguished place put $P_g$ for the fixed polynomial evaluated there; $P_g\equiv c\bmod p^{a_p}$. The expression
$$
                 P_g\big(\operatorname{tr}\rho(s^2)-2\big)+3c
                                                                         \tag{3}
$$
is zero modulo $p^{a_p}$ by the old trace. As a function of $x$ in the single relevant commutator, after division by $p^{a_p}$ it is an integral polynomial whose reduction is affine with **nonzero slope**. Indeed $\rho(\tau_r^x)=1+xp^{a_p}M_{r,p}$ including negative $x$; the terms of degree at least two in the product carry at least $p^{2a_p}$. The derivative after normalization modulo $p$ is $2c$ times the trace of the above diagonal-changing difference multiplied by $\operatorname{diag}(\zeta_p^2,\zeta_p^{-2})$. This is nonzero since the two diagonal entries of that diagonal matrix are distinct. Successive lifting therefore attains every desired target at finite precision. For the same $r$ use Chinese remaindering on $x$ for its different study primes. Different $r$ give independent adjustments.

Apply the projective adjustment above to $s$ before squaring. This does not change (3), and after squaring all the last-case competing representations have trace two. The reducible cases also have trace two. The irreducible old cases distinct from $E$ have $P=0$ residually. Chebotarev gives infinitely many single good primes $t$ realizing the resulting conjugacy class. The determinant and the old trace give the asserted congruences on $t,a_t(E)$. At every competing factor (1) thus has residual scalar $3c$; at the distinguished factor it has the prescribed value to the stated precision.

## Consequence for the integral group

On $L\otimes\mathbf Z_p$ the distinguished summand has rank one by the positive double-raising theorem; every other summand has $R_t$ invertible by the residual calculation. With exact targets the image of $R_t^b$ on the line is precisely $p^{ba_p}$ times the line, just as for the sum of all $b$-fold old Hecke differences. Localizing the two denominator lattices at each $p\mid D$ thus gives identical images, and outside $D$ both contain $D^b L$. This proves literal equality of the global lattices and (2). Obtaining nonmembership of the path at $b=2$ for infinitely many distinct study primes remains open.

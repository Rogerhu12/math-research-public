# R2148 — The rational norm classes after all Kummer data and growing nilpotent and linear observations

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-rational-norm-classes-after-all-kummer-data-and-growing-nilpotent-and-linear-observations.md)。以下保留全部证明正文。

# The rational norm classes after all Kummer data and growing nilpotent and linear observations

Keep a sufficiently large $p$ for which $E:y^2=x^3+225$ has $\Sha(E/\mathbf Q)[p]\ne0$, and put $K=\mathbf Q(\sqrt{-3})$, $F=K(E[p])$. Use a field $L$ and $T=L^\Gamma$ of [the rational norm theorem](../notes/2026-12-11-a-hasse-norm-obstruction-over-the-rational-numbers-for-both-splitting-types.md). Put $J=\operatorname{Gal}(L/\mathbf Q)$, $\Gamma=\operatorname{Gal}(F/\mathbf Q)$, using its indicated complement in $J$. For the finite abelian $p$-group
$$
 C=(\mathbf Q^\times\cap N_{T/\mathbf Q}\mathbf A_T^\times)/N_{T/\mathbf Q}T^\times
$$
write $d_p C=\dim_{\mathbf F_p}(C/pC)$. We have
$$
           d_p C\ge\eta\lambda^w-O_E(p^2),\qquad
       \lambda=25/6,\quad w=p-1\ \text{or}\ 2(p-1)                      \tag{1}
$$
in the split or inert cases respectively.

Here is a field accommodating extra information at **this same** $p$. Let $U/K$ be the union of all finite Galois extensions unramified at every place over $p$, with arbitrary ramification elsewhere. Set
$$
       B=K^{\rm ab}U,\qquad B_c=\bar{\mathbf Q}^{\,\gamma_{c+1}(G_B)}
                               \qquad(c\ge1).
$$
The lower central series is taken with closed subgroups, starting at the group itself. In particular $B_1=B^{\rm ab}$. All these fields are Galois over $\mathbf Q$. An extra observation consists of a Frobenius condition in a **finite** Galois subfield of
$$
                L B_c R,\qquad
 R=\bar{\mathbf Q}^{\,\ker\rho},\qquad
 \rho:G_{\mathbf Q}\longrightarrow {\rm GL}_n(\mathbf Q_p)
$$
with $\rho$ continuous. We can omit $R$ by putting $n=0$. One can always include $L$ among the observed fields. We restrict to nonempty conditions for which the class in $J$ meets the complement $\Gamma$, or a union of such classes. Outside the finitely many ramified and marked primes this means exactly that the rational prime under observation is everywhere locally a norm from $T$.

**Theorem.** In every such condition the relative density of primes $q$ giving **any one prescribed value** of $[q]\in C$ is exactly $1/|C|$ for $c=1,n=0$. For general $c,n$ there is a subgroup $C_*\subset C$ independent of the condition such that the relative masses of any two elements in the same coset of $C_*$ are equal. We have
$$
 \begin{split}
 d_p C_* &\ge d_p C-\sum_{i=2}^c D^i-n^2-\frac{n(n-1)}2,\\
 D&=d_p\mathrm{Cl}(F)=O_E(p^2).                                       \tag{2}
 \end{split}
$$
In particular, for any fixed $0<\epsilon<\log\lambda$ and
$$
    c\le \frac{(\log\lambda-\epsilon)w}{2\log p},
       \qquad n\le\exp\big((\log\lambda-\epsilon)w/2\big),               \tag{3}
$$
every one of the relative densities, including that of global norm primes, is at most $p^{-\eta\lambda^w/2}$ at all sufficiently large $p$. These thresholds concern simultaneous extra conditions, with no bound on the degree of their part from $B_c$. In particular observing extra data from all the original point division fields at once, to any finite precision, costs nothing at $c=1$. One must distinguish the density of an individual class from the density of the entire local norm condition.

## 1. The central field and the full unramified-away-from-$p$ input

We recall the construction to specify the group actions. For an ideal of $L$ let $b>0$ be the generator of its ideal norm to $\mathbf Q$. This is everywhere locally a norm from $T$. At the marked primes there is a degree-one factor because the decomposition group has order prime to $p$ and is conjugate into the complement. Elsewhere use the unramified local valuation criterion, and at infinity use odd degree. This gives an invariant surjection $\mathrm{Cl}(L)_{(p)}\to C$, where $(p)$ denotes the primary subgroup. Indeed principal ideals give global norms up to a sign which is itself a norm, and a representative of any class in $C$ raised to the power $[L:T]$ is locally a norm from $L$, hence has ideal an ideal norm from $L$. That exponent is prime to $p$. Write $Z$ for the subfield of the Hilbert $p$-class field of $L$ determined by this map. Then $Z/\mathbf Q$ is Galois, $Z/L$ has central group $C$, and
$$
              P=\operatorname{Gal}(Z/F)
$$
is a $p$-group, everywhere unramified over $F$.

At a prime unramified in $Z$ whose image in $J$ has prime-to-$p$ order $f$, the Frobenius in $\operatorname{Gal}(Z/\mathbf Q)$ is uniquely a central element times the prime-to-$p$ lift of that image. Indeed the $f$th power map on $C$ is bijective. The central element is $[q]$, as raising to $f$ gives the Artin element of a prime of $L$ of norm $q^f$. The prime-to-$p$ elements of $J$ are precisely those conjugate into $\Gamma$. An element with nontrivial $p$-part has every orbit on $J/\Gamma$ of length divisible by $p$ since its $p$-part lies in the regularly acting kernel. This also proves the local norm criterion in the statement. Central translation on the allowed Frobenius elements changes the class by that translation.

The key restriction calculation is
$$
                      G_B\twoheadrightarrow P,\qquad C\subset [P,P].
                                                                         \tag{4}
$$
To prove it put $\Delta=\operatorname{Gal}(F/K)$ and $A=\operatorname{Gal}(Z/K)$. Its maximal abelian quotient is $\Delta$. Otherwise there is a quotient of order $p$, since $P$ is a $p$-group and the quotient by $P$ is abelian of prime-to-$p$ order. Such a cyclic subextension would be everywhere unramified over $K$ by unramifiedness over $F$ and the prime-to-$p$ degree of $F/K$, contrary to class number one.

The inertia subgroups over $p$ normally generate $A$. Otherwise the remaining nontrivial solvable quotient has a cyclic prime-degree quotient, which by the preceding paragraph must come from $F/K$. But inertia above $p$ generates $\Delta$. At an inert prime this is the full fundamental character of level two, and at a split prime the two inertia groups give the two coordinate factors by ordinary CM reduction. In $\operatorname{Gal}(B/K)$ the inertia at each such place is central, by embedding into the product of the two defining Galois groups. Thus $Z\cap B$ is abelian over $K$, since its group is generated by central elements. It equals $F$ by the abelianization calculation. This proves the first assertion in (4).

The coinvariants of $P^{\rm ab}$ under $\Delta$ vanish, either by splitting the extension by Schur–Zassenhaus or directly from the abelianization of the semidirect product. Since $|\Delta|$ is prime to $p$, averaging identifies these coinvariants with the invariants. The image of $C$ is invariant, proving the second assertion. In particular $G_{B_1}$ maps onto $[P,P]$ and contains all the central translations in its image, even with $L$ fixed.

## 2. The cost of deeper nilpotent and linear data

By (4), the image of $G_{B_c}$ in $P$ is exactly $\gamma_{c+1}(P)$. Intersecting with $G_L$ therefore gives as image $C_c=C\cap\gamma_{c+1}(P)$. The generator number of $P$ is at most $D$ since $Z/F$ is an unramified $p$-extension. The abelian group $\gamma_i(P)/\gamma_{i+1}(P)$ has generator number at most $D^i$ by the commutators of length $i$ on a generating set. Its subgroups satisfy the same bound, by the structure theorem for finite abelian $p$-groups. Filtering $C/C_c$ from degree two by (4) now gives
$$
                        d_p(C/C_c)\le\sum_{i=2}^c D^i .
$$
For the uniform bound on $D$, the degree $[F:\mathbf Q]$ is $O(p^2)$ and the logarithm of its absolute discriminant is $O_E(p^2\log p)$. Indeed the degree over $K$ is prime to $p$, the ramification there is tame, and at old places the inertia is bounded by a single fixed extension of potential good reduction. In the latter estimate one can also use the conductor-discriminant formula for $F/K$ and the fixed conductor of the CM Hecke character outside $p$. Minkowski gives an integral ideal of norm at most $\exp(O_E(p^2\log p))$ in every class. Counting ideals of norm at most $X$ by $X^2\zeta_F(2)\le X^2\zeta(2)^{[F:\mathbf Q]}$ proves $\log|\mathrm{Cl}(F)|=O_E(p^2\log p)$.

Now take $C_*$ to be the image of $G_{L B_c R}$ in $C$. The group $C_c/C_*$ is a continuous abelian $p$-quotient of the compact subgroup $\rho(G_{L B_c})$. Any compact subgroup of $\mathrm{GL}_n(\mathbf Q_p)$ preserves a lattice, obtained by taking the sum of the translates of a fixed lattice, bounded by compactness. After choosing coordinates let $A_0$ be the resulting subgroup of $\mathrm{GL}_n(\mathbf Z_p)$ and let $A_j$ be its intersection with the principal congruence subgroup at depth $j\ge1$. The spaces
$$
          W_j=\{p^{-j}(a-1)\bmod p:a\in A_j\}
                                      \subset M_n(\mathbf F_p)
$$
are nested increasingly by taking $p$th powers, since $p$ is odd. Lift a basis of $W_1$ and then a basis of each new complement in $W_{j+1}$. At most $n^2$ elements have been chosen. Their powers span each successive layer $A_j/A_{j+1}$, so successive approximation proves that they generate $A_1$ topologically. The $p$-part of $|A_0/A_1|$ is at most $p^{n(n-1)/2}$ by the order of $\mathrm{GL}_n(\mathbf F_p)$. This proves the last loss in (2).

For each finite auxiliary observation the image in the joint finite Galois group contains all of $C_*$ acting trivially on the observed coordinates. Translation by these elements preserves the condition and carries a specified norm class to the translated class. It preserves conjugacy-stable counting since the translations are central on the $Z$ coordinate and trivial on the others. Finite Chebotarev therefore gives the assertion, including exact uniformity when $C_*=C$. For (3) use $\log D\le2\log p+O_E(1)$ when $D\ge1$, so the two losses in (2) total $o(\lambda^w)$. The pointwise density is bounded by $1/|C_*|$. This proves all claims.

## 3. Range of the test

All torsion of the original CM curve is defined over $B$, and the simultaneous division field of *all* points of $E(B)$ is contained in $B_1$. Indeed over $B$ each division cocycle is a homomorphism into torsion. The same holds for the fields of all cocycles into the full torsion module restricted to $G_B$, even without any local condition. Thus (4) proves exact independence after any finite collection of these data, including arbitrarily many levels, together with arbitrary extensions unramified above $p$ over $K$. The statement concerns Frobenius conditions at finite levels, with conjugacy taken in the appropriate Galois closure. For fixed $p$ one can take that closure inside $B_1$.

There is a useful geometric version of (3). One can additionally observe the based action on the pro-$p$ geometric fundamental group of $E-\{O\}$ modulo its $(h+1)$st closed lower central subgroup, even with $h=2w$. This causes a further loss in (2) of only $O(2^h)=o(\lambda^w)$. One may mark a fixed finite number of paths to rational points with the same asymptotic cost. Use a rational tangential base point. By complex comparison the geometric group before truncation is free pro-$p$ on two generators. In the truncated group $\Pi$ the $j$th lower central quotient is abelian pro-$p$ generated by at most $2^j$ elements. For the automorphism group, after the action on the abelianization, filter the kernel by acting trivially modulo $\gamma_{j+1}(\Pi)$ for $1\le j\le h$. In successive quotients the two generators' displacements inject the quotient into two copies of $\gamma_{j+1}(\Pi)/\gamma_{j+2}(\Pi)$. Indeed an automorphism trivial on abelianization acts trivially on all the graded pieces by the commutator description, so displacements add, and zero displacement is exactly the next kernel. These bounds hold on closed subgroups as well, by the elementary divisor theorem over $\mathbf Z_p$. The abelianization action costs at most five by the matrix argument above. Each extra path, after a choice of trivialization, adds at most a translation in $\Pi$, with the same geometric-series bound. Successive restriction of an abelian $p$-quotient to the filtration now gives the claimed cost for any closed subgroup, hence for the additional Galois image over $LB_cR$. This also covers observations of the outer action by passage to a quotient.

In particular if a Frobenius test over $LB_c$ together with congruences from $\rho$ determines the actual norm class on every admissible prime outside a density-zero set, every occurring class in a nonempty observation must have conditional probability one. Thus $C_*=1$ and necessarily
$$
             \sum_{i=2}^c D^i+n^2+\frac{n(n-1)}2
                          \ \ge\ \eta\lambda^w-O_E(p^2).
$$
Even a single nonempty such condition forcing **global** norm status would suffice for this inequality. One possible arithmetic route to the original problem would be to force global norms on a larger relative fraction than the bound in (3), for every possible witness at each of infinitely many primes. The result proves the independence and the necessary complexity bound under nonzero original torsion. It does not assert that such a norm supply exists.

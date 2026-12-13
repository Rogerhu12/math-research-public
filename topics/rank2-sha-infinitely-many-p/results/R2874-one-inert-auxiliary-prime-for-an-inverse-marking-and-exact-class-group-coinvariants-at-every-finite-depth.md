# R2874 — One inert auxiliary prime for an inverse marking and exact class-group coinvariants at every finite depth

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-one-inert-auxiliary-prime-for-an-inverse-marking-and-exact-class-group-coinvariants-at-every-finite-depth.md)。以下保留全部证明正文。

# One inert auxiliary prime for an inverse marking and exact class-group coinvariants at every finite depth

Let $E:y^2=x^3+225$, $k=\mathbf Q(\sqrt{-3})$, and let $p$ be any sufficiently large prime splitting in $k$. Choose a CM slot $\psi$, put $n=p^m$, $R=\mathbf Z/n$, $F=k(\psi\bmod n)$ and $\Delta=\operatorname{Gal}(F/k)=R^\times$. Let $S$ contain the bad, wild and archimedean places. One may also prescribe finitely many additional finite places at which the new marking must be locally zero. Write $B_m$ for the image in the chosen slot of the **entire** rational usual $n$-Selmer group strict at $p$, as in R2870.

For every $m\ge1$ there is a positive-density set of primes $\mathfrak q$ of $k$ inert in $F/k$, with $p\nmid N\mathfrak q-1$, for which there is a genuine inverse-character marking
$$
              x\in H^1(k,R(\psi^{-1}))
$$
unramified outside $S\cup\{\mathfrak q\}$, locally zero at all of $S$ and at the additional prescribed places, and surjective on tame inertia at $\mathfrak q$. Its normal closure $M/F$ is cyclic of degree $n$, split above $S$ and the prescribed places, and totally tamely ramified at the **unique** prime of $F$ over $\mathfrak q$. This is the only ramified prime of $M/F$. Its affine complement field $J/k$ has degree $n$. One has simultaneously
$$
 \operatorname{Cl}(J)\twoheadrightarrow B_m^\vee,\qquad
       \operatorname{Cl}(M)_{\operatorname{Gal}(M/F)}
          \ \xrightarrow[\ \sim\ ]{\operatorname{Norm}}\
                                      \operatorname{Cl}(F).          \tag{1}
$$
The second assertion holds integrally for the full ordinary ideal class groups. In the first assertion the abstract type of $B_m^\vee$ dominates $\mathbf Z/p^m\oplus\Sha(E/\mathbf Q)[p^m]$. The class extension over $J$ is unramified also at the single new place, not a ray class extension. The marking is chosen anew at the prescribed finite precision; a single fixed tame prime is not asserted to support marks of unbounded precision.

## Simultaneous Frobenius on the full dual Selmer conditions

Let $D=R(\psi^{-1})$. Its Cartier dual is $D^D=R(\psi\varepsilon)$, with $\varepsilon=\psi\bar\psi$ the cyclotomic character. On the joint CM torsion field the two characters $\psi,\bar\psi$ have full image $R^\times\times R^\times$ for sufficiently large split $p$: at one $p$-place ordinary connected inertia supplies the full unit group in one coordinate and identity in the other, and the other place interchanges them. Let $u$ be a generator of $R^\times$ and specify
$$
                (\psi(g),\bar\psi(g))=(u,u^{-2}).                    \tag{2}
$$
Thus $\varepsilon(g)=u^{-1}=\psi^{-1}(g)$, neither $\varepsilon(g)$ nor $\psi(g)$ is $1\bmod p$, and $D^D(g)=1$ at full precision. Although $u$ usually has a wild part, (2) is compatible with making all the old dual classes vanish at Frobenius.

To prove this, enlarge $S$ by the finitely many prescribed places to $S_0$ and take a finite set of generators of $H^1(G_{k,S_0},D^D)$. Adjoin the translations of their representative cocycles to the joint linear torsion field. Let $L$ be the translation subgroup in the product $V$ of the copies of $D^D$. The vector of translations modulo $L$ is a cocycle of the abelian Cartan group on $V/L$. A Cartan element acting by a scalar on $D^D$ differing from $1$ by a unit kills $H^1$ by the scalar lemma. Hence this cocycle is a coboundary. On the particular element (2) its value is zero in $V/L$, because its scalar action is the identity. There is therefore a lift of (2) with translation zero *in $V$*: subtract the actual translation in $L$ from any lift. Every conjugate lift has zero translation as well, since the linear group is abelian and this element acts trivially on $V$. Chebotarev gives positive density of primes outside $S_0$ with this Frobenius. In particular the unique prime of $F$ above each such $\mathfrak q$ has residue degree $\varphi(n)$.

For those primes $H^1_{\rm nr}(k_{\mathfrak q},D)=0$ since $\psi^{-1}(g)-1$ is a unit; evaluating on tame inertia identifies the singular quotient $H^1/H^1_{\rm nr}$ with a free $R$-line, since $\psi^{-1}(g)=N\mathfrak q\bmod n$. Use the Poitou–Tate comparison of local conditions. Take zero local condition at $S_0$, unramified at the other finite places, and compare unramified with unrestricted just at $\mathfrak q$. The obstruction to realizing any specified tame class there pairs with the old dual group, which is contained in $H^1(G_{k,S_0},D^D)$: locally the orthogonal of the unramified condition at $\mathfrak q$ is the unramified condition on the dual. Its local value is zero by the simultaneous Frobenius choice. Thus the local comparison map is surjective at the new tame line. Take a generator for $x$. This use of the full dual group, including at the prescribed places, keeps all the old restrictions zero.

The full inertia translation already gives all of $R$ over $F$. Consequently $\operatorname{Gal}(M/k)=R\rtimes\Delta$, where the action is $\psi^{-1}$. On restricting to $F$ the local coboundaries at $S_0$ become zero. Over $\mathfrak q$ the inertness and the chosen tame value give one prime of $F$, totally ramified in $M/F$. This proves the asserted local description. All finite places outside $S_0\cup\{\mathfrak q\}$ are unramified.

## The ordinary classes over the degree-$n$ field

Use the evaluation pairing $D\otimes R(\psi)\to R$ and the constant central coefficient extension of R2870 for this $x$. The original $y\in B_m$ is strict at $S$. At the new place $\mathfrak q$ it is unramified, and $\psi(g)-1$ is a unit, so its local cohomology class is zero there as well. The finite coefficient representation and $x$ are unramified away from $S\cup\{\mathfrak q\}$: even if extra places were included in $S_0$ just to force local vanishing of $x$, no ramification at them was introduced. Use $S\cup\{\mathfrak q\}$ for this central lifting step.

Since $p\nmid N\mathfrak q-1$, the new place has no constant tame $p$-character. The global abelian pro-$p$ group unramified outside this enlarged set is still the direct product of the local principal units at the two wild places: $k$ has finite global units, and omit divisors of the fixed class number and the fixed old residue-unit orders. The global $H^2$ with constant coefficients is zero by the Euler characteristic as in R2870. Every $y$ lifts globally through the twisted module. At $\mathfrak q$ the ambiguity from a local coboundary is a constant character, necessarily unramified since $p\nmid N\mathfrak q-1$. The same is true at the old fixed places, and at the two $p$-places the unique global adjustment by the two wild abelian characters cancels local ramification. Projecting onto the constant coordinate over $J$ therefore gives an everywhere unramified character.

If this character is zero, commutators of pairs of elements of $G_F$ give
$$
          x(g)y(h)-x(h)y(g)=0 .
$$
Indeed the commutator fixes the marked origin and all the coefficients. Taking $h$ in the kernel of $x|_{G_F}$ shows that $y|_{G_F}$ factors through $x$ by a $\Delta$-equivariant map $R(\psi^{-1})\to R(\psi)$. The generator $u$ has $u^2-1$ a unit, so this map is zero. The scalar lemma then kills the inflation ambiguity. This proves the same faithful character map as in R2870 and the first surjection in (1) by evaluation.

Different auxiliary primes may be chosen successively outside any prescribed finite sets. For $t$ different such primes and one mark per prime, their translations over $F$ are independent: inertia in the $i$th new prime maps onto the $i$th coordinate and is trivial on the others. The joint complement can be identified with the compositum of the $t$ origin fields using the simultaneous affine marking; its degree is $n^t$ over $k$. Its ordinary class group surjects onto $(B_m^\vee)^t$. To verify this last assertion, add the $t$ normalized cocycle columns with separate original inputs $y_i$. If the projected sum vanishes, the joint commutator gives $\sum_i(x_i(g)y_i(h)-x_i(h)y_i(g))=0$. The same independent-translation argument makes each $y_i$ factor through the $t$ inverse-character slots over $F$, hence vanish by equivariance. No additional local normalization costs accrue.

## Exact genus quotient and its residual weights

Let $C=\operatorname{Gal}(M/F)$. Every unit of $F$ is a local norm at the unramified places. By global reciprocity its local Artin value at the only possibly remaining place is then trivial as well. The cyclic Hasse norm theorem gives
$$
                 \mathcal O_F^\times\subset N_{M/F}M^\times .
$$
This is a statement about norms of elements. It does not identify all units as norms of units. Chevalley's ambiguous class number formula now gives
$$
             |\operatorname{Cl}(M)^C|=|\operatorname{Cl}(F)|,
$$
since the only nontrivial ramification index is exactly $[M:F]$ and the unit index just computed is one. The norm of the ideal class group is onto: $M$ is disjoint over $F$ from its Hilbert class field, since every nontrivial subextension of $M/F$ ramifies at the designated prime. Equivalently a prime representative for each ideal class can be chosen split in $M$. The norm factors through coinvariants and a finite group with cyclic action has equally many invariants and coinvariants. This proves the full norm isomorphism in (1), equivariantly for the complement. The equality applies as well to each intermediate cyclic subextension over $F$.

At $m=1$ put $A=\operatorname{Cl}(M)/p$. Since $|\Delta|=p-1$, the $p$-class rank of $J$ is $\dim A^\Delta$: prime-to-$p$ transfer and norm identify the two spaces. Write $\sigma$ for a generator of $C$ and $I=(\sigma-1)$. The first graded quotient $A/IA$ is exactly $\operatorname{Cl}(F)/p$ by (1). Its trivial $\Delta$-part is zero, by prime-to-$p$ descent and $p\nmid|\operatorname{Cl}(k)|$. On $I^jA/I^{j+1}A$ multiplication by $(\sigma-1)^j$ gives a quotient of $(A/IA)\otimes\psi^{-j}$, because $\delta\sigma\delta^{-1}=\sigma^{\psi^{-1}(\delta)}$. Also $I^pA=0$. Each nontrivial initial weight can therefore contribute to weight zero in at most one degree among $0,\ldots,p-1$. In particular
$$
        \dim B_1\ \le\ d_p\operatorname{Cl}(J)\
                \le\ d_p\operatorname{Cl}(F).                       \tag{3}
$$
Here $d_p$ denotes the dimension after reduction modulo $p$. The lower bound specifically comes from characters killed by $I^2$ after restriction to $M$: on translating a projected central character its first difference is the original unramified character restricted from $F$, and its second difference vanishes. Thus it uses the residue weight $\psi$ in the first nonconstant layer. The genus equality controls the number and weights of starting generators, but does not bound that original weight uniformly in $p$.

One local limitation is particularly transparent. In the residual case, if an ideal $\mathfrak a$ of $F$ with order dividing $p$ capitulates in $M$, write $\mathfrak a^p=(a)$, choosing a representative prime to the ramified prime. Norming a generator of $\mathfrak a\mathcal O_M$ shows that $a$ times a unit of $F$ is a $p$th power in the residue field at the ramified prime: the extension is totally tamely ramified there and the norm of a unit reduces to its $p$th power. All global units of $F$ already reduce to $p$th powers there by the norm-of-elements computation and the same local observation. On residue classes modulo $p$th powers the complement generator at $\mathfrak q$ acts by $N\mathfrak q=u^{-1}$. Reduction of virtual units to this quotient can therefore see only the $\psi^{-1}$-weight. An eigenclass of virtual units in the original $\psi$-weight automatically has trivial residue. Multiplying a radicand by a $p$th power to make it locally a unit does not change the quotient. Thus the single-prime norm residue condition by itself cannot exclude the original first-degree characters appearing in (3).

The construction gives a family of actual ordinary class groups with tightly prescribed ramification, uniformly in the coefficient precision. It neither assumes nor proves a uniform upper bound on the $\psi$-part of the starting abelian field as the split prime $p$ varies.

- [R2314, the one-sided ray group from an old strict mark](R2314-a-degree-p-one-sided-ray-bound-for-the-original-corank-and-the-stable-and-transient-unit-norm-groups.md).
- [R2870, constant-center normalization and pure-degree fields](../notes/2026-12-13-inverse-translation-markings-put-all-strict-usual-classes-in-one-ordinary-class-group-of-pure-prime-power-degree.md).
- Chia-Fu Yu, *A remark on Chevalley's ambiguous class number formulas*. https://arxiv.org/abs/1412.1458
- Jianing Li and Chia-Fu Yu, *The Chevalley–Gras formula over global fields*. https://arxiv.org/abs/2001.11413

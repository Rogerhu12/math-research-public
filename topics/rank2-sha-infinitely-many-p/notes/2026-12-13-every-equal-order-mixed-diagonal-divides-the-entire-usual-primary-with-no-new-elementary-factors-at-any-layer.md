# Every equal-order mixed diagonal divides the entire usual primary with no new elementary factors at any layer

Use $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, any sufficiently large rational study prime $p$ of either splitting type, and $s=\dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)$. Use the [odd inert strong and split weak ray construction](2026-12-13-an-odd-inert-strong-axis-forces-exact-central-values-on-the-entire-mixed-cm-character-table-and-removes-all-mixed-mordell-weil-rank.md) at arbitrary depth $b\ge1$. It gives two cyclic order-$p^b$ fields with generating characters $\sigma,\tau$, ramified respectively at $s-1$ distinct inert primes of $K$ and one independent degree-one prime of $K$. Denote this set of $s$ places by $\Sigma$. Take any character $\sigma^a\tau^d$ with both components of the same nontrivial order $p^k$, $k\le b$, and let $M_j/K$ be the degree-$p^j$ layer of its cyclic field, $0\le j\le k$. Write $X_F=\Sha(E/F)[p^\infty]$ and $S_F=\operatorname{Sel}_p(E/F)$.

**Theorem.** Put $F=M_{j-1}$, $L=M_j$ for any $1\le j\le k$. Then
$$
 \begin{gathered}
  S_K\xrightarrow{\ \operatorname{res}\ }S_F
             \xrightarrow{\ \operatorname{res}\ }S_L
                      \quad\text{are isomorphisms},\\
  X_F\xrightarrow{\ \operatorname{res}\ }pX_L
                      \quad\text{is an isomorphism},\qquad
  \operatorname{Nm}:X_L\twoheadrightarrow X_F,\qquad
  \operatorname{res}\operatorname{Nm}=p\quad\text{on }X_L .
 \end{gathered}
 \tag{1}
$$
The norm kernel is $\operatorname{res}(X_F[p])=X_L[p]$, of $\mathbf F_p$-dimension $2s-4$. For any $j$ the finite local evaluations at the $s$ places above $\Sigma$ give an isomorphism
$$
             S_{M_j}\overset{\sim}{\longrightarrow}
             \bigoplus_{v\mid\Sigma} E(k_v)/p .
 \tag{2}
$$
Each summand has dimension two and its residue field is the original one in every layer. The statements hold simultaneously in every equal-order diagonal from the same original character table.

Let the reduced original rational primary $X_{\mathbf Q}/(X_{\mathbf Q})_{\rm div}$ have positive elementary exponents $e_1,\dots,e_t$. After $j$ steps the reduced group over $M_j$ has exponents $e_1+j,\ldots,e_t+j$, each occurring twice. There are no additional elementary factors. The old maximal divisible group over $K$ maps isomorphically to the new one. In particular the exact finite cokernel on the whole primary from $K$ to $M_j$ is
$$
          X_{M_j}/\operatorname{res}X_K\simeq
                        (\mathbf Z/p^j\mathbf Z)^{2t}.
 \tag{3}
$$
No finiteness of the original primary, no bound on $s/p$, and no estimate for the pure weak-axis central values are assumed.

## The integral relative norm variety

Each place in $\Sigma$ is totally ramified in the chosen cyclic field: the character has full local inertia order at each one. All other primes are unramified. Every nontrivial character in any successive faithful cyclic orbit has equal order at its strong and weak marks, so its entire primitive CM discrete Selmer is zero by the [full-table result](2026-12-13-an-odd-inert-strong-axis-forces-exact-central-values-on-the-entire-mixed-cm-character-table-and-removes-all-mixed-mordell-weil-rank.md). This applies at both coefficient places if $p$ splits in $K$: one may run the local row and valuation proof at either place, as the strong rows and the weak row were prescribed for both original and dual components. Equivalently conjugate both the coefficient and the marks and invert the exponents. At an inert study prime there is one coefficient place.

Let $B/F$ be the connected kernel of $\operatorname{Nm}:\operatorname{Res}_{L/F}E\to E$. The zero Selmer assertion applies to the *actual integral* $B$ and its dual. Indeed over $K$ the restriction of scalars of $B$ uses the kernel of the natural quotient
$$
 \mathbf Z[C_{p^j}]\longrightarrow \mathbf Z[C_{p^{j-1}}],
 \qquad C_{p^j}=\langle g\rangle .
$$
This kernel is $(g^{p^{j-1}}-1)\mathbf Z[C_{p^j}]$, freely isomorphic as a Galois lattice to $\mathbf Z[\zeta_{p^j}]$ by multiplication by $g^{p^{j-1}}-1$ from $\mathbf Z[C_{p^j}]/(\Phi_{p^j}(g))$. After tensoring with the old CM elliptic curve this is exactly the Serre tensor lattice of the primitive character orbit. The tensor order $\mathcal O_K[\zeta_{p^j}]$ is maximal here since $p>3$ and the two discriminants are coprime. The inverse action convention only inverts the character and leaves it in the same equal-order family. Thus Shapiro gives $\operatorname{Sel}_{p^\infty}(B/F)=0$. Over $F$ the dual exact sequence identifies $B^\vee$ with $\operatorname{Res}_{L/F}E/E$ using the principal polarization. For a generator $h$ of $\operatorname{Gal}(L/F)$ the endomorphism $h-1$ has scheme-theoretic kernel the diagonal $E$ and image $B$, as seen on the split product. This yields an isomorphism of abelian varieties $B^\vee\simeq B$; no prime-to-$p$ principal polarization on the augmentation lattice is required.

The point lattices in the tower are stable because all nontrivial rational constituents here are mixed of rank zero and the $p$-extension acquires no $E[p]$. Indeed if $pR$ lies in $E(F)$ for $R\in E(L)$ then $hR-R\in E(L)[p]=0$. It follows that $E(L)\otimes\mathbf Z_p=E(F)\otimes\mathbf Z_p$, free of rank four with trivial action. The ranks over $K$ and $\mathbf Q$ differ by a factor of two, since multiplication by $\sqrt{-3}$ exchanges the two conjugation signs over $K$. The old $p$-torsion also vanishes. Thus $H^1(\operatorname{Gal}(L/F),E(L))=0$: it is killed by $p$ and can be calculated on the completed trivial torsion-free lattice. In particular restriction on $H^1(F,E)$ is injective.

## Computing the norm kernel before imposing divisibility

Write $R=\operatorname{Res}_{L/F}E$. Global duality for an abelian variety gives
$$
 H^1(F,B)[p^\infty]\ \xrightarrow{\sim}\
                         \bigoplus_v H^1(F_v,B)[p^\infty].
 \tag{4}
$$
The kernel is $\Sha(B/F)[p^\infty]=0$; the cokernel pairs with the compact $p$-Selmer group of $B^\vee$, which is zero because both its entire discrete $p$-Selmer and its old $p$-torsion vanish. Equivalently obtain (4) from Poitou–Tate at finite levels and the Kummer sequence on taking limits. The global and local exact sequences for $0\to B\to R\to E\to0$, together with (4), now give
$$
 \ker(\operatorname{Nm}:X_L\longrightarrow X_F)
   \ \simeq\
 \operatorname{coker}\left(
  (E(F)/\operatorname{Nm}E(L))[p^\infty]\longrightarrow
  \bigoplus_v (E(F_v)/\operatorname{Nm}R(F_v))[p^\infty]\right).
 \tag{5}
$$
Specifically the local factors are the images of the connecting maps into $H^1(F_v,B)$. Every tuple of them lifts uniquely by (4); its image in $H^1(F,R)$ is everywhere trivial and has norm zero. Conversely a norm-zero class lifts to $H^1(F,B)$ with just these localizations. All global and local point-norm quotients are killed by $p$, and taking primary lifts is legitimate for these torsion cohomology groups.

At a marked place, total tame ramification and unchanged residue field give the norm $p$ on the finite special fiber. The norm is onto on the formal subgroup since multiplication by $p$ is already an automorphism on it in residue characteristic different from $p$. Hence the local norm quotient is $E(k_v)/p$ of dimension two. At other good unramified places the norm is surjective on the special fiber by Lang's theorem. At residue characteristic $p$ the unramified norm is also onto on the formal subgroup: the trace on each successive additive residue layer is onto for the finite separable residue extension, and successive approximation in the complete local ring gives surjectivity. At old bad places the component group has order prime to the sufficiently large $p$ even after an unramified extension (use the fixed geometric component group). The norm is surjective on the connected finite-field group by Lang and on the formal group in that residue characteristic. Thus all unmarked norm quotients have zero $p$-part.

At $K$ the old CM rows are a basis on the old Selmer component in each split orientation and on its Tate dual; at inert $p$ they are a $k=\mathbf F_{p^2}$ basis by scalar extension of the rational rows. In particular their combination for the whole $E[p]$ gives (2) over $K$. On the rank-four original points their evaluations have rank four. These point evaluations remain unchanged along the tower since the point lattices and marked residue fields remain the same. The global source of (5) is the four-dimensional point space modulo $p$, and evaluation at the marks is injective. Therefore (5) has dimension $2s-4$ at every step.

All the classes of $X_L$ are invariant under the group of the step. Indeed $0\to E\to R\to B^\vee\to0$ maps them into $\Sha(B^\vee/F)[p^\infty]=0$. They therefore lift by ordinary restriction from global $H^1(F,E)[p^\infty]$, whether or not that lift is itself locally trivial. Consequently
$$
              \operatorname{res}\operatorname{Nm}=p
                     \quad\text{on all of }X_L.
 \tag{6}
$$
Since restriction on Weil–Châtelet is injective, (5) and (6) give $\dim X_L[p]=2s-4$.

## Surjectivity of norm and persistence of the old rows

We use induction with (2) over $F$, having already proved its base over $K$. Take $\beta\in X_F$. It admits a global $p$-division $y\in H^1(F,E)[p^\infty]$. Indeed its obstruction in $H^2(F,E[p])$ is locally zero and hence dual to the group of everywhere locally trivial classes in $H^1(F,E[p])$. The latter vanishes: after restriction to the finite $p$-division field, Chebotarev kills an everywhere locally trivial homomorphism, and inflation vanishes by the nonidentity central scalar $-I$. This scalar still belongs to the CM residual image over $F$ since the directions from $K$ are $p$-extensions and the residual Cartan has prime-to-$p$ order. Thus the local-global kernel in degree two is zero.

Every local $y_v$ lies in $H^1(F_v,E)[p]$ and only finitely many are nonzero. At any unmarked place we wish to cancel this local value. At the marked places one may prescribe arbitrary values in $H^1(F_v,E)[p]$. More explicitly finite Poitou–Tate for $E[p]$ with the usual self-dual Kummer conditions makes the image of
$$
 H^1(F,E[p])\longrightarrow\bigoplus_v H^1(F_v,E)[p]
$$
the annihilator of the original $S_F$ under the sum of the finite local Tate pairings. Because (2) is injective on $S_F$, one may choose the values at the marks so that a tuple with any specified values outside them annihilates all of $S_F$. Here the dual of the marked local $H^1(F_v,E)[p]$ is $E(F_v)/p=E(k_v)/p$. Subtract from $y$ the Weil–Châtelet image of the resulting global $E[p]$-class. This gives another $p$-division of $\beta$ which is locally zero outside $\Sigma$.

At a mark, restriction to $L$ kills all of $H^1(F_v,E)[p]$. By local Tate duality the restriction kernel is dual to $E(F_v)/\operatorname{Nm}R(F_v)$, which is exactly $E(F_v)/p$ by the already computed full norm index. Thus the restriction of the adjusted division lies in $X_L$ and its norm is $\beta$. This proves norm surjectivity. Equation (6) gives $pX_L=\operatorname{res}X_F$.

To propagate (2), at the bottom $\dim X_K[p]=2s-4$ by Kummer and the four original point dimensions. At subsequent stages (5)–(6) give the same number. The injective restriction on $X_F[p]$ is therefore onto $X_L[p]$. Together with the point comparison the ordinary Kummer exact sequences give $S_F\simeq S_L$. At the marks, finite localization is reduction of points and the residue fields on the two sides are identical. Hence the isomorphism (2) persists, completing the induction.

The structure theorem for cofinitely generated discrete $p$-primary groups now proves the elementary divisors. Since $pX_L\simeq X_F$, every positive finite length grows by one; equality of the socle dimensions excludes any extra factors of length one. The maximal divisible groups are identified by restriction. Finally over $K$ the two signs of complex conjugation are isomorphic on $p$-primary usual groups via $[\sqrt{-3}]$, a prime-to-$p$ isogeny, and the positive part is the group over $\mathbf Q$ by restriction and corestriction in degree two. This gives the two copies and (3).

The [regular-auxiliary primary division theorem](2026-12-12-exact-full-primary-division-on-general-ray-extensions-using-one-short-sided-character.md) already obtains the two maps in (1) on its successful directions. Its reduced primary decomposition may contain additional order-$p$ factors, and its one-sided short-order hypothesis is needed there. In the present simultaneous family all marked places instead have full residual invariants, and all faithful mixed Serre tensor factors have zero integral Selmer on the actual orbit lattice. Formula (5) and the persistent isomorphism (2) remove every extra elementary factor at every layer. The number of strong marks still uses the original $s$. Formula (3) therefore does not prove the required infinitude for the fixed curve.

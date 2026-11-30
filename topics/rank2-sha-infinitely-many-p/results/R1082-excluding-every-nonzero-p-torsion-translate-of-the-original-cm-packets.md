# Removing every nonzero torsion translate of the two complete CM packets

**已证明。**

The two full packets and their signed zero-translation intersections are those of [the Gaussian Miller theorem](R1082-the-complete-gaussian-miller-difference-and-its-actual-ramification.md) and [its inert Kolyvagin ray](R1082-the-same-complete-gaussian-class-at-true-kolyvagin-primes.md).

Write $X=(X_0(32),\infty)$ with its elliptic curve group law and $J=[i]$, given on the modular parameter by $z\mapsto z+1/4$. Fix a sufficiently large study prime $p$, inert in $\mathbf Q(i)$. We use the entire two ramified CM packets of discriminants $-685q$ and $-5q$ at auxiliary primes $q$ of the Gaussian Miller calculation. Their underlying orders are maximal and split at $2$. The following statement holds after omitting a density-zero set of rational primes $q$ for each fixed $p$. It holds within any of the positive-density Chebotarev sets under consideration.

Let $x$ be the reduction at $q$ of any marked point from the first packet and $y$ the reduction of any marked point from the second. If $q$ is inert in $\mathbf Q(i)$, then
$$
       x-J^\epsilon y\notin X[p]\setminus\{0\}
              \qquad(\epsilon=1,-1).
$$
The equalities with difference zero are precisely the full marked intersections used in the Gaussian Miller calculation. The result treats the complete $p^2$-element torsion group.

### Bounding the finite set in characteristic zero

For the identification of $X_0(32)$ with $X$, the torsion differences of pairs of characteristic-zero modular CM points form a finite set. To see this, apply Pila–Tsimerman, Theorem 1.1 to the graph of the identification restricted to the open modular curve and to its square. If two CM-point images have torsion difference $T$, their pair is a distinguished point-graph and the smallest special coset containing its image is contained in $\Delta_T=\{u-v=T\}$. Pass to a larger distinguished graph whose image lies in that same smallest coset if possible, and continue until maximal. The dimension increases each time, and the smallest coset stays inside $\Delta_T$. The resulting exemplary graph is still contained in $\Delta_T$. Only finitely many such exemplary graphs exist and the $\Delta_T$ for distinct $T$ are disjoint. This argument includes the positive-dimensional exceptional graphs. In particular, for every sufficiently large $p$ no nonzero $T\in X[p]$ is a difference of two modular CM points. [Pila–Tsimerman, Independence of CM points in elliptic curves, Definitions in §1 and Theorem 1.1](https://ems.press/content/serial-article-files/32746).

For $l=1,137$, let $\mathfrak q$ be the ramified ideal of $\mathcal O_{\mathbf Q(\sqrt{-5lq})}$ above $q$, and $\mathfrak b_l$ the product of its ramified ideals over $5l$. Then $(\sqrt{-5lq})=\mathfrak q\mathfrak b_l$ and the class of $\mathfrak b_l$ equals its inverse. On reduction of a marked CM elliptic curve the $q$ ideal acts by the connected degree-$q$ kernel, which is the relative Frobenius kernel of this supersingular curve. The CM action of an ideal prime to $2$ transports the original horizontal cyclic $32$ subgroup. The principal element of norm $5lq$ acts invertibly on this cyclic group. Equivalently one can use reciprocity in the Hilbert class field, whose extension at $\mathfrak q$ is unramified, and then reduce. Thus, writing $F$ for the $q$-Frobenius on the modular curve, we have actual marked cyclic isogenies
$$
               (x,Fx)\in T_{685},\qquad (y,Fy)\in T_5 .
$$
The squarefree norms give cyclic kernels. This applies to both structural CM lifts at each marking.

For $T\in X[p]\setminus\{0\}$ and $T'\in X[p]$ form the characteristic-zero intersection on $X^2$
$$
             T_{685}\ \cap\
      \bigl((T,T')+(J^\epsilon,J^{-\epsilon})T_5\bigr).
$$
The two Hecke curves are geometrically irreducible: $X_0(32n)$ is connected and parametrizes the cyclic $n$-isogeny for $n=5,685$ prime to $32$. Their first projection degrees are respectively $828$ and $6$, the numbers of cyclic subgroups. They remain irreducible of those degrees under the indicated automorphisms and translations. Accordingly each intersection is finite. For the fixed $p$ the union over $T,T',\epsilon$ is finite. Spread the entire intersection over a localization of the integers of a finite Galois field containing $X[p]$, $i$, and its characteristic-zero support. After exclusion of finitely many primes the proper zero-dimensional intersection has no vertical component, is finite, and every geometric special point is a reduction of its generic support. For example one can apply proper quasi-finiteness and take closures of all generic support points before removing the finite vertical support. Remove primes where distinct generic points or their finitely many distinct coordinate values acquire the same reduction.

A forbidden equality at $q$ puts $(x,Fx)$ in one such special fiber with $T'=FT$. Here $FJ=J^{-1}F$. At its characteristic-zero lift $(u,u')$ put $v=J^{-\epsilon}(u-T)$ and $v'=J^\epsilon(u'-T')$. Then $(v,v')\in T_5$. If $u$ and $v$ were both CM, so would be $J^\epsilon v$, since the normalizer acts via an isogeny of $2$-power degree on the underlying elliptic modular object. This contradicts $u-J^\epsilon v=T$ by the preceding finiteness theorem. A cusp in a coordinate cannot reduce to the noncuspidal CM reduction outside the fixed exceptional primes. Thus at least one of the two relevant underlying elliptic curves is non-CM.

### Excluding supersingular reduction on every needed Frobenius coset

Enlarge the finite Galois field $L$ to contain models for all the noncuspidal marked objects just listed, cyclic isogenies witnessing the two Hecke curves, and all their conjugates and necessary identifications. Equivalently one may first use a fine level away from the fixed bad primes, then take the splitting field of the finite fibers over the genuine markings. Only finitely many possible maps between these fixed curves of either prescribed degree occur. Good models exist after deleting finitely many primes.

Fix $\sigma\in\operatorname{Gal}(L/\mathbf Q)$ and a candidate with this Frobenius. The coordinate condition implies $u'=\sigma u$ outside the exceptional primes by separating all finitely many distinct coordinates, and likewise $v'=\sigma v$ because $\sigma J=J^{-1}$ and $T'=\sigma T$. Choose one of the non-CM coordinates $u,v$ and denote its elliptic curve by $B$. Its marked Hecke arrow then gives an isogeny $f:B\to{}^\sigma B$ in characteristic zero, of degree $685$ or $5$. Allow finitely many identifications of isomorphic ends, all defined over $L$. Write $d$ for the order of $\sigma$. On the $\ell$-adic rational Tate module for a fixed prime $\ell$ put
$$
          C(g)=f^{-1}g,\qquad g\in G_{\mathbf Q},\quad g|_L=\sigma .
$$
The map $g$ on the right has source $V_\ell B$ and target $V_\ell({}^\sigma B)$. By transporting $f$ with each factor of $g$ one obtains the exact identity
$$
          g^d=\bigl({}^{\sigma^{d-1}}\!f\circ\cdots\circ{}^\sigma f\circ f\bigr)C(g)^d .
$$
The parenthesized endomorphism is a nonzero rational scalar because $\operatorname{End}^0 B=\mathbf Q$. For fixed $g_0$ in the coset, $C(g)$ ranges over $C(g_0)\rho_B(G_L)$, an open subset of $\operatorname{GL}_2(\mathbf Q_\ell)$ by Serre's open image theorem over $L$. [Serre, Propriétés galoisiennes des points d'ordre fini des courbes elliptiques, §4.4, Théorème 3](https://doi.org/10.1007/BF01405086).

If a good reduction of $B$ over the residue field of $L$ is supersingular, the two eigenvalues of its Frobenius have quotient a root of unity of order at most six. Indeed over a finite extension all endomorphisms of the supersingular reduction are defined and a power of Frobenius is central in their quaternion algebra. The Frobenius polynomial has degree two, so the root of unity has degree at most two. Hence the two eigenvalues of $C(g)$ have quotient of order at most $6d$ for $g$ a Frobenius lift giving this reduction. This cuts out a finite union of proper algebraic zero sets in an open matrix coset; one may use $\operatorname{tr}(C)^2/\det(C)$ taking finitely many prescribed values. The zero sets have Haar measure zero. Their inverse images in the original coset have Haar measure zero by pushforward of Haar on $G_L$. Including every conjugate and every possible candidate, the exceptional Frobenius set is contained in a finite union of compact measure-zero subsets. This union or its finite symmetrization under the conjugation of candidates is conjugation-invariant: the conditions depend on the traces of the representations of $g^d$ on the fixed curves. Cover by conjugation-invariant clopen neighborhoods of arbitrarily small Haar measure and apply finite Chebotarev. The exceptional rational primes have upper density zero. This argument permits any additional fixed positive-density Chebotarev prescription for a given $p$. It does not require independence of the Tate modules of different candidates.

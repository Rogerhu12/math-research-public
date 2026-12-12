# A sharp dimension threshold for rational abelian torsion on the two-root curves

Let $\mathcal R_g$ be the compositum of all torsion fields of all abelian varieties over $\mathbf Q$ of dimension at most $g$. In particular $\mathcal R_1$ contains $\mathbf Q^{\rm ab}$ by the Weil pairing. Use one good unmodified profile of [the compatible-root theorem](R2119-equivariant-sixteenth-roots-of-the-raw-theta-quotients-give-large-cubic-values.md), $L=K\mathbf Q(E[2],\mu_3)$, $B=LM$ for any fixed finite Galois extension $M/\mathbf Q$, and
$$
                    A_{i,d}:\quad y^2=u(u-z_i^d)(u-z_{i+1}^d)
$$
for all three cyclic pairs and a fixed finite nonempty set $\mathcal D$ of positive exponents. Take $p$ sufficiently large for the geometric separation theorem for these curves.

**Theorem (proved).** For each such input there is a finite set of prime numbers $\Sigma$, possibly depending on the input, for which the simultaneous image of $G_{B\mathcal R_2}$ is
$$
                \prod_{l\notin\Sigma}\prod_{i,d}
                                      \mathrm{SL}_2(\mathbf Z_l).       \tag{1}
$$
More precisely for *any* prime $l\ge5$ where the joint residual image over $B\mathbf Q^{\rm ab}$ is the full product, the whole $l$-adic product survives over $B\mathcal R_2$, simultaneously at all such primes. This includes the fixed-prime applications of [the denominator-depth theorem](R2119-joint-three-pair-images-from-the-original-denominator-depth.md) whenever its $h_l=0$, taking its three pairs, $M=\mathbf Q$ and $d=1$. In contrast, every torsion point of every $A_{i,d}$ is defined over $L\mathcal R_3$.

The dimension-three inclusion follows from [the exact cubic model](R2119-an-exact-cubic-model-and-a-simple-rational-threefold-for-two-root-torsion.md).

## 1. The residual condition holds at all sufficiently large primes of each input

Set $H=G_{B\mathbf Q^{\rm ab}}$. The curves are non-CM and pairwise geometrically nonisogenous by [the geometric separation theorem](R2119-geometric-separation-across-all-powers-of-the-three-two-root-curves.md). By J.-P. Serre's open image theorem (*Propriétés galoisiennes des points d'ordre fini des courbes elliptiques*, 1972) for non-CM elliptic curves over number fields, for each of the finitely many curves the individual residual image over $G_B$ contains $\mathrm{SL}_2(\mathbf F_l)$ for all sufficiently large $l$. This remains true over $H$ by perfectness, since $G_B/H$ is abelian. The determinant is trivial on $H$.

Here are details that give the simultaneous assertion without a uniform form of open image. Write $G=\mathrm{SL}_2(\mathbf F_l)$ and $S=\mathrm{PSL}_2(\mathbf F_l)$ for $l\ge5$. The only nontrivial simple quotient of $G$ is $S$, since $G$ is perfect and $S$ is simple. A proper subdirect product of copies of $G$ identifies two of their projective quotients up to automorphism. Indeed take a minimal offending subproduct and apply Goursat to its last factor and the previous full product. A common nontrivial quotient has a simple quotient, which must come from just one previous factor since the factor images commute.

Every automorphism of $S$ acts by projective conjugation. For this prime field case, the Sylow $l$-subgroups are naturally indexed by the projective line through their unique fixed points. The induced permutation intertwines the original action and the transformed one, hence normalizes $S$. Compose with a projective map to make it fix $\infty,0,1$. It then normalizes the translations and fixes zero, so is additive on $\mathbf F_l$. Fixing one makes it the identity. Faithfulness proves the assertion.

If a pair is projectively identified on $H$, the conjugacy holds on $G_B$ as well. Indeed $H$ is normal there, and the projective centralizer of $S$ is trivial by the same fixed points. If infinitely many primes gave a proper product, one fixed pair would have equal squared Frobenius traces modulo infinitely many primes, at every place of simultaneous good reduction of $B$ after omitting the residue characteristic. Thus the integer squared traces agree. This is impossible. At one fixed auxiliary prime the pair has open joint special linear image over $H$ by the geometric separation and Lie algebra argument of [the elliptic torsion openness theorem](R2119-openness-of-the-actual-two-root-images-over-all-rational-elliptic-torsion.md). In particular its squared traces differ on some element, hence also modulo some finite level. The Chebotarev density theorem (N. Tschebotareff, *Die Bestimmung der Dichtigkeit einer Menge von Primzahlen, welche zu einer gegebenen Substitutionsklasse gehören*, 1926) applied over the number field $B$ to that finite torsion level gives a good place with different squared traces. This proves the desired cofiniteness.

## 2. A finite group bound allowing arbitrary polarizations

Suppose a prime $l\ge5$ satisfies the full residual product condition, and let $S=\mathrm{PSL}_2(\mathbf F_l)$. For any rational abelian variety $D$ of dimension at most two, any prime $t$, and any $a\ge1$, the image of $H$ on $D[t^a]$ has no quotient $S^3$.

A polarization over $\mathbf Q$ exists by taking an ample bundle over $\mathbf Q$. Its alternating pairing on $T_tD$ is invariant under $H$ after the cyclotomic identification. Divide out the highest common power of $t$ from the integral pairing. It is still nondegenerate over $\mathbf Q_t$, and its reduction is nonzero. The determinant of the action is one over $\mathbf Q_t$, hence on the lattice and on its reductions. The kernel of reduction from level $t^a$ to level $t$ is a $t$-group and has trivial image in $S^3$ by normality. On a surface the reduced alternating form has rank four or two. In rank four the image is in $\mathrm{Sp}_4(\mathbf F_t)$. In rank two the radical and the quotient are two-dimensional, both of determinant one since the quotient is symplectic. The kernel of action on these two spaces is a $t$-group, again removable. The remaining group embeds in $\mathrm{SL}_2(\mathbf F_t)^2$, hence also in $\mathrm{Sp}_4(\mathbf F_t)$. The elliptic case embeds there as well. This avoids any restriction on the polarization degree.

For $t=l$ use
$$
 |\mathrm{Sp}_4(\mathbf F_l)|=l^4(l^2-1)(l^4-1),\qquad
 |S|=l(l^2-1)/2.
$$
The ratio of the first order to $|S|^3$ is $8l(l^2+1)/(l^2-1)$, which is nonintegral since $l^2-1$ does not divide $16$ and is prime to $l$.

For $t\ne l$, an $l$-Sylow subgroup of $\mathrm{Sp}_4(\mathbf F_t)$ is abelian of rank at most two. Indeed when $l\mid t^2-1$, the product of the two split or two nonsplit cyclic tori in the two elliptic blocks accounts for the full $l$-part of $t^4(t^2-1)^2(t^2+1)$. When $l\mid t^2+1$, use the cyclic norm-one torus in $\mathbf F_{t^4}$ for the extension over $\mathbf F_{t^2}$. It preserves the nondegenerate alternating form
$$
            (x,y)\longmapsto
            \operatorname{Tr}_{\mathbf F_{t^4}/\mathbf F_t}
                     (\beta x y^{t^2}),\qquad
                 \beta\ne0,\quad\beta^{t^2}=-\beta .
$$
This works also for $t=2$ since the intermediate trace vanishes on $\beta x x^{t^2}$. The order $t^2+1$ accounts for the full $l$-part. If neither divisibility holds there is no $l$-part. Thus no subgroup can map onto $S^3$, whose $l$-Sylow subgroup is elementary abelian of rank three.

## 3. Three conjugate simple fields

If $G_{B\mathcal R_2}$ has proper image at the residual product, that image is normal since $B\mathcal R_2$ is normal over $\mathbf Q$. A simple quotient of the resulting nontrivial quotient of the full product gives a map onto $S$ from one of the curves. Thus the projective field of this curve over $B\mathbf Q^{\rm ab}$ lies in $B\mathcal R_2$. The map factors through finitely many rational abelian torsion coordinates of prime-power level, by continuity and compactness. A surjection from a subdirect product onto a nonabelian simple group factors through one coordinate. For two coordinates the projection kernels commute with each other and have normal images, and induction gives the assertion in general. Hence the projective field is already in one field $B\mathbf Q^{\rm ab}(D[t^a])$ with $D$ rational of dimension at most two.

This last field is normal over $\mathbf Q$. The three invariants for the same exponent are conjugate, so all three projective fields are there. To check this even for twists, the $z_i$ are permuted and possibly inverted simultaneously. Interchanging a pair leaves its curve unchanged, and inverting both entries $a,b$ scales the roots by $1/(ab)$ and interchanges them. Thus the conjugate model is isomorphic over $L$ to the corresponding model, since the $z_i$ are squares there. As $H$ is normal in $G_{\mathbf Q}$ this gives the asserted conjugacy of fields. Their compositum has group $S^3$ over $B\mathbf Q^{\rm ab}$ by the residual product hypothesis. This contradicts §2.

For completeness the residual product lifts to the whole $l$-adic product over $B\mathcal R_2$. From a lift of an elementary unipotent in one factor, trivial in the other factors modulo $l$, take the $l$th power. In the indicated factor this is $I+lE_{12}$ modulo $l^2$ by the lift computation in the elliptic torsion openness theorem, valid for $l\ge5$. In the others it is the identity modulo $l^2$. Conjugation gives the whole first trace-zero layer independently in each slot. Successive $l$th powers then give all later layers. For different primes there is no common nontrivial finite simple quotient, by perfectness and the distinct orders of the simple projective groups. Goursat and induction on finite products thus give independence across primes. Passing to the inverse limit proves (1).

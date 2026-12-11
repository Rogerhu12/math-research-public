# A uniform integral relation bound on arbitrary projective markings by two unramified Hecke correspondences

**Proved.** Let $E/\mathbf Q$ be any non-CM elliptic curve. No exceptional prime is assumed. Let $X$ be a compact congruence modular curve of level dividing $m$ obtained from a full marking by dividing out scalar units and a normal subgroup of the resulting deck group. Include all determinant components. Write $\mathcal G$ for the deck quotient and $I$ for the degree of each geometric component over the $j$-line. Let $x$ be a full $\mathcal G$-marking of the original $E$ on $X$. For distinct rational primes $r,s\ge5$ prime to $m$ and $0\ne A\in\mathbf Z[\mathcal G]$ such that $A[x]$ has degree zero on each component, one has
$$
  [A x]\text{ torsion in }\operatorname{Jac}(X)(\overline{\mathbf Q})
  \quad\Longrightarrow\quad
     \|A\|_1\ \ge\ \frac{7I}{3200(r+1)(s+1)} .                    \tag{1}
$$
Here the Jacobian is the product over geometric components with its natural descent. In particular $r=5,s=7$ work for arbitrary products of powers of $2,3,p$ with $p>37$. No bound on the degree of the field of the marked point, its ramification, the exponent of torsion, or the conductor of $E$ occurs. This includes the old spaces where there is no nontrivial tame inertial scalar available to bound torsion by a small fixed integer.

## 1. The torsion operation

For $l\nmid m$ let $T_l$ take the sum over cyclic $l$-isogenies, transporting the markings by the isogeny. This convention needs all components. The correspondences are rational and commute with the deck group. Fix an arithmetic Frobenius lift $\sigma_l$ at $l$. On geometric classes put
$$
                   R_l=T_l-\sigma_l-l\sigma_l^{-1}.
$$
This uses the Galois action and need not be an algebraic endomorphism of the generic fibre. It preserves torsion and kills its prime-to-$l$ part.

Indeed the curve and its Jacobian have good reduction at $l\ge5$ prime to the level. On the ordinary locus of the special fibre the degree-$l+1$ correspondence is the graph of Frobenius plus the transpose graph with the scalar diamond at $l$, the Eichler–Shimura congruence relation. To recall the multiplicities, quotient by the connected subgroup is Frobenius, and the étale-subgroup quotient is the source of the dual Frobenius. The latter branch projects to the given curve by the purely inseparable degree-$l$ map, hence contributes $l$ times the inverse Frobenius point. The dual composition is scalar $l$ on the marking, which was divided out. These are the two ordinary branches accounting for the whole degree. The equality on the Jacobian follows from ordinary point differences, which generate by moving divisors off the finite excluded locus. One may first make this calculation at a fine auxiliary level prime to $l$ and then forget it. Equivalently the congruence relation on the prime-to-$l$ Tate modules is $\sigma_l^2-T_l\sigma_l+l=0$ since all central characters are trivial. Injectivity of specialization on prime-to-$l$ torsion proves the assertion even when the individual divisor representatives are ramified at $l$.

It follows that **$R_sR_r$ kills all torsion**. After $R_r$ the surviving torsion is $r$-primary and $r\ne s$. The order of composition is fixed. The Frobenius lifts need not commute. These operators also act on formal divisors and preserve degree zero separately on the components.

## 2. Keeping the divisor nonzero

Apply both operations to $A[x]$. The resulting norm is at most $4(r+1)(s+1)\|A\|_1$, since each Galois operation is a permutation and each Hecke degree is $l+1$. The term $T_sT_r A[x]$ occurs once. All other terms are supported on markings of $E$ itself or quotients of $E$ by a single cyclic subgroup of order $r$ or $s$. Here it matters that $E$ is rational, so conjugation permutes isogenies of a fixed degree from $E$.

The distinguished term has support on cyclic degree-$rs$ quotients. No such quotient is geometrically isomorphic to one of the other degrees, since the geometric Hom group to a fixed isogenous target is free of rank one and the ratio of such degrees would have to be a rational square. Also the different cyclic kernels of degree $rs$ yield pairwise distinct geometric targets since equal degree forces equality up to sign of two maps to the same target. Each kernel occurs once, by its unique order-$r$ subgroup. Finally the original deck orbit is free and the transported markings at a given quotient still give a free orbit since the quotient is non-CM and $rs$ is a unit modulo the level. Thus the distinguished term is nonzero with no cancellation by other terms.

If the class of $A[x]$ were torsion the resulting nonzero divisor would be principal componentwise. On a component where it is nonzero its positive part has degree at most the norm bound above. D. Abramovich, [*A linear lower bound on the gonality of modular curves* (1996), Theorem 0.1](https://arxiv.org/abs/alg-geom/9609012), gives geometric gonality at least $7I/800$. This proves (1). One can use half the norm as the degree bound, but that improvement is unnecessary.

## 3. Extra isogenies and selected neighbours

In (1) one can replace $A[x]$ by $\sum_{a,C} A_{a,C}[x_C]$ over finitely many distinct squarefree degrees $a$ prime to $mrs$ and distinct cyclic kernels $C$ of order $a$ at each degree. Here $x_C$ uses the transported marking, the polynomials are not all zero and the sum has degree zero on each component. Replace $\|A\|_1$ by $\sum_{a,C}\|A_{a,C}\|_1$. Indeed the degree-$rsa$ terms are disjoint from each other and all lower terms by exactly the same argument: in degree $rsa$ the kernel remembers its unique order-$a$ subgroup. Galois permutations of the selected neighbours only occur in lower terms. In particular this allows a small auxiliary Hecke operator to discard unwanted eigenpackets or a difference of two individually chosen neighbours.

The bound detects formal deck combinations. To deduce non-torsion in one chosen Hecke orbit a further selector or a separate multiplicity argument is required. Compare [the count on the full ternary marking](R2119-almost-linearly-many-non-cm-types-at-every-prescribed-rotation-on-the-original-ternary-marking.md).

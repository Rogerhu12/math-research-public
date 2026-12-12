# The entire subfield lattice and the exact compositum degree for two rational division points

**Theorem (proved).** Let $B/\mathbf Q$ be non-CM, $K$ a quadratic field with nontrivial character $\varepsilon$, and $B'=B^\varepsilon$. Let $a,b$ have all prime factors $>37$. Choose $P\in B(\mathbf Q)$ and $Q\in B'(\mathbf Q)$ nondivisible in their rational point groups at all primes of $a$ and $b$, respectively. Fix $aR=P$, $bS=Q$. Write
$$
 F=\mathbf Q(R),\quad F'=\mathbf Q(S),\quad
 F_i=\mathbf Q((a/i)R)\ (i\mid a),\qquad F'_j=\mathbf Q((b/j)S)\ (j\mid b).
$$
Write $N_K$ for the product of the true Cartan powers above $37$ of $B$ with this sign (unchanged by quadratic twisting).

1. The entire subfield lattice of $F$ is the divisor lattice of $a$, via $i\mapsto F_i$, with $[F_i:\mathbf Q]=i^2$. The analogous assertion holds for $F'$.
2. There is an integer $m\mid\gcd(a,b,N_K)$ depending only on the rational points and levels, and a torsion point $D\in B'[m]$ depending also on the chosen lifts, such that with $h=m/\operatorname{ord}(D)$,
$$
          F\cap F'=F_h=F'_h,\qquad
         [FF':\mathbf Q]=\frac{a^2 b^2}{m^2}\,[\mathbf Q(D):\mathbf Q].     \tag{1}
$$
   We take order one for zero. With the points fixed one can realize all $D\in B'[m]$ by changing the lifts. Thus all divisors of $m$ occur as intersection levels.
3. For fixed original $E,K$ with $N_K$ sufficiently large one can choose $B$ among rational twists of $E$, take $a=b=N_K$ and attain $m=N_K$. In particular every allowed subfield level then occurs. At a single sufficiently large actual exceptional prime one can have trivial intersection while $[FF':\mathbf Q]<[F:\mathbf Q][F':\mathbf Q]$.

## 1. One-point fields

At each relevant prime both residual modules are irreducible, even over $K$, by the full-image or nonsplit-normalizer alternatives in the [adelic Kummer theorem](R2119-the-entire-adelic-kummer-defect-is-bounded-by-the-actual-cartan-depth.md). A rational point nondivisible at $p$ stays nondivisible over $K$, by the trace and $p$ odd. The rank-one assertion of that theorem gives the full translation group at every prime dividing its level over the torsion field containing $K$. We can everywhere use the same field
$$
                       T=K(B_{\mathrm{tors}})=K(B'_{\mathrm{tors}}).
$$
Since finite groups of distinct prime-power orders have no common nontrivial quotient, the projection over $T$ is all of $B[a]$ in the first case and $B'[b]$ in the second. In particular all translates of each lift are conjugate.

Identify the first division set with $B[a]$ using $R$ as origin. Its affine permutation group contains all translations. The stabilizer of zero therefore acts by the entire linear image. Subgroups containing this stabilizer correspond exactly to invariant subgroups of the translations, by stripping off the linear part. On each $p$-primary module the invariant subgroups are the scalar depth subgroups: take the least depth among nonzero elements, apply irreducibility in that graded piece and then Nakayama. The primary decomposition now gives the divisor lattice, with blocks given by the fibres of the lower division sets. The Galois correspondence proves assertion 1. In particular any intersection must be of the form $F_h=F'_h$ for one common divisor by the square degree.

## 2. A maximal common congruence

For a prime $p$ of both levels, the rational points become independent modulo $p$ after identifying the curves over $K$: they remain nonzero and have opposite signs. Apply (2) of the adelic theorem to these two points. Write $r_p=0$ for full translation, otherwise take its graph depth, truncated at $\min(v_p(a),v_p(b))$. Let $m=\prod p^{r_p}$, so $m\mid N_K$. The finite joint translation subgroup over $T$ on the original two division sets has the form
$$
        \{(x,y)\in B[a]\oplus B'[b]:(b/m)y=U((a/m)x)\}               \tag{2}
$$
for an isomorphism $U:B[m]\to B'[m]$. Indeed project the two Tate coordinates at each prime, absorbing the prime-to-$p$ unit factors from $a,b$ into the isomorphism if necessary. With a common choice of compatible division towers the two images at level $m$ are the Kummer translations of $(a/m)R,(b/m)S$, independently of lift choices over $T$. Distinct primary images again combine as a product. The subgroup is stable under the diagonal action of $G_{\mathbf Q}$ by conjugation, so the graph on level $m$ is rational. This also proves uniqueness of $U$ for those level identifications.

Put
$$
         z_\sigma=(b/m)(\sigma S-S)-U((a/m)(\sigma R-R)).
$$
This is a cocycle with values in $B'[m]$. We show it is a coboundary over $\mathbf Q$. For each primary component the graph relation holds already over $K(B[p^\infty])$, by §2 of the adelic theorem. Hence that component of the cocycle factors through $\operatorname{Gal}(K(B[p^\infty])/\mathbf Q)$. The latter group embeds into the product of the $p$-adic matrix group and $\operatorname{Gal}(K/\mathbf Q)$. By the scalar argument of §1 of the adelic theorem it contains a scalar on $T_p B$ nonidentity modulo $p$ and with trivial sign on $K$. This is central in the larger group as well and acts on the twisted module by the very same scalar. The central scalar lemma kills the first cohomology at every $p$-power level. Thus there is a unique $D\in B'[m]$ with
$$
                              z_\sigma=\sigma D-D .                \tag{3}
$$
Uniqueness uses the absence of rational invariants. Translating $S$ by arbitrary $b$-torsion shifts $D$ by arbitrary $m$-torsion as claimed.

## 3. Orbits and intersections

The joint orbit of the lifts is a union of full cosets of (2), of size $a^2 b^2/m^2$ each. The quotient of the two translation sets by (2) identifies with $B'[m]$ via the difference in (3). Thus the cosets visited from the starting pair correspond exactly to the distinct $\sigma D-D$, proving the degree formula.

For any common divisor $i$ of $a,b$ the projected translations at level $i$ have cardinality $i^4/\gcd(i,m)^2$ by the same primary graph description. If $F_i=F'_i$ the joint degree is $i^2$, forcing $i\mid m$. At such a level the orbit computation just made applies with the reduction of $U$ and the point $(m/i)D$. The joint degree is $i^2$ precisely when this point is rational, equivalently zero. Thus the largest possible $i$ for the given lifts is $m/\operatorname{ord}(D)$. Assertion 1 then yields the intersection in (1).

Finally the [simultaneous rational construction](R2119-identical-division-point-fields-over-the-rationals-on-two-different-elliptic-twists.md) at $n=N_K$ gives exactly (2) at $m=n$. For $a=b=m=p$ choose a nonzero $D$. Then the intersection is rational but the degree is at most $p^2(p^2-1)<p^4$, since a nonzero torsion point cannot be conjugate to zero. This proves assertion 3. The potential lack of linear disjointness has now been identified precisely, without a uniform upper bound on $N_K$.

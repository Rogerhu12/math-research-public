# Independent rational Hecke traces on the original curve at every large level

Write $X=X_{\rm ns}^+(p)$, $J=\operatorname{Jac}(X)$, and let $P_1,\ldots,P_k\in X(\mathbf Q)$ be any nonempty family with pairwise distinct reduced $j$-invariants $x_i$ at $p$. Take $R=c p^{1/8}$ and the primes $\mathcal P$ of $[R,2R]$ as in [simultaneous separation](R2119-simultaneous-separation-from-all-rational-supersingular-vertices.md), using a common $c$ for both auxiliary primes. Delete any two distinct primes $t,t'$ to obtain $\mathcal P_*$.

**Theorem (proved).** For all sufficiently large $p$, the following classes are linearly independent in $J(\mathbf Q)$ modulo torsion:
$$
   [P_i-P_1]\ (2\le i\le k),\qquad
   [(T_q-q-1)P_i]\ (1\le i\le k,\ q\in\mathcal P_*).
$$
In particular they give rank $k-1+k|\mathcal P_*|\gg k p^{1/8}/\log p$ even when the prime-to-six rational cuspidal group is trivial. Both CM and non-CM points are allowed. This assertion uses no hypothesis on the number of different rational reductions available.

## A specialization test

Use the regular model with normal crossings over the strict unramified base at $p$ in B. Edixhoven and P. Parent, *Regular models of modular curves in prime level over the integers of the maximal unramified extension of the $p$-adics* (2024), [Theorem 3.8 and Figure 6](https://arxiv.org/pdf/2211.01690), DOI [10.4171/DM/974](https://doi.org/10.4171/DM/974). We can complete the base. The central component $V$ has multiplicity $(p-1)/2$. Over each supersingular invariant $z$ different from $0,1728$ there is a component $D_z$ of multiplicity $p+1$ meeting $V$ and two leaves $E_z,F_z$ of multiplicities $(p+1)/2,1$, respectively, with one transverse intersection per edge. For $p>73$ the full model has no components of multiplicity at most $12$ except the single multiplicity-one component over each supersingular invariant, including the exceptional ones. The labels here are for the forgetful map to the $j$-line. In the cited construction the map on the full-level model descends through the finite quotients and pulls back to the resolutions, with the Drinfeld chains lying over the indicated supersingular points.

For any squarefree $n$ prime to $p$, the closure of $T_n P_i$ meets only the multiplicity-one components, with intersection numbers given by the formal supersingular trace $T_n[x_i]$. To check this, recall the reduction argument in [the local point comparison](R2119-pairing-arbitrary-local-points-on-the-original-normalizer.md). A local point is noncuspidal, its elliptic curve has potentially good supersingular reduction and one can use a good model over the extension by $p^{1/12}$ of the completed unramified field. At $j=0,1728$ use the good representative and the fact that the orbit of a marking under inertia has size at most three, since it is contained in its orbit under geometric automorphisms modulo signs. This orbit is tame, so the same extension suffices to fix the marking. At other invariants the marking itself is fixed since signs act trivially. All prime-to-$p$ kernels then extend étale and are individually defined over this strictly henselian base of ramification index $12$. Taking the quotients commutes with reduction. The trace counts all kernels with multiplicity, also at elliptic points, by pushing down the sum over kernels on the marked curve with an auxiliary rigidifying level.

A section over this extension can meet only a component of multiplicity at most $12$ and cannot meet a crossing, by the local equation with exponents the two multiplicities. Thus its specialization is on the unique multiplicity-one component above the quotient invariant. Counting branches over the completed unramified field gives exactly the claimed intersection numbers. Indeed a horizontal prime specializing there has intersection with that component equal to its degree, by intersecting with the whole fibre. This also counts ramification in a trace.

Let $C$ be a principal degree-zero combination of these traces, and $a_z$ the coefficient at $z$ of the corresponding combination of formal traces. Then
$$
                a_z\equiv a_{z'}\pmod{p-1}                         \tag{1}
$$
for all nonspecial supersingular $z,z'$. Indeed the horizontal multidegree equals the intersection vector of an integral vertical divisor $v$ by taking the negative of the vertical part of a rational function divisor. Intersecting with the whole fibre gives the self-intersections $-1,-2,-(p+1)$ of $D_z,E_z,F_z$. At the first two the multidegree is zero. Omitting subscripts $z$ on these components gives
$$
           v_D=2v_E,\qquad v_E=v_V+v_F,\qquad
           a_z=v_D-(p+1)v_F=2v_V-(p-1)v_F .
$$
This proves (1) without needing the structure of the full component group.

## Two tests for a torsion relation

Suppose an integral linear combination
$$
          C=\sum_i b_iP_i+\sum_{i,q}a_{iq}(T_q-q-1)P_i,\qquad
                         \sum_i b_i=0
$$
represents torsion. For $\ell=101,103$ put $B_\ell=T_\ell-\ell-1$. Then $\ell^{h_\ell}B_\ell C$ is principal for some $h_\ell\ge0$. Indeed $J$ has good reduction at $\ell$ and Eichler–Shimura gives $T_\ell=1+\ell$ on prime-to-$\ell$ rational torsion by reduction. The correspondence argument in [the torsion comparison](R2119-no-torsion-loss-at-any-prime-of-the-cuspidal-norm-character.md) applies with the auxiliary marking omitted. The scalar diamond acts trivially here.

At the separating vertex for $(x_1,t')$ of the linked separation theorem, the formal trace for this principal divisor is zero. At that for $(x_i,q)$ it is $\ell^{h_\ell} w_{x_i} a_{iq}$, with $w_x=|\operatorname{Aut}(x)|/2\in\{1,2,3\}$. All these vertices are nonspecial since even the identity terms of all rational supersingular vertices are excluded. By (1) and coprimality of the two powers of auxiliary primes,
$$
                    p-1\mid w_{x_i} a_{iq}.
$$
Now use $6\ell^{h_\ell}T_t B_\ell C$. This is principal and all its terms involving $a_{iq}$ vanish coefficientwise modulo $p-1$. All indices are still squarefree by the deletion of $t$. Compare the vertices for $(x_1,t')$ and $(x_i,t)$ by (1) and again use both auxiliary primes. This gives $p-1\mid 6w_{x_i} b_i$. Consequently every coefficient is divisible by $(p-1)/\gcd(p-1,36)>1$. A nonzero relation modulo torsion could have been chosen primitive, a contradiction. The prime number theorem gives the stated growth.

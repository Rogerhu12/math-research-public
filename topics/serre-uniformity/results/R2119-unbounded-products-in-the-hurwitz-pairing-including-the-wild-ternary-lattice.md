# Unbounded products in the Hurwitz pairing including the wild ternary lattice

**Theorem (proved).** Let the actual non-CM exceptional pair at $p>37$ have Cartan field $K=\mathbf Q(\sqrt{-3})$. Fix a character $\psi$ of the projective rotations of order at least $(p+1)/6$. Use one of the following on $G_K$:

* $\theta=\beta\psi$ or $\beta\eta\psi$, where $K$ is the quadratic subfield of the binary $S_3$ field, $\beta$ is a binary cubic direction and $\theta$ is unramified at two.
* $\theta=\delta|_{G_K}\psi$ or $\delta|_{G_K}\eta\psi$, where $\delta$ is the binary sign, and $\theta$ is nontrivial tame cubic on units at two.

When the three-partition marking $\eta$ is used, require $\theta$ ramified at three. Otherwise the restriction at three is arbitrary. There exists a single positive-density Frobenius class $\mathcal S'_p$ for all four choices such that if the ring conductor away from $6p$ consists of any finite set of primes in $\mathcal S'_p$, with local unit characters of order three, then
$$
                2^{v_2(p+1)}\ll 3^{2v_3(p+1)}4^{\omega(p+1)}
                                                   \log^7p .        \tag{1}
$$
This is an exclusion beyond the displayed bound, including integral points and arbitrary conductor size. The prime class is defined without using any prospective $E$.

## 1. Residual type and genuine angular supports

Use the inertia class of [the marked transfer theorem](R2119-one-inertia-class-carries-the-marked-principal-series-through-arbitrary-cubic-conductor-products.md), enlarging its finite Galois compositum to include all residual new systems of levels $2p^2,4p^2$ with the indicated two-place type and primitive principal type at $p$. Take the class of the same $\tau^{p-1}$. All additional systems still have trace two modulo three there because their inertia at $p$ is the principal pair. This defines $\mathcal S'_p\subset\mathcal S_p$ of positive density. Its primes are $1\bmod 3p$.

Put $N=p+1$, $L=2^{v_2(N)}$, $P=3^{v_3(N)}$. The order of $\theta$ divides $N$. Its inertia on units at $p$ has index at most $108$ by the rotation inertia index at most three and the low factor exponent dividing six. The ring exponent $a_3$ at three is $0,1,2$ by the calculation in [the wild ternary theorem, §1](R2119-ordered-poles-with-a-wild-ternary-character-and-both-inert-dyadic-types.md): the same bound applies when omitting $\eta$. The prime-to-three part $\chi$ of $\theta$ factors through the ring class group of conductor $p$, since the quadratic units modulo rational units at the ramified three have only three-power finite quotients. Its angular order $d$ satisfies $g=N/d\le108P$. We can assume $d>2$, since otherwise (1) holds directly.

For primitive $\alpha$ on $\mathbf F_p^\times$ use the Hurwitz invariant space of [the wild ternary theorem](R2119-ordered-poles-with-a-wild-ternary-character-and-both-inert-dyadic-types.md) if the partition is used. Otherwise use the [Steinberg](R2119-many-nonzero-periods-in-every-regular-principal-series-at-the-ramified-prime.md) or [residue character](R2119-the-two-residue-characters-and-ramified-cm-embeddings-on-the-hurwitz-order.md) model with the same $p$ marking, valid for general angular order by [ordered pole separation](R2119-independent-ordered-poles-after-reducing-the-marked-angular-vectors-at-p.md). Use the group $\Gamma_1$ of units modulo $N$ congruent to one modulo three. This fixes the specified two-adic residue line and any ternary unipotent direction. The dual uses inverse characters. The finite types and their duals have identical away packets. For $u\in\Gamma_1$ let $\mathcal F(u)$ denote the systems with joint Mordell–Weil vanishing for $\theta^u$ over the field of the actual markings. This includes the support of the period and its inverse by the respective Selmer comparisons. The Steinberg comparison is as in [the relative cubic theorem, §1](R2119-relative-cubic-orientations-with-large-rotation-and-one-cyclic-shift.md).

As in [the norm-seven argument, §1](R2119-an-unbounded-conductor-exclusion-from-the-norm-seven-pairing-of-ternary-periods.md), the systems undergo simultaneous permutation by multiplication on the exponents, and the common size is $t\ll\log p$. For this last bound first extend to every unit exponent by conjugacy, changing the low lines as appropriate. With the partition marking apply the two logarithms of the wild ternary proof. Without it use [the class number test, §1](R2119-a-class-number-test-for-every-detectable-rotation-order.md) from its short-operator step onward: the good count itself suffices, regardless of conductor size. In both cases $t>0$ gives integrality and $1+h(J)\ll p^2\log p/t$, proving the claim by R2065.

## 2. A lattice for the divided pairing

Keep the notation of [the three Hurwitz double cosets](R2119-three-isolated-hurwitz-double-cosets-at-the-ramified-cubic-prime.md), including $S$ of order three. At the division prime two a possible residue character reduces to one. At the split prime three, when marked, use the lattice spanned by the **two** independent vectors
$$
                  y_+=(1,\zeta_3,\zeta_3^2),\qquad
                  y_-=(1,\zeta_3^2,\zeta_3).
$$
The lattice is stable under every permutation since a three-cycle scales both vectors and a transposition exchanges them up to phases. Use the dot product divided by three on this factor: its matrix in this basis has zero diagonal and both off-diagonal entries one. Thus the reduction has two distinct basis lines, with even permutations acting trivially and odd permutations exchanging them. Here the permutation is on the partitions, and its sign for an element of $\mathrm{GL}_2(\mathbf F_3)$ is the quadratic character of the determinant. In particular the norm-one units $H$ preserve both lines. This lattice is smaller than the ordinary augmentation lattice.

At $p$ use the two dual homogeneous function lattices over the same place above three. On the invariant lattices take the sum pairing over projective directions divided by three, using the preceding normalized dot product on the extra factor when present. Its integrality again follows by free $S$-orbits. It reduces by summing one term per orbit. Elements from the additional lattice are paired before this second division. The same left and right orbit argument as in the inertia class proof applies to these stable lattices. All away Hecke operators are adjoint between the two models by the inverse double coset, so every pairing of genuine columns after integral Hecke operations has at most one rank-one term per common system.

## 3. The initial columns at three

Write $e=a_3$ without a partition marking and $e=a_3-1$ with it. The base order in the marked formula has conductor $3^e\prod_{q\in U}q$ where $U$ is the set of additional primes. We give details of its reduction because forgetting the ternary factor in the ordinary augmentation lattice would lose the pairing.

Use the sum over base classes with the unnormalized $H$ sum divided by the base stabilizer order modulo signs, namely three only at maximal base order. As in §2 of the norm-seven argument this is an integral orbit sum: the marked vector with its phase is fixed by the transported order units by the global unit identity. In particular at maximal base order take just the four representatives of $H/S$. At the genuine conductor the vectors are scalar multiples of the toric projections. Reduce the character phases to those of $\chi^u$, with the $p$ angular function as in the Hurwitz double coset proof. When marked at three choose the eigenvector cancelling the last unipotent character as in the wild ternary proof.

In this reduction the ternary coordinate is the **same basis line** for every term at fixed $e,U$, and the dual terms use the opposite line. To see this, represent the base classes by local units at the conductor primes and identity elsewhere, possible because $K$ has class number one. Choose the conductor lattices with local determinants $3^e$ and $q$ at the primes $q\in U$ in fixed multiplication bases. Principalization uses a quaternion of norm $3^e\prod_{q\in U}q$: the local ideals have exactly these norm valuations and the norm is positive. At three the residual determinant of the resulting unit marking is therefore, modulo squares, a fixed factor times the norm of a quadratic local unit divided by $\prod_{q\in U}q$. Quadratic units have square residue norm at the ramified three, and all extra primes are one modulo three. The choice of bases contributes only a common factor. This proves the assertion, including for multiplication by $H$, and the two matching eigenvectors are inverse lines. All their third-root scalars reduce to one.

Consequently the split three-marking can be dropped from the reduced columns for the computation of this pairing, using the normalized value one between the fixed opposite lines. At two the possible residue character similarly drops out. The reduced extra-prime recurrence is exactly (5) of the norm-seven proof, using the same orbit count at the maximal order: a split prime has two horizontal lines and all other lines occur in free orbits of three under $S$. In the marked case the matrices for the added Hecke primes have determinant $1\bmod3$ and preserve the reduced line. The recurrence can also be read by first computing in the ordinary unmarked Hurwitz model with the lifted character $\chi^u$ and then reducing, by the fixed-line computation just made. Inverses lift on the genuine invariant lattice by the Frobenius test. Apply them separately for each exponent in each model. Hence there are integral lifts supported in the original $\mathcal F(u)$ whose paired reductions are those of the unmarked initial columns at base conductor $3^e$.

In that unmarked model the initial vector at conductor one is $W_u$ of the Hurwitz double coset theorem. Put $\lambda=\chi(\mathfrak p_3)$ at the ramified prime over three, including either reciprocity convention. It is a sign since $\mathfrak p_3^2=(3)$ and is unchanged by every odd power or inversion. The initial column for base conductor $3^e$ is
$$
            Q_e(T_3)W_u,\qquad
  Q_0=1,\quad Q_1(X)=X-\lambda,\quad Q_2(X)=X(X-\lambda)-3 .
$$
Indeed at the maximal order there is one horizontal line and three descending lines in a single free unit orbit, accounted for by the four-term normalization of $W_u$. At conductor three the upward fibre has size one in the coarse class group, but the upward target has full $H$ sum equal to three times $W_u$, giving the coefficient three. Equivalently use the $p$-marked order, whose units are only signs, where the first descending fibre has size three. The opposite model has the same polynomial. This use of $T_3$ is only on the unmarked initial vectors, not a good-prime operator on a system ramified at three.

## 4. The two bounds on the same matrix

Pair the integral lifts of §3 across the primitive angles. After reduction the result equals the divided Hurwitz pairing for $Q_e(T_3)^2$, by adjointness in the unmarked model. The polynomial has unit leading coefficient and degree $2e\le4$. Thus on every block $u\equiv1,\ v\equiv v_0\not\equiv\pm1\bmod B$ for a power of two $B\mid d$, its rank is at least
$$
                 cN/(gB\,2^{\omega(d)})^2-C
$$
by the three isolated double cosets. Restriction to $\Gamma_1$ leaves the same primitive exponents modulo $d$ by the Chinese remainder theorem.

Take the least power of two $B>4\max(1,t)^2$. If $B\nmid d$, $L<gB$ suffices. Otherwise [the rank conflict theorem, §1](R2119-a-rank-conflict-between-two-prescribed-residue-classes-of-primitive-angles.md) gives some such block of rank at most $tNB/L$. Its proof applies to $\Gamma_1$ since it still surjects onto the full two-primary unit group and has size at most $N$; for $t=0$ every block is zero. Comparison yields $L\ll(1+t)g^2 B^3 4^{\omega(d)}$, also when the lower bound is nonpositive. Use $B\ll\log^2p$, $t\ll\log p$, $g\le108P$ to prove (1).

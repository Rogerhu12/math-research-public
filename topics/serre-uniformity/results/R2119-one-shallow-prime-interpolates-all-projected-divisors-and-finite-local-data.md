# Simultaneous interpolation of the entire leading-divisor test with a single shallow prime

**Theorem (proved).** Fix an imaginary quadratic field $K$ and any finite nonempty set $\mathcal P$ of primes $p>37$ inert in $K$. For each $p$ put $F_p=K(\mu_p)$, $\Delta_p=\operatorname{Gal}(F_p/\mathbf Q)$ and $\psi_p=\widetilde\omega_p\epsilon_K$. Choose finitely many rational places $T_p$ including $p$, and specify arbitrary local **unit** classes in
$$
             \left(\prod_{v\mid T_p}
                \mathcal O_{F_p,v}^\times/\mathcal O_{F_p,v}^{\times p}
                   \right)^{\psi_p}.
$$
At $p$ take the nonzero class corresponding to the desired local normalization on norm-one principal units. Elsewhere this includes prescribing any unramified anticyclotomic local character compatible with the indicated action. One can also prescribe the local units to arbitrarily high finite precision in their projected pro-$p$ groups.

There is a positive-density Chebotarev set of rational primes $q$ outside all these places, either **split for every comparison**, $q\equiv1\bmod\prod p$ split in $K$, or **inert for every comparison**, $q\equiv-1\bmod\prod p$ inert in $K$, at choice, with the following property. For every $p$ simultaneously, there is a normalized anticyclotomic character of degree $p$ ramified only at $p,q$, of order $p$ on inertia at both, satisfying all prescriptions. Its radical has a representative in the $\psi_p$ component of the completed $q$-units with divisor exactly
$$
                          e_{\psi_p}\mathfrak q_p
$$
for a prime $\mathfrak q_p$ above $q$. The divisor can instead be any prescribed unit multiple of this one. In particular it passes the integral weighted ideal and leading-divisor tests of [the first-layer calculation](R2119-depth-weighted-reflected-ideal-classes-at-every-true-pole.md) and [the full test](R2119-the-final-wild-layers-with-arbitrary-poles-and-an-exact-finite-count.md) for $s_q=1$. The same putative pole order $\prod p$ works at the level of depths.

The prime can also be required to split completely, respectively have Frobenius in the class of complex conjugation, in the compositum of arbitrary finite abelian extensions of $\mathbf Q$ and the fields $\mathbf Q(E_p[p^{a_p}])$ of one fixed comparison curve per $p$ with the following properties. Its residual image over $K$ lies in the nonsplit Cartan, and the chosen higher image contains a scalar reducing to $zI$ with $z^2\ne1\bmod p$. The curves and exponents here are optional. No bound on or coprimality of $h_K$ is needed.

## 1. A projected ray requirement

Use the diagonal action of $\Delta_p$ on the product at the places over $T_p$. The local data lift to the corresponding projected products of finite local unit quotients for a sufficiently high invariant modulus $\mathfrak m_p$ supported over $T_p$. Indeed all $p$th powers contain an open subgroup in each of these local unit groups, and an idempotent of order prime to $p$ preserves surjections. Write
$$
         A_p=e_{\psi_p}\big(\operatorname{Cl}_{\mathfrak m_p}(F_p)
                                      \otimes\mathbf Z_p\big)
$$
and let $J_p/F_p$ be the abelian ray extension with this quotient. It is Galois over $\mathbf Q$ with $\Delta_p$ acting by $\psi_p$ on $A_p$. The desired local unit tuple has a well-defined image $a_p'$ in $A_p$, by taking the principal ideal of an element with these residues, then projecting. Use arithmetic ideal reciprocity. For a specified divisor coefficient $b_p\in\mathbf Z_p^\times$ it suffices to realize
$$
                     \operatorname{Frob}_{\mathfrak q_p}(J_p/F_p)
                            =b_p^{-1}a_p'.                           \tag{1}
$$
In fact the difference between $b_p e_{\psi_p}\mathfrak q_p$ and the projected principal divisor is then the divisor of a projected element congruent to one at the modulus, in the completed sequences. Adding this element in additive notation gives the required representative, with no support outside $q$. This uses the exact defining sequence for the ray class group tensored with the flat module $\mathbf Z_p$, so does not require a principal prime before projection. The resulting Kummer class over $F_p$ descends to a unique anticyclotomic character over $K$ by the prime-to-$p$ degree and the Kummer action. The coefficient of the chosen prime is a unit because its decomposition group is killed by $\psi_p$. This proves the inertia and local assertions.

## 2. Disjointness with the simultaneous comparison fields

Let $H$ be the Galois compositum of the comparison fields and all $F_p$. First $J_p\cap H=F_p$. To see this let $H_0$ be the same compositum with only residual division fields. It is abelian over $K$. The intersection with $H_0$ is trivial over $F_p$ since conjugation by $\operatorname{Gal}(F_p/K)$ on every nonzero quotient of $A_p$ is nontrivial. Also $\operatorname{Gal}(H/H_0)$ embeds into a product of $p$-groups with one factor for each distinct $p\in\mathcal P$, by the principal congruence kernels. Its $p$-Sylow is supported entirely in the corresponding factor. If that factor is absent there is no nontrivial common $p$-quotient. Otherwise lift the indicated scalar to an element of $\operatorname{Gal}(H/\mathbf Q)$. It fixes $K$ because the residual scalar has Cartan sign $+1$ when the curve has Cartan sign field $K$. More generally under just the containment hypothesis here, the residual image cannot lie wholly in the Cartan since complex conjugation is a nonscalar split involution. Thus the preimage of the Cartan is exactly $G_K$, giving the same assertion. This scalar lift centralizes the $p$-Sylow just described but acts on the putative common quotient by the Teichmüller lift of $z^2$, an impossibility. In detail, restriction from $\operatorname{Gal}(H/H_0)$ onto $\operatorname{Gal}((J_p\cap H)/F_p)$ is surjective by the intersection with $H_0$, so the contradiction is on the entire quotient.

Consequently all the $J_p H/H$ are disjoint together, being Galois of pairwise coprime degrees. Write $A=\prod A_p$ for the group of their compositum over $H$.

## 3. Simultaneously choosing both the rational and the relative Frobenius

For split primes take an element of $A$ with the components (1). For inert primes take complex conjugation $c$ on the total compositum. It centralizes $A$, since $\psi_p(c)=1$ for every $p$. Choose $b\in A$ with $b^2$ equal to the desired tuple (1), possible since the order is odd. The element $bc$ induces complex conjugation on $H$, and its square is precisely that tuple. The residue degrees in $F_p$ are two in this case, so this square gives the required relative Frobenius. Chebotarev applied to either element gives the claimed positive density, choosing a place with the specified representative.

This strengthens [R1906 §6](R1906-original-full-type-anticyclotomic-character-and-denominator-support-test.md) by imposing the actual projected divisor, either splitting type, simultaneous different residual primes, and arbitrary finite local data. It shows the limitation of testing these local data without tying $q$ itself to the elliptic invariant. No curve with the interpolated characters is asserted to exist.

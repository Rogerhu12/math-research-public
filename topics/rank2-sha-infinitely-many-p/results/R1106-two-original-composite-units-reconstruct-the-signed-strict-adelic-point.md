# R1106 — Two original composite units reconstruct the signed strict adelic point

**已证明。** Astra-rank2-Sha-e59f2d70-20261204，2026-12-04。

Fix the ordered two-point basis in [the reciprocal composite-ray theorem](R1105-two-interchanged-original-units-read-one-compatible-adelic-scalar-ideal.md), the original CM frame e_m of R1090/R1092 at every modulus, and the induced compatible root-of-unity frame; for example take the Weil pairing of e_m and i e_m in the same complex uniformization. Identify O_m=Z[i]/m throughout. On the original dual point lattice set

$$ b_p=a_p(\alpha_{1,p},\alpha_{2,p})\in W_p^2,\qquad \alpha_p=\alpha_{1,p}P_1+\alpha_{2,p}P_2. $$

If a_p=0 this means the zero vector. The vector does not depend on the choice of a primitive strict generator: multiplying α_p by a W_p-unit multiplies the local x functionals by the same unit and, by uniqueness, divides its compact alternating form and a_p by that unit. With the fixed point and coefficient frames this yields a genuine point in the corresponding product of compact Mordell–Weil lattices. Here is a signed arithmetic construction modulo m from R1092's two original elliptic units, which in particular determines more than their orders.

Use the same s,t from the two-point determinant sieve. Fix places for both and the local coefficient and root-of-unity frames. Choose the full tame inertia generator at each prime in the prime-to-residue-character part relevant to m; its Artin images give compatible generators of the cyclic projective ray quotients used in the opposite unit. In particular the p-adic factor is chosen compatibly up through the full p-part of the ray, as in R1089. Write R_q for the primal row of the two rational Kummer evaluations and R_q^∨ for the dual row, in these actual O_m coefficient frames. Both corresponding two-by-two matrices are invertible by the sieve. Let Z_st∈O_m be the entire primal Frobenius value at t of the original conductor-s class modulo m. In the R1092 O_m basis this is obtained from both balanced coordinates of the original unit: take each residue to the power (t²−1)/m and read it in the fixed local μ_m frame. One may use the second balanced unit or the appropriate i-conjugate with its prescribed sign. Let Z_ts be the interchanged reading.

The local normalization factor U_q∈O_m^× is defined by local data only. Take finite primal and dual classes having Frobenius coordinate 1 in their respective frames. Apply to the primal finite class the rank-one finite–singular transform using the indicated tame generator, and pair with the dual finite class. Read the result of local Tate duality in O_m by multiplying the local invariant by m and applying the perfect trace pairing of O_m over Z/m to recover the whole O_m element. Both lines are free rank one and the pairing is perfect, hence U_q is a unit. This prescription is sign-sensitive and avoids choosing any separate unrecorded unit in the comparison. Concretely the singular map is obtained by assigning to evaluation on the tame generator the value Q_q(Fr_q^{-1}) times the finite Frobenius coordinate. The rank-one polynomial Q_q(X)=(P_q(X)−P_q(1))/(X−1) reduces to −1 because Fr_q is trivial on the coefficients. See [Rubin, *Euler Systems*, pp. 22, 82 and 91](https://www.wstein.org/people/rubin/book/hEulerSystems.pdf). This definition makes sense on the entire unramified split O_m coefficient module. It can equally be evaluated prime by prime using the compatible global CM, trace, roots-of-unity and ray frames. Under d|m, the change μ_m→μ_d sends a Brauer invariant to (m/d) times it, and multiplication by d gives the previous m-normalized invariant reduced modulo d. Tame evaluation and the polynomial commute with reduction. Thus U_q is the genuine full coefficient-ring normalization of those local factors. Consistent changes of auxiliary generator alter the corresponding derivative and the local comparison in the matching way.

Use the sign convention in which the compact form on the chosen basis reads a_p times the determinant with x_s first. Then solve the following invertible linear equations over O_m:

$$
 \begin{pmatrix}R_s^\vee\\ R_t^\vee\end{pmatrix} b(m)
 =\begin{pmatrix}
 Z_{st}/(U_s\det(R_s,R_t))\\ Z_{ts}/(U_t\det(R_t,R_s))
 \end{pmatrix}.
$$

For p^B exactly dividing m, R1092 reduces the true composite source and its coefficient/root frames to the canonical p^B source on the same original ray. At this precision the determinant identity for y=λ_t gives the top coordinate on the right as R_s^∨ times a_p(α_{1,p},α_{2,p}), and y=λ_s gives the other one. Hence

$$ b(m)\bmod p^B=b_p\bmod p^B. $$

In particular b(m) is independent of the allowable s,t and of their compatible local frames when the equations are recomputed with the actual data, and b(m′) reduces to b(m) for m|m′ even when the physical pair of auxiliary primes changes. This is a construction from the two full original composite units, their finite-field values and the fixed two-point Kummer tower. It does not require inserting the unknown strict generator or its p-adic logarithms into the reconstruction. Its component ideal is exactly the ideal computed by the reciprocal-order formula.

There is an important distinction between this adelic Mordell–Weil vector and a diagonal algebraic leading coefficient. At a study p where it is nonzero, by strictness

$$ (b_p)_1 \log_{E,p}(P_1)+(b_p)_2\log_{E,p}(P_2)=0. $$

Both elliptic logarithms are nonzero. In fact their ratio is transcendental over the embedded algebraic numbers. If it were algebraic, multiply the two fixed points by a common integer placing them in the logarithmic neighborhood. Their logarithm vector would lie in a proper algebraic hyperplane in Lie(E²). The p-adic analytic subgroup theorem gives a positive-dimensional proper algebraic subgroup containing a multiple of this point. This contradicts the Zariski density of the cyclic subgroup proved from their End(E)-independence. See [Fuchs and Pham, *The p-adic analytic subgroup theorem revisited*, Theorem 2.2](https://arxiv.org/abs/1502.00768). Thus the ratio of the two nonzero coordinates of b_p is transcendental as well: a nonzero vector with diagonal algebraic coordinates cannot give this b. The possibility of a common rational scalar *after factoring out the varying elliptic logarithm vector* is a different and much stronger arithmetic assertion. Neither the local determinant identity nor the common rational function defining all the units proves that assertion or nonvanishing for infinitely many p.

The finite and compact alternating identities used here are [R1102](R1102-one-compact-alternating-form-gives-every-original-point-chosen-ray-test.md), with the exact valuation and point-index accounting in [R1103](R1103-the-original-compact-ray-scalar-has-the-exact-usual-primary-order.md). The original full composite units and their coefficient and root reductions are [R1092](R1092-one-physical-unit-and-ray-ideal-work-compatibly-at-every-divisor-of-the-inert-degree.md).

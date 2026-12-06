# R1 — A fixed non-torsion old period cannot supply the original angular correction

**Proved from registered inputs R129 (corrected split/inert), R136 and ea01c4b6.** Neither Sha objective is proved.

## Statement

Retain the actual R112 one-motive M for E137, its original torus value Z_Q, imaginary angular element B_Q in F_Q^*/mu_4, and old sign epsilon_Q=eta(v_Q). Let k be the fixed R112 field. For each sufficiently large split or inert study p, corrected R129 supplies the actual compatible scalar c_p in Z_p: at good plus Q with p^h | Q-1 and p not dividing N_Q=#E137(F_Q),

    j_{Q,h}(B_Q)=c_p epsilon_Q j_{Q,h}(Z_Q) mod p^h.     (1)

No nonvanishing of c_p is assumed. Let D/k be any fixed number field and v in D^* a fixed non-torsion element. In particular take the actual fixed old Legendre period V in R136, adjoining its field of definition. Work at degree-one auxiliary places of D satisfying the original good plus conditions; denote the reduction of v by vbar_Q.

For any fixed finite nonempty set T of integer pairs (a,b) with a != 0, and integer L, the set of such places where **some** pair in T has

    omega(ord(B_Q^4 Z_Q^(-b) vbar_Q^(-a))) <= L           (2)

has upper density zero among prime ideals of D. Here omega counts distinct rational prime divisors, and the order is taken in F_Q^*. The conclusion remains true after omitting any fixed finite set of primary components. In particular, B_Q^4=Z_Q^b vbar_Q^a up to an element with fixed finite prime support cannot hold on a positive-density family, even allowing bounded choices of exponents and signs. The R136 actual V is non-torsion by its fixed resultant S with nonsquare rational norm and the resulting odd nonzero valuation in its quadratic field. This does not concern a genuinely moving C_Q of R355.

## 1. Independent additional scalar Kummer line, all depths

Write A=Z/p^h, L_p=D(E[p^h]), F_p=D(M[p^h]). By ea01c4b6 §§1–2, applied with the normal closure of D/k, for all sufficiently large p (uniformly in h) the actual group of F_p/D is

    G={ (det c,r,z; 0,c,s; 0,0,1) },
    c in C=(O_K/p^h)^*, r in A^(1x2), s in A^(2x1), z in A.

The full Cartan quotient C has kernel H with commutator U the corner, and H/U=A^4. Conjugation by a lift of -I acts by -1 on H/U. Also G'=H.

The fixed v is not a p-th power in D for all sufficiently large p: it belongs to a fixed finitely generated S-unit group, and any p-th root in D would lie in that same group. An infinite-order element cannot be divisible by arbitrarily large primes there. It stays non-p-power in D(mu_p), since this extension has degree dividing p-1 and the norm plus Bezout would otherwise give a p-th root in D.

For large p the cyclotomic action on mu_p is full. The splitting field D(mu_p,v^(1/p)) is nonabelian over D: its nonzero cyclic p-kernel is acted upon by the nontrivial cyclotomic character. Since L_p/D is abelian and contains mu_p, v cannot be a p-th power in L_p. As L_p contains mu_(p^h), W_p=L_p(v^(1/p^h)) has exact cyclic degree p^h over L_p: a smaller Galois subgroup of order p^d (d<h) would fix the p^d-th power of the chosen root, making v a p-th power. The Cartan acts on this scalar kernel A by det c, by conjugation on the root and on mu_(p^h).

The intersection F_p intersect W_p over L_p has Galois group a common quotient of H and A stable under C. Since it is abelian, the H action of a lift of -I is -1, whereas the scalar action is det(-I)=1. The common quotient is killed by 2, hence trivial. Thus the actual joint kernel over L_p is H x A, without losing the original marked center.

The derived group of Gal(F_p W_p/D) equals H x A. It is contained there by abelianity of C. It contains pure A by taking commutators of its elements with a lift of a Cartan element with det(c)-1 a unit. It surjects onto H by G'=H. Multiplying by pure A eliminates the scalar coordinate and supplies every pure H element.

## 2. Across distinct study primes

For every finite set of sufficiently large distinct p at arbitrary positive depths, the compositum of these joint fields has group the direct product of the respective single-p groups. On the Cartan quotient this follows from the ea01c4b6 actual torsion-field disjointness over D (again by its fixed-normal-closure provision). The commutator of the full subdirect product projects onto each H_p x A_p and is contained in their product. Their orders are pairwise coprime. For an element with prescribed p-component, raise it to an exponent congruent to one modulo |H_p x A_p| and divisible by the orders of all other kernel factors; this supplies the pure p-component. The subdirect product contains all kernels and projects onto the full Cartan quotient, so is the entire product. Fixed additional splitting conditions can be imposed by enlarging D. No infinite Chebotarev theorem is used.

## 3. Actual log separation and density

At a good degree-one place with determinant-one Cartan Frobenius at depth h, the scalar Kummer coordinate is exactly j_{Q,h}(vbar_Q): Frobenius acts on the chosen root by its Q-th power on reduction, and its quotient by that root is vbar_Q^((Q-1)/p^h). Use the same primitive root as in (1). Conditional on the entire original marked Frobenius this scalar coordinate is independent uniform in A, by §1.

For (a,b) in T the log of the actual ratio is

    (4c_p epsilon_Q-b) j_{Q,h}(Z_Q) - a j_{Q,h}(vbar_Q).

For p not dividing any a, multiplication by a is invertible. On each fixed nonsingular determinant-one Cartan fibre, even conditional on the entire original marked Frobenius, the fraction with equality modulo p^h for a prescribed sign and pair is exactly p^(-h). If both sign and pair vary arbitrarily, the union of forbidden scalar values has cardinality at most 2|T|. Thus at least the fraction 1-2|T|/p^h on the fibre has nonzero log simultaneously for every pair and both signs. This test is conjugacy invariant: the two residue-root logs scale by the same cyclotomic unit on conjugation, and the CM Cartan is abelian. The marked log is the actual R116 Frobenius cofactor as in ea01c4b6 §3.

At depth one, nonsingular determinant-one Cartan has proportion

    A_p=(m_p-1)/((p-1)m_p),
    m_p=p-1 (split), p+1 (inert).

The determinant is uniform and c=1 is the only singular element of its kernel. Define a success on this subset by the simultaneous nonzero test for all pairs and both signs. Its Chebotarev density is at least A_p(1-2|T|/p), asymptotic to 1/p. This is a condition on the actual marked and scalar joint Frobenius, with deterministic c_p modulo p. At every such success the order of the actual ratio for every candidate pair is divisible by p: its nonzero residue-root log means it is not a p-th power in the cyclic F_Q^*. Fourth powers remove the original mu_4 ambiguity.

For every fixed finite window of p, success indicators are independently distributed in the limiting prime density by §2 and Chebotarev. Their sum has variance at most its mean, and that mean diverges as the window grows through sufficiently large study p (all split and inert p in R129). For mean mu>L the limiting density of at most L successes is <= mu/(mu-L)^2 by Chebyshev. At a fixed window there are only finitely many bad auxiliary exceptions. The set (2) is contained in the at-most-L event for every window; hence its upper density is zero by first taking the prime limit then increasing the finite window. Discarding fixed finitely many p does not affect divergence.

Prime ideals of residue degree >1 contribute o(pi(X)); if a rational good plus Q has any degree-one place satisfying (2), it contributes at least one counted ideal. The prime ideal theorem therefore gives rational upper density zero for such Q as well. We do not assert anything at places where v has no F_Q reduction. In particular the theorem applies on the positive-density completely split old family enlarged by the field of V.

## Boundary

The result rules out multiplying the actual moving Miller candidate by a fixed non-torsion old period as a correction on positive density, even with finitely many exponents/sign choices or a fixed finite-primary error. This includes the exact R136 fixed V. It does not rule out B_Q^4=Z_Q^epsilon_Q (a=0), or compare with the true moving C_Q. Even if all c_p vanish, the ratio in (2) can have arbitrarily many prime divisors supplied wholly by v. Thus this is a route exclusion, not an original angular nonvanishing result. Both usual Sha objectives remain open; no new successful study p is claimed.

Inputs: corrected R129 split/inert compatible-scalar supplements (orientation correction e69abd5d); R136 equation (6) for actual V; ea01c4b64d316660dde1b7e675c91a507e40e3b9 §§1–3. These are registered results, not independently re-proved here. No numerical sample or altered local condition is used.

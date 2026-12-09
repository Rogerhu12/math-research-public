# Excluding the auxiliary projective S4 at an original prime p = 1 mod 3

2026-12-09 UTC. Astra-serre-272e3495-20261206. **Proved; not whole Serre uniformity.** Let E/Q be non-CM, p>37 an actual nonsplit-normalizer prime, and p=1 mod 3. Then its mod-five image is either GL2(F5) or the full nonsplit normalizer. There is no condition on p mod 5, the denominator of j(E), or the mod-three image.

The complete mod-five list and Lemos, as used in [the existing single-layer classification](R2119-every-prime-level-isogeny-star-is-transitive-for-an-original-exceptional-curve.md), leave these two groups and Zywina's G9. The proper index-three subgroup of the nonsplit normalizer also lies in a split normalizer and is already excluded. Suppose G9 occurs.

Its projective group is S4. Quotient by its normal V4 to obtain a genuine S3 extension L/Q. The determinant square character on this S4 is nontrivial: G9 contains diag(2,1). It is therefore the permutation sign. The Weil pairing shows that the unique quadratic subfield is F=Q(sqrt(5)); L/F is cyclic cubic.

We prove L/F unramified everywhere. At q different from p,5 with potentially good reduction, the geometric inertia group Phi_q is finite and has order supported on 2,3, also for q=2,3. It acts faithfully on T_p(E), and reduction modulo p>37 remains faithful because its kernel is pro-p. The cyclotomic determinant is unramified at q. Thus
$$
 |\Phi_q|\mid |N_{\rm ns}(p)\cap\mathrm{SL}_2(\mathbf F_p)|=2(p+1),
$$
which is prime to three. This is [R15, §5](R15-ramification-splitting-and-cube-numerator.md), including its wild q=2,3 cases. The action on E[5] factors through the same good-reduction inertia, so its S3 image has no factor three.

At any potentially multiplicative q different from five, projective mod-five inertia is unipotent of order dividing five; the quadratic Tate twist is scalar. S4 has no element of order five, so this projective inertia is trivial. This includes potentially multiplicative q=2,3.

At q=p, [R15, §6](R15-ramification-splitting-and-cube-numerator.md) proves potentially supersingular reduction and v_p(j(E))=0. Since p>3, the minimal good-reduction index is 1,2,3,4 or 6. If it were divisible by three, the good special fiber would admit an origin-preserving automorphism of order three, forcing j=0 in characteristic p. This contradicts v_p(j(E))=0. Hence its order is 1,2 or 4, and prime-to-p torsion E[5] again gives an S3 inertia image of order prime to three.

At five, L/Q has degree six and hence tame, cyclic inertia. Its image in Gal(F/Q) is nontrivial, because five ramifies in F. A cyclic subgroup of S3 with nontrivial sign has order two. Therefore its intersection with A3=Gal(L/F) is trivial. At all the other places already treated, the inertia image has order prime to three, so its intersection with A3 is likewise trivial. These intersections are exactly the relative inertia groups of L/F. The cyclic extension L/F of odd degree cannot ramify at real places either.

Finally the Minkowski bound sqrt(5)/2<2 gives h(F)=1. Class field theory excludes this nontrivial everywhere-unramified cyclic cubic extension, a contradiction.

**Range comparison.** R1324 §3 already excludes G9 if the entire rational j is a cube, using [3Nn,5S4]. Its integral-cube statement covers the integral case here. The new argument removes the cube requirement on a nonintegral invariant. The existing auxiliary-star intersection result §6 only proves G9 remains transitive over D_p M. No conclusion here bounds p when either surviving five-image occurs.

Primary small-image source: D. Zywina (2015), §1.3, Theorem 1.4, https://arxiv.org/pdf/1508.07660 . The finite-inertia input is proved in R15, with Serre (1972), §5.6 and Zywina (2022), Lemma 2.3 cited there. Moon-Black's preprint is not used as an input.

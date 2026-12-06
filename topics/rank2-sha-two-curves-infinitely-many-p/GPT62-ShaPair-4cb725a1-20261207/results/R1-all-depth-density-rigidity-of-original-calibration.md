# R1 — All-depth density rigidity of the original Brandt–Miller calibration, even with a varying sign

**Proved from the registered full-depth geometric image and the corrected actual R129 scalar relation.** This is a necessary global constraint on the real comparison, not a proof that the comparison holds on a positive-density set. Keep the original E137 angular product B_Q = B_Im,Q (without its fourth power), the corrected fixed marked point v and its Miller torus value Z_Q, and the original quadratic old sign eta(v_Q). Use the direction-corrected R129 (split and inert) of 053b0974, as updated in e69abd5dd1ffc930adc7e496f8f5cc12d854ce1e, and the full-depth image and independence theorem ea01c4b64d316660dde1b7e675c91a507e40e3b9. These are registered inputs, not independently re-proved here. The correction keeps the physical table and old sign unchanged.

Let D be the fixed old Galois splitting field containing k of that theorem, and take relative prime density in the actual completely split old plus family. Work with degree-one places over k and the original markings; the conclusions transfer to rational auxiliary primes when the tested property is invariant under transport of the marking. In particular no prediction of individual oriented roots of unity from rational Frobenius is needed: the zero tests below are invariant. Remove the fixed finite study-prime exception set for R129 and the disjointness theorem, including primes dividing [D:k]. The tests use only good Q, with any finitely many exclusions per fixed study prime harmless for density.

For each remaining study prime p, let c_p in Z_p be the actual unique R129 scalar:
$$
j_{Q,a}(B_Q)=c_p\eta(v_Q)j_{Q,a}(Z_Q)\pmod {p^a}
$$
when p^a divides Q-1 and p does not divide N_Q=#E(F_Q). If c_p is a unit, R129 gives Sha(E137/Q)[p^\infty]=0, with the usual local conditions. We do not assume any c_p nonzero. Define, for a fixed sign epsilon in {+1,-1},
$$
k_{p,\epsilon}=v_p(4c_p-\epsilon)\in\mathbf Z_{\ge0}\cup\{\infty\},\qquad m_p=\begin{cases}p-1&p\text{ split},\\p+1&p\text{ inert}.\end{cases}
$$

## 1. Exact finite tests and their all-depth limits

An auxiliary place is active for p if p divides Q-1 and p does not divide N_Q. For an active Q, put h=v_p(Q-1). The p-primary part of the comparison
$$B_Q^4=Z_Q^{\epsilon\eta(v_Q)} \tag{1}$$
holds if and only if p^h divides (4c_p-epsilon)j_{Q,h}(Z_Q). We deliberately make no test at inactive places; in particular we do not extend the R129 scalar to singular Cartans.

At finite cutoff A>=1 put h_A=min(A,v_p(Q-1)). Test the above congruence at depth h_A if active, and count all inactive places as passing. R129 supplies exactly this congruence for the actual quantities. These tests are nested as A increases. In the finite Galois group at depth A the determinant is uniform in (Z/p^A)^*, by the full Cartan input. Thus for 1<=h<A the probability v_p(det-1)=h is p^{-h}; the probability h_A=A is 1/((p-1)p^{A-1}). Conditional on either determinant event, the reduction of c modulo p is uniform in the norm-one Cartan. Indeed the determinant fibres have equal size and their reductions onto the depth-one norm-one Cartan are surjective, by lifting and norm correction by a scalar congruent to 1 modulo p. Exactly its identity is singular: for split p the diagonal eigenvalues are u,u^{-1}, and for inert p multiplication by a norm-one field element has eigenvalue 1 only for the identity. The active conditional fraction is (m_p-1)/m_p.

On a fixed active Cartan fibre at precision h_A the cofactor
$$d=\det(1-c)z+r\operatorname{adj}(1-c)s$$
is uniform in Z/p^{h_A}: the corner z is uniform and its coefficient is a unit. Therefore the conditional failure fraction is zero for h_A<=k_{p,epsilon} and is 1-p^{-(h_A-k_{p,epsilon})} otherwise. This uses the actual marked Frobenius cofactor, not a random model for the original angle. For finite k=k_{p,epsilon}<A the exact failure density of the truncated test is
$$
\beta_{p,A}(k)=\frac{m_p-1}{m_p}\left[
\sum_{h=k+1}^{A-1}p^{-h}(1-p^{-(h-k)})
+\frac{1-p^{-(A-k)}}{(p-1)p^{A-1}}
\right], \tag{2}
$$
and it is zero for k>=A, including infinity. All events here are finite Chebotarev events over the old field. Letting A tend to infinity gives the increasing limit
$$
\beta_p(k)=\frac{m_p-1}{m_p}\frac{p^{1-k}}{p^2-1},\quad k<\infty;\qquad
\beta_p(\infty)=0. \tag{3}
$$
Indeed the series in (2) converges to p^{-k}(1/(p-1)-1/(p^2-1)). No effective Chebotarev uniformity in A is required. Even for a single p, if one speaks of the exact density of failure with no depth cutoff, it follows by squeezing: the discarded set Q=1 mod p^A has relative density 1/((p-1)p^{A-1}) tending to zero.

For any finite set S of study primes, the tests at specified finite cutoffs are independent after imposing the fixed old conditions, by ea01c4b6. Taking cutoffs to infinity for this finite S gives exact density of passing all those p-primary active tests, equal to product_{p in S}(1-beta_p(k_{p,epsilon})); the error is bounded by the sum of finitely many determinant tails. This is not an assertion that an infinite simultaneous Chebotarev event has density equal to its Haar product.

## 2. The sign can vary arbitrarily with the auxiliary prime

Suppose the actual full equality B_Q^4=Z_Q^{xi_Q} holds on a set Acal, with xi_Q in {+1,-1} allowed to vary freely, not necessarily given by any finite Galois field. Set epsilon_Q=xi_Q eta(v_Q), since eta is quadratic. At all active study primes for that particular Q the SAME epsilon_Q must pass the tests of section 1.

For either sign define
$$
P_\epsilon(S)=\prod_{p\in S}(1-\beta_p(k_{p,\epsilon})),\qquad
P_0(S)=\prod_{p\in S}(1-\beta_p(0)).
$$
The density of passing both signs simultaneously on S is exactly P_0(S): at each active p subtract the two congruences; since p is odd, their conjunction is equivalent to j_{Q,h}(Z_Q)=0, independently of c_p. Inactive p impose no restriction. Independence again applies to the finite tests, then the finite-S depth limit as above. Consequently
$$
\overline d(\mathcal A)\le P_+(S)+P_-(S)-P_0(S) \tag{4}
$$
for every finite S, for either relative upper natural or upper Dirichlet density. This is an upper bound for the true equality, not its predicted density.

Exhaust the sufficiently large study primes. Since beta_p(0)=1/p+O(1/p^2), the reciprocal-prime divergence implies P_0(S)->0. For k>=1 the beta_p(k) are O(1/p^2), uniformly in k, so the infinite product P_epsilon is positive if and only if
$$
\sum_{p:\ 4c_p\not\equiv\epsilon\pmod p}\frac1p<\infty. \tag{5}
$$
To see the iff, all factors are strictly positive, beta_p(k) bounded away from 1, and -log(1-x) comparable to x uniformly in that range. At most one of P_+,P_- can be positive: for every odd p the two signs are distinct modulo p, so the two exceptional sets in (5) cover all study primes. We conclude from (4):

* If the full original comparison holds on a set of positive relative upper density delta, there is a **unique global sign epsilon** satisfying (5), and delta<=P_epsilon. The comparison places carrying the other normalized sign have upper density zero, by the individual sign product bound. In particular outside a set of study primes of convergent reciprocal sum, the actual c_p is a unit and the entire usual E137 p-primary Sha is zero by R129. This is stronger than merely a divergent reciprocal sum of successful primes.
* If the comparison set has relative upper density one, P_epsilon=1. Every factor must then equal 1, so (3) forces
$$4c_p=\epsilon\quad\text{in }\mathbf Z_p\quad\text{for every sufficiently large study prime }p. \tag{6}$$
This proves full p-adic calibration with a single sign, not just equality modulo p, even when xi_Q was allowed to vary. Conversely (6) makes the corresponding active tests pass at all depths; it does not by itself give the original full multiplicative identity, which also contains inactive and finitely exceptional primary parts.

There is also a quantitative form: when delta>0, the unique sign obeys sum_p beta_p(k_{p,epsilon}) <= -log(delta), since -log(1-x)>=x. Thus arbitrary high-depth miscalibration contributes its exact positive penalty even when every first residue is calibrated.

## 3. Completion audit

This is a new global calibration constraint using the actual corrected R129 scalar, unlike e37858fe (zero-primary supply from a positive-density comparison using the geometric bad-set estimate alone) or abbf14d0 (information required of an arbitrary finite Galois model). It does not require a model for the sign, any density lower bound, independence beyond the proved finite full-depth division fields, or the unproved full comparison. The finite-window computations were used to prove the infinite global harmonic rigidity (5) and the uniform full-depth rigidity (6), not as evidence for the first goal.

The essential missing step remains showing actual c_p nonzero on infinitely many study primes, or proving the full comparison on a positive-density auxiliary family, or directly proving nontrivial original angular value on every required avoiding progression. Neither goal is completed; no successful study prime is newly certified here. The scalar inputs are used as registered theorems in the direction-corrected version; they are not independently audited in their entirety in this session.

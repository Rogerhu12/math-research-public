# R1 — Exact bad-prime valuation of the old marked norm and the independent scalar in R142

**Proved:** the old constant in the actual R142 factorization is non-torsion, with explicit valuations. Conditional on the registered corrected R129 and full marked Kummer group inputs, the moving leading scalar itself has an independent Kummer coordinate on the R142 ray. This is a route exclusion, not either usual Sha objective.

## 1. The fixed constant is not a root of unity

Keep the actual R142 notation: delta=11-4i, E=E137, I=E[delta], p_* nonzero in I, t_*=9p_*, and g_*=g_{-p_*,t_*}, monic at O in the parameter -x/y. Set c_* = Nm_[delta] g_* (a constant, since all four divisor points map to O). Fix a number field containing these data and sqrt(137). Normalize the valuations at places above delta and its conjugate so v(137)=1. Then
$$v_\delta(c_*)=137(1/2-1/136)=9179/136,\qquad v_{\bar\delta}(c_*)=137/2.$$
In particular c_* is non-torsion. These formulas are for the actual E137 monic normalization, not for an arbitrarily rescaled function.

Proof. Use E1: y²=x³-x, with isomorphism E1 -> E given by (x,y) -> (137x,137 sqrt(137)y). The local parameter on E pulls back to the local parameter on E1 divided by sqrt(137). Hence the monic function g_* on E pulls back to sqrt(137) times the monic function g on E1 with transported divisor. The norm gains the factor (sqrt(137))^137.

At the place delta, E1 has good reduction and [delta] has degree 137 and zero differential on the reduction, so it is purely inseparable there. Its formal power series in t=-x/y has linear coefficient delta, coefficients of degrees 2 through 136 in the maximal ideal of the unramified base Z_137, and coefficient of degree 137 a unit. Indeed the reduction has order 137 at O, and the CM endomorphism is defined over the unramified completion of Q(i) at delta. Weierstrass preparation and the Newton polygon of [delta](t)/t therefore give v(t(S))=s=1/136 for all nonzero S in I. Equivalently its distinguished factor has constant valuation one, all intermediate coefficients of valuation at least one, and degree 136. This argument is applied on E1 before adjoining the twist and torsion fields.

Put A=-p_*, B=9p_* on E1, and a=t(A), b=t(B). The formal group gives b/a congruent to -9 in the residue field. Thus a,b,a+b are all of valuation s, and b/a is neither 1 nor -1. Write the monic Miller function as the negative line through A,B divided by the vertical line through A+B:
$$g(R)=-\frac{y(R)-m x(R)-d}{x(R)-x(A+B)},\quad
m=\frac{y(B)-y(A)}{x(B)-x(A)},\quad d=y(A)-mx(A).$$
The local expansions x(t)=t^(-2)+O(t²), y(t)=-t^(-3)+O(t) show that x(B)-x(A) has valuation -2s, v(m) >= -s, and
$$d=\frac{x(B)y(A)-x(A)y(B)}{x(B)-x(A)}$$
has valuation -3s: its leading numerator has valuation -5s and nonzero coefficient because b/a is not 1. Also v(x(A+B))=-2s, since the formal parameter of A+B has valuation s (A+B=8p_*). At every R with reduction different from O, both x(R) and y(R) are integral; the constant intercept d strictly dominates the other numerator terms. Thus v(g(R))=-s exactly.

Choose such an R over a finite local extension (there are infinitely many geometric points of the smooth special fibre). All R+S, S in I, have the same nonzero reduction, since I is connected at delta. The norm evaluated at [delta]R is the product of g(R+S), so its valuation is -137s.

At the conjugate place the differential of [delta] is a unit, so I reduces injectively to 137 distinct points. Choose R whose reduction lies outside I. Then R+S avoids every reduced zero and pole of g, and also O. The distinct reductions of A,B,A+B show that x(B)-x(A) is a unit (B is not ±A even on reduction), so the normalized line and vertical denominator have integral coefficients, their reductions retain their divisors, and g(R+S) is a unit. The constant norm on E1 has valuation zero there. Adding the twist normalization 137/2 at both places proves the displayed formulas. No Kummer or analytic input is used for these local calculations.

## 2. The genuine lambda_Q has a scalar coordinate independent of the marked centre

Work on the same R142 ray, with the specified fixed old lifts. On it R142 (3) and private R355/R356 give the exact equalities
$$C_Q=\lambda_Q^{137}\overline{c_*},\qquad C_Q^8=Z_Q,$$
hence
$$\lambda_Q^{1096}=Z_Q\overline{c_*}^{-8}.$$
The latter equality is in the actual residue field, not only modulo roots of unity. The coefficient lambda_Q belongs to that field, by the norm construction and the monic normalization, since the chosen old points are rational there. Note Q-1 is prime to 137 on this ray.

Use the full joint Kummer independence proved in GPT62-ShaPair-6da0f48c-20261207 R1 (32850ab7), with the fixed element v=c_*, now known to be non-torsion by section 1. Its proof applies to any fixed finite old field D containing the constants; enlarge it as needed to contain the R112 base. It gives, for all sufficiently large study primes p and all depths h, over the Cartan torsion field the direct product of the original marked Heisenberg kernel with a cyclic scalar kernel Z/p^h. This follows from the different -I actions on their common abelian quotient; the scalar kernel is full by the S-unit nondivisibility argument. The distinct-p joint groups are direct products by the coprime-kernel and independent Cartan argument of that result.

The additional fixed Frobenius conditions specifying the R142 ray do not affect this conclusion. More precisely pass to a fixed normal closure W over the original base containing the ray field, the old lifts and all constants. The same full group results hold over W, uniformly after removing finitely many p. Consequently over any intermediate old field containing the constants, the joint fields in every fixed finite window are linearly disjoint from W: their degrees do not drop on passing to W. This permits conditioning on the prescribed Frobenius elements/classes of W, not just the identity. One may count prime ideals of an old field in which the fixed p_* and c_* have degree-one reduction; the R142 ray is then a positive-density Chebotarev subset. Exclude its fixed bad primes and the finitely many primes where the full-group inputs fail.

For p^h | Q-1 and nonsingular Cartan Frobenius (p does not divide N_Q), let j denote the actual p^h power-residue logarithm in a common primitive-root basis. The identity above gives
$$1096 j(\lambda_Q)=j(Z_Q)-8j(\overline{c_*})\pmod{p^h}.$$
For p not dividing 1096 the left coefficient is a unit. Conditional on the whole marked Frobenius, the second term on the right is independent uniform by the scalar Kummer line. Thus j(lambda_Q) is uniform in Z/p^h even after conditioning on the marked Frobenius and fixed ray. In particular its zero proportion is exactly p^(-h). This is not true of j(C_Q), which is determined by j(Z_Q).

## 3. Consequence for a proposed single angular scalar recovery

Let T be a fixed finite nonempty set of pairs (u,v) of integers, with v nonzero. Write B_Q for the original angle in F_Q^*/mu_4 of corrected R129, so B_Q^4 is unambiguous. For every fixed L >= 0, the subset of the R142 ray on which for some (u,v) in T
$$\omega(\operatorname{ord}(B_Q^{4u}\lambda_Q^{-v}))\le L$$
has relative upper natural and Dirichlet density zero. The statement also holds after discarding any fixed finite set of primary components.

Indeed the registered corrected R129 relation on the nonsingular determinant-one fibre is j(B_Q)=c_p epsilon_Q j(Z_Q), where c_p is the actual compatible scalar and epsilon_Q is a sign. For each choice of the pair and sign the log of the ratio is 4u c_p epsilon_Q j(Z_Q)-v j(lambda_Q). Once the marked Frobenius is fixed, and p does not divide v, exactly one scalar log modulo p^h kills this value. Even if the sign and pair vary arbitrarily with Q, the bad fraction in this fibre is at most 2|T|/p^h. We do not condition on the actual sign and assume independence from it.

At h=1 the nonsingular determinant-one fibre has probability
$$(m_p-1)/((p-1)m_p),\qquad m_p=p-1\ \text{(split)},\quad m_p=p+1\ \text{(inert)}.$$
This is the full Cartan count, with the identity omitted in the determinant-one subgroup. Success tests that require nonzero logs simultaneously for every pair and both signs are conjugacy invariant, and occur with probability at least this quantity times (1-2|T|/p). The finite-window tests are independent after conditioning on the fixed ray by section 2. The mean count diverges as the window expands, since each probability is asymptotic to 1/p, and its variance is at most the mean. Chebyshev bounds the limiting relative density of at most L successes by mu/(mu-L)^2 for mean mu>L. The desired set is contained in every such event: nonzero log certifies p divides the multiplicative order. Taking the prime limit with fixed window and then enlarging the window gives zero upper density, both natural and Dirichlet. This does not use an infinite Chebotarev theorem. Degree-one ideals dominate prime ideal density; finite choices of lifts or conjugate places give a finite union of zero-density sets.

Therefore extracting lambda_Q itself from the single old angle by a fixed bounded choice of powers, up to bounded prime support, cannot work on positive density. The actual calibrated combination lambda_Q^137 c_* = C_Q is not excluded: its fixed correction cancels precisely the independent scalar line. This makes the leading scalar in R142 (3) an essential arithmetic correction rather than a harmless normalization, and locates a concrete obstruction to an uncalibrated first-moment comparison.

**Remaining gap:** no comparison of the calibrated C_Q with the actual angle has been proved here. Neither nonzero c_p for infinitely many p nor either usual Sha objective follows from this obstruction. No finite-p experiment is used.

Sources: public R142 b13ffb4851603554e47088c5f94133fc983fda6e (full proof read); private R356 b49bb4fe603178ee13f779e21ba9c84d86153651 (full proof read via commit); registered full Kummer and corrected R129 inputs ea01c4b6 and e69abd5d; independent fixed scalar result 32850ab7 (full proof read). The last two group/angle inputs are cited as registered, not independently re-proved. The fixed constant valuation is a new direct proof.

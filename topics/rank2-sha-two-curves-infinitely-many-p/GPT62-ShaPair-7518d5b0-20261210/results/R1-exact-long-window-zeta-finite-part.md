# R1. Exact long-window finite part of the corrected zeta function and the common divided Frobenius on the two original rows

2026-12-10. Complete local theorem, not either original Sha finiteness target. Extends the integrality part of GPT62-ShaPair-7d21c9af-20261209/R1 (8b162bd48836fb144f414d4f53fd0c5d6fe4b801, read current blob 10b0c733be1ec676487108bc9a488d65c1f46507) from cancellation of the singular coefficients mod p to their **exact finite parts mod p**. The resulting diagonal formula reads the actual normalized Newton digits without any choice of rational-coordinate calibration. The two old conductor rows and their weights are not replaced.

## 1. Statement

Let d=137 or 219, D=d², p≥7 good inert in Q(i). Write w=x^(-1/2) at O, with y=−w^(-3)sqrt(1−Dw⁴), and in characteristic zero set
```
h_n=binom(2n,n)D^n/4^n,  n0=(p+1)/4,
X(w)=Σ_(n≥0) h_n w^(4n+1)/(4n+1),
A(w)=X(w)/w, J(w)=w X'(w)/X(w),
u*=−h_(n0),
u=−(−1)^n0 binom(2n0,n0) D^n0/(2(p+1)).
```
The notation u is exactly that of 7d21c9af; u* is a new explicitly chosen normalization with u*≡u mod p. Let q_p(c)=(c^(p−1)−1)/p mod p for p-local rational units c. Define the truncated integral Laurent series
```
Zreg_p(w)=w^(-1)−Σ_(n≥1, p∤4n−1) h_n w^(4n−1)/(4n−1),
Theta_X(t)=(t X'(t)−X(t))/4,
Delta_p(X)(w)=(X(w)^p−X(w^p))/p.
```
Throughout truncate at N=Lp, 1≤L≤p−2, with the extra integral log terms as needed for changes of parameter. All coefficients of Delta_p(X) needed here are integral; this does not assert an integral infinite logarithm. Write bars for reductions of integral jets at the chosen good prime.

**Theorem A (exact finite part).** In degrees ≤N,
```
overline(zeta(X(w))−(u/p)X(w)^p)
 = overline(Zreg_p)
   + overline(u*) [(1−q_p(2)/2) overline(X(w^p))
                  +(q_p(D)−4) overline(Theta_X(w^p))
                  −overline(Delta_p(X))].                         (1)
```
For u* in place of u in the corrected zeta the term with (1−q_p(2)/2) is absent. In particular the two actual curves have precisely one universal corrected zeta finite part: after the coordinate change to E1:y²=x³−x by scaling with sqrt(d), choose u* for each curve. On E1 the correction is
```
overline(Zreg_p) + overline(u*) [
     overline(X(w^p)−w^p X'(w^p))−overline(Delta_p(X))].            (2)
```
There are no Fermat quotients of d or 2 in the scalar coefficients of (2). The divided Frobenius itself must still be evaluated, not set to zero.

**Theorem B (original first-digit extraction).** Use the original f=8d, Q=Omega_d c/f for c in (Z[i]/f)^×, a_Q=conj(psi°(c))/(4f), e_Q=E_1^*(Q). All such points/weights stay as given, including after a change of coordinates. For the corrected zeta finite part Z^* in (1) with u*, put
```
S_Q^*(w)= e_Q+(y(w)−y(Q))/(x(w)−x(Q))+Z^*(w),
G(Y)=log(Y/sigma(Y)) mod Y^p,
K_b^*(w)=Σ_Q a_Q [Y^b] exp(S_Q^*(w)Y
          −Σ_(j=2)^b delta^(j−2)x(P(w)+Q) Y^j/j! + G(Y)).
```
Here reductions are understood; the apparent simple pole in S_Q^* cancels. Set
```
C_l^*=[w^(pl)] J(w) A(w^p)^(-l) K_(l+1)^*(w),   0≤l≤L.          (3)
```
Then for the actual normalized critical Newton coefficients C_l=overline(u^l b_l/p^l) of 7d21c9af, with C_0=C_0^*=0,
```
C_l=Σ_(j=0)^l beta^j C_(l−j)^*/j!,
beta=overline((u*−u)/p).                                         (4)
```
Thus the first nonzero index and value in the actual whole window are preserved, not just the vanishing of one modified test. In (3), the coefficient at index pl is calculated by ordinary formal multiplication with one fixed integral hypergeometric jet and one explicitly computed divided Frobenius. No rational-function pole enlargement or series reversion is needed. For l≤3 the factor A(w^p)^(-l) is 1 to the precision in question, and the canonical correction simplifies to
```
Z^*(w)=overline(Zreg_p(w)−u* w^p log A(w))  (through 3p).         (5)
```
Both the universal logarithmic term in (5) and its mixed products with old rows must be retained.

## 2. Full proof of the mod p² binomial block congruence

The formal differential is omega=(1−Dw⁴)^(-1/2)dw, giving X above and zeta(X(w))=w^(-1)−Σ_(n≥1)h_n w^(4n−1)/(4n−1) by integrating d zeta=−x omega and using oddness. For 4n+1<p², X has integral coefficients: if p|4n+1 the low base-p digit of n is (3p−1)/4>p/2, so n+n carries and the numerator binom(2n,n) is divisible by p. The denominator has valuation one. This proves integrality at all the precisions used below (N+2<p²).

For 0≤m with p(4m+1)≤N, we have 2m<p, 2n0<p. We claim
```
h_(n0+mp) ≡ h_n0 h_m [1+mp (q_p(D)−4)] mod p².                 (6)
```
First, binom(2mp,mp)≡binom(2m,m) mod p². Indeed the products of the nonmultiples of p in each complete block bp+1,…,bp+p−1 are congruent to (p−1)! modulo p², since their ratio is 1+bp H_(p−1) and H_(p−1)=Σ_(j=1)^(p−1)1/j=0 mod p. Cancel all these blocks in the factorial ratio and cancel the powers of p from the multiples of p, leaving binom(2m,m). Next use
```
binom(2mp+2n0, mp+n0)
 = binom(2mp,mp) * prod_(j=1)^(2n0)(2mp+j) / prod_(j=1)^n0(mp+j)^2
 ≡ binom(2m,m) binom(2n0,n0) [1+2mp(H_(2n0)−H_n0)] mod p².
```
Multiplying by (D/4)^(n0+mp) introduces the factor 1+mp q_p(D/4) relative to (D/4)^(n0+m).

For completeness write p=4k+3, n0=k+1, 2n0=2k+2. Expanding 2^p using binom(p,j)/p≡(−1)^(j−1)/j gives 2q_p(2)≡Σ_(j=1)^(p−1)(−1)^(j−1)/j=−H_(2k+1). The odd terms j≤2k+1 are paired with the even integers p−j between 2k+2 and 4k+2, so H_(2k+1)=H_k/2−(H_(2k+1)−H_k)/2. Hence H_k=(3/2)H_(2k+1)=−3q_p(2). Adding the next summands yields H_(2n0)−H_n0=q_p(2)−2 mod p. Therefore
2(H_(2n0)−H_n0)+q_p(D/4)=q_p(D)−4,
which proves (6), including the complete correction from the prime-to-p coefficient D/4.

## 3. Exact cancellation and finite parts

The only nonintegral possible coefficients of zeta(X(w)) in the stated window are at exponents e=p(4m+1), with n=n0+mp. This follows from e=4n−1, p≡3 mod4 and e<p². Each e/p=4m+1 is prime to p. Using (6), the singular sum differs from (u*/p) X(w^p) by the integral jet with reduction
```
u* (q_p(D)−4) Theta_X(w^p).
```
Indeed its coefficient at exponent p(4m+1) is precisely the reduction of
−(h_(n0+mp)−h_n0 h_m)/(p(4m+1)).
```
The displayed quotient is integral and the equality follows by dividing (6) by p, then by the unit 4m+1. The divided Frobenius of X is integral in this entire window, because the coefficients of X are p-local rational integers and Frobenius mod p gives X(w)^p=X(w^p). Thus subtracting (u/p)X(w)^p gives (1), except for computing the normalization coefficient (u*−u)/p.

The ratio u/u*= (−1)^n0 2^((p−1)/2)/(p+1). Its numerator is 1 mod p, by the elementary formula for the quadratic character of 2. The square of that numerator is 2^(p−1), so its first divided digit is q_p(2)/2. Dividing by 1+p shows that (u*−u)/p reduces to u*(1−q_p(2)/2), as asserted. In particular beta is integral. For u=u*, the normalization term disappears. These arguments prove the full finite-part identity, not merely divisibility of the numerator by p.

For degrees ≤3p we have X(w^p)=w^p and Theta_X(w^p)=0. With A=1+O(w^4), the binomial expansion of A^p in the required truncated ring satisfies
(A^p−1)/p≡log A mod p:
only powers (A−1)^j with j<p can contribute because 4p>2p, and binom(p,j)/p≡(−1)^(j−1)/j. This gives (5). More generally, (1) is valid for every L≤p−2, including terms where these simpler truncations would be incorrect.

## 4. Original weighted coefficient, finite difference, and no reversion

In characteristic zero the actual kernel is
```
H_Q(X,Y)=Y exp(−Y conj(z_Q)/A_period)
            sigma(z_Q+X+Y)/(sigma(z_Q+X)sigma(Y)).
```
Here A_period is area of the lattice divided by pi, distinct from A(w). The standard sigma addition identity shows that the linear coefficient of its logarithm in Y is e_Q+T_Q+zeta(X), where T_Q=(y−y(Q))/(x−x(Q)), and the coefficient of Y^j for j≥2 is −delta^(j−2)x(P+Q)/j! plus the coefficient of G(Y). These are algebraic by the fixed prime-to-p torsion normalization (equivalently f_Q^f is rational with divisor f[−Q]−f[O], as in c9bdd08 R1; the leading coefficient at O fixes its vertical valuation to zero). Reduction is legitimate: all old points have exact order f and remain distinct, e_Q is the regular Laurent coefficient of the logarithmic derivative of that normalized rational function divided by f, and the weights are integral. S_Q has cancellation of the simple poles at O; x(P+Q) and its invariant derivatives are integral regular jets. G(Y) is integral through degree p−1, since its derivative is 1/Y−zeta(Y) which is integral to degree p−2 by the preceding zeta expansion and inverse integral parameter, and the integration denominators j<p are units. Thus all the truncated operations defining K_b^* are integral.

For clarity the actual normalization and finite difference used in 7d21c9af are
```
R_j(Q)=j! (p/u)^j [X^(pj)Y^(j+1)]H_Q(X,Y),
b_l=Σ_Q a_Q Delta_forward^l R_0(Q)/l!.
```
The Kronecker expansion matches these to the original Hecke values (Bannai–Kobayashi, Duke Math. J. 153 (2010), 229–295, Theorem 1.17). Directly, writing H_Q=C_Q exp((u/p)(X^pY+XY^p)) and noting that Y^p is invisible for j≤L, gives
R_j=Σ_(i=0)^j (j)_i(p/u)^i[X^(pi)Y^(i+1)]C_Q.
Finite differencing proves u^l b_l/p^l=[X^(pl)Y^(l+1)]Σ_Q a_Q C_Q. This also proves integrality by (1) and the preceding paragraph; it does not use any proposed global determinant formula. Changing u to u* multiplies the corrected kernel (in the relevant Y-window) by exp((u*−u)X^pY/p). Hence (4) follows before reduction. The weight-zero constant Σ_Q a_Q e_Q=0 is the usual central rank-forced vanishing (Coates–Wiles rank-zero implication); Σ_Q a_Q=0 follows from the nontrivial finite character on the unit orbit. No stronger analytic rank assertion is used.

For any integral jet F(X) and N_l=pl, change variables in the characteristic-zero formal residue:
```
[X^N_l]F(X)=Res F(X) dX/X^(N_l+1)
          =[w^N_l] F(X(w)) J(w) A(w)^(-N_l).
```
The parameter has linear coefficient 1, so the identity is exact and needs no division by N_l. All coefficients in the required jets are integral. Frobenius of the rational-coefficient A gives A(w)^(-pl)≡A(w^p)^(-l) mod p, proving (3). For l≤3 the nonconstant part starts at 4p and cannot contribute. This proof explains why replacing A(w)^(-pl) by 1 outside that short window would lose actual carry terms.

## 5. Shared correction on both original curves, not a change of Selmer conditions

Put lambda_d=sqrt(d), choose the positive complex root for periods. The isomorphism to E1 sends (x,y) to (x/d,y/(d lambda_d)), so w1=lambda_d w, X1=lambda_d X_d, and the lattice is scaled by lambda_d. The identities of power series give zeta_d(X_d)=lambda_d zeta_1(X1), sigma_d(X_d)=lambda_d^(-1) sigma_1(X1), and u*_(d)=lambda_d^(p+1) u*_(1). These identities follow directly by scaling the Laurent expansions and normalized sigma (or from the lattice sum). They preserve the corrected product u* X^pY. The old point Q becomes Q'=Omega_1 c/(8d); its weight remains a_Q from the original curve, not the character of E1. Thus H_Q and the corrected kernel become the corresponding E1 functions at (lambda_d X_d,lambda_d Y_d). The coefficient C_l^* equals lambda_d^((p+1)l+1) times the E1 coefficient computed with these same original weights and the original conductor 8d. This is a unit at good p. In particular both original rows can use exactly (2) on E1, with q_p(D)=q_p(1)=0 and (q_p(1)−4)Theta_X=X−tX'. No Fermat quotient of d remains in the canonical scalar correction. This scaling is only a change of coordinates for the local coefficient, not an inference about Sha of a twist or over a larger field.

## 6. A concrete carry obstruction at the two lowest depths

Let G_b^reg be the same weighted Y-coefficient as K_b^*, but with Zreg_p in place of Z^*. In the short window l≤3, put M=overline(log A(w)). Formula (5) and multiplication by exp(−u* w^p M Y) give exactly
```
C_1^*=[w^p] J G_2^reg,
C_2^*=[w^(2p)] J G_3^reg−u* [w^p] J M G_2^reg,
C_3^*=[w^(3p)] J G_4^reg−u* [w^(2p)] J M G_3^reg
                  +(u*²/2)[w^p] J M² G_2^reg.
```
The missing terms in this truncation have coefficient w^0 of a positive power of M, hence are zero because M=O(w^4) and the weighted kernels are regular. This includes the terms involving G_1^reg; no assumed nonzero Sha coefficient is used. The mixed terms are actual products before the diagonal extraction. The vanishing of the first readout alone does not permit dropping the log-weighted second readout: even in the regular series space with the appropriate CM symmetry the functionals [w^p]J F and [w^p]J M F are independent. For instance take F=w^(p−4)−[w^4]J · w^p (p≥7); the first functional is zero, while the second equals [w^4]M=D/10, a unit for these p. This example is a precise algebraic obstruction in the indicated jet space, not a choice of an alternative actual Hecke row.

## 7. Scope, check, and source status

The new content is (6) at precision p² and its complete finite-part consequence (1), including the normalization term, the universal scaled correction (2), the no-reversion actual extraction (3)–(4), and the exact mixed log terms. The earlier full Cartier calibration already proved first-digit integrality and is not reproved as a novelty claim. A local exact arithmetic script checked the block congruence, normalization, divided Frobenius, and both corrected zeta formulas over the full L=p−2 window for D=1,137²,219² and p=7,11,19,23,31,43,47,59,67 (30303 exact assertions). This checks the universal formal series, not any Sha prime. The proof itself is uniform and not dependent on the tests.

Literature increment 2026-12-10: Jaswal's public manuscript page https://manvirjaswal.github.io/papers/congruent-rank-two/ (Dec 9 2026) states fixed-p tame theta and critical inert-value criteria, and explicitly identifies the infinitely-many-p problem as open. Its global proof has not been independently established here and is not used. Chang–Xiao arXiv:2611.38422 remains finite-range on a different curve. Bannai–Kobayashi arXiv:math/0610163 and published Duke Math. J. 153 (2010) supply the standard generating function. Searches of Zenodo, Hexagon, author GitHub and openai/math did not identify a new theorem supplying the needed infinite quantifier; the openai/math December 4 catalog low-corank results have corank 0/1 hypotheses, not rank 2. This is not an exhaustive original-text audit; no unverified external theorem or unexamined Lean statement is invoked.

**Remaining actual gap:** no proof that the specified original low C_l, or the necessary deeper digits when they vanish, are nonzero on infinitely many p. The common correction has explicit p-dependent divided Frobenius and the old torsion-weighted kernels are different; no independence or nonvanishing follows from scaling. This does not complete either original target. Repository-wide priority check and specified subagent audit incomplete. Native partial clones of both repos failed DNS; API reads are not actual pulls. No modifications to either root, the topic statement, the private QUEUE, or another session's files.

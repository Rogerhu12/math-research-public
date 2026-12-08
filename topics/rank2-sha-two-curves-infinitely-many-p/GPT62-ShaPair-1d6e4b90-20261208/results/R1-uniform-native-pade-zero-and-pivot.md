# R1 — Uniform native Padé zero estimate and coordinate-invariant arithmetic pivot for the two original towers

**Proved intermediate result.** For the two *actual* centered Robert derivatives of R32/R33, with \(r\) and the total degree \(D\) in their divided germs fixed, the order bound for polynomial coefficients in the *algebraic* coordinate \(u=1/x\) is \(O_{r,D}(L+1)\), uniformly in the positive integer dilation \(b\equiv1\bmod N\). In particular for the actual eight functions the factor \(b^{16}\) in R34 is removed, without replacing \(u\) by the non-native covering coordinate \(\xi=z^2\) of R36. A complex degeneration of the finite family of monomials as \(1/b\to0\), followed by evaluation at a fixed number of genuine period translates, proves the bound. It also supplies a native arithmetic pivot minor whose characteristic-zero value is unchanged by the invariant-coordinate change or the common entire pole-clearing section. A uniform complex bound, including a power saving in \(b\) for the fixed monomial degree, is given below. This does **not** control all arithmetic denominators of that minor, or prove either Sha finiteness target.

## 1. Actual functions and theorem

Use \(E:y^2=x^3-x=\mathbf C/\Lambda\), invariant coordinate \(z\), algebraic parameter \(t=-x/y\) and \(u=1/x=z^2+O(z^6)\). Use exactly the two even centered functions \(f_d=D_E\log R_d\), \(d=137,219\), of R32/R33, with original old marking multiple \(N\), and the actual germs
\[
 Y_{j,d}(z)=\sum_{k\ge j}\binom{k-1}{j-1}f_d(z/b^k).
\]
R33 proves their algebraic independence over \(\mathbf C(E)\) for every allowed \(b>1\), at each fixed height \(r\). It also gives their meromorphic continuation and Taylor coefficients. No other source row is introduced.

**Theorem.** Fix \(r\ge1,D\ge0\). There is \(C=C_{r,D,f,\Lambda,N}\) independent of \(b,L\) such that for every nonzero polynomial \(P(u,\mathbf Y)\) of \(u\)-degree at most \(L\), total \(\mathbf Y\)-degree at most \(D\), and complex scalar coefficients,
\[
 \operatorname{ord}_{u=0}P(u,\mathbf Y)\le C(L+1).                 \tag{1}
\]
The scalar coefficients may depend arbitrarily on \(b,L\). The constant is not asserted uniform as \(r\) or \(D\) grows.

Let \(m=\binom{2r+D}{D}\). List all \(m\) monomials \(W_i=\mathbf Y^{\alpha_i}\) of total degree at most \(D\), including \(1\). The following construction uses one invertible \(m\times m\) rational-function matrix \(M(s)\), \(s=1/b\), determined only by the fixed input and \(r,D\), not by \(L\). Its determinant has a finite vanishing order \(\kappa\ge0\) at \(s=0\) (positive if \(D>0\)). Put
\[
 \mathcal J_L=\{u^a W_i:0\le a\le L,\ 1\le i\le m\}.
\]
There are \(m(L+1)\) columns. Read their coefficient rows in order of increasing index in \(u\), retaining a row precisely when independent of the preceding rows. By (1), the first full-rank square matrix has all its retained indices \(\le C(L+1)\). Its determinant \(A_{b,L}\) is nonzero, the same in the strict even parameters \(u,t^2,\xi=z^2\). For all sufficiently large allowed \(b\) it satisfies
\[
 |A_{b,L}|_\infty\le \exp(C'(L+1)^2)\ b^{-\kappa(L+1)}.             \tag{2}
\]
All constants can be chosen for the finitely many embeddings of the fixed algebraic coefficient field of the original functions. The exponent \(\kappa\) is fixed as \(b,L\) vary. This is a bound for the original columns, not for columns multiplied by arbitrary \(p\)-dependent scalars.

## 2. A flat basis at the degeneration \(s=0\)

Write \(f_d(z)=\sum_{n\ge1}a_{d,n}z^n\). For a complex variable \(s\) near zero define
\[
 Y_{j,d}(z;s)=\sum_{n\ge1}a_{d,n} z^n\,\frac{s^{jn}}{(1-s^n)^j}.
                                                               \tag{3}
\]
For every fixed \(R<\infty\), this series converges jointly holomorphically on a neighborhood of \(|z|\le R,\ s=0\): a positive radius of convergence for the fixed \(f_d\) gives a geometric majorant when \(|s|\) is sufficiently small, with \(j\ge1\) and \(|1-s^n|\ge1-|s|\). At \(s=1/b\) it is the actual germ by R32. For the finite row \(\mathbf W(z;s)=(W_i(z;s))_{i=1}^m\) of monomials, each Taylor coefficient in \(z\) is a row \(c_n(s)\) of rational functions in \(s\), regular at \(0\). This follows from (3), since at a fixed \(z\)-degree only finitely many products occur. Moreover each coefficient of \(s^k\) in \(\mathbf W\) is a polynomial in \(z\) of degree at most \(k\): a \(z^n\) term of (3) starts at \(s^{jn}\), and this property is preserved by products and sums. These polynomial coefficients are valid on every fixed disk in \(z\).

The rows \(c_n(s)\) have full rank over \(\mathbf C(s)\). Otherwise all \(m\)-row determinants would be identically zero; evaluating at any fixed allowed \(s=1/b_0\), where their rational expressions are regular, contradicts the independence of the \(W_i\) as actual analytic germs, which follows from R33. Thus some finite minor is nonzero. Among all nonzero \(m\)-row determinants select one \(M(s)\) of *least* order \(\kappa\) at zero. This minimum exists in the nonnegative integers, without any uniformity assumption on the selected row indices. For \(D>0\), at \(s=0\) all nonconstant \(W_i\) vanish, giving \(\kappa>0\).

On a punctured small disk put
\[
 \mathbf G(z;s)=\mathbf W(z;s)M(s)^{-1}.
\]
For each \(n\), the entries of \(c_n(s)M(s)^{-1}\) are regular at zero: by Cramer's rule their numerators are \(m\)-row determinants (or zero), each of order at least \(\kappa\). In particular the selected coefficient rows of \(\mathbf G\) are identically the identity matrix. This argument does not assume any *integral* change of basis at finite primes.

For clarity, the coefficientwise argument really gives joint holomorphy on every fixed disk in \(z\) for sufficiently small \(s\). The matrix \(s^\kappa M^{-1}\) is holomorphic at zero, since \(\det M=s^\kappa\) times a unit. Hence \(\mathbf G\) has at most a finite pole of order \(\kappa\) in \(s\), with its negative Laurent coefficients holomorphic in \(z\) on that disk. The Taylor coefficients in \(z\) of each negative Laurent coefficient vanish by the preceding Cramer calculation. By the identity theorem these Laurent coefficients are identically zero. Thus the singularity is removable jointly, and the limit row \(\mathbf G(z;0)\) consists of polynomials of degree at most \(\kappa\). Indeed its entries are combinations of the finitely many coefficients of \(\mathbf W\) up to order \(\kappa\) in \(s\), times constant matrices from \(s^\kappa M^{-1}\). The selected identity coefficient rows persist at \(s=0\); the resulting polynomials are linearly independent over \(\mathbf C\). This is the required flat basis. It works for all sufficiently large \(b\), not merely for a subsequence. No assertion about arithmetic heights of \(M^{-1}\) is made.

## 3. Fixed same-fibre evaluations and a uniform zero bound

Because the limit polynomials are independent, there exist \(m\) fixed lattice translates \(\lambda_1,\ldots,\lambda_m\in\Lambda\) such that
\[
 \mathcal E(0;0)=\big(G_i(\lambda_\ell;0)\big)_{\ell,i}
\]
is invertible. In fact evaluations on the infinite set of integer multiples of any nonzero period span the full dual of the space of these polynomials; a polynomial that vanished on all of them would be zero. One may select from \(\kappa+1\) distinct such multiples, since the degrees are at most \(\kappa\). This is a single fixed choice, not a replacement of an old CM mark or of either original source.

Choose a small \(\delta>0\) and then \(R>2(\max_\ell|\lambda_\ell|+\delta)\), with the circle \(|z|=R\) avoiding the poles of \(u\). Shrink \(\delta\) if necessary so that \(u\) is holomorphic on every disk \(|z-\lambda_\ell|\le\delta\) and at the origin. By joint holomorphy and continuity at \((z,s)=(0,0)\), for all sufficiently small \(|s|\) the matrices
\[
 \mathcal E(z;s)=\big(G_i(z+\lambda_\ell;s)\big)_{\ell,i},
 \qquad |z|\le\delta,
\]
have uniformly bounded inverse. The \(\mathbf G\) themselves are uniformly bounded on the fixed closed disk of radius \(R\), taking \(|s|\) smaller if necessary. These choices are independent of \(L\).

Given \(P=\sum_i P_i(u)W_i\), replace its column of coefficient polynomials by \(\widetilde P=M(s)P\), so that the *same* function is
\[
 F(z)=\mathbf G(z;s)\widetilde P(u(z)).
\]
All \(\widetilde P_i\) have degree \(\le L\), and they are not all zero. Multiplying \(F\) by a nonzero complex scalar, normalize
\[
 \max_i\sup_{|z|\le\delta}|\widetilde P_i(u(z))|=1.
\]
This is possible because \(u\) is nonconstant on this disk. Periodicity of the actual algebraic coordinate gives \(u(z+\lambda_\ell)=u(z)\). Therefore the vector of values \((F(z+\lambda_\ell))_\ell\) is exactly \(\mathcal E(z;s)\widetilde P(u(z))\). The uniform inverse bound gives at least one evaluation point \(z+\lambda_\ell\), \(|z|\le\delta\), with \(|F(z+\lambda_\ell)|\ge c>0\) independent of \(b,L\). The equality uses the *same* \(u\) on every translated disk; it would not hold with coefficients in the nonperiodic coordinate \(\xi\).

Choose a fixed polynomial \(Q(z)\) whose zeros are the poles of \(u\) in the disk \(|z|\le R\) with their exact orders, normalized by \(Q(0)=1\). No such pole is a lattice point. The translated small disks avoid all zeros of \(Q\), so \(|Q|\ge c_Q>0\) there. The function \(H=Q^L F\) is holomorphic on a neighborhood of \(|z|\le R\). On the circle \(|z|=R\),
\[
 |H(z)|\le \exp(C_1(L+1)).
\]
Indeed the image of the small origin disk under \(u\) contains a fixed open disk about zero by the open mapping theorem. Normalization and Cauchy's estimates on a smaller closed disk there give a bound \(\rho^{-a}\) for the coefficient of \(u^a\) in each \(\widetilde P_i\), with fixed \(\rho>0\). Since \(u,Q,\mathbf G\) are bounded on the outer circle, the claimed exponential bound follows by summing these polynomial coefficients. If \(n=\operatorname{ord}_{z=0}F\), then \(\operatorname{ord}_0 H=n\) since \(Q(0)=1\). The maximum principle applied to \(H(z)/z^n\) on that disk gives
\[
 \sup_{|z|\le R/2}|H(z)|\le \exp(C_1(L+1))\,2^{-n}.
\]
An identically zero function is already excluded by the nonzero evaluation. At the translated evaluation point above, which lies in this half-disk, \(|H|\ge c\min(1,c_Q)^L\). Comparing proves \(n\le C_2(L+1)\) uniformly for all large \(b\). All original functions are even, and \(u=z^2+O(z^6)\), so \(n=2\operatorname{ord}_u F\).

There are only finitely many positive allowed integers \(b\) outside the sufficiently large range. For them apply the already proved R35 (1) with fixed \(r,D,b\):
\[
 \operatorname{ord}_u P\le (b^2+1)^{m-1}L+
 s_0D\,((b^2+1)^{m-1}-1)/b^2,
\]
where \(s_0\) is its fixed original rational-function degree parameter. Taking the maximum of these finitely many constants and the new large-\(b\) constant proves (1) for every allowed \(b\). In particular no bound uniform in \(b\) is being inferred from R35 itself.

## 4. The actual native pivot, its invariances and complex size

Fix the ordered columns \(\mathcal J_L\), say grouped by \(a\). Bound (1) implies injectivity of their jet map at depth \(\lceil C(L+1)\rceil\): otherwise a nonzero coefficient vector would give a function vanishing to greater order. Take the greedy independent rows, in increasing coefficient index. This yields the nonzero square determinant \(A_{b,L}\).

Here is an exact fact about such a pivot. If two strict formal coordinates \(v,w\) satisfy \(v=w+O(w^2)\), their coefficient matrices for any fixed finite list of formal series differ by a lower triangular row matrix with diagonal one. The same is true of multiplication of every series by a common unit with constant term one. Greedy independent row indices are unchanged: each new row equals the corresponding old row plus a linear combination of strictly earlier old rows, and earlier rows have the same span in both matrices by triangularity. At each retained row those earlier rows lie in the span of the preceding retained rows. Thus the square pivot determinants are **equal**, not just related by a possibly nonunit denominator. This is an identity over the characteristic-zero coefficient field, so does not require the coordinate-change matrix to be integral. Since \(u,\xi=z^2,t^2\) are strict even coordinates, it applies to the actual columns here.

For the estimate (2), replacing the monomial row \(\mathbf W\) by \(\mathbf G=\mathbf W M^{-1}\) in every block \(a\) is an invertible *column* change. It preserves the greedy row indices. The original determinant is the transformed determinant times \(\det(M)^{L+1}\). The coefficient entries of the transformed columns \(u^a G_i\), at any index \(k\le C(L+1)\) in \(\xi\), are bounded by \(\exp(C_3(L+1))\): take a fixed small circle \(|z|=\eta>0\) about zero on which \(u\) and the jointly holomorphic \(\mathbf G\) are bounded, and use Cauchy's formula for the coefficient of \(z^{2k}\). Hadamard's bound for the \(m(L+1)\)-row determinant therefore gives \(\exp(C_4(L+1)^2)\), with \(m\) fixed. Since \(\det M(s)=s^\kappa\) times a holomorphic unit near zero, \(|\det M(1/b)|\le C_5 b^{-\kappa}\). This proves (2) after absorbing the fixed \(C_5^{L+1}\). The selected coefficient matrix and its minimum \(\kappa\) can be used over the fixed algebraic coefficient field: its rational-function entries have algebraic coefficients; conjugation preserves the orders and nonvanishing of all minors. Taking the maximum of the analytic constants over its finitely many embeddings gives the asserted uniform house bound.

The common entire clearing is also compatible with exactly this pivot, if desired for analytic estimates. Let \(S_{\rm old}=S_D\) of R34 for the union of the fixed old pole sets (the subscript there denotes the pole divisor, not polynomial degree here). Let
\[
 S_0(z)=\sigma_\Lambda(z)^2x(z),\qquad B_L=S_{\rm old}^{D}S_0^L .
\]
The first is entire with zeros at \(T_0+\Lambda\) of order two, where \(T_0=(0,0)\), and value one at zero; the lattice poles of \(x\) cancel. In particular \(S_0 u=\sigma_\Lambda^2\). R34 proves that \(S_{\rm old}\) clears all the original simple poles and has value one at zero. Thus every \(B_Lu^aW_i\) is entire (factor it into powers of \(S_{\rm old}Y_{j,d}\), \(S_{\rm old}\), \(S_0\), and \(\sigma_\Lambda^2\)). Multiplication by \(B_L\) preserves the pivot by the preceding argument. These entire columns have a uniform bound \(\exp(C(L+D+1)(R+1)^2)\) on \(|z|\le R\), from R34 and the usual sigma growth, hence invariant-coordinate coefficient bound for \(k\ge1\)
\[
 |[\xi^k](B_Lu^aW_i)|\le
 \exp(C'(k+L+D+1))((L+D+1)/k)^k.
\]
For the displayed estimate use Cauchy on \(|z|=\sqrt{k/(L+D+1)}\); the zeroth coefficient is bounded directly. This last bound does not claim that \(B_L\) has bounded type as \(L\) grows.

## 5. Arithmetic scope and the exact remaining obstruction

At a good split study prime with the common single generator \(b\) of R32, \(u(t)\in t^2\mathbf Z_p[[t^2]]\). By the actual R32 integral-germ theorem, the original \(Y_{1,d},Y_{2,d}\) are integral; \(Y_{3,d},Y_{4,d}\) are integral on a row if its usual \(p\)-primary Sha is infinite. Therefore under simultaneous usual infinitude every original native column for \(r=4\), including all products of fixed degree \(D\), has integral entries and so \(A_{b,L}\) is integral at the chosen place. The same assertion for \(r=2\) is unconditional. The clearing \(B_L\) is a native integral unit there as well: R34 identifies the actual sigma germ with the integral ordinary sigma, and \(S_0=(\sigma(z(t))/t)^2 t^2x(t)\). The determinant identity shows that it is *this same* native-integral pivot that is bounded in (2) or can be read from the entire invariant-coordinate columns. No arithmetic integrality of \(\xi\) or of \(M^{-1}\) was used.

This removes the dilation-dependent zero-order cost and the need to take polynomial coefficients in the non-native \(\xi\) for a fixed-degree Padé test. The remaining gap is not a zero estimate: it is the denominator/positive-valuation budget for the particular nonzero original pivot, with repeated \((b^{2k}-1)\) factors and the original numerator cancellations accounted for. Bound (2) is not a product-formula contradiction; its \(b^{-\kappa(L+1)}\) saving has \(\kappa\) fixed and its quadratic \(L\) cost need not be dominated by it. In particular the universal joint-image lower bound of 5faba099 must not be substituted for the denominators of the actual columns. Neither a new successful study prime nor any of the two required infinite quantifiers follows yet.

## Registered sources and scope

- R32, 46fab499cfa58a69cb87482e519ea0d18d93b64f, actual centered inverses and integral original germs; R33, bc8bc9360d568cf3723bc2744c6190ab383694a4, independence of the two original towers; R34, 621a72a75e63ab10b4ab18e66fd3d1fd6427b8d6, fixed sigma section and original native linear bound.
- R35, 70c80be8 (full file R35-explicit-polynomial-jets-on-the-original-elliptic-cover.md), formula (1) used only for finitely many small \(b\); R36, fb875383, the different invariant-coordinate polynomial estimate. The new argument is the finite degeneration and fixed-period evaluation at the same elliptic coordinate.
- GPT62-ShaPair-a7e31c9f-20261208 R1, 5faba099cfa03ac6d63d4d83bb8311426872a8da, universal joint native quotient; we make no claim to have bounded actual global denominators by that universal result.

No new external unproved assertion or Lean black box is used. The usual-Sha implications are the registered R32 inputs, not independently reproved here.

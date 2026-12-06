# R102: a fixed physical coefficient matrix and the original two-coordinate contraction

**Proved intermediate result.** The formulas use the same original units and Néron frames as [the second integral coordinate](R102-the-second-integral-local-coordinate-and-the-complete-degree-two-test.md). They give globally priced rational representatives of the actual congruence and a genuinely nonzero fixed minor. They do not establish the infinite-prime goal.

Let \(d=137,219\), \(K_0=\mathbf Q(i)\), and let \(f_d\) be the complete normalized odd Robert function of the second-coordinate result. Its divisor is \(\sum_Qe_Q[Q]\), including the old trace, smoothing and integral multiplicities. Use the original Néron parameter \(z=-x_d/y_d\) on each \(E_d\). The [complete half-period calculation](R102-the-complete-original-division-polynomial-array-through-six-digits.md) supplies one polynomial \(\Phi_p(X)\) of degree at most \(N=(p^2-1)/4\) with
\(\psi_{1,p}(x)\equiv\Phi_p(x^2)\pmod {p^6}\) and \(\Phi_p(X)\equiv-1\bmod p\). Here \(p\equiv3\bmod4\) is sufficiently large and all the old data are unramified and integral. Write \(m=p^2-1\). The polynomial's common denominator and house up to \(p^2\le H\) have logarithm \(O(H)\), directly from its fixed rational series and a fixed power of \({\rm lcm}(1,\ldots,2H)\). We retain the polynomial with its stated sign.

## A fixed array and the exact local contraction

Define in the function field of the original curve, writing \(P=P(z)\) near \(O\),
\[
 X_{d,Q}(P)=x_d(P-Q)^2/d^2,\qquad
 C_{d,j,n}=[z^j]\sum_Q e_Q X_{d,Q}(P(z))^n,\quad n\ge1,\ j\ge0 .
\]
The first formula is precisely the \(x^2\) of the transfer to \(E_1\). It requires no choice of \(\sqrt d\). All marked \(Q\) are nonzero, so these expansions are regular at \(O\). The complete divisor is defined over \(K_0\), hence the array takes values there. This is the full old-orbit descent and odd quotient used in [the seven-value proof](R102-seven-complete-pure-critical-values-for-the-second-integral-coordinate.md); it is the divisor, rather than a choice of square root in the curve transfer, that is used here. Take
\[
 b_p(X)=\sum_{a=1}^5(-1)^{a+1}(-\Phi_p(X)-1)^a/a,\qquad
 b_{p,n}=[X^n]b_p(X).
\]
It has zero constant term, degree \(\le5N\), and integral coefficients divisible by \(p\). Throughout the latter divisibility and integrality refer to the study place. Set \(Y_{d,p}=\sum_Q e_Q b_p(X_{d,Q})\) as a function or as its \(z\)-expansion.

Take the same primitive \(P_1\in E_d[p]\) and strict Lubin–Tate parameter as in the seven-value result, with \(t=t(P_1)\), \(t^m=p\). At any nonzero \(T\in E_d[p]\), the old shifts specialize away from \(O\), and every \(-\psi_{1,p}(\iota_d(T-Q))\) belongs to \(1+p\mathcal O\). The omitted terms of its logarithm have valuation at least six since \(a-v_p(a)\ge6\) for \(a\ge6,\ p\ge7\). The exact division identity and \(\sum e_Q=0\) give
\[
 Y_{d,p}(T)\equiv-p^2\log f_d(T)\pmod {p^6\mathcal O}.
\]
The valuation of \(z(T)\) is \(1/m\), since the two Néron-linear coordinates differ by an integral strict power series. All coefficients of \(Y_{d,p}(z)\) are integral (indeed in \(p\mathcal O\)). Truncation to \(0\le j<6m\) therefore preserves the displayed precision simultaneously throughout the actual tame orbit. No complex evaluation on a torsion grid is used in this truncation.

Let \(e_r=m^{-1}\sum_{a\in\mathbf F_{p^2}^{\times}}\omega(a)^{-r}[a]\) be the actual field projector, with \([a]t=\omega(a)t\). For \(r=1,p\) define
\[
 \lambda_{d,p,r,j}=t^{-r}e_r\big(z(P_1)^j\big)\in\mathbf Z_{p^2}.
\]
Indeed the first local division ring has the integral basis \(1,t,\ldots,t^{m-1}\) over \(\mathbf Z_{p^2}=\mathbf Z_p[i]\). Thus this map sends \(p^6\mathcal O\) to \(p^6\mathbf Z_{p^2}\), including after any unramified base extension. Pick a Gaussian representative \(l_{d,p,r,j}\equiv\lambda_{d,p,r,j}\bmod p^6\) with its two integer coordinates of absolute value at most \(p^6/2\). This prices the whole projection in one operation, including its division by \(t^r\). For these representatives put
\[
 U_{d,p,r}=\sum_{j<6m,\ n\le5N} l_{d,p,r,j} C_{d,j,n}b_{p,n}\in K_0,\qquad
 V_{d,p}=\frac{(1+p)U_{d,p,p}-\overline{U}_{d,p,1}}{p^3}.
\]
The bar is the coefficient Frobenius on \(K_0\), taken after the first projection. With the normalization of the second-coordinate result,
\[
 V_{d,p}\equiv R(z_{d,1})\pmod{p^3\mathbf Z_{p^2}},\qquad
 V^{\mathbf Q}_{d,p}:=\tfrac12{\rm Tr}_{K_0/\mathbf Q}(V_{d,p}/\bar f_d^{\,{\rm cond}})
 \equiv R(z_{d,1})/\bar f_d^{\,{\rm cond}}\pmod{p^3\mathbf Z_p}.
\]
Here \(f_d^{\,{\rm cond}}\) denotes the fixed Gaussian conductor generator called \(f_d\) in the seven-value formula, as distinct from the Robert function. That result proves the rationality of the normalized full local coordinate in \(\mathbf Q_p\); the rational trace above uses this fact. The loss of three digits comprises the exact division by \(p^2\) and the final divided difference by \(p\).

## Common cost

Over the fixed old splitting field choose one integer \(B\) such that the coefficient of degree \(j\) in every \(X_{d,Q}\) has denominator dividing \(B^{j+1}\). Here is a direct denominator argument. In this parameter write \(x_d=z^{-2}U\), \(y_d=-z^{-3}U\), where \(U^2-U-d^2z^4=0\), \(U(0)=1\). Recursive comparison gives \(U\in\mathbf Z[d^2][[z^4]]\). The addition formula \(x_d(P-Q)=((y_d(P)+y_d(Q))/(x_d(P)-x_d(Q)))^2-x_d(P)-x_d(Q)\) involves the inverse of the unit \(U-x_d(Q)z^2\). Its finitely many negative powers cancel because \(Q\ne O\). Each degree therefore has denominator dividing a fixed integer to a constant multiple of \(j+1\), from the fixed old coordinates only. Enlarge \(B\) once to absorb this constant and the fixed field's integral-basis denominator. Each archimedean embedding admits one common positive disk on which these finitely many series are bounded. Hence \(B^{j+n}\) clears the coefficients of \(X_{d,Q}^n\) and their houses are \(\le C^{j+n+1}\) for one \(C\). The same conclusions up to fixed multiplicative constants hold after the finite divisor sum.

For all \(p^2\le H\) the array window and all the \(b_{p,n}\) together have one common denominator of logarithm \(O_d(H)\) and houses \(\exp(O_d(H))\). The five powers in \(b_p\) cost only a fixed multiple of the common bound, even after truncation in \(\Phi_p\). The representatives \(l\) cost \(O(\log H)\) per entry in the logarithmic house and have no denominator. The number of summed terms is \(O(H^2)\); the outer \(p^3\) denominators over the primes in question contribute \(O(\sqrt H)\) to the logarithm of a common denominator. Thus the entire family of the explicit rational representatives \(V^{\mathbf Q}_{d,p}\), \(p^2\le H\), has common denominator and houses at most \(\exp(O_d(H))\). In clearing a global matrix one must keep the local valuations of its chosen denominator. No study prime is declared prime to this common integer.

## A nonzero minor and the outstanding rank question

For each \(H\ge1\) the fixed array \(C_d\) has a nonzero \(H\)-square minor using columns \(1,\ldots,H\) and rows \(0,\ldots,4Hs_d\), where \(s_d\) is the number of distinct marked points in the support. In characteristic zero column \(n\) has a pole of exact order \(4n\) at any one point \(Q\) with \(e_Q\ne0\); the other summands are regular there. The columns are therefore linearly independent as functions. A nonzero combination has polar degree at most \(4Hs_d\), so recording its indicated jet at \(O\) is injective. Select the lexicographically first nonzero square minor. Restriction of scalars from \(K_0\) gives a rational square block with determinant its nonzero norm. The elementary logarithmic common-denominator and house bounds for this determinant are \(O_d(H^2)\).

The local calculation evaluates \(l_{d,p,r}^{\,t} C_d b_p\), with a particular right vector \(b_p\) and two particular left vectors. A divisibility of these contractions does not give the same left annihilators on every column of \(C_d\). Even an invertible matrix over a residue field can send a prescribed nonzero right vector into the intersection of two prescribed kernels whenever that intersection has positive dimension. Translations of a full tame orbit only multiply the two field projectors by their characters. The preceding proof supplies no growing rank defect of this single nonzero minor. For \(P<p\le2P\), fixed-precision scalar divisibilities of the two original rows alone carry \(O(P)\) total logarithmic weight, while their present common coefficient window has length \(O(P^2)\). The rational representatives are congruence representatives; the characteristic-zero nonvanishing of the seven exact critical values does not by itself prove nonvanishing of any selected representative. A matrix argument would need forced independent relations for the same globally fixed block or a separately priced different construction.
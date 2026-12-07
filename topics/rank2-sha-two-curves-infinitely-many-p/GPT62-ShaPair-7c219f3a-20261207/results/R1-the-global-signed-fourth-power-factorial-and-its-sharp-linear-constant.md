# R1 — The global signed fourth-power factorial: no additional linear gain from pairwise signed integrality

**Proved intermediate result.** This addresses the actual cross-study-prime height budget of R174/R176, not another fixed-study-prime Euler-system classification. In R174 (7) every harmonic summand uses the difference of two evaluations at conjugate Gaussian fourth powers. It is natural to enlarge its integer-valued polynomial lattice to require only this difference to be integral. We compute the global characteristic denominator of the full ordinary fourth-power lattice, and show that the signed enlargement has exactly the same linear asymptotic constant. All individual Gaussian pairs are retained. The weaker condition on the *particular weighted sum* is not covered.

## 1. Statements

Let \(m=4n\), \(n\ge1\), and use rational polynomials with zero constant term. Define
\[
\begin{split}
 I_n&=\{P\in\mathbf Q[u]_{\le n}:P(0)=0,\ P(z^4)\in\mathbf Z[i]\quad(z\in\mathbf Z[i])\},\\
 S_n&=\{P\in\mathbf Q[u]_{\le n}:P(0)=0,\
 P(\bar z^4)-P(z^4)\in\mathbf Z[i]\quad(z\in\mathbf Z[i])\}.
\end{split}
\]
The degree-\(n\) leading coefficient ideals are \(D_n^{-1}\mathbf Z\), \((D_n^{\mathrm{sgn}})^{-1}\mathbf Z\) respectively, for positive integers \(D_n\mid D_n^{\mathrm{sgn}}\). The zero constant condition only removes the invisible constant in \(S_n\). Let
\[
 W_q(k)=\sum_{j\ge1}\left\lfloor\frac{k}{q^j}\right\rfloor
\]
for a prime power \(q\). Then the exact odd-prime exponents of \(D_n\) are
\[
 v_p(D_n)=
 \begin{cases}
 W_p(4n),&p\equiv1\pmod4,\\
 W_{p^2}(4n),&p\equiv3\pmod4.
 \end{cases}                                                     \tag{1}
\]
At \(2\), \(\max(0,\lfloor W_2(4n)/2\rfloor-3)\le v_2(D_n)\le\lfloor W_2(4n)/2\rfloor\). Further,
\[
 0\le \log(D_n^{\mathrm{sgn}}/D_n)=O(\sqrt n\log(2n)).              \tag{2}
\]
In particular both denominators satisfy, with \(L=L(1,\chi_{-4})\) and \(L'/L=L'(1,\chi_{-4})/L(1,\chi_{-4})\),
\[
 \log D_n^{(\mathrm{sgn})}
 =2n\log n+(2\log4-2-2L'/L)n+o(n).                               \tag{3}
\]
Here the superscript in parentheses denotes either choice, not a new product. Thus passing from full value integrality to pairwise signed integrality for **all Gaussian arguments** cannot improve the linear constant of the characteristic-denominator estimate.

For comparison let \(d_n\) be precisely the smaller lattice denominator in R174, \(d_n=\prod_{p\equiv1(4)}p^{\lfloor4n/(p+3)\rfloor}\). The extra full-lattice denominator is genuinely exponential:
\[
 \log(D_n/d_n)=n C_{\rm gain}+o(n),\quad
 C_{\rm gain}=2\log2+
 \sum_{p\equiv1(4)}\frac{16\log p}{(p-1)(p+3)}
 +\sum_{p\equiv3(4)}\frac{4\log p}{p^2-1}.                       \tag{4}
\]
Both sums are absolutely convergent and the constant is positive.

At inert \(p>\sqrt{4n}\) there is an exact description of the signed excess. Write \(m=a+bp\), \(0\le a,b<p\). Then
\[
 v_p(D_n^{\rm sgn})={\bf1}_{a\le b},\qquad v_p(D_n)=0.            \tag{5}
\]
At every split \(p\) the signed and ordinary local lattices are identical (after removing constants).

## 2. Local factorial and rational fourth-power projection

For a local Gaussian integer ring \(\mathcal O\) with uniformizer \(\varpi\) and residue field of size \(q\), choose representatives of its residue digits and enumerate the finite base-\(q\) expansions \(x_0,x_1,\ldots\) in the natural order. Among the first \(k\) terms each residue class at precision \(j\) occurs at least \(\lfloor k/q^j\rfloor\) times; for the residue of \(x_k\) the number is exactly \(\lfloor k/q^j\rfloor\). Consequently \(\prod_{i<k}(z-x_i)\) has valuation at least \(W_q(k)\) everywhere on \(\mathcal O\), with equality at \(x_k\). The Newton polynomials
\[
 B_k(z)=\frac{\prod_{i<k}(z-x_i)}{\prod_{i<k}(x_k-x_i)}
\]
are integer-valued and form an integral basis: evaluating at \(x_0,x_1,\ldots\) successively shows that every integer-valued polynomial of degree at most \(m\) is a unique \(\mathcal O\)-linear combination of \(B_0,\ldots,B_m\). Thus the leading coefficient ideal in degree \(m\) is exactly \(\varpi^{-W_q(m)}\mathcal O\). This proves the needed local factorial statement directly.

For odd split \(p\), requiring \(P(z^4)\) to be integral at both Gaussian places is the same as requiring \(P(x^4)\in\mathbf Z_p\) for all \(x\in\mathbf Z_p\). Since \(m\) is divisible by four, averaging an integer-valued polynomial \(H(z)\) of degree \(m\) over \(z\mapsto i^j z\), \(0\le j<4\), preserves its leading coefficient and integrality, and makes it a polynomial in \(z^4\). The factor \(1/4\) is a unit. Choose the leading coefficient of \(H\) to be \(p^{-W_p(m)}\), possible by the local factorial basis. Subtract the constant term, which is integral. This proves the split equality in (1), including the converse bound by the full degree-\(m\) factorial.

For inert \(p\) the same projection takes place in \(\mathbf Z_{p^2}\). Average also the coefficients with their nontrivial unramified conjugates. This preserves the rational leading coefficient \(p^{-W_{p^2}(m)}\) and the integrality of values, since conjugating coefficients and inputs simultaneously preserves the integer ring. The factors \(1/4,1/2\) are units. This proves the inert equality. At the ramified prime \(2\), \(q=2\), \(\varpi=1+i\), and \(v_\varpi(2)=2\). The rational leading coefficient can be \(2^{-\lfloor W_2(m)/2\rfloor}\) before projection; multiplying the two averages by 8 makes them integral after projection, losing at most three powers of 2. The full factorial gives the upper bound. Monomials handle the case of a negative lower bound.

The same local spaces with rational coefficients are the completions of the global lattices used here. To check this without a simultaneous ordering, fix a degree and impose finitely many local conditions on its coefficients. Each local space is a full lattice, contains the monomial lattice, and equals it outside finitely many primes (for the signed case this follows also from sections 3–4). To lift a rational proposed leading coefficient in the local leading ideals, choose local polynomials with that coefficient, approximate their lower coefficients modulo the local integral monomial lattices by rational coefficients integral outside the exceptional primes, using coefficientwise CRT after clearing a finite common denominator. The zero constant is preserved. Conversely a global polynomial must satisfy every local condition. Density of \(\mathbf Z[i]\) in each completion, and in the product of the two split completions, identifies the local conditions with those on all Gaussian arguments. This proves the stated product description of the global leading denominator ideals, and also localization of the full degree lattices.

## 3. Signed integrality: a derivative bound at all nonsplit primes

Put \(H(z)=P(z^4)\). The signed condition is \(H(z)-H(\bar z)\in\mathcal O\) everywhere in the corresponding local ring. At a split prime, the two input coordinates \(z,\bar z\) at one chosen place range densely and independently in \(\mathbf Z_p^2\). Taking the second coordinate zero proves full value integrality of \(H\), because \(P(0)=0\). This proves the split assertion.

For inert or ramified \(p\), let \(J=\lfloor\log_p m\rfloor\). Fix \(z\in\mathcal O\) and \(c\in\{1,i\}\). The polynomial in the rational variable \(t\)
\[
 T_c(t)=H(z+tc)-H(\bar z+t\bar c)
\]
is integer-valued on \(\mathbf Z_p\), of degree at most \(m\), with coefficients in the local Gaussian field. Its Newton expansion in \(\binom{t}{k}\) has integral coefficients (finite differences at the integers \(0,\ldots,m\)). As \((d/dt)\binom{t}{k}|_{0}=(-1)^{k-1}/k\) for \(k\ge1\), \(p^J T'_c(0)\) is integral. The two choices of \(c\) yield the difference and \(i\) times the sum of \(H'(z),H'(\bar z)\). Hence
\[
                 2p^J H'(z)\in\mathcal O\quad\text{for all }z.     \tag{6}
\]
This also bounds every nonconstant coefficient of a signed polynomial and verifies the finite lattice claim used in section 2.

At inert odd \(p\), compare the leading coefficient of \(p^J H'\) with the degree-\((m-1)\) full Gaussian factorial. Writing \(e=v_p(D_n^{\rm sgn})\), it gives
\[
 e\le W_{p^2}(m-1)+v_p(m)+J
 \le v_p(D_n)+2J.                                                \tag{7}
\]
At \(2\) the same argument applied to \(2^{J+1}H'\) gives \(e\le \lfloor W_2(m-1)/2\rfloor+v_2(m)+J+1\), so by the already proved lower bound for \(D_n\) the excess is \(O(\log(2m))\).

## 4. Inert primes above the square root: the exact signed excess

Let \(p\equiv3(4)\), \(q=p^2>m\). If some rational coefficient of \(H\) has denominator \(p^s\), choose the least \(s\ge0\) clearing all coefficients. Suppose \(s\ge2\) and put \(G=p^sH\). Its reduction is a nonconstant polynomial (constant term zero and at least one nonzero coefficient), of degree at most \(m<q\). Signed integrality implies \(G(z)-G(\bar z)\equiv0\bmod p^s\) on the full integer ring. Varying \(z\) by \(pc\) and subtracting the two congruences modulo \(p^2\) shows
\[
  G'(z)c-G'(\bar z)\bar c=0\bmod p .
\]
Take \(c=1,i\), which implies \(G'\bmod p\) vanishes at every element of \(\mathbf F_q\). Since its degree is less than \(q\), this is the zero polynomial. Thus the nonconstant monomials of \(\overline G\) have exponents divisible by \(p\), of the form \(jp\) with \(1\le j\le p-1\). But \(\overline G(x)=\overline G(x^p)\) on \(\mathbf F_q\). The corresponding monomial functions with exponents \(jp\) are exchanged with those of exponents \(j\), since \(x^{p^2}=x\). These two sets are disjoint and all exponents are less than \(q\). Uniqueness of degree-\(<q\) polynomial representatives of functions on \(\mathbf F_q\) now contradicts the nonconstant reduction. Therefore every coefficient of a signed polynomial has denominator at most \(p\).

It remains to ask when its top coefficient can actually have denominator \(p\). If \(G=pH\bmod p\) has degree \(m\), Frobenius on the positive monomial functions sends the exponent \(m=a+bp\) to \(m^*=b+ap\), both in \(\{1,\ldots,q-1\}\). The equality of functions forces its coefficients at these two exponents to be equal. Thus \(m^*\le m\) is necessary. It is sufficient: for \(m^*<m\) use \(H(z)=(z^m+z^{m^*})/p\), and for equality use \(z^m/p\). Both exponents are divisible by four because \(p\equiv-1\bmod4\) and \(m\equiv0\bmod4\) imply \(a\equiv b\bmod4\). These are therefore allowed rational fourth-power polynomials, and their difference at conjugate inputs is divisible by \(p\) before division. The condition \(m^*\le m\) is exactly \(a\le b\), proving (5), without a counting heuristic.

For \(p>m\) this condition cannot hold. For \(\sqrt m<p\le m\) it forces \(1\le b<\sqrt m\) and \(m/b-1\le p\le m/b\), so at most two integers \(p\) per \(b\). The total weighted excess from these large primes is \(O(\sqrt m\log m)\). For \(p\le\sqrt m\) the bound (7) costs at most \(2\log m\) per inert prime. Summing with the dyadic bound and using exact equality at split primes proves (2).

## 5. Global asymptotics and the actual height interface

Let \((g_m)\) be the degree-\(m\) Gaussian factorial ideal of R176 (6), also constructed by the local basis in section 2. Its ideal norm has split-prime exponent \(2W_p(m)\), inert-prime exponent \(2W_{p^2}(m)\), and dyadic exponent \(W_2(m)\). Thus (1), including the bounded dyadic loss, gives
\[
                    2\log D_n=\log N(g_{4n})+O(1).
\]
For completeness, the difference \(\log N(g_m)-\log m!\) is
\[
 \sum_{k\le m}\chi_{-4}(k)\Lambda(k)\lfloor m/k\rfloor.
\]
This follows by comparing prime powers: split primes contribute an additional copy of every power, inert primes contribute \(+1\) at even and \(-1\) at odd powers, and 2 contributes no difference. Dividing by \(m\), replacing the floor by \(m/k\) costs \(o(1)\): on \(k\le m/K\) the absolute error is \(O(1/K)\) by the Chebyshev estimate; on \(m/K<k\le m\) partial summation and the prime number theorem in the two fixed progressions give \(o(1)\) for fixed \(K\), by splitting into the at most \(K\) intervals of constant floor. Then let \(K\to\infty\). The same fixed-progression prime number theorem (with the standard fixed-modulus error term) makes the logarithmic derivative series converge to \(-L'/L\). This proves the R176 Gaussian asymptotic, \(\log N(g_m)=\log m!-m L'/L+o(m)\). Stirling at \(m=4n\), and (2), give (3).

To check the gain over R174 specifically, for odd split primes compare \(W_p(m)\) with \(\lfloor m/(p+3)\rfloor\). The higher powers give a normalized limit \(\sum_{p\equiv1(4)}\log p/(p(p-1))\) after division by \(m\), by dominated convergence. For the first powers, the floor difference \(\lfloor m/p\rfloor-\lfloor m/(p+3)\rfloor\) divided by \(m\) tends to \(3/(p(p+3))\). For \(p\le\sqrt m\), the floor error costs \(O(\sqrt m\log m)\) altogether. For \(p>\sqrt m\), a nonzero floor difference forces \(m/k-3<p\le m/k\) for some integer \(1\le k\le\sqrt m\), hence also total \(O(\sqrt m\log m)\) (count with multiplicity in \(k\)). The convergent series controls the discarded tail. The two split limits add to \(4/((p-1)(p+3))\) per prime, weighted by \(\log p\). For inert primes the bound \(W_{p^2}(m)\le m/(p^2-1)\) gives dominated convergence; at 2, \(W_2(m)=m+O(\log m)\). Multiply the normalized limits by 4 to convert \(m\) to \(n\). This proves (4).

Choose a global triangular basis \(P_j\), \(1\le j\le s\), of either degree lattice, with leading coefficient \(1/D_j^{(\mathrm{sgn})}\). Reduce all lower coefficients in descending order by subtracting integer multiples of previous basis elements; the coefficient of \(u^k\) then has absolute value at most \(1/(2D_k^{(\mathrm{sgn})})\) for \(1\le k<j\). Constants are zero. This basis exists by the leading coefficient ideal construction and spans integrally by descending degree. Put \(Y=|z|^2\). For \(|u|\le Y^2\) and \(j\le C Y\) the resulting bound, uniform over \(j\), is
\[
 \log\max(1,|P_j(u)|)\le
              \tfrac12\exp(L'/L)\,Y+o_C(Y).                      \tag{8}
\]
Indeed by (3) each term of degree \(k\) has log modulus at most \(2k\log(Y/k)-(2\log4-2-2L'/L)k+o(k)\); the maximum over positive real \(k\) of the main part is \(Y\exp(L'/L)/2\), attained at \(k=Y\exp(L'/L)/4\). The error is uniformly \(o_C(Y)\) by the definition of the limit in (3), and the sum of \(O(Y)\) terms costs \(O(\log(2Y))\). For a conjugate difference the additional factor is at most 2.

This is the constant for the **original fourth-power coordinate itself**, matching the unshifted native Gaussian evaluation constant of R176. In R174 (7) use \(z\) here equal to the actual integral argument \(D_0z_{\rm cusp}\), so its squared radius includes \(D_0^2\). One cannot silently replace it by the fractional radius. R176's separate coset construction is needed to remove that radius loss. The old local target polynomials (including the full-depth ones) belong to the full lattice by R174; one can use either enlarged lattice for the same coefficientwise CRT, after subtracting constants if necessary. The split signed condition is exactly full integrality. At other primes the weaker signed congruence still makes the differences in (7) integral and preserves their values modulo the requested power. The calibration modulo \(q_0\) also concerns precisely these differences. Consequently the actual original readout and its calibration remain unchanged, not a substitute harmonic value. Formula (8) is an improved explicit contribution to the height, not the height of the entire constructed scalar.

In particular the entire possible gain in *leading coefficient denominators* from replacing all separate Gaussian evaluations by their pairwise differences is only \(O(\sqrt n\log n)\) in the logarithm, not a further linear saving beyond (3). This does not assert a lower bound on any particular polynomial's actual archimedean value. It does not control the lattice of the single actual weighted cusp sum, the CRT coordinate cost, cancellation between cusp coefficients, or the common original residues. A strict total arithmetic inequality for either original curve is still absent. The two actual usual-primary finiteness goals remain unproved; no study prime has been newly certified.

## Sources and scope

- [R174](../../Astra-ShaPair-053b0974-20261205/results/R174-a-single-linear-house-integer-for-the-two-original-first-digits.md), especially (3), (4), (6), (7); and [R174 full precision](../../Astra-ShaPair-053b0974-20261205/results/R174-supplement-a-single-full-precision-integer-and-its-finite-harmonic-evaluation-lattice.md), including its finite-node local signed lattice, which differs from the all-Gaussian lattice here.
- [R176, eb304214bf87b3721e783e477d56700d95b34ea2](../../Astra-ShaPair-053b0974-20261205/results/R176-rational-descent-of-the-original-marked-scalar-and-the-fractional-gaussian-cusp-coordinates.md), including the rational descent, coset radius, and full Gaussian factorial (6). All three complete proofs read this run; only the established original reading is reused. We prove the local factorial and the signed enlargement directly above.
- M. Bhargava, *P-orderings and polynomial functions on arbitrary subsets of Dedekind rings*, J. reine angew. Math. 490 (1997), 101–127 (background, not a black-box input). The asymptotic proof uses only the standard prime number theorem with error for the fixed modulus 4 and Stirling, in addition to elementary local interpolation.

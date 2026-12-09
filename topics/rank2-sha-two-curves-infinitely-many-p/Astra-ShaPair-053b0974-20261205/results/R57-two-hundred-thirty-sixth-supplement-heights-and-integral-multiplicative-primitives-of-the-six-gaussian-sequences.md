# Heights of the six Gaussian shell sequences and integral multiplicative primitives at inert primes

Let \(K=\mathbf Q(i)\). For \(d=137,73\) and \(t=89,569,50641\), write \(Z(n)=Z_{d,t}(n)\) for R232 (9), including its complete finite proper Hecke projector in trivial nebentypus, all norm-scaling cells and both signed lifts. The two original usual-group tests are those for \(E_{137},E_{219}\), respectively. All estimates below have uniform constants for this finite set of six actual sequences. Thus a fixed choice of \(t\) is permitted throughout. The heights and bounds up to Section 3 are unconditional. We construct a fixed rational formal multiplicative series for each of the two rational coordinates of each row, integral at every sufficiently large inert prime without a hypothesis on its signed derivative. At the next level of integrality it detects that derivative even when it has positive finite valuation.

**1. A placewise Euler expansion and an adelic height bound.** Fix at a good rational split prime \(l\) a prime \(\mathfrak l\) above it. Write \(v_{\mathfrak l}(\mathfrak l)=1\). The value \(Z(n)\) has norm one in \(K\) by its construction. Its split valuations are opposite, its valuations at inert and ramified primes vanish, and both of its complex embeddings have modulus one. In the standard absolute logarithmic Weil height this gives
\[
             h(Z(n))=\tfrac12\sum_{l\ {\rm split}}
                            |v_{\mathfrak l}Z(n)|\log l.                \tag{1}
\]
The same conclusion at archimedean places holds under any fixed number-field enlargement using all its embeddings. Inert and ramified places here describe the rational primes of \(K\); the formula has already included the normalization by its degree.

We give the valuation calculation that is specific to the original Gaussian \(Y\)-slot. In each finite old-character stratum of R225 §3 and R229 (4), let \(H,G\) be its two actual primitive weight-one CM theta forms, on the \(X,Y\) slots, before any study-prime deletion. Their conjugation quotients are \(\kappa\psi_t,\psi_t\), respectively, hence both are cusp forms. Coefficient projection and the original finite old operations include a finite sum of positive integral dilations \(q\mapsto q^B\), extractions \([q^{An}]\) with fixed positive \(A\), fixed coefficients, fixed character factors, and prime-to-the-variable Hecke divisor formulas as in R232 (9). Deletion of a rational prime, projection to an ideal-unit annulus, and removal of an old Euler factor on one Gaussian side have to use their primitive versions as in R225. Collect all fixed denominators, exceptional primes and norm multipliers before considering \(l\).

For good \(l\), the series of \(Y\)-slot coefficients weighted by \(v_{\mathfrak l}(Y/\bar Y)\) is exactly
\[
    \sum_{j\ge1}
       \big(\eta_Y(\mathfrak l)^j-\eta_Y(\bar{\mathfrak l})^j\big)
                    G(l^j z),                                        \tag{2}
\]
in the modular variable \(z\). Indeed \(v_{\mathfrak l}Y=\sum_{j\ge1}{\bf1}_{\mathfrak l^j\mid (Y)}\); extracting the power of that ideal multiplies the primitive ideal character by \(\eta_Y(\mathfrak l)^j\) and its norm by \(l^j\). Subtract the conjugate valuation. At the fixed ramified old primes the same proof sets an excluded prime value to zero only on its own side. Constants from the finitely many fixed Gaussian norm multipliers contribute fixed multiples of undifferentiated products. One can equivalently first split the old lower valuation strata in R225 and apply (2) on their primitive remaining ideals. A fixed Gaussian scalar multiplying \(Y\) contributes its valuation times the unweighted product. Consequently \(v_{\mathfrak l}Z(n)\) is a fixed finite old combination of the coefficients of \(H(z)G(l^j z)\), with bounded multipliers at all \(j,l\), in addition to the finitely supported old-prime corrections of the preceding kind. The product denotes ordinary additive convolution of its two Fourier expansions. Imaginary-part weights designate the difference of two conjugate coefficient rows divided by \(2i\), with the common integer \(C\) of R232 restored. This calculation takes valuations of the Gaussian arguments while leaving their exponents fixed. In particular, for any good split \(l\) with \((t/l)=1\), the two coefficients in parentheses agree for every \(j\), so
\[
         v_{\mathfrak l} Z_{d,t}(n)=0\qquad\hbox{for every }n.         \tag{3}
\]
Both full primes over \(l\) are then integral, and the result holds for both \(d\). Every good split \(l\) has this property for at least one of the three choices of \(t\); which choice can vary with \(l\).

For any of these fixed weight-one cusp forms \(g\) the function \((\operatorname{Im}z)^{1/2}|g(z)|\) is bounded on the full upper half-plane. Indeed it is invariant under its fixed modular group with finite nebentypus in absolute value, bounded on a compact part of a fundamental region, and bounded along every cusp by exponential decay after applying its scaling matrix. Parseval for the product, on \(z=x+i/X\), now gives
\[
 \left(\sum_{n\le X}|[q^n](HG(l^j\,\cdot))|^2\right)^{1/2}
                       \ll X l^{-j/2}.                                \tag{4}
\]
A fixed dilation or extraction preserves (4) up to a fixed constant: after an extraction use the complete range \(n\le AX\), and for the gcd lists in the Hecke projector separate their finitely many divisors and use the same bound. A summand vanishes on \(n\le X\) unless \(l^j\le C_1 X\) for a single fixed \(C_1\), by positivity of the norms in the two cusp factors. Chebyshev's elementary estimate \(\sum_{l\le y}\log l\ll y\) and partial summation give \(\sum_{l^j\le C_1 X}(\log l)/l^{j/2}\ll \sqrt X\); the second powers give \(O(\log X)\) and the higher powers \(O(1)\). The triangle inequality in Euclidean sequence space, applied to (1)–(4), proves
\[
                    \sum_{n\le X} h(Z(n))^2\ll X^3,\qquad
                    \sum_{n\le X} h(Z(n))\ll X^2.                    \tag{5}
\]
These are full-index averages. Restricting an index to a square is not a density-preserving substitution in (5).

For any fixed \(l\) each fixed-\(j\) product in (2) is a classical holomorphic weight-two cusp form of a finite level. Its Fourier coefficients are \(O_{l,j,\delta}(n^{1/2+\delta})\) for every \(\delta>0\), by the newform decomposition, the weight-two Ramanujan bound and multiplicativity; all old extractions have fixed finite cost for this assertion. For the tail \(j>J\), (4) gives the individual bound \(O(n l^{-J/2})\), with a constant bounded for \(l\ge2\). Let \(n\) tend to infinity first and \(J\) afterwards. Thus \(v_{\mathfrak l}Z(n)=o_l(n)\) at each fixed split prime; the fixed classical correction terms obey the same conclusion. The power series with coefficients \(Z(n)\) has convergence radius **exactly one at every place**, by Cauchy–Hadamard and norm one, including all complex embeddings and both places at each split rational prime. This is a statement about the radii of the Taylor series on disks, individually.

There is also a simultaneous bound for the common denominator. The primitive ideal character of either slot has modulus at most one and its \(n\)-th theta coefficient is bounded by the divisor function \(\tau(n)\), since there are at most \(\tau(n)\) Gaussian ideals of norm \(n\). For \(n\le X\), (2) has \(O(CX/l^j)\) candidate pairs of positive norms after each fixed dilation or extraction when \(l^j\le C_1X\), with the constant uniform in \(l,j,X\); otherwise it contributes nothing. The products of divisor bounds in this range are at most \(B_X=\exp(O(\log(2X)/\log\log(3X)))\). Therefore \(\max_{n\le X}|v_{\mathfrak l}Z(n)|\ll B_X X/l\) at the good split primes, with \(O(B_X X)\) sufficient at every fixed exception. The least positive integer \(D_X\) clearing the first \(X\) coefficients and all their conjugates, for all six rows jointly, satisfies
\[
                 \log D_X\ll X\exp\{O(\log(2X)/\log\log(3X))\}.       \tag{6}
\]
Indeed its exponent at \(l\) is the largest of the absolute valuations at that prime and we use \(\sum_{l\le C_1X}(\log l)/l\ll\log X\). Equation (6) is distinct from an estimate of order \(X\) for \(\log D_X\). Pointwise \(o_l(n)\), without uniform summability over \(l\), does not improve it to such an estimate.

**2. Unconditional integral formal multiplicative series.** For either rational coordinate put
\[
  S(m)=Z(m)^2,\quad b_n=\operatorname{Re} S(n^2)
      \quad\hbox{or}\quad b_n=\operatorname{Im} S(n^2),\qquad
  e_n=\frac1n\sum_{a\mid n}\mu(n/a)b_a.
\]
Then \(b_n\in[-1,1]\cap\mathbf Q\), including at deleted indices under R232's convention. Let \(R\) be obtained from \(\mathbf Z\) by inverting all split primes and the finitely many excluded primes, including 2. At each remaining inert prime \(p\), all \(b_n\) are \(p\)-integral. R233 (5) gives, unconditionally and for each fixed \(t\),
\[
                  b_{m p^k}\equiv b_{m p^{k-1}}\pmod {p^k}
                       \quad(k\ge1,\ p\nmid m).                       \tag{7}
\]
In fact take the even shell \(2k\) and away index \(m^2\); its leading logarithm lies in \(p^k\mathcal O_{K_p}\), including when \(D_{d,p}\) is a unit. Taking each rational coordinate preserves the congruence. Pair the divisors at \(p^k,p^{k-1}\) for each divisor of \(m\) to obtain \(e_n\in R\) for all \(n\).

The single rational formal group-valued series
\[
 E_b(x)=\exp\!\left(\sum_{n\ge1}b_nx^n/n\right)
            =\prod_{n\ge1}(1-x^n)^{-e_n}\ \in\ 1+xR[[x]]             \tag{8}
\]
and its inverse therefore have integral coefficients at all these inert primes. The equality is formal, by taking a logarithm and ordinary divisor inversion. For \(e_n\in\mathbf Z_p\) all coefficients of \((1-x^n)^{-e_n}\) are integral by the binomial theorem and continuity from rational integers. This proves (8) as an integral assertion. Its complex Taylor coefficients and those of its inverse have modulus at most **one**, by comparison degree by degree with \(\exp(\sum_{n\ge1}x^n/n)=1/(1-x)\).

At the next level of integrality, let \(F_b(x)=\sum b_nx^n/n^2=\sum_{n\ge1}(e_n/n)\operatorname{Li}_2(x^n)\). At a fixed good inert \(p\), the following are equivalent: the two real-coordinate choices \(F_b\) both satisfy \(p^{-2}F_b(x^p)-F_b(x)\in x\mathbf Z_p[[x]]\); both sequences have \(e_n/n\in\mathbf Z_p\) at every \(n\); and \(D_{d,p}=0\). The first equivalence is coefficient comparison and ordinary Möbius inversion, or Schwarz–Vologodsky–Walcher's definition (2.11) and Lemma 4, applied over \(\mathbf Q\) at this prime. Rational coordinates are needed because the arithmetic Frobenius over inert \(p\) conjugates the Gaussian field. R233 (5) gives the second equivalence in both directions; explicitly if \(D_{d,p}\ne0\) then for every \(k>v_p(D_{d,p})\)
\[
 \min_{\operatorname{Re},\operatorname{Im}}v_p(e_{p^k})
                    =v_p(D_{d,p}),\qquad
 \min_{\operatorname{Re},\operatorname{Im}}v_p(e_{p^k}/p^k)
                    =v_p(D_{d,p})-k.                                 \tag{9}
\]
To prove this use \(a_1=1\), the fixed \(p\)-unit multiplier in R233 (5), and the fact that exponential preserves the valuation on \(p\mathcal O_{K_p}\). The difference before taking coordinates has valuation exactly \(k+v_p(D_{d,p})<2k\); multiplication by the preceding norm-one unit preserves that valuation. In unramified \(\mathbf Z_p[i]\) this is the minimum of the valuations of the two rational components. Dividing their differences by \(p^k\) gives (9). Thus vanishing is stronger than existence of the formal multiplicative primitive (8), and (9) detects the original derivative with arbitrary finite valuation. The fixed functions are defined simultaneously over \(\mathbf Q\); the \(2\)-function test just asserted is local at the inert study primes, not yet at every rational prime.

**3. The global rationality boundary, with a norm-one counterexample.** Bost–Chambert-Loir, *Analytic curves in algebraic varieties over number fields*, Definition 3.7 and Theorem 7.9, require that the formal graph be \(A\)-analytic and meromorphic on a suitable adelic tube with strictly positive capacity degree. In the disk case Taylor radii one at all places supply capacity degree zero. \(A\)-analyticity itself includes convergence of the product of local sizes to a positive number. These sizes record initial denominator losses and are not the Cauchy–Hadamard convergence radii. An extension to the complement of a suitable cut could improve a capacity even at fixed Taylor radius; none is implicit in (5)–(7).

Here is an independent check that even considerable additional denominator control does not replace the missing condition. For every split prime \(l\) choose a Gaussian prime \(\pi_l\) of norm \(l\). Put \(S_*(n)=1\) except at the integers \(n=l^2m^2\), where \(m\) is supported entirely on inert primes (the empty support is allowed), and there put \(S_*(n)=(\pi_l/\bar\pi_l)^2\). Define a nonintegral index to have value one. For every inert \(p\), every \((n,p)=1\) and all \(r\ge1\),
\[
                  S_*(np^r)=S_*(np^{r-2})
\]
exactly. Indeed an odd inert exponent rules out the exceptional shape, and adding two to any inert exponent preserves both its applicability and its unique split label. These norm-one numbers have height at most \(\log(2n)\), at most the primes \(l\le\sqrt n\) in their support, and a joint common denominator up to \(X\) of logarithm \(O(\sqrt X)\). Each local radius of \(\sum S_*(n)x^n\) is one. Its graph is even \(A\)-analytic: at a split place over \(l\) take the model at zero, use the triangular analytic change subtracting the series (and add its linear and constant terms if fixing the tangent). Each nonintegral coefficient has valuation \(\ge-2\) and occurs in degree at least \(l^2\); on the ball of radius \(l^{-2/(l^2-1)}\) that term of degree \(n\) has norm at most the radius. The inverse triangular change obeys the same bound. The logarithms of these losses sum to a finite number. At the other places choose unit size, up to harmless finitely many initial primes. This verifies the local-size condition directly.

Yet \(\sum S_*(n)x^n\) is transcendental over \(K(x)\): its coefficients require inverting infinitely many primes, since the value at \(l^2\) has a negative valuation at one prime over \(l\). An algebraic power series over a number field is integral outside finitely many primes by Eisenstein's theorem. The classes of the values \(S_*(l^2)\) have infinite rational rank even on the square subsequence, by their disjoint valuations. Thus the local congruences, the norm-one condition, complex boundedness, joint exponential denominator control, and actual size-product convergence can all coexist with a transcendental series. This example is not asserted to be a modular shell. New information from the actual fixed-weight Euler traces, or a positive adelic continuation estimate for the actual source, would be needed to extract a global rationality assertion. In particular the present height and formal-group results do not give a supply of primes with nonzero \(D_{d,p}\).

**Sources.** Bost–Chambert-Loir, Definition 3.7, Theorem 7.9 and Example 7.10, https://arxiv.org/pdf/math/0702593 . Schwarz–Vologodsky–Walcher, *Integrality of framing and geometric origin of 2-functions*, §2.2, (2.11)–(2.13) and Lemma 4, https://arxiv.org/pdf/1702.07135 . For the original shell, all local normalizations are those of R225 §3, R229 (2)–(4), and R232 (8)–(10) with the full Hecke divisor lists; R233 (5) removes the tame ambiguity before (7).

## Root check of the estimates and the arithmetic scope

The root fetched the complete actual raw blob
4e9dbe3fef648e2c3810470b51d61753e7d20cd7 (15,633 UTF-8 bytes)
and read it in full. No numerical test is needed for these estimates.

For (4) the two fixed weight-one factors separately satisfy
\(|H(x+iy)|\le C y^{-1/2}\) and
\(|G(l^j(x+iy))|\le C(l^jy)^{-1/2}\).
Integration over one period therefore bounds the squared coefficient norm
with its exponential weights by \(C X^2/l^j\) at \(y=1/X\).
For indices at most \(X\), removing those exponential weights costs only
a fixed constant. This proves the displayed norm estimate with a constant
uniform in the varying \(l,j\). After taking the triangle inequality,
the prime-power sum of weights is \(O(\sqrt X)\), which gives \(X^{3/2}\)
for the height-vector norm and \(X^3\) for its square. This is not an
average along square indices.

The assertion \(v_{\mathfrak l}Z(n)=o_l(n)\) uses two different limits in
their stated order. A finite number of \(j\)-terms gives fixed classical
weight-two forms and hence \(o(n)\); their tail is bounded by
\(C n l^{-J/2}\). Letting \(n\) grow with \(J\) fixed and then \(J\) grow
proves the claim for each fixed prime. It supplies no summability over
all primes. Likewise (6) retains its subpower factor; it is not silently
replaced by a linear logarithmic denominator bound.

The next integrality condition uses both rational coordinates. Write
\(S(p^{2k})/S(p^{2k-2})=\exp(u_k)+O(p^{2k})\) in multiplicative congruence
notation, with \(v_p(u_k)=k+v_p(D)\) when the original derivative is
nonzero and \(k>v_p(D)\). The earlier norm-one factor is an integral unit.
Thus the minimum of the two coordinate differences has exactly that
valuation. This is the reason the two rational sequences together detect
the derivative at arbitrary positive valuation; no assumption that its
first digit is a unit has entered (9).

The root separately read Bost--Chambert-Loir's Definition 3.7, Theorem 7.9
and Example 7.10, and Schwarz--Vologodsky--Walcher's Definition (2.11),
Lemma 4 and the 1-function integrality discussion. The capacity
requirement in the former is strictly positive degree; a product of unit
Taylor disks has degree zero. The norm-one example here has a genuinely
summable local-size loss and still infinitely many denominator primes,
so it checks precisely the stronger proposed implication as well.
It is not a counterexample to an unstated modular or geometric theorem.

All estimates, the integral \(E_b\) and the counterexample are independent
of a hypothetical vanishing of the original derivatives. The local
2-function assertion for the actual two rational coordinate series is
an exact test for their vanishing at one inert study prime. No fixed
choice of \(t\) has been made good at all split primes, and no
nonvanishing supply for the original usual Sha problem follows here.

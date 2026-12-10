# The faithful tame logarithm of the original conductor-p CM points

**R57 Supplement 281. Proved intermediate nonvanishing on both original elliptic targets. The original whole-Sha completion standards remain open.** Frozen draft: 13341 UTF-8 bytes, SHA-256 0422e28b5e087b4c3d49324033d2aa6da6da0fa13e99ee332df6b6239ec406a2. Root and independent global review read the full proof. The one source-reference sentence below is qualified after root's direct check of the published Goren–Kassaei paper; the Gaussian lifting argument is included explicitly.

Let \(K=\mathbf Q(i)\), and fix the actual two marked morphisms \(G_d:X\longrightarrow E_d\), \(d=137,219\), of R272–274 over a number field \(L\), with the same full old test vectors and the same marked \(K\)-CM point \(x\). Translate each \(G_d(x)\) to zero. We prove nonvanishing of a specific finite conductor-\(p\) elliptic logarithm **on both original targets**, outside \(O(\log\log X)\) split primes in every sufficiently large window \(X<p\le2X\). This is a finite tame character, distinct from the original infinite algebraic angular character. We also determine its first possible valuation and identify its first digit with the original test; finite nonvanishing alone gives no assertion that this valuation is attained.

Fix a sufficiently large \(p\equiv1\bmod4\), the study embedding and a Serre–Tate parameter \(U\) centered at \(x\). The fixed characteristic-zero period coordinate of R272 satisfies \(v=C_p^{-1}\log(1+U)\) as a formal identity, with \(C_p\) an unramified unit. Let \(\zeta\) be any primitive \(p\)-th root of unity, and write \(x_a\) for the point with \(1+U=\zeta^a\), \(a\in\mathbf F_p^\times\). Relative to the canonical lift of the original Gaussian elliptic curve, these are genuine quasi-canonical lifts of exact conductor \(p\), with the unique lifts of the fixed prime-to-\(p\) level. In particular \(x_a\) and \(Q_{d,a}:=G_d(x_a)\) are algebraic points. Indeed the endomorphisms lifting on a Serre–Tate parameter satisfy \((1+U)^{\alpha-\bar\alpha}=1\); at these points this gives the order \(\mathbf Z+p\mathcal O_K\). CM elliptic curves and their finite level structures descend to number fields. This is the Serre–Tate endomorphism-lifting argument of Goren–Kassaei, *p-adic dynamics of Hecke operators on modular curves*, Prop. 4.2.1, reproduced here for the marked Gaussian fine-level setting, with the unique prime-to-\(p\) level lift. Tame inertia fixes the unramified framing and acts on the labels by multiplication. Replacing \(\zeta\) by \(\zeta^b\), or changing the generator of the Serre–Tate character group by a \(p\)-adic unit, permutes the labels by multiplication and rescales each character sum by a root of unity.

Use \([a]\) for the Teichmüller lift of \(a\) in \(\mathbf Z_p^\times\). For an integer \(k\) define the actual finite logarithm
\[
 S_{d,k}(p)=\sum_{a\in\mathbf F_p^\times}[a]^{-k}
                            \log_{\omega_d}(Q_{d,a}).                    \tag{1}
\]
The elliptic logarithms use the fixed Néron differentials. The subscript 1 designates the faithful character with the displayed orientation. All compact old weights and the rotations which absorb the original \(b_t^k\) are retained in \(G_d\). In particular (1) is defined by a literal sum of logarithms on the original \(E_d\), with no identification of a finite character on all ideles with the infinitely typed \(\xi_0=q^{-1}\). The connection with the original first digit will follow from the common fixed map, with no appeal to an unspecified comparison of two cohomological periods.

**Diagonalizing the local tame action.** Omit the subscript \(d\) for one row. Define an integral coordinate on the Serre–Tate disc by
\[
 W(U)=\frac1{p-1}\sum_{\epsilon\in\mu_{p-1}}
       \epsilon^{-1}\big((1+U)^\epsilon-1\big),\qquad
 W((1+U)^\epsilon-1)=\epsilon W(U).
\]
The \(p\)-adic binomial series have integral coefficients; \(W(0)=0,\ W'(0)=1\), and \(W\) has an integral inverse throughout the open disc. Put \(\varpi=W(\zeta-1)\); then \(v_p(\varpi)=1/(p-1)\) and \(W(\zeta^a-1)=[a]\varpi\) exactly. In the formal variable \(T=\log(1+U)\) over characteristic zero,
\[
                  W=T+T^p/p!+O(T^{2p-1}).
\]
We only use this identity to compute formal coefficients at zero. Evaluations at \(\zeta^a-1\) will use the convergent integral coordinate and the true elliptic logarithm, never an exponential series evaluated at its boundary.

Let \(Y(v)=\log_{\omega_d}(G_d(v))=\sum y_n v^n\), and let \(\mathcal L(W)=\sum A_n W^n\) be the elliptic logarithm of the same map in \(W\). The ramification \(e=\operatorname{ord}_x G_d\ge5\) is fixed. In the elliptic parameter \(z=-X_E/Y_E\), \(z(G_d(W))\in W^e\mathcal O[[W]]\). Since \(\omega_d=\sum b_{j-1}z^{j-1}dz\) has integral coefficients,
\[
 v_p(A_n)\ \ge\ -\lfloor\log_p(n/e)\rfloor\quad(n\ge e),\qquad
 A_n=0\quad(n<e).                                                   \tag{2}
\]
This follows by expanding \(\sum_{j\le n/e} b_{j-1} z(G_d(W))^j/j\). The estimate proves convergence at \(\varpi\) and permits the finite character projection term by term. For \(1\le k<p-1\) one obtains
\[
 \frac{S_k(p)}{p-1}=\sum_{j\ge0} A_{k+j(p-1)}\varpi^{k+j(p-1)},
 \qquad  A_k=C_p^{-k}y_k.                                           \tag{3}
\]
In fact the second equation holds for \(k<p\), by the first terms of \(W\) in \(T\). Every term in (3) with \(j\ge1\) has valuation strictly greater than \(k/(p-1)\): \((k+j(p-1))/e<p^j\) for \(e\ge2,\ 1\le k<p-1\), so \(j-\lfloor\log_p((k+j(p-1))/e)\rfloor\ge1\). Hence whenever \(y_k\) is a \(p\)-unit,
\[
                          v_p(S_k(p))=k/(p-1).                       \tag{4}
\]

For \(k=1\), \(A_1=0\). Since \(W=T+O(T^p)\) and the linear term of \(Y\) vanishes, the entire degree-\(p\) coefficient in this coordinate is \(A_p=C_p^{-p}y_p\). In the notation of R272 \(y_p=c_{d,p-1}/p\in\mathcal O\). Terms with \(j\ge2\) in (3) now have valuation at least \(2+1/(p-1)\). Indeed \((1+j(p-1))/e<p^{j-1}\) for \(j\ge2\) since \(e\ge5\). Therefore
\[
  \frac{S_{d,1}(p)}{p-1}=C_p^{-p}y_{d,p}\varpi^p
               +O_{v_p}\!\left(2+\frac1{p-1}\right).                 \tag{5}
\]
Here \(O_{v_p}(a)\) denotes an error of valuation at least \(a\). The faithful tame elliptic logarithm has its first possible digit at \(1+1/(p-1)\), and this digit is nonzero precisely when the original \(\Theta'_d(0)\) is a \(p\)-adic unit. No choices of algebraic embeddings between different primes are used in (5).

**Faithful conjugates.** The algebraic tensor
\[
               \mathcal Q_{d,k}=\sum_a Q_{d,a}\otimes [a]^{-k}
 \ \in \left(E_d(\overline{\mathbf Q})\otimes_{\mathbf Z}\mathbf Q\right)
                              \otimes_{K}\overline{\mathbf Q}
\]
uses the specified complex multiplication action of \(K={\rm End}^0(E_d)\) on the first factor and its chosen differential embedding on the second. View the finite roots of unity as algebraic numbers under the fixed \(p\)-adic embedding. Its logarithm is \(S_{d,k}(p)\). The algebraic-coefficient logarithm map on the finite span of these points is injective. For completeness take a \(K\)-basis of the span of the points modulo torsion, chosen as rational combinations of algebraic points. Clear fixed denominators when representing them by algebraic points. If an algebraic linear combination of their logarithms vanished, the corresponding algebraic point of \(E_d^r\) would have logarithm in a proper algebraic hyperplane. Any non-torsion algebraic point has nonzero logarithm after passing to the formal group; all the original points here are already in it. Fuchs–Pham's \(p\)-adic analytic subgroup theorem (Th. 2.2) places the tuple in a proper algebraic subgroup. By Poincaré reducibility a proper abelian subvariety of \(E_d^r\) is killed by a nonzero homomorphism \(E_d^r\to E_d\) with coefficients in \(K\) after isogeny. Killing any finite components then yields a \(K\)-linear dependence of the basis modulo torsion. The rank-one case follows directly from the kernel of the elliptic logarithm on algebraic points. This proves the claimed injectivity and
\[
                          S_{d,k}(p)=0\quad\Longleftrightarrow\quad
                          \mathcal Q_{d,k}=0.                         \tag{6}
\]

For \(p\equiv1\bmod4\), \(K\subset\mathbf Q(\mu_{p-1})\). If \((k,p-1)=1\) and \(k\equiv1\bmod4\), the operation \(\epsilon\mapsto\epsilon^k\) is in the Galois group of the coefficient cyclotomic field over \(K\). Acting **only on the coefficient factor** of the displayed tensor sends \(\mathcal Q_{d,1}\) to \(\mathcal Q_{d,k}\). The geometric points are kept fixed. This transfers exact vanishing by (6); it need not preserve a \(p\)-adic valuation. In particular,
\[
 S_{d,1}(p)=0\quad\Longrightarrow\quad
 y_{d,k}\ \hbox{is not a \(p\)-unit for every }\
 1\le k<p-1,\ (k,p-1)=1,\ k\equiv1\bmod4.                           \tag{7}
\]

**A thin uniform exception.** R272's fixed tame test and Greenberg's theorem give \(y_{d,k}\ne0\) for all sufficiently large \(k\equiv1\bmod8\), for both original targets simultaneously. Here \(k y_{d,k}=c_{d,k-1}\). In that progression the dyadic type and both archimedean signs are fixed; the actual old Gauss vectors test the surviving annuli and the two complex Hecke factors of bounded conductor are nonzero at all sufficiently large such weights. We require actual nonzero algebraic coefficients; a statement about a possibly changing family of old test vectors would not suffice.

We give the elementary size bound needed uniformly in \(k\). For fixed integers \(A,B>0\) and the one fixed number field \(L\) of the sources, one has
\[
 B A^k k! y_{d,k}\in\mathcal O_L,\qquad
 \log\left|N_{L/\mathbf Q}(B A^k k! y_{d,k})\right|=O(k\log(2k))
                                                           \tag{8}
\]
whenever the coefficient is nonzero; enlarge \(L\) a fixed amount if needed. To verify integrality, work on a fixed algebraic neighborhood of the marked Gaussian point, with an étale local parameter \(t\), and use the frame of the rank-two Gauss–Manin differential system regular there. Its two normalized solutions and their first derivatives are local analytic functions governed by a first-order algebraic system. After adjoining the fixed inverse denominators that are nonzero at the point, \(v=\beta/\alpha\) is a coordinate of the frame and \(dv/dt\) is invertible. The derivation \(D=(dv/dt)^{-1}d/dt\) is regular on a smaller fixed affine neighborhood of that frame. The fixed finite-level algebraic data of \(X\) and of the tame map are allowed there. Adjoin another affine coordinate \(Y\) with \(DY=(G_d^*\omega_d)(D)\) and initial value zero. Giving a derivation on that coordinate requires only this regular function. Choose finite algebra generators, including the necessary inverse denominators, and express their derivatives as polynomials in the generators over \(L\). Scale the generators to have integral initial values, and multiply \(D\) by a fixed \(A\) to clear all polynomial coefficients in these expressions. The resulting integral algebra is preserved by \(AD\). Evaluating \((AD)^k(BY)\) at the initial point proves the first part of (8). For the second, each complex embedding has a positive analytic radius for the regular system at its nonsingular initial point. Cauchy's estimate at any smaller radius gives \(|y_{d,k}|\le C^{k+1}\) simultaneously at the finitely many embeddings. This proves (8).

In \(X<p\le2X\), put \(H=C_0\log X\), with a sufficiently large fixed \(C_0\), for instance 100. Use primes \(k\equiv1\bmod8\) in \([H/2,H]\) above the fixed nonvanishing threshold. The prime number theorem in that fixed progression gives \(\sum\log k=H/8+o(H)\) on this interval. The primes \(k\) dividing \(p-1\) have sum of their logarithms at most \(\log(2X)\). Hence \(\gg H/\log H\) trial primes remain for each \(p\), all with \(k<p-1\). For a bad \(p\) for which at least one of the two specified sums is zero, apply (7) to that row. Since \(p>H\), outside the fixed divisors of \(AB\) its \(y_{d,k}\) are integral by (8) and \(k!\) is a unit. Each of those \(\gg H/\log H\) trial primes therefore gives divisibility by the rational prime \(p\) of the corresponding nonzero norm in (8). Summing logarithms of **all** the nonzero trial norms for both rows costs \(O(H^2)\): each contributes \(O(H\log H)\) and there are \(O(H/\log H)\) primes. Each bad study prime consumes \(\gg(H/\log H)\log X\) of this sum. It follows that
\[
 \#\{X<p\le2X:\ p\equiv1\bmod4,\ S_{137,1}(p)S_{219,1}(p)=0\}
                           \ll \log\log X .                            \tag{9}
\]
The constants may depend on the two fixed algebraic maps and their fixed old levels. In particular the two actual faithful tame character components of the geometric points are simultaneously non-torsion in the indicated coefficient space outside this thin exceptional set. The comparison is qualitative at (6) and quantitative at (4), (5), and (9). The remaining horizontal gap is exact: a nonzero \(S_{d,1}\) can land at valuation at least \(2+1/(p-1)\), and (6) does not transport the valuation of a different faithful character to this one. This result supplies no bound on the full strict Selmer excess and no proof of infinitely many original nonzero first derivatives.

Primary sources. E. Goren and P. Kassaei, *p-adic dynamics of Hecke operators on modular curves*, Prop. 4.2.1, pp. 402–403, https://doi.org/10.5802/jtnb.1165 . C. Fuchs and D. H. Pham, *The p-adic analytic subgroup theorem revisited*, Th. 2.2, https://arxiv.org/abs/1502.00768 . R272–274 give the original fixed maps, their tame torus and angular frames, and the exact unit comparison in (5); Greenberg's *On the critical values of Hecke L-functions for imaginary quadratic fields*, Invent. Math. 79 (1985), Th. 1, is applied in their fixed positive-sign progression.

## Source qualification and exact remaining scope

Goren–Kassaei impose a standing exclusion of the Gaussian and Eisenstein endomorphism algebras in their ordinary graph/dynamics sections. We do not import those graph or orbit assertions. The endomorphism-lifting proof of their Proposition 4.2.1 only uses the Serre–Tate pairing and the invertibility of the discriminant at the ordinary study prime. The calculation above applies it directly with the Gaussian order and the fixed fine marking of R272; the automorphism quotient is absent. Root read the published proposition and its full proof on pp.402–403, and Fuchs–Pham Theorem 2.2 with its algebraic-point conclusion.

Both specified finite tame components are nonzero for almost every split study prime in the strong window sense (9). This is exact characteristic-zero nonvanishing. Equation (5) identifies the original mod-p first digit with a stricter minimum-valuation condition; a nonzero component may have larger valuation. No coefficient-field Galois automorphism in (6) has been used to carry a valuation between different p-adic embeddings, and no extra global descent or divisibility theorem is asserted here.
